"""Acquire matched Blender renders and project evaluated geometry into pixels.

Run inside Blender. RGB is normalized display-linear sRGB after the scene's
display transform; it is not scene-linear radiance or material transmittance.
"""

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
import re
import sys
from time import perf_counter

import bpy
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "production" / "scripts" / "blender"))
from qa_reveal import camera_ray, opaque_proxy


def project_path(path):
    """Resolve an evidence path and reject paths outside the authorized root."""
    resolved = Path(path).resolve()
    if ROOT not in resolved.parents:
        raise ValueError(f"Evidence path is outside the project: {resolved}")
    return resolved


def file_hash(path):
    with project_path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def digest(value):
    encoded = json.dumps(value, sort_keys=True, allow_nan=False).encode()
    return hashlib.sha256(encoded).hexdigest()


def mask_hash(mask):
    sha = hashlib.sha256(str((mask.shape, mask.dtype)).encode())
    sha.update(mask.tobytes())
    return sha.hexdigest()


def mesh_hash(objects):
    """Fingerprint evaluated target geometry including world transforms."""
    deps = bpy.context.evaluated_depsgraph_get()
    payload = []
    for obj in sorted(objects, key=lambda candidate: candidate.name):
        evaluated = obj.evaluated_get(deps)
        mesh = evaluated.to_mesh()
        try:
            vertices = [list(evaluated.matrix_world @ vertex.co) for vertex in mesh.vertices]
            faces = [list(face.vertices) for face in mesh.polygons]
            payload.append((obj.name, vertices, faces))
        finally:
            evaluated.to_mesh_clear()
    return digest(payload)


def configure_optix(scene):
    """Select the installed OptiX GPU in memory without saving preferences."""
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "OPTIX"
    prefs.refresh_devices()
    enabled = []
    for device in prefs.devices:
        device.use = device.type == "OPTIX"
        if device.use:
            enabled.append(device.name)
    if not enabled:
        raise RuntimeError("No OptiX device available")
    scene.cycles.device = "GPU"
    return enabled


@dataclass(frozen=True)
class Raster:
    path: Path
    sha256: str
    rgb: np.ndarray
    frame: int
    camera_sha256: str
    settings_sha256: str
    seconds: float | None = None


class CameraView:
    def __init__(self, scene, deps, width, height, ignored, camera, opacity):
        self.scene = scene
        self.deps = deps
        self.width, self.height = width, height
        self.camera = (camera or scene.camera).evaluated_get(deps)
        if self.camera.data.type not in {"PERSP", "ORTHO"}:
            raise ValueError("Only perspective and orthographic cameras are supported")
        corners = self.camera.data.view_frame(scene=scene)
        self.frustum = (min(v.x for v in corners), max(v.x for v in corners),
                        min(v.y for v in corners), max(v.y for v in corners), corners[0].z)
        vertices, faces, self.owners = [], [], []
        ignored = set(ignored)
        for instance in deps.object_instances:
            obj = instance.object
            if (obj.type != "MESH" or not instance.show_self or obj.original.name in ignored
                    or not opaque_proxy(obj, deps, opacity)):
                continue
            mesh = obj.to_mesh()
            try:
                offset = len(vertices)
                vertices.extend(instance.matrix_world @ v.co for v in mesh.vertices)
                for face in mesh.polygons:
                    faces.append([offset + i for i in face.vertices])
                    self.owners.append(obj.original.name)
            finally:
                obj.to_mesh_clear()
        self.tree = BVHTree.FromPolygons(vertices, faces) if faces else None

    def ray(self, x, y):
        """Accept subpixel coordinates, with (0, 0) the top-left pixel center."""
        if not (-.5 <= x < self.width-.5 and -.5 <= y < self.height-.5):
            raise ValueError("Cannot cast a ray outside the raster")
        return camera_ray(self.camera, self.scene, x, self.height - 1 - y,
                          self.width, self.height, self.frustum)

    def hit(self, x, y):
        ray = self.ray(x, y)
        if self.tree is None:
            return None, None
        position, _, index, _ = self.tree.ray_cast(*ray)
        return (None, None) if index is None else (self.owners[index], position)

    def project(self, world):
        uv = world_to_camera_view(self.scene, self.camera, world)
        if not (0 <= uv.x < 1 and 0 < uv.y <= 1 and
                self.camera.data.clip_start <= uv.z <= self.camera.data.clip_end):
            return None
        return uv.x*self.width-.5, (1-uv.y)*self.height-.5

    def bounds(self, objects):
        """Conservative clipped ROI in xmin, ymin, xmax-exclusive, ymax-exclusive order."""
        from mathutils import Vector
        uv = []
        for obj in objects:
            evaluated = obj.evaluated_get(self.deps)
            corners = [world_to_camera_view(self.scene, self.camera, evaluated.matrix_world @ Vector(v))
                       for v in evaluated.bound_box]
            near, far = self.camera.data.clip_start, self.camera.data.clip_end
            if all(v.z < near for v in corners) or all(v.z > far for v in corners):
                continue
            if any(v.z < near for v in corners):
                return 0, 0, self.width, self.height
            uv.extend(corners)
        if not uv:
            return None
        x = [v.x*self.width-.5 for v in uv]
        y = [(1-v.y)*self.height-.5 for v in uv]
        box = (max(0, int(np.floor(min(x)))), max(0, int(np.floor(min(y)))),
               min(self.width, int(np.ceil(max(x)))+1), min(self.height, int(np.ceil(max(y)))+1))
        return box if box[0] < box[2] and box[1] < box[3] else None


class Capture:
    def __init__(self, output):
        self.output = project_path(output)
        self.output.mkdir(parents=True, exist_ok=True)
        self.scene = bpy.context.scene
        self.source = project_path(bpy.data.filepath)
        self.source_sha256 = file_hash(self.source)
        self.renders = []
        render = self.scene.render
        if (render.use_border or render.use_multiview or render.use_motion_blur
                or render.use_sequencer and self.scene.sequence_editor is not None):
            raise ValueError("Registration requires unbordered single-view stills without motion blur or VSE")
        if self.scene.display_settings.display_device != "sRGB":
            raise ValueError("Only an sRGB display device is supported")
        self.width = render.resolution_x * render.resolution_percentage // 100
        self.height = render.resolution_y * render.resolution_percentage // 100

    def frame(self, frame):
        if type(frame) is not int or frame < 1:
            raise ValueError("Require a positive integer frame")
        self.scene.frame_set(frame)
        bpy.context.view_layer.update()

    def view(self, ignored=(), camera=None, opacity=1e-6):
        bpy.context.view_layer.update()
        return CameraView(self.scene, bpy.context.evaluated_depsgraph_get(), self.width,
                          self.height, ignored, camera, opacity)

    def _registration(self):
        bpy.context.view_layer.update()
        s = self.scene
        camera = s.camera.evaluated_get(bpy.context.evaluated_depsgraph_get())
        r = s.render
        view = s.view_settings
        image = r.image_settings
        camera_sha = digest((camera.original.name, [list(row) for row in camera.matrix_world],
                             [list(v) for v in camera.data.view_frame(scene=s)],
                             camera.data.type, camera.data.clip_start, camera.data.clip_end))
        cycles = []
        if r.engine == "CYCLES":
            cycles = [getattr(s.cycles, key) for key in (
                "device", "samples", "use_adaptive_sampling", "adaptive_threshold", "seed",
                "use_animated_seed", "use_denoising", "denoiser", "denoising_input_passes",
                "denoising_prefilter", "denoising_use_gpu", "max_bounces", "transparent_max_bounces")]
        settings_sha = digest((bpy.app.version_string, r.engine, self.width, self.height,
                               r.pixel_aspect_x, r.pixel_aspect_y, r.film_transparent,
                               r.use_compositing, bpy.context.view_layer.name,
                               s.display_settings.display_device, view.view_transform, view.look,
                               view.exposure, view.gamma, view.use_curve_mapping,
                               image.file_format, image.color_mode, image.color_depth,
                               image.color_management, cycles))
        return s.frame_current, camera_sha, settings_sha

    def load(self, path):
        """Decode an sRGB PNG. The caller must verify provenance for supplied files."""
        path = project_path(path)
        if path.suffix.lower() != ".png":
            raise ValueError("Require an sRGB PNG raster")
        image = bpy.data.images.load(str(path), check_existing=False)
        try:
            image.colorspace_settings.name = "Non-Color"
            if tuple(image.size) != (self.width, self.height) or image.channels != 4:
                raise ValueError(f"Unmatched raster dimensions or channels: {path}")
            pixels = np.empty(self.width*self.height*4, dtype=np.float32)
            image.pixels.foreach_get(pixels)
            rgba = pixels.reshape(self.height, self.width, 4)[::-1]
            if not np.all(rgba[..., 3] == 1):
                raise ValueError(f"Expected opaque rendered pixels: {path}")
            srgb = rgba[..., :3]
            rgb = np.where(srgb <= .04045, srgb/12.92, ((srgb+.055)/1.055)**2.4)
        finally:
            bpy.data.images.remove(image)
        return Raster(path, file_hash(path), rgb, *self._registration())

    def render(self, label):
        """Render without saving the blend or overwriting an evidence image."""
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", label):
            raise ValueError("Use a filename-safe render label")
        path = project_path(self.output / f"{label}.png")
        if path.exists():
            raise FileExistsError(path)
        render = self.scene.render
        if render.image_settings.file_format != "PNG" or render.image_settings.color_management != "FOLLOW_SCENE":
            raise ValueError("Configure native PNG with Follow Scene color management")
        old_path, old_extension = render.filepath, render.use_file_extension
        registration = self._registration()
        start = perf_counter()
        try:
            render.filepath = str(path)
            render.use_file_extension = False
            result = bpy.ops.render.render(write_still=True)
        finally:
            render.filepath, render.use_file_extension = old_path, old_extension
        elapsed = perf_counter() - start
        if "FINISHED" not in result or registration != self._registration():
            raise RuntimeError(f"Render did not finish with stable registration: {path}")
        loaded = self.load(path)
        raster = Raster(loaded.path, loaded.sha256, loaded.rgb, *registration, seconds=elapsed)
        self.renders.append({"path": str(path.relative_to(ROOT)), "sha256": raster.sha256,
                             "frame": raster.frame, "seconds": elapsed,
                             "camera_sha256": raster.camera_sha256, "settings_sha256": raster.settings_sha256})
        return raster

    def register(self, surface_id, geometry_sha, actual, covered, opened, target_mask, valid_mask):
        frame, camera, settings = self._registration()
        common = dict(frame=frame, camera_sha256=camera, settings_sha256=settings,
                      color_space="linear_rgb", surface_id=surface_id,
                      target_geometry_sha256=geometry_sha)
        result = {}
        for name, raster in (("actual", actual), ("covered", covered), ("opened", opened)):
            if (raster.frame, raster.camera_sha256, raster.settings_sha256) != (frame, camera, settings):
                raise ValueError(f"Unmatched raster registration: {name}")
            result[name] = dict(common, source_sha256=raster.sha256)
        for name, mask in (("target_mask", target_mask), ("valid_mask", valid_mask)):
            result[name] = dict(common, source_sha256=mask_hash(mask))
        return result
