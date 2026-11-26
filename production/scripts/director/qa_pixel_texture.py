"""Matched rendered texture diagnostics for camera-projected surfaces.

Run in a fresh Blender process with a verified source blend and a contract.
Only diagnostic PNGs, per-pixel masks and JSON are written. Appearance
decisions use decoded display-linear RGB under identical color management.
"""
import argparse
from contextlib import contextmanager
from dataclasses import asdict, dataclass
import hashlib
import json
import math
from pathlib import Path
import sys
import time

import numpy as np


@dataclass(frozen=True)
class TexturePolicy:
    min_visible_pixels: int = 32
    min_component_pixels: int = 8
    min_deviation: float = 0.06
    min_reference_contrast: float = 0.06
    min_hypothesis_progress: float = 0.60
    max_hypothesis_progress: float = 1.40
    max_axis_residual: float = 0.35
    b1_replay_tolerance: float = 0.02

    def __post_init__(self):
        if (type(self.min_visible_pixels) is not int or type(self.min_component_pixels) is not int or
                not 1 <= self.min_component_pixels <= self.min_visible_pixels or
                not 0 < self.min_reference_contrast <= math.sqrt(3) or
                not 0 < self.min_deviation <= math.sqrt(3) or
                not 0 < self.b1_replay_tolerance < self.min_deviation or
                not 0 < self.min_hypothesis_progress <= 1 <= self.max_hypothesis_progress or
                not math.isfinite(self.max_hypothesis_progress) or
                not 0 < self.max_axis_residual <= 1):
            raise ValueError("Invalid texture policy")


def components(mask, minimum):
    """Return supported four-connected component area and half-open bounds."""
    height, width = mask.shape
    points = set(np.flatnonzero(mask).tolist())
    reports = []
    while points:
        point = points.pop()
        queue = [point]
        y, x = divmod(point, width)
        x0, x1, y0, y1 = x, x, y, y
        for p in queue:
            py, px = divmod(p, width)
            x0, x1 = min(x0, px), max(x1, px)
            y0, y1 = min(y0, py), max(y1, py)
            neighbors = (p-1 if px else -1,
                         p+1 if px+1 < width else -1,
                         p-width if py else -1,
                         p+width if py+1 < height else -1)
            for neighbor in neighbors:
                if neighbor in points:
                    points.remove(neighbor)
                    queue.append(neighbor)
        if len(queue) >= minimum:
            reports.append({"pixels": len(queue), "bbox_xyxy": [x0, y0, x1+1, y1+1]})
    return sorted(reports, key=lambda row: (-row["pixels"], row["bbox_xyxy"]))


def interior(mask):
    """Discard one pixel at object/depth boundaries and frame edges."""
    out = np.zeros_like(mask)
    out[1:-1, 1:-1] = (mask[1:-1, 1:-1] & mask[:-2, 1:-1] &
                        mask[2:, 1:-1] & mask[1:-1, :-2] & mask[1:-1, 2:])
    return out


def _dilate_binary(mask, radius):
    """Exact separable Chebyshev-square binary dilation without SciPy."""
    if radius <= 0:
        return mask.copy()
    h, w = mask.shape
    pad_x = np.pad(mask, ((0, 0), (radius, radius)), mode="constant", constant_values=False)
    horiz = np.zeros_like(mask, dtype=bool)
    for dx in range(2 * radius + 1):
        horiz |= pad_x[:, dx:dx + w]
    pad_y = np.pad(horiz, ((radius, radius), (0, 0)), mode="constant", constant_values=False)
    out = np.zeros_like(mask, dtype=bool)
    for dy in range(2 * radius + 1):
        out |= pad_y[dy:dy + h, :]
    return out


def _distance_to_mask_px(source_mask, target_mask):
    """Exact 2D Euclidean pixel distance from True pixels in `target_mask` to `source_mask`."""
    ty, tx = np.nonzero(target_mask)
    if not len(tx):
        return np.empty(0, dtype=np.float32)
    sy, sx = np.nonzero(source_mask)
    if not len(sx):
        return np.full(len(tx), np.inf, dtype=np.float32)
    # Chunked broadcast keeps peak RAM tiny even on large masks.
    min_d2 = np.full(len(tx), np.inf, dtype=np.float64)
    sx_f = sx.astype(np.float64)
    sy_f = sy.astype(np.float64)
    for start in range(0, len(tx), 2048):
        end = start + 2048
        dx = tx[start:end, None].astype(np.float64) - sx_f[None, :]
        dy = ty[start:end, None].astype(np.float64) - sy_f[None, :]
        min_d2[start:end] = np.min(dx * dx + dy * dy, axis=1)
    return np.sqrt(min_d2).astype(np.float32)


def measure_texture(actual, clean, variants, mask, footprints, native_ground, policy, *,
                    overhang_halos=None, parallax_envelopes_px=None, overhang_radius_px=32):
    """Measure one target; texture signatures require independently fixed geometry.

    `variants` maps the historically covered/baked texture roles to matched RGB
    references. The per-role footprint maps cover names to boolean masks inside
    physical projector geometry. When `overhang_halos` is supplied (Attempt 1),
    outside-footprint plate matches connected within the bounded overhang halo
    around physical cover/continuation silhouettes are attributed to
    `BAKED_COVER_BOUNDARY_OVERHANG` (never silently ignored), and `parallax_envelopes_px`
    (Attempt 2) partitions overhang vs true 3D slab-height parallax distances.
    """
    actual, clean = (np.asarray(array, dtype=np.float32) for array in (actual, clean))
    mask, native_ground = np.asarray(mask), np.asarray(native_ground)
    if (actual.ndim != 3 or actual.shape[-1] != 3 or actual.shape != clean.shape or
            mask.shape != actual.shape[:2] or native_ground.shape != mask.shape or
            mask.dtype != bool or native_ground.dtype != bool or
            set(variants) != set(footprints)):
        raise ValueError("Expected aligned RGB, boolean masks and per-role footprints")
    valid_count = int(mask.sum())
    if not all(np.isfinite(rgb[mask]).all() and
               ((0 <= rgb[mask]) & (rgb[mask] <= 1)).all() for rgb in (actual, clean)):
        raise ValueError("Expected normalized display-linear RGB on the surface")
    delta = actual[mask] - clean[mask]
    distance = np.linalg.norm(delta, axis=1)
    changed = distance > policy.min_deviation
    recognized = np.zeros(valid_count, dtype=bool)
    findings, diagnostics, overhang_support = [], {}, {}

    def record(kind, matches, **extra):
        if np.count_nonzero(matches) < policy.min_component_pixels:
            return
        canvas = np.zeros_like(mask)
        canvas[mask] = matches
        blobs = components(canvas, policy.min_component_pixels)
        if blobs:
            findings.append(dict(kind=kind, components=blobs,
                                 component_pixels=sum(b["pixels"] for b in blobs), **extra))

    parallax_map = parallax_envelopes_px or {}
    role_overhang_masks = {}

    for role, reference in variants.items():
        other = np.asarray(reference, dtype=np.float32)
        if (other.shape != actual.shape or not np.isfinite(other[mask]).all() or
                not ((0 <= other[mask]) & (other[mask] <= 1)).all()):
            raise ValueError(f"Invalid matched texture reference for {role}")
        axis = other[mask] - clean[mask]
        contrast = np.linalg.norm(axis, axis=1)
        strong = contrast >= policy.min_reference_contrast
        progress = np.zeros(valid_count, dtype=float)
        progress[strong] = ((delta[strong] * axis[strong]).sum(axis=1) /
                            np.square(contrast[strong]))
        residual = np.linalg.norm(delta - progress[:, None] * axis, axis=1)
        similar = (changed & strong & (progress >= policy.min_hypothesis_progress) &
                   (progress <= policy.max_hypothesis_progress) &
                   (residual <= policy.max_axis_residual * contrast))
        role_union_footprint = np.zeros(valid_count, dtype=bool)
        for cover, footprint in footprints[role].items():
            footprint = np.asarray(footprint)
            if footprint.shape != mask.shape or footprint.dtype != bool:
                raise ValueError(f"Invalid projector footprint for {cover}")
            inside = footprint[mask]
            role_union_footprint |= inside
            matched = similar & inside
            recognized |= matched
            injection = inside & strong & (contrast > policy.min_deviation)
            positive_pixels = 0
            if np.count_nonzero(injection) >= policy.min_component_pixels:
                candidate_area = np.zeros_like(mask)
                candidate_area[mask] = injection
                positive_pixels = sum(b["pixels"] for b in
                                      components(candidate_area, policy.min_component_pixels))
            diagnostics[f"{role}/{cover}"] = {
                "projector_pixels": int(inside.sum()),
                "reference_contrast_pixels": int((inside & strong).sum()),
                "positive_injection_component_pixels": positive_pixels,
                "matched_pixels": int(matched.sum()),
            }
            record("RESIDUAL_COVER_PROJECTION", matched, role=role, cover=cover)
            if role == "baked_open_plate":
                record("PROJECTOR_PARALLAX_CANDIDATE", matched & native_ground[mask],
                       role=role, cover=cover)

        if overhang_halos and role in overhang_halos:
            overhang_matched_role = np.zeros(valid_count, dtype=bool)
            total_overhang_support = 0
            for cover, halo_info in overhang_halos[role].items():
                halo_mask = np.asarray(halo_info["halo"], dtype=bool)[mask] & ~role_union_footprint
                seed_canvas = np.asarray(halo_info["seed"], dtype=bool)
                # Injection support inside bounded halo for visibility-aware support accounting
                halo_inj = halo_mask & strong & (contrast > policy.min_deviation)
                supp_px = 0
                if np.count_nonzero(halo_inj) >= policy.min_component_pixels:
                    supp_canvas = np.zeros_like(mask)
                    supp_canvas[mask] = halo_inj
                    supp_px = sum(b["pixels"] for b in components(supp_canvas, policy.min_component_pixels))
                overhang_support[f"{role}/{cover}"] = {
                    "halo_pixels": int(halo_mask.sum()),
                    "halo_contrast_pixels": int((halo_mask & strong).sum()),
                    "halo_injection_component_pixels": supp_px,
                    "matched_pixels": 0,
                }
                total_overhang_support += supp_px
                ov_match = similar & ~recognized & halo_mask
                if np.count_nonzero(ov_match) >= policy.min_component_pixels:
                    ov_canvas = np.zeros_like(mask)
                    ov_canvas[mask] = ov_match
                    blobs = components(ov_canvas, policy.min_component_pixels)
                    if blobs:
                        recognized |= ov_match
                        overhang_matched_role |= ov_match
                        dists = _distance_to_mask_px(seed_canvas, ov_canvas)
                        env_px = float(parallax_map.get(cover, 0.0))
                        within_3d = int(np.sum(dists <= env_px)) if len(dists) else 0
                        beyond_3d = int(np.sum(dists > env_px)) if len(dists) else 0
                        overhang_support[f"{role}/{cover}"]["matched_pixels"] = int(ov_match.sum())
                        findings.append(dict(
                            kind="BAKED_COVER_BOUNDARY_OVERHANG",
                            role=role,
                            cover=cover,
                            overhang_radius_px=int(overhang_radius_px),
                            seed_distance_max_px=float(dists.max()) if len(dists) else 0.0,
                            seed_distance_median_px=float(np.median(dists)) if len(dists) else 0.0,
                            slab_3d_parallax_envelope_px=env_px,
                            within_3d_parallax_pixels=within_3d,
                            beyond_3d_silhouette_pixels=beyond_3d,
                            components=blobs,
                            component_pixels=sum(b["pixels"] for b in blobs),
                        ))
            role_overhang_masks[role] = (overhang_matched_role, total_overhang_support)

    record("GROUND_TEXTURE_CONTAMINATION", recognized)
    record("UNEXPECTED_TEXTURE_DEVIATION", changed & ~recognized)
    out = {
        "visible_pixels": valid_count,
        "coverage_complete": valid_count >= policy.min_visible_pixels,
        "deviation_pixels": int(changed.sum()),
        "deviation_fraction": float(changed.mean()) if valid_count else None,
        "max_distance": float(distance.max()) if valid_count else None,
        "reference_support": diagnostics,
        "findings": findings,
    }
    if overhang_halos is not None:
        out["overhang_support"] = overhang_support
    return out


def texture_summary(required_frames, rows):
    """A spot check never changes the required frame/surface contract."""
    missing = sorted(set(required_frames) - set(rows))
    incomplete = [frame for frame, row in sorted(rows.items()) if not row["coverage_complete"]]
    candidates = sum(len(result["findings"]) for row in rows.values()
                     for result in row["objects"].values())
    complete = not missing and not incomplete
    return {
        "coverage_complete": complete,
        "status": ("CANDIDATES" if candidates else "NO_CANDIDATES_IN_SAMPLES") if complete
                  else "PARTIAL_COVERAGE_INCONCLUSIVE" if rows else "INCONCLUSIVE",
        "required_frames": len(required_frames),
        "sampled_frames": sorted(rows),
        "missing_frames": missing,
        "incomplete_sampled_frames": incomplete,
        "candidate_count": candidates,
    }


def sha_file(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def repo_path(root, value):
    path = (root / value).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"Path escapes authorized root: {path}")
    return path


def verified_source(root, spec):
    path = repo_path(root, spec["path"])
    actual = sha_file(path)
    if actual != spec["sha256"]:
        raise ValueError(f"Source digest mismatch for {path}: {actual}")
    return path


@contextmanager
def cover_hidden(covers, view_layer):
    previous = [(obj, obj.hide_render) for obj in covers]
    try:
        for obj, _ in previous:
            obj.hide_render = True
        view_layer.update()
        yield
    finally:
        for obj, state in previous:
            obj.hide_render = state
        view_layer.update()


def plate_slots(objects):
    """Conservatively select one linked color-image node per used slot."""
    result = []
    for obj in objects:
        used = {face.material_index for face in obj.data.polygons}
        for index in sorted(used):
            slot = obj.material_slots[index]
            tree = slot.material.node_tree if slot.material else None
            nodes = [node for node in tree.nodes if node.type == "TEX_IMAGE" and
                     node.image and node.outputs["Color"].is_linked] if tree else []
            if len(nodes) != 1:
                raise ValueError(f"{obj.name} slot {index} requires an unambiguous projected plate")
            result.append((obj, index, nodes[0].name))
    return result


@contextmanager
def replace_plate(slots, image, view_layer):
    """Only substitute target-object texture pixels; preserve routing and animation."""
    originals = []
    replacements = {}
    try:
        for obj, index, node_name in slots:
            slot = obj.material_slots[index]
            old_material = slot.material
            originals.append((slot, slot.link, old_material))
            if old_material not in replacements:
                replacement = old_material.copy()
                node = replacement.node_tree.nodes[node_name]
                if (node.image.size[:] != image.size[:] or
                        node.image.colorspace_settings.name != image.colorspace_settings.name):
                    raise ValueError(f"Plate dimensions or color space differ for {obj.name}")
                node.image = image
                replacements[old_material] = replacement
            slot.link = "OBJECT"
            slot.material = replacements[old_material]
        view_layer.update()
        yield
    finally:
        for slot, link, material in reversed(originals):
            if link == "OBJECT":
                slot.material = material
            slot.link = link
        view_layer.update()


def covers_tree(covers, deps):
    """Geometry for the photographed slab volumes, independent of shader fades."""
    from mathutils.bvhtree import BVHTree

    vertices, faces, owners = [], [], []
    for cover in covers:
        obj = cover.evaluated_get(deps)
        mesh = obj.to_mesh()
        try:
            offset = len(vertices)
            vertices.extend(obj.matrix_world @ v.co for v in mesh.vertices)
            for polygon in mesh.polygons:
                faces.append(tuple(offset + i for i in polygon.vertices))
                owners.append(cover.name)
        finally:
            obj.to_mesh_clear()
    if not faces:
        raise ValueError("Missing projector cover geometry")
    return BVHTree.FromPolygons(vertices, faces), owners


def surface_masks(b1, native, projector, photographed, ground, controls, cover_names):
    """Project B1 ground points to the texture camera and ray-test cover volumes."""
    shape = (b1.height, b1.width)
    names = [obj.name for obj in (*ground, *controls)]
    if len(names) >= np.iinfo(np.uint16).max or len(cover_names) >= np.iinfo(np.uint16).max:
        raise ValueError("Too many geometry mask identifiers")
    ids = {name: idx for idx, name in enumerate(names, start=1)}
    cover_ids = {name: idx for idx, name in enumerate(cover_names, start=1)}
    receivers = {obj.name for obj in ground}
    surface = np.zeros(shape, dtype=np.uint16)
    projection = np.zeros(shape, dtype=np.uint16)
    cover_screen = np.zeros(shape, dtype=np.uint16)
    native_exposed = np.zeros(shape, dtype=bool)
    offsets_px = {}
    bounds = b1.bounds((*ground, *controls))
    if bounds is None:
        return surface, projection, cover_screen, native_exposed, ids, cover_ids, offsets_px
    left, top, right, bottom = bounds
    cover_tree, owner = photographed
    for y in range(top, bottom):
        for x in range(left, right):
            visible_native, _ = native.hit(x, y)
            if visible_native in cover_ids:
                cover_screen[y, x] = cover_ids[visible_native]
            name, point = b1.hit(x, y)
            if name not in ids:
                continue
            surface[y, x] = ids[name]
            if name not in receivers:
                continue
            uv = projector.project(point)
            if uv is None:
                continue
            start, direction, distance = projector.ray(*uv)
            limit = min(distance, (point - start).dot(direction) - 1e-5)
            if limit <= 0.0:
                continue
            cover_point, _, index, _ = cover_tree.ray_cast(start, direction, limit)
            if cover_point is None:
                continue
            cover = owner[index]
            projection[y, x] = cover_ids[cover]
            if visible_native != name:
                continue
            projected_cover = native.project(cover_point)
            if projected_cover is not None:
                displacement = math.hypot(x - projected_cover[0], y - projected_cover[1])
                if displacement > 1e-5:
                    native_exposed[y, x] = True
                    offsets_px.setdefault(cover, []).append(displacement)
    return surface, projection, cover_screen, native_exposed, ids, cover_ids, offsets_px


def slab_parallax_envelopes(covers, deps, native, projector):
    """Attempt 2: bound true 3D cover/continuation height parallax on Z=0 ground."""
    from mathutils import Vector

    envelopes = {}
    for cov in covers:
        ev = cov.evaluated_get(deps)
        max_px = 0.0
        for corner in ev.bound_box:
            w = ev.matrix_world @ Vector(corner)
            uv = projector.project(w)
            if uv is None:
                continue
            start, direction, _ = projector.ray(*uv)
            if abs(direction.z) < 1e-6:
                continue
            t = -start.z / direction.z
            if t <= 0:
                continue
            g_pt = start + t * direction
            nw = native.project(w)
            ng = native.project(g_pt)
            if nw is not None and ng is not None:
                max_px = max(max_px, math.hypot(nw[0] - ng[0], nw[1] - ng[1]))
        if max_px > 0.0:
            envelopes[cov.name] = max_px
    return envelopes


def build_overhang_halos(projection, cover_screen, cover_ids, role_covers, radius_px):
    """Attempt 1: build mutually disjoint nearest-cover halos around 3D silhouettes."""
    if not radius_px or radius_px <= 0:
        return None
    shape = projection.shape
    seeds = {
        name: (projection == cover_ids[name]) | (cover_screen == cover_ids[name])
        for name in {n for names in role_covers.values() for n in names}
        if name in cover_ids
    }
    dilated = {
        name: _dilate_binary(seed, radius_px) if np.any(seed) else np.zeros(shape, dtype=bool)
        for name, seed in seeds.items()
    }
    halos = {}
    for role, names in role_covers.items():
        union_halo = np.zeros(shape, dtype=bool)
        for name in names:
            if name in dilated:
                union_halo |= dilated[name]
        best_dist = np.full(shape, np.inf, dtype=np.float32)
        owner = np.zeros(shape, dtype=np.uint16)
        for name in names:
            seed = seeds.get(name)
            dmask = dilated.get(name)
            if seed is None or not np.any(seed) or not np.any(dmask):
                continue
            dists = _distance_to_mask_px(seed, dmask)
            ys, xs = np.nonzero(dmask)
            better = dists < best_dist[ys, xs]
            best_dist[ys[better], xs[better]] = dists[better]
            owner[ys[better], xs[better]] = cover_ids[name]
        halos[role] = {
            name: {"halo": (owner == cover_ids[name]), "seed": seeds[name]}
            for name in names if name in cover_ids and np.any(seeds.get(name, False))
        }
    return halos


def _load_texture_reuse_index(reuse_dirs):
    index = {}
    for reuse_dir in reuse_dirs:
        report_path = reuse_dir / "texture_report.json"
        if not report_path.is_file():
            raise ValueError(f"Reuse directory missing texture_report.json: {reuse_dir}")
        rep = json.loads(report_path.read_text(encoding="utf-8"))
        plates = rep.get("reference_plates", {})
        blend_sha = (rep.get("source") or {}).get("sha256")
        for fkey, row in rep.get("frames", {}).items():
            frame = int(fkey)
            cam_sha = row.get("camera_sha256")
            set_sha = row.get("settings_sha256")
            geom_sha = row.get("target_and_cover_geometry_sha256")
            actual = row.get("actual") or {}
            if actual.get("path") and actual.get("sha256"):
                p = Path(actual["path"])
                if not p.is_file():
                    cand = reuse_dir / p.name
                    if cand.is_file():
                        p = cand
                if p.is_file():
                    index[("actual", frame, None)] = {
                        "path": p, "sha256": actual["sha256"],
                        "blend_sha256": blend_sha, "camera_sha256": cam_sha,
                        "settings_sha256": set_sha, "geometry_sha256": geom_sha,
                    }
            for role, ref in (row.get("references") or {}).items():
                plate_sha = (plates.get(role) or {}).get("sha256")
                if not plate_sha or not ref.get("path") or not ref.get("sha256"):
                    continue
                p = Path(ref["path"])
                if not p.is_file():
                    cand = reuse_dir / p.name
                    if cand.is_file():
                        p = cand
                if p.is_file():
                    index[("ref", frame, plate_sha)] = {
                        "path": p, "sha256": ref["sha256"],
                        "blend_sha256": blend_sha, "camera_sha256": cam_sha,
                        "settings_sha256": set_sha, "geometry_sha256": geom_sha,
                    }
    return index


def _try_reuse_raster(capture, index, key, expected_reg):
    entry = index.get(key)
    if not entry:
        return None
    blend_sha, frame, cam_sha, set_sha, geom_sha = expected_reg
    if (entry["blend_sha256"] != blend_sha or entry["camera_sha256"] != cam_sha or
            entry["settings_sha256"] != set_sha or entry["geometry_sha256"] != geom_sha):
        return None
    loaded = capture.load(entry["path"])
    if (loaded.sha256 != entry["sha256"] or loaded.frame != frame or
            loaded.camera_sha256 != cam_sha or loaded.settings_sha256 != set_sha):
        return None
    return loaded


def objects_with_prefix(scene, prefixes):
    return tuple(sorted((obj for obj in scene.objects if obj.type == "MESH" and
                        obj.name.startswith(tuple(prefixes))), key=lambda obj: obj.name))


def packed_image_hash(image, cache):
    if image.name not in cache:
        packed = image.packed_file
        cache[image.name] = hashlib.sha256(packed.data).hexdigest() if packed else None
    return cache[image.name]


def plate_timing(capture, target, start, end, allowed):
    """Corroborate sampled RGB results with packed-image and evaluated fade data."""
    if not target:
        return {}
    import bpy

    obj = capture.scene.objects[target]
    result, cached_digests = {}, {}
    for frame in range(start, end+1):
        capture.frame(frame)
        evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
        images, alpha = {}, []
        for slot in evaluated.material_slots:
            tree = slot.material.node_tree if slot.material else None
            if not tree:
                continue
            for node in tree.nodes:
                if node.type == "TEX_IMAGE" and node.image:
                    images[node.image.name] = packed_image_hash(node.image, cached_digests)
                elif node.type == "VALUE" and "visibility" in node.name.lower():
                    alpha.append(float(node.outputs[0].default_value))
        visible = max(alpha) if alpha else 1.0
        result[frame] = {"images": images, "visibility_proxy": visible,
                         "visible_covered_plate": visible > 1e-6 and allowed in images.values()}
    return result


def run(contract, fixture_id, root, output, selected_frames=None, reuse_dirs=(), clean_plate_override=None):
    import bpy
    from qa_pixel_blender import Capture, configure_optix, mesh_hash

    t0 = time.perf_counter()
    fixture = contract["fixtures"][fixture_id]
    blend_path = verified_source(root, fixture["blend"])
    if Path(bpy.data.filepath).resolve() != blend_path:
        raise ValueError(f"Start Blender with the contract blend: {blend_path}")
    plates_spec = {k: dict(v) for k, v in contract["plates"].items()}
    if clean_plate_override is not None:
        override_path = repo_path(root, clean_plate_override)
        plates_spec["clean"] = {"path": str(override_path.relative_to(root).as_posix()),
                                "sha256": sha_file(override_path),
                                "holdout_override": True}
    assets = {key: verified_source(root, spec) for key, spec in plates_spec.items()}
    if output.exists() and any(output.iterdir()):
        raise ValueError(f"Diagnostics require a new or empty output directory: {output}")
    output.mkdir(parents=True, exist_ok=True)
    policy = TexturePolicy(**contract["policy"])
    capture = Capture(output)
    scene, layer = capture.scene, bpy.context.view_layer
    if scene.render.engine != "CYCLES":
        raise ValueError("This native fixture requires preserved Cycles settings")
    profile = contract["render_profile"]
    if any(getattr(scene.cycles, key) != value for key, value in profile.items()):
        raise ValueError("Source settings differ from the independent B1 render profile")
    devices = configure_optix(scene)
    images = {key: bpy.data.images.load(str(path), check_existing=False)
              for key, path in assets.items()}
    ground = objects_with_prefix(scene, contract["ground_prefixes"])
    covers = objects_with_prefix(scene, contract["cover_prefixes"])
    controls = objects_with_prefix(scene, contract["legitimate_stone_prefixes"])
    projector = scene.objects.get(contract["projector"])
    if (set(obj.name for obj in ground) != set(contract["ground_objects"]) or
            not covers or not controls or projector is None or projector.type != "CAMERA"):
        raise ValueError("Native scene does not match contracted geometry")
    slots = plate_slots(ground)
    cover_names = [obj.name for obj in covers]
    stored_b1 = {int(f): verified_source(root, spec)
                 for f, spec in fixture["preserved_b1"].items()}
    required = list(range(*contract["required_frame_range"]))
    samples = sorted(stored_b1) if selected_frames is None else sorted(selected_frames)
    if not required or required[0] < 1 or not samples or len(set(samples)) != len(samples) or set(samples) - set(required):
        raise ValueError("Choose at least one sample inside the frame policy")
    reuse_index = _load_texture_reuse_index([repo_path(root, d) for d in reuse_dirs]) if reuse_dirs else {}
    overhang_radius_px = int(contract.get("overhang_radius_px", 0))
    timing = plate_timing(capture, contract.get("transition_target"), required[0],
                          required[-1], plates_spec["covered_plate"]["sha256"])
    rows, cache = {}, {}
    rendered_total, reused_total = 0, 0
    for frame in samples:
        start = time.perf_counter()
        t_mask = time.perf_counter()
        capture.frame(frame)
        material_provenance = {}
        for obj, index, node_name in slots:
            mat = obj.material_slots[index].material
            source = mat.node_tree.nodes[node_name].image
            material_provenance.setdefault(obj.name, []).append(
                {"slot": index, "material": mat.name, "image": source.name,
                 "packed_sha256": packed_image_hash(source, cache)})
        native = capture.view()
        b1 = capture.view(ignored=cover_names)
        projector_view = capture.view(camera=projector)
        deps = bpy.context.evaluated_depsgraph_get()
        graph = covers_tree(covers, deps)
        geometry_sha = mesh_hash((*ground, *controls, *covers))
        surface, projection, cover_screen, exposed, ids, cover_ids, offsets = surface_masks(
            b1, native, projector_view, graph, ground, controls, cover_names)
        slab_envelopes = slab_parallax_envelopes(covers, deps, native, projector_view)
        overhang_halos = (
            build_overhang_halos(projection, cover_screen, cover_ids,
                                 contract["hypothesis_covers"], overhang_radius_px)
            if overhang_radius_px > 0 else None
        )
        mask_path = output / f"{frame:04d}_texture_masks.npz"
        with mask_path.open("xb") as handle:
            np.savez_compressed(handle, surface=surface, projection=projection,
                                cover_screen=cover_screen, native_ground=exposed)
        mask_seconds = time.perf_counter() - t_mask
        cur_frame, cur_cam, cur_set = capture._registration()
        expected_reg = (fixture["blend"]["sha256"], cur_frame, cur_cam, cur_set, geometry_sha)
        t_render = time.perf_counter()
        fresh_reused = False
        fresh = _try_reuse_raster(capture, reuse_index, ("actual", frame, None), expected_reg)
        if fresh is not None:
            fresh_reused = True
            reused_total += 1
        references = {}
        ref_reused = {}
        for role, pspec in plates_spec.items():
            cached_ref = _try_reuse_raster(capture, reuse_index, ("ref", frame, pspec["sha256"]), expected_reg)
            if cached_ref is not None:
                references[role] = cached_ref
                ref_reused[role] = True
                reused_total += 1
        if fresh is None or len(references) < len(plates_spec):
            with cover_hidden(covers, layer):
                if fresh is None:
                    fresh = capture.render(f"{frame:04d}_b1_actual")
                    rendered_total += 1
                for role, image in images.items():
                    if role in references:
                        continue
                    with replace_plate(slots, image, layer):
                        references[role] = capture.render(f"{frame:04d}_b1_{role}")
                        ref_reused[role] = False
                        rendered_total += 1
        render_seconds = time.perf_counter() - t_render
        registration = (fresh.frame, fresh.camera_sha256, fresh.settings_sha256)
        if any((r.frame, r.camera_sha256, r.settings_sha256) != registration
               for r in references.values()):
            raise ValueError(f"Unmatched texture renders at frame {frame}")
        prior = capture.load(stored_b1[frame]) if frame in stored_b1 else None
        if prior is not None:
            if prior.rgb.shape != fresh.rgb.shape:
                raise ValueError(f"Preserved B1 geometry does not match f{frame}")
            diff = np.linalg.norm(prior.rgb-fresh.rgb, axis=-1)
            same = prior.sha256 == fresh.sha256
            replay = {"path": str(prior.path), "sha256": prior.sha256, "exact_bytes": same,
                      "rgb_distance_p99": float(np.quantile(diff, .99)),
                      "rgb_distance_max": float(diff.max())}
            replay["registration_verified"] = replay["rgb_distance_max"] <= policy.b1_replay_tolerance
        else:
            replay = None
        footprints = {role: {name: projection == cover_ids[name] for name in names}
                      for role, names in contract["hypothesis_covers"].items()}
        clean = references["clean"].rgb
        variant_rgb = {role: references[role].rgb for role in footprints}
        objects = {}
        t_meas = time.perf_counter()
        for obj in (*ground, *controls):
            name = obj.name
            mask = interior(surface == ids[name])
            ground_surface = name in contract["ground_objects"]
            result = measure_texture(
                fresh.rgb, clean, variant_rgb if ground_surface else {}, mask,
                footprints if ground_surface else {}, exposed, policy,
                overhang_halos=overhang_halos if ground_surface else None,
                parallax_envelopes_px=slab_envelopes if ground_surface else None,
                overhang_radius_px=overhang_radius_px)
            result["role"] = "ground" if ground_surface else "legitimate_stone_control"
            result["camera_hit_pixels"] = int((surface == ids[name]).sum())
            if ground_surface:
                result["actual_sources"] = material_provenance[name]
            if frame in timing and name == contract["transition_target"]:
                for finding in tuple(result["findings"]):
                    if (finding["kind"] in {"RESIDUAL_COVER_PROJECTION", "BAKED_COVER_BOUNDARY_OVERHANG"} and
                            finding["role"] == "covered_plate" and
                            finding["cover"] in contract["transition_covers"] and
                            timing[frame]["visible_covered_plate"]):
                        result["findings"].append({**finding, "kind": "DELAYED_MATERIAL_TRANSITION"})
            if replay and replay["registration_verified"]:
                frozen = measure_texture(
                    prior.rgb, clean, variant_rgb if ground_surface else {}, mask,
                    footprints if ground_surface else {}, exposed, policy,
                    overhang_halos=overhang_halos if ground_surface else None,
                    parallax_envelopes_px=slab_envelopes if ground_surface else None,
                    overhang_radius_px=overhang_radius_px)
                result["preserved_b1_findings"] = frozen["findings"]
            if not ground_surface:
                for key in ("findings", "preserved_b1_findings"):
                    if key in result:
                        result[key] = [f for f in result[key]
                                       if f["kind"] == "UNEXPECTED_TEXTURE_DEVIATION"]
                        for finding in result[key]:
                            finding["kind"] = "LEGITIMATE_STONE_CONTROL_DEVIATION"
            objects[name] = result
        measure_seconds = time.perf_counter() - t_meas
        required_visible = set(contract["required_visible_objects"])
        for name, first_vis in contract.get("required_visible_from", {}).items():
            if frame >= first_vis:
                required_visible.add(name)
        required_visible.update(name for name in contract["ground_objects"]
                                if objects[name]["camera_hit_pixels"])
        for name, first_absent in contract.get("visibility_exempt_from", {}).items():
            if frame >= first_absent and not objects[name]["camera_hit_pixels"]:
                required_visible.discard(name)
        ground_missing = sorted(name for name in required_visible
                                if not objects[name]["coverage_complete"])
        reference_missing = {}
        for name, role_spec in contract["required_reference_roles"].items():
            if name not in required_visible:
                continue
            if isinstance(role_spec, str):
                role, support_domain = role_spec, "projector"
            else:
                role = role_spec["role"]
                support_domain = role_spec.get("support_domain", "projector")
            proj_supported = sum(rec["positive_injection_component_pixels"]
                                 for label, rec in objects[name]["reference_support"].items()
                                 if label.startswith(f"{role}/"))
            halo_supported = sum(rec["halo_injection_component_pixels"]
                                 for label, rec in objects[name].get("overhang_support", {}).items()
                                 if label.startswith(f"{role}/"))
            if support_domain == "projector":
                supported = proj_supported
            elif support_domain == "overhang_halo":
                supported = halo_supported
            elif support_domain == "projector_or_overhang":
                supported = proj_supported + halo_supported
            else:
                raise ValueError(f"Unsupported reference support_domain: {support_domain}")
            objects[name]["required_reference_support"] = {
                "role": role,
                "support_domain": support_domain,
                "required_pixels": policy.min_component_pixels,
                "projector_measured_pixels": proj_supported,
                "overhang_halo_measured_pixels": halo_supported,
                "measured_pixels": supported,
            }
            if supported < policy.min_component_pixels:
                reference_missing[name] = f"{role}:{support_domain}"
        control_pixels = sum(objects[obj.name]["visible_pixels"] for obj in controls)
        rows[frame] = {
            "coverage_complete": (not ground_missing and not reference_missing
                                  and control_pixels >= policy.min_visible_pixels
                                  and (replay is None or replay["registration_verified"])),
            "required_visible_ground_objects": sorted(required_visible),
            "required_visible_pixels_per_object": policy.min_visible_pixels,
            "incomplete_ground_objects": ground_missing,
            "incomplete_reference_support": reference_missing,
            "stone_control_pixels": control_pixels,
            "camera_sha256": fresh.camera_sha256,
            "settings_sha256": fresh.settings_sha256,
            "target_and_cover_geometry_sha256": geometry_sha,
            "surface_ids": ids, "projector_cover_ids": cover_ids,
            "mask": {"path": str(mask_path), "sha256": sha_file(mask_path)},
            "native_projector_offset_px": {
                name: {"samples": len(values), "median": float(np.median(values)),
                       "max": max(values)} for name, values in offsets.items()},
            "slab_3d_parallax_envelope_px": slab_envelopes,
            "actual": {"path": str(fresh.path), "sha256": fresh.sha256,
                       "reused": fresh_reused, "render_seconds": fresh.seconds or 0.0},
            "references": {role: {"path": str(raster.path), "sha256": raster.sha256,
                                  "reused": bool(ref_reused.get(role)),
                                  "render_seconds": raster.seconds or 0.0}
                           for role, raster in references.items()},
            "preserved_b1_replay": replay, "objects": objects,
            "mask_seconds": round(mask_seconds, 3),
            "render_seconds": round(render_seconds, 3),
            "measure_seconds": round(measure_seconds, 3),
            "elapsed_s": round(time.perf_counter()-start, 3),
        }
        print(f"P0D f{frame}: {rows[frame]['elapsed_s']}s, "
              f"{len(ground_missing)} required ground surfaces incomplete, "
              f"{len(reference_missing)} ref missing", flush=True)
    return {
        "fixture": fixture_id, "source": fixture["blend"], "reference_plates": plates_spec,
        "blender": bpy.app.version_string, "devices": devices, "policy": asdict(policy),
        "overhang_radius_px": overhang_radius_px,
        "acquisition_counts": {"rendered": rendered_total, "reused": reused_total},
        "frames": rows, "material_timing": timing, "summary": texture_summary(required, rows),
        "renders": capture.renders,
        "elapsed_s": round(time.perf_counter()-t0, 3),
    }


def main():
    args = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contract", required=True)
    parser.add_argument("--fixture", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--frames", type=int, nargs="+")
    parser.add_argument("--reuse-dir", action="append", default=[],
                        help="Prior P0-D output directory for hash-verified render reuse")
    parser.add_argument("--clean-plate", help="Optional override path for clean holdout PNG")
    opts = parser.parse_args(args)
    root = Path(__file__).resolve().parents[3]
    contract_path = repo_path(root, opts.contract)
    output = repo_path(root, opts.output)
    contract = json.loads(contract_path.read_text(encoding="utf-8"))
    report = run(contract, opts.fixture, root, output, opts.frames,
                 reuse_dirs=opts.reuse_dir, clean_plate_override=opts.clean_plate)
    report["contract"] = {"path": str(contract_path), "sha256": sha_file(contract_path)}
    with (output / "texture_report.json").open("x", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, allow_nan=False)
        handle.write("\n")
    print(json.dumps(report["summary"], sort_keys=True), flush=True)
    if not report["summary"]["coverage_complete"]:
        return 2
    return int(report["summary"]["candidate_count"] > 0)


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    raise SystemExit(main())
