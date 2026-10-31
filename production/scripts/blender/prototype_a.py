"""Small Blender helpers; run with Blender --python, or import in its console."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import sys
import time
from datetime import datetime, timezone

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_prototypeA_scene as builder


def owned_role(role):
    matches = [o for o in bpy.context.scene.objects
               if o.get(builder.OWNER_KEY) == builder.OWNER
               and o.get("prototype_a_role") == role]
    if len(matches) != 1:
        raise ValueError(f"Expected one helper-owned {role}; build the scene first")
    return matches[0]


def apply_motion(path):
    builder.MOTION_JSON_PATH = Path(path)
    motion = builder.load_motion()
    builder.validate_endpoints(motion["frames"])
    root = owned_role("motion_root")
    if root.parent or root.constraints or tuple(root.location) != (0, 0, 0):
        raise ValueError("Motion root must remain unconstrained at globe origin")
    if tuple(root.scale) != (1, 1, 1):
        raise ValueError("Motion root scale must remain one")
    old = root.animation_data.action if root.animation_data else None
    root.animation_data_clear()
    builder.animate_root(root, motion["frames"])
    if old and old.users == 0:
        bpy.data.actions.remove(old)
    bpy.context.scene.frame_set(bpy.context.scene.frame_current)


def helper_object(name, kind):
    obj = bpy.data.objects.get(name)
    if obj:
        if (obj.get(builder.OWNER_KEY) != builder.OWNER
                or obj.name not in bpy.context.scene.objects or obj.type != kind):
            raise ValueError("Unowned helper name collision: " + name)
        if obj.parent or obj.constraints or obj.animation_data or obj.data.users != 1:
            raise ValueError("Helper has manual rigging/shared data: " + name)
        return obj
    data = (bpy.data.cameras.new(name) if kind == "CAMERA"
            else bpy.data.lights.new(name, "SUN"))
    obj = bpy.data.objects.new(name, data)
    obj[builder.OWNER_KEY] = builder.OWNER
    bpy.context.scene.collection.objects.link(obj)
    return obj


def frame_globe(frame=None):
    """Move only our camera. Optional frame chooses viewing direction toward Plate 501.

    Restore the timeline afterwards; no geological transforms or keys are edited.
    """
    scene = bpy.context.scene
    earth = owned_role("earth")
    root = owned_role("motion_root")
    camera = helper_object("PA_BenchmarkCamera", "CAMERA")
    previous = scene.frame_current
    subframe = scene.frame_subframe
    try:
        if frame is not None:
            if not 1 <= frame <= 600:
                raise ValueError("Frame must be 1..600")
            scene.frame_set(frame)
        center = earth.matrix_world.translation.copy()
        direction = camera.location - center
        if frame is not None or direction.length < 0.01:
            points = [o.matrix_world @ Vector(p.co[:3]) for o in root.children
                      if o.type == "CURVE" for s in o.data.splines for p in s.points]
            if not points:
                raise ValueError("No Plate 501 curve points to frame")
            direction = sum(points, Vector()) / len(points) - center
        if direction.length < 1e-6:
            raise ValueError("Cannot determine camera direction")
        radius = max((earth.matrix_world @ Vector(c) - center).length
                     for c in earth.bound_box) / math.sqrt(3)
        if max(earth.scale) - min(earth.scale) > 1e-6:
            raise ValueError("Framing requires a uniformly scaled globe")
        camera.data.type = "PERSP"
        camera.data.lens = 50
        camera.data.sensor_width = 36
        camera.data.sensor_fit = "HORIZONTAL"
        camera.data.shift_x = camera.data.shift_y = 0
        camera.data.dof.use_dof = False
        aspect = (scene.render.resolution_x * scene.render.pixel_aspect_x /
                  (scene.render.resolution_y * scene.render.pixel_aspect_y))
        half_fov = math.atan(min(0.36, 0.36 / aspect))
        distance = radius / math.sin(math.atan(math.tan(half_fov) * 0.8))
        camera.location = center + direction.normalized() * distance
        camera.rotation_euler = (center - camera.location).to_track_quat('-Z', 'Y').to_euler()
        camera.data.clip_start = 0.01
        camera.data.clip_end = max(100, distance + radius * 2)
        scene.camera = camera
    finally:
        scene.frame_set(previous, subframe=subframe)
    return camera


def preset(engine):
    scene = bpy.context.scene
    devices = []
    if engine == "cycles":
        prefs = bpy.context.preferences.addons["cycles"].preferences
        prefs.compute_device_type = "OPTIX"
        prefs.get_devices()
        devices = [d.name for d in prefs.devices if d.type == "OPTIX"]
        if not devices:
            raise RuntimeError("No OptiX GPU available; no CPU fallback")
        for device in prefs.devices:
            device.use = device.type == "OPTIX"
        scene.render.engine = "CYCLES"
        scene.cycles.device = "GPU"
        scene.cycles.samples = 64
        scene.cycles.use_adaptive_sampling = True
        scene.cycles.adaptive_threshold = 0.01
        scene.cycles.adaptive_min_samples = 0
        scene.cycles.use_denoising = True
        scene.cycles.denoiser = "OPENIMAGEDENOISE"
        scene.cycles.seed = 0
        scene.cycles.use_animated_seed = False
        scene.cycles.max_bounces = 12
        scene.cycles.diffuse_bounces = 4
        scene.cycles.glossy_bounces = 4
        scene.cycles.transmission_bounces = 12
        scene.cycles.transparent_max_bounces = 8
        scene.cycles.volume_bounces = 0
    else:
        engines = scene.render.bl_rna.properties['engine'].enum_items.keys()
        scene.render.engine = ('BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in engines
                               else 'BLENDER_EEVEE')
        scene.eevee.taa_render_samples = 64
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    scene.render.resolution_percentage = 100
    scene.render.pixel_aspect_x = scene.render.pixel_aspect_y = 1
    scene.render.fps, scene.render.fps_base = 24, 1.0
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"
    scene.render.image_settings.compression = 15
    scene.render.film_transparent = False
    scene.render.use_border = False
    scene.render.use_compositing = False
    scene.render.use_sequencer = False
    scene.render.use_motion_blur = False
    scene.render.use_persistent_data = False
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0
    scene.view_settings.gamma = 1
    return devices


def build(data_dir):
    data_dir = Path(data_dir).resolve()
    builder.GEOJSON_100MA_PATH = data_dir / "reconstructed_pygplates_100.00Ma.geojson"
    builder.GEOJSON_60MA_PATH = data_dir / "reconstructed_pygplates_60.00Ma.geojson"
    builder.MOTION_JSON_PATH = data_dir / "plate501_motion_100Ma_to_60Ma.json"
    builder.build_scene()
    scene = bpy.context.scene
    scene["prototype_a_inputs"] = json.dumps({p.name: hashlib.sha256(p.read_bytes()).hexdigest()
        for p in (builder.GEOJSON_100MA_PATH, builder.GEOJSON_60MA_PATH, builder.MOTION_JSON_PATH)})


def benchmark(output, start=300, end=None, warmup=1):
    end = start if end is None else end
    if not 1 <= start <= end <= 600 or end - start >= 48:
        raise ValueError("Use 1..600 and at most 48 frames per benchmark")
    if not 0 <= warmup <= 3:
        raise ValueError("Warmup must be 0..3")
    scene = bpy.context.scene
    if scene.camera is None:
        raise ValueError("Set a camera before rendering")
    output = Path(output).resolve()
    output.mkdir(parents=True, exist_ok=False)  # Never overwrite a previous run.
    camera = scene.camera
    report = dict(schema_version=1, started_utc=datetime.now(timezone.utc).isoformat(),
                  blender=bpy.app.version_string, engine=scene.render.engine,
                  resolution=[scene.render.resolution_x, scene.render.resolution_y,
                              scene.render.resolution_percentage],
                  samples=(scene.cycles.samples if scene.render.engine == 'CYCLES'
                           else scene.eevee.taa_render_samples),
                  fps=scene.render.fps / scene.render.fps_base,
                  inputs=json.loads(scene.get("prototype_a_inputs", "{}")),
                  blend_file=bpy.data.filepath, objects=len(scene.objects),
                  camera_matrix=[list(row) for row in camera.matrix_world],
                  lens=camera.data.lens, view_transform=scene.view_settings.view_transform,
                  warmup_count=warmup, records=[], status="running",
                  timing="wall seconds; measured frames include PNG encoding/write",
                  gpu_memory_mib=None,
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  builder_sha256=hashlib.sha256(Path(builder.__file__).read_bytes()).hexdigest())
    if scene.render.engine == 'CYCLES':
        prefs = bpy.context.preferences.addons['cycles'].preferences
        report.update(devices=[d.name for d in prefs.devices if d.use],
                      adaptive_threshold=scene.cycles.adaptive_threshold,
                      denoiser=scene.cycles.denoiser, seed=scene.cycles.seed)
    old_frame, old_subframe, old_path = scene.frame_current, scene.frame_subframe, scene.render.filepath

    def log():
        temp = output / "benchmark.tmp"
        temp.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        temp.replace(output / "benchmark.json")

    log()
    try:
        for index, frame in enumerate([start] * warmup + list(range(start, end + 1))):
            is_warmup = index < warmup
            scene.frame_set(frame)
            scene.render.filepath = str(output / f"frame_{frame:04d}.png")
            began = time.perf_counter()
            result = bpy.ops.render.render(write_still=not is_warmup)
            if 'FINISHED' not in result:
                raise RuntimeError("Render cancelled")
            report['records'].append(dict(frame=frame, warmup=is_warmup,
                seconds=time.perf_counter() - began,
                png=None if is_warmup else scene.render.filepath,
                bytes=None if is_warmup else Path(scene.render.filepath).stat().st_size))
            log()
        report['status'] = 'complete'
    except BaseException as exc:
        report.update(status='failed', error=str(exc))
        raise
    finally:
        log()
        scene.frame_set(old_frame, subframe=old_subframe)
        scene.render.filepath = old_path
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['build', 'motion', 'camera', 'preset', 'render'])
    parser.add_argument('--data-dir', type=Path, default=builder.DATA_DIR)
    parser.add_argument('--motion', type=Path)
    parser.add_argument('--engine', choices=['eevee', 'cycles'], default='eevee')
    parser.add_argument('--frame', type=int, default=300)
    parser.add_argument('--end', type=int)
    parser.add_argument('--warmup', type=int, default=1)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--save', type=Path)
    args = parser.parse_args(argv)
    if args.save and args.save.exists():
        parser.error('--save must be a new .blend path')
    if args.save and args.save.suffix.lower() != '.blend':
        parser.error('--save must end in .blend')
    if args.command == 'render' and args.output is None:
        parser.error('render needs --output (a new directory)')
    if args.command == 'motion' and args.motion is None:
        parser.error('motion needs --motion')
    if args.command == 'build':
        # Dedicated empty scene isolates factory cube and any manually authored scene.
        scene = bpy.data.scenes.get('PA_Benchmark')
        if scene is None:
            scene = bpy.data.scenes.new('PA_Benchmark')
            scene[builder.OWNER_KEY] = builder.OWNER
        elif scene.get(builder.OWNER_KEY) != builder.OWNER:
            raise ValueError('Unowned PA_Benchmark scene')
        bpy.context.window.scene = scene
        build(args.data_dir)
        preset(args.engine)
        frame_globe(args.frame)
        sun = helper_object('PA_BenchmarkSun', 'LIGHT')
        sun.rotation_euler = scene.camera.rotation_euler
        sun.data.energy = 3
        sun.data.angle = math.radians(10)
    elif args.command == 'motion':
        apply_motion(args.motion)
        hashes = json.loads(bpy.context.scene.get('prototype_a_inputs', '{}'))
        hashes[args.motion.name] = hashlib.sha256(args.motion.read_bytes()).hexdigest()
        bpy.context.scene['prototype_a_inputs'] = json.dumps(hashes)
    elif args.command == 'camera':
        frame_globe(args.frame)
    elif args.command == 'preset':
        preset(args.engine)
    elif args.command == 'render':
        preset(args.engine)
        benchmark(args.output, args.frame, args.end, args.warmup)
    if args.save:
        args.save.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(args.save.resolve()))


if __name__ == '__main__':
    main(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])
