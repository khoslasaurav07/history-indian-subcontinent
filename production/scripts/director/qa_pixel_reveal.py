"""Blender diagnostic for camera-tracked, rendered progressive reveals.

Run under Blender with --disable-autoexec. Uses a supplied physical-surface
contract and never saves the source scene. A preserved raster is empirical
evidence only when its exact source and display settings are registered.
"""
import argparse
from contextlib import contextmanager
import hashlib
import json
import math
from pathlib import Path
import sys
import time

import bpy
from bpy_extras.object_utils import world_to_camera_view
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from qa_pixel_blender import Capture, configure_optix
from qa_render_reference import evaluate, evaluate_pair, measure, probe_mask


def visibility_controls(cover, name):
    """Find only the explicitly declared cover control, including its F-curve."""
    trees = {}
    for slot in cover.material_slots:
        material = slot.material
        tree = material.node_tree if material else None
        node = tree.nodes.get(name) if tree else None
        if not node or node.type != "VALUE" or not node.outputs[0].is_linked:
            raise ValueError(f"Missing linked {name} control on {cover.name}")
        trees[tree.as_pointer()] = (tree, node.outputs[0])
    if not trees:
        raise ValueError(f"No cover materials on {cover.name}")
    controls = []
    for tree, socket in trees.values():
        path = socket.path_from_id("default_value")
        animation = tree.animation_data
        curves = []
        if animation:
            if animation.use_nla and any(not track.mute for track in animation.nla_tracks):
                raise ValueError(f"Unsupported NLA control on {cover.name}")
            if any(driver.data_path == path for driver in animation.drivers):
                raise ValueError(f"Unsupported driven control on {cover.name}")
            if animation.action and animation.action_slot:
                for layer in animation.action.layers:
                    for strip in layer.strips:
                        bag = strip.channelbag(animation.action_slot)
                        if bag:
                            curves.extend(curve for curve in bag.fcurves if curve.data_path == path)
        controls.append((tree, socket, curves))
    return controls


@contextmanager
def override_visibility(controls, value):
    previous = [(tree, socket, socket.default_value,
                 [(curve, curve.mute) for curve in curves])
                for tree, socket, curves in controls]
    try:
        for tree, socket, _, curves in previous:
            for curve, _ in curves:
                curve.mute = True
            socket.default_value = value
            tree.update_tag()
        bpy.context.view_layer.update()
        yield
        if any(abs(socket.default_value - value) > 1e-6 for _, socket, _, _ in previous):
            raise RuntimeError("Cover intervention did not survive render evaluation")
    finally:
        for tree, socket, old, curves in previous:
            for curve, muted in curves:
                curve.mute = muted
            socket.default_value = old
            tree.update_tag()
        bpy.context.view_layer.update()


def surface_geometry(objects, deps):
    vertices, faces, owners = [], [], []
    for obj in objects:
        evaluated = obj.evaluated_get(deps)
        mesh = evaluated.to_mesh()
        try:
            offset = len(vertices)
            vertices.extend(evaluated.matrix_world @ vertex.co for vertex in mesh.vertices)
            for polygon in mesh.polygons:
                faces.append([offset + index for index in polygon.vertices])
                owners.append(obj.name)
        finally:
            evaluated.to_mesh_clear()
    if not faces:
        raise ValueError("Declared surface has no evaluated mesh faces")
    return BVHTree.FromPolygons(vertices, faces), vertices, faces, owners


def _bounds(view, vertices):
    """ROI only. Clipping an ROI never moves a physical probe."""
    points = [world_to_camera_view(view.scene, view.camera, point) for point in vertices]
    near, far = view.camera.data.clip_start, view.camera.data.clip_end
    if all(p.z < near for p in points) or all(p.z > far for p in points):
        return None
    if any(p.z < near for p in points):
        return 0, 0, view.width, view.height
    xs = [point.x * view.width - .5 for point in points]
    ys = [(1 - point.y) * view.height - .5 for point in points]
    left, right = max(0, math.floor(min(xs))), min(view.width, math.ceil(max(xs)) + 1)
    top, bottom = max(0, math.floor(min(ys))), min(view.height, math.ceil(max(ys)) + 1)
    return (left, top, right, bottom) if left < right and top < bottom else None


def _erode(mask, radius):
    """Use an interior square neighborhood to avoid geometric edge pixels."""
    if radius == 0:
        return mask.copy()
    height, width = mask.shape
    padded = np.pad(mask, radius, constant_values=False)
    result = mask.copy()
    for dy in range(2 * radius + 1):
        for dx in range(2 * radius + 1):
            result &= padded[dy:dy + height, dx:dx + width]
    return result


def mask_surface(view, cover, objects, deps, *, padding, edge_radius):
    """Trace target-only and scene-wide rays at identical pixel centers.

    The target lies within a contract cover's local lateral envelope. Open
    geometry, including unrelated intervening objects, determines validity.
    """
    tree, vertices, faces, owners = surface_geometry(objects, deps)
    cover_ev = cover.evaluated_get(deps)
    relative = cover_ev.matrix_world.inverted()
    cover_corners = tuple(cover_ev.bound_box)
    vx0 = min(v[0] for v in cover_corners) - padding
    vx1 = max(v[0] for v in cover_corners) + padding
    vy0 = min(v[1] for v in cover_corners) - padding
    vy1 = max(v[1] for v in cover_corners) + padding
    vz1 = max(v[2] for v in cover_corners)
    low_z = min((relative @ vertex).z for vertex in vertices)
    volume = [cover_ev.matrix_world @ Vector((x, y, z))
              for x in (vx0, vx1) for y in (vy0, vy1) for z in (low_z, vz1)]
    bounds = _bounds(view, volume)
    target = np.zeros((view.height, view.width), dtype=bool)
    visible = target.copy()
    points = {}
    if bounds:
        left, top, right, bottom = bounds
        for y in range(top, bottom):
            for x in range(left, right):
                origin, direction, distance = view.ray(x, y)
                point, _, index, _ = tree.ray_cast(origin, direction, distance)
                if point is None:
                    continue
                local = relative @ point
                if not (vx0 <= local.x <= vx1 and vy0 <= local.y <= vy1 and local.z <= vz1):
                    continue
                target[y, x] = True
                owner, hit = view.hit(x, y)
                if owner == owners[index] and (hit - point).length <= 1e-4:
                    visible[y, x] = True
                    points[x, y] = (owner, point)
    interior = _erode(target, edge_radius)
    valid = _erode(visible, edge_radius)
    geometry = dict(objects=owners, faces=faces, vertices=[list(v) for v in vertices])
    return interior, valid, points, geometry


def pick_anchor(scene, deps, valid, points, radius, *, verify_view=None, verify_valid=None, verify_deps=None):
    ys, xs = np.nonzero(_erode(valid, radius))
    if not len(xs):
        return None
    center = (xs.mean(), ys.mean())
    order = np.argsort((xs - center[0]) ** 2 + (ys - center[1]) ** 2)
    fallback = None
    for index in order:
        owner, point = points[int(xs[index]), int(ys[index])]
        candidate = (owner, scene.objects[owner].evaluated_get(deps).matrix_world.inverted() @ point)
        if fallback is None:
            fallback = candidate
        if verify_view is None or verify_valid is None or verify_deps is None:
            return candidate
        counts, _ = anchor_coverage(verify_view, scene, verify_deps, candidate, verify_valid, radius)
        if counts["valid"] == 1:
            return candidate
    return fallback


def verify_probe(view, point, owner):
    pixel = view.project(point)
    if pixel is None:
        return (float('nan'), float('nan')), False, "OFFSCREEN", None
    x, y = pixel
    # Pixel coordinates refer to pixel centers. An exact projected point can
    # fall between centers or have a neighborhood outside the image.
    if not (0 <= x < view.width and 0 <= y < view.height):
        return pixel, False, "OFFSCREEN", None
    front, hit = view.hit(x, y)
    if front != owner or (hit - point).length > 1e-3:
        return pixel, False, "OCCLUDED_OR_OFF_SURFACE", front
    return pixel, True, "VISIBLE", front


def anchor_coverage(view, scene, deps, anchor, valid, radius):
    if anchor is None:
        return dict(required=1, valid=0, offscreen=0, occluded=1, nonfinite=0), None
    owner, local = anchor
    point = scene.objects[owner].evaluated_get(deps).matrix_world @ local
    pixel, visible, status, front = verify_probe(view, point, owner)
    if status == "OFFSCREEN":
        counts = dict(required=1, valid=0, offscreen=1, occluded=0, nonfinite=0)
    else:
        patch, counts = probe_mask([pixel], [visible], valid.shape, radius=radius)
        if counts["valid"] and not np.all(valid[patch]):
            counts.update(valid=0, occluded=1)
            status = "PATCH_NOT_ON_VALID_SURFACE"
    evidence = dict(owner=owner, local_xyz=list(local), world_xyz=list(point),
                    pixel=list(pixel) if all(math.isfinite(v) for v in pixel) else None,
                    status=status, front=front)
    return counts, evidence


def frame_policy(start, end, pre_start):
    return {frame: {**({"max_progress": pre_start} if frame <= start else {}),
                    **({"gradual": True} if start < frame <= end else {}),
                    **({"min_progress": 1.0 - pre_start, "open_expected": True}
                       if frame >= end else {})}
            for frame in range(max(1, start - 1), end + 1)}


def early_exposure(view, cover_view, mask, actual, opened, covered, limit, min_pixels):
    """Evidence for zero-crossing leaks, where both reference colors agree."""
    footprint = np.argwhere(mask)
    leaks, by_owner = [], {}
    for y, x in footprint:
        open_name, _ = view.hit(x, y)
        closed_name, _ = cover_view.hit(x, y)
        if open_name != closed_name:
            continue
        if (np.linalg.norm(actual.rgb[y, x] - opened.rgb[y, x]) <= limit and
                np.linalg.norm(covered.rgb[y, x] - opened.rgb[y, x]) <= limit):
            leaks.append((int(x), int(y)))
            by_owner[open_name] = by_owner.get(open_name, 0) + 1
    if len(leaks) < min_pixels:
        return None
    xs, ys = zip(*leaks)
    return dict(kind="PREMATURE_UNCOVERED_SURFACE", pixels=len(leaks), objects=by_owner,
                bbox_xyxy=[min(xs), min(ys), max(xs) + 1, max(ys) + 1])


def _index_cover_reuse(index, reuse_dir, cover):
    cname = cover.get("cover")
    rows_by_frame = {}
    for surf_rows in cover.get("rows", {}).values():
        for row in surf_rows:
            rows_by_frame[int(row["frame"])] = (
                row.get("camera_sha256"),
                row.get("settings_sha256"),
            )
    for fkey, art in cover.get("framed_artifacts", {}).items():
        frame = int(fkey)
        cam_sha, set_sha = rows_by_frame.get(frame, (None, None))
        if not cam_sha or not set_sha:
            continue
        for kind in ("covered", "opened"):
            src_raw = art.get(kind)
            sha = art.get(f"{kind}_sha256")
            if not src_raw or not sha:
                continue
            src = Path(src_raw)
            if not src.is_file():
                candidate = reuse_dir / src.name
                if candidate.is_file():
                    src = candidate
            if src.is_file():
                index[(cname, frame, kind)] = {
                    "path": src,
                    "sha256": sha,
                    "camera_sha256": cam_sha,
                    "settings_sha256": set_sha,
                }


def _load_reuse_index(reuse_dirs, scene_sha256):
    index = {}
    for reuse_dir in reuse_dirs:
        report_path = reuse_dir / "reveal_report.json"
        if report_path.is_file():
            report = json.loads(report_path.read_text(encoding="utf-8"))
            if report.get("scene_sha256") != scene_sha256:
                continue
            for cover in report.get("covers", ()):
                _index_cover_reuse(index, reuse_dir, cover)
            continue
        meas_files = sorted(reuse_dir.glob("*_measurements.json"))
        if not meas_files:
            raise ValueError(f"Reuse directory missing reveal_report.json and *_measurements.json: {reuse_dir}")
        for mpath in meas_files:
            cover = json.loads(mpath.read_text(encoding="utf-8"))
            _index_cover_reuse(index, reuse_dir, cover)
    return index


def _try_reuse(capture, reuse_index, cover_name, frame, kind):
    entry = reuse_index.get((cover_name, frame, kind))
    if not entry:
        return None
    cur_frame, cur_cam, cur_set = capture._registration()
    if (cur_frame, cur_cam, cur_set) != (frame, entry["camera_sha256"], entry["settings_sha256"]):
        return None
    loaded = capture.load(entry["path"])
    if (loaded.sha256 != entry["sha256"] or loaded.frame != frame or
            loaded.camera_sha256 != cur_cam or loaded.settings_sha256 != cur_set):
        return None
    return loaded


def run_cover(capture, spec, config, source, frame_filter, replay_frames, reuse_index=None):
    scene = capture.scene
    cover = scene.objects[spec['cover']]
    controls = visibility_controls(cover, config['visibility_control'])
    cover_trees = {tree.as_pointer() for tree, _, _ in controls}
    used_elsewhere = {obj.name for obj in scene.objects if obj != cover
                      for slot in obj.material_slots if slot.material and slot.material.node_tree
                      and slot.material.node_tree.as_pointer() in cover_trees}
    if used_elsewhere:
        raise ValueError(f"Cover override would affect other objects: {sorted(used_elsewhere)}")
    policy = frame_policy(*spec['fade'], config['max_early_progress'])
    surface_vis = spec.get('surface_visibility', {})
    records = {surface: [] for surface in spec['surfaces']}
    anchors, end_checks, controls_evidence, acquisition = {}, {}, [], {}
    reuse_index = reuse_index or {}
    rendered_count = 0
    reused_count = 0
    end_frame = int(spec['fade'][1])
    for frame in policy:
        if frame_filter is not None and frame not in frame_filter:
            continue
        native = source / f'{frame:04d}.png'
        if not native.is_file():
            continue
        t_mask_start = time.perf_counter()
        capture.frame(frame)
        deps = bpy.context.evaluated_depsgraph_get()
        view = capture.view(ignored=(cover.name,))
        closed_view = None
        if frame <= spec['fade'][0]:
            with override_visibility(controls, 1.0):
                closed_view = capture.view()
            deps = bpy.context.evaluated_depsgraph_get()
        masks = {}
        min_pixels = config['measurement']['min_pixels']
        for label, names in spec['surfaces'].items():
            target_objs = [scene.objects[name] for name in names]
            target, valid, points, geometry = mask_surface(
                view, cover, target_objs, deps,
                padding=spec.get('lateral_padding', 0), edge_radius=config['edge_radius'])
            if label not in anchors and int(valid.sum()) >= min_pixels:
                verify_args = {}
                if frame != end_frame and end_frame in policy:
                    if label not in end_checks:
                        capture.frame(end_frame)
                        end_deps = bpy.context.evaluated_depsgraph_get()
                        end_view = capture.view(ignored=(cover.name,))
                        _, end_valid, _, _ = mask_surface(
                            end_view, cover, target_objs, end_deps,
                            padding=spec.get('lateral_padding', 0), edge_radius=config['edge_radius'])
                        end_checks[label] = (end_view, end_valid, end_deps)
                        capture.frame(frame)
                        deps = bpy.context.evaluated_depsgraph_get()
                    v_view, v_valid, v_deps = end_checks[label]
                    verify_args = dict(verify_view=v_view, verify_valid=v_valid, verify_deps=v_deps)
                anchor = pick_anchor(scene, deps, valid, points, config['probe_radius'], **verify_args)
                if anchor is not None:
                    anchors[label] = anchor
            counts, anchor_info = anchor_coverage(view, scene, deps, anchors.get(label), valid,
                                                 config['probe_radius'])
            masks[label] = (target, valid, geometry, counts, anchor_info)
        for control in spec.get('rejected_probe_controls', []):
            if frame not in control['frames']:
                continue
            point = Vector(control['world_xyz'])
            pixel, _, state, front = verify_probe(view, point, control['object'])
            projected = world_to_camera_view(view.scene, view.camera, point)
            controls_evidence.append(dict(id=control['id'], frame=frame, status=state, front=front,
                                          projected_xy=[projected.x*view.width-.5,
                                                        (1-projected.y)*view.height-.5],
                                          pixel=list(pixel) if all(math.isfinite(v) for v in pixel) else None))
        mask_seconds = time.perf_counter() - t_mask_start
        actual = capture.load(native)
        timer = time.perf_counter()
        replay_info = {}
        if replay_frames and frame in replay_frames:
            replay = capture.render(f'{cover.name}_{frame:04d}_native_replay')
            errors = np.linalg.norm(replay.rgb - actual.rgb, axis=-1)
            replay_info = dict(path=str(replay.path), sha256=replay.sha256,
                               p99=float(np.quantile(errors, .99)), max=float(errors.max()))
            if replay_info['p99'] > .01:
                raise ValueError(f'Native rerender mismatch: {replay_info}')
        covered = _try_reuse(capture, reuse_index, cover.name, frame, 'covered')
        covered_reused = covered is not None
        if covered is None:
            with override_visibility(controls, 1.0):
                covered = capture.render(f'{cover.name}_{frame:04d}_covered')
            rendered_count += 1
        else:
            reused_count += 1
        opened = _try_reuse(capture, reuse_index, cover.name, frame, 'opened')
        opened_reused = opened is not None
        if opened is None:
            with override_visibility(controls, 0.0):
                opened = capture.render(f'{cover.name}_{frame:04d}_opened')
            rendered_count += 1
        else:
            reused_count += 1
        render_seconds = time.perf_counter() - timer
        t_meas_start = time.perf_counter()
        acquisition[frame] = dict(seconds=render_seconds, mask_seconds=mask_seconds,
                                  covered_reused=covered_reused, opened_reused=opened_reused,
                                  native=str(actual.path), covered=str(covered.path), opened=str(opened.path),
                                  native_sha256=actual.sha256, covered_sha256=covered.sha256,
                                  opened_sha256=opened.sha256)
        if replay_info:
            acquisition[frame]['native_replay'] = replay_info
        mask_path = capture.output / f'{cover.name}_{frame:04d}_masks.npz'
        with mask_path.open('xb') as handle:
            np.savez_compressed(handle, **{f'{label}_{kind}': masks[label][index]
                                          for label in masks
                                          for index, kind in enumerate(('target', 'valid'))})
        acquisition[frame].update(masks=str(mask_path),
                                  masks_sha256=hashlib.sha256(mask_path.read_bytes()).hexdigest())
        for label, (target, valid, geometry, counts, anchor_info) in masks.items():
            geometry_hash = hashlib.sha256(json.dumps(geometry, sort_keys=True).encode()).hexdigest()
            surface_id = f'{cover.name}/{label}'
            metadata = capture.register(surface_id, geometry_hash, actual, covered, opened, target, valid)
            vis_cfg = surface_vis.get(label, {})
            support_domain = vis_cfg.get('support_domain', 'target_interior')
            min_vf = vis_cfg.get('min_visible_fraction')
            occ_frames = set(vis_cfg.get('expected_occluded_frames', ()))
            row = measure(actual.rgb, covered.rgb, opened.rgb, target, valid, metadata,
                          probe_counts=counts, support_domain=support_domain,
                          min_visible_fraction=min_vf, expected_occluded=(frame in occ_frames),
                          **config['measurement'])
            row['anchor'] = anchor_info
            row['objects'] = spec['surfaces'][label]
            if closed_view:
                row['early_exposure'] = early_exposure(
                    view, closed_view, valid, actual, opened, covered,
                    config['measurement']['max_open_distance'], config['early_min_leak_pixels'])
            records[label].append(row)
        acquisition[frame]['measure_seconds'] = time.perf_counter() - t_meas_start
    results = {}
    for surface, rows in records.items():
        occ_frames = surface_vis.get(surface, {}).get('expected_occluded_frames', ())
        results[surface] = evaluate(rows, policy, expected_occluded_frames=occ_frames, **config['temporal'])
    for surface, rows in records.items():
        for row in rows:
            if row.get('early_exposure'):
                results[surface]['findings'].append(dict(frame=row['frame'], **row['early_exposure']))
                results[surface]['candidate_status'] = 'CANDIDATES'
                if results[surface]['coverage_complete']:
                    results[surface]['status'] = 'CANDIDATES'
    pairs = {}
    for brick, floor in spec['pairs']:
        pair_occ = set(surface_vis.get(brick, {}).get('expected_occluded_frames', ())) | set(
            surface_vis.get(floor, {}).get('expected_occluded_frames', ()))
        pairs[f'{brick}/{floor}'] = evaluate_pair(records[brick], records[floor], policy,
                                                  max_gap=config['max_split_gap'],
                                                  expected_occluded_frames=pair_occ)
    return dict(cover=cover.name, required_policy=policy, framed_artifacts=acquisition, surfaces=results,
                surface_pairs=pairs, rows=records, rejected_probe_controls=controls_evidence,
                acquisition_counts=dict(rendered=rendered_count, reused=reused_count))


def _inside(root, name):
    path = name.resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"Path outside project: {path}")
    return path


def _frames(text):
    frames = set()
    for part in text.split(','):
        first, separator, last = part.partition('-')
        frames.update(range(int(first), int(last) + 1) if separator else [int(first)])
    return frames


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--contract', type=Path, required=True)
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--frames', type=_frames, help='Limit acquisition, never the required policy')
    parser.add_argument('--replay-frames', type=_frames, help='Also rerender native state to verify preserved pixels')
    parser.add_argument('--covers', help='Comma-separated cover names, for scoped diagnostic runs')
    parser.add_argument('--reuse-dir', type=Path, action='append', default=[],
                        help='Hash-verified prior P0-C output directory from which covered/opened renders may be reused')
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[3]
    contract = _inside(root, args.contract)
    source = _inside(root, args.source)
    output = _inside(root, args.output)
    reuse_dirs = [_inside(root, d) for d in args.reuse_dir]
    blend = _inside(root, Path(bpy.data.filepath))
    with blend.open('rb') as handle:
        digest = hashlib.file_digest(handle, 'sha256').hexdigest()
    config = json.loads(contract.read_text(encoding='utf-8'))
    if (digest, source.relative_to(root).as_posix()) not in {
            (source_info['scene_sha256'], source_info['native_frames']) for source_info in config['sources']}:
        raise ValueError("Source scene and native frames are not a registered pair")
    reuse_index = _load_reuse_index(reuse_dirs, digest) if reuse_dirs else {}
    output.mkdir(parents=True, exist_ok=False)
    capture = Capture(output)
    devices = configure_optix(capture.scene)
    requested = set(args.covers.split(',')) if args.covers else {cover['cover'] for cover in config['covers']}
    if not requested <= {cover['cover'] for cover in config['covers']}:
        raise ValueError("Requested cover missing from contract")
    start = time.perf_counter()
    report = dict(contract=str(contract), contract_sha256=hashlib.sha256(contract.read_bytes()).hexdigest(),
                  scene=str(blend), scene_sha256=digest, native_frames=str(source),
                  color_domain='display-linear RGB from same-settings native sRGB PNGs',
                  reuse_dirs=[str(d) for d in reuse_dirs],
                  devices=devices, covers=[])
    for spec in config['covers']:
        if spec['cover'] not in requested:
            continue
        t_cov = time.perf_counter()
        cover = run_cover(capture, spec, config, source, args.frames, args.replay_frames, reuse_index)
        cover['seconds'] = time.perf_counter() - t_cov
        report['covers'].append(cover)
        with (output / f"{spec['cover']}_measurements.json").open('x', encoding='utf-8') as handle:
            json.dump(cover, handle, indent=2, allow_nan=False)
    report['seconds'] = time.perf_counter() - start
    all_required = len(requested) == len(config['covers'])
    summaries = [summary for cover in report['covers']
                 for key in ('surfaces', 'surface_pairs') for summary in cover[key].values()]
    report['coverage_complete'] = all_required and all(summary['coverage_complete'] for summary in summaries)
    candidates = any(summary['findings'] for summary in summaries)
    report['candidate_status'] = 'CANDIDATES' if candidates else 'NO_CANDIDATES_IN_SAMPLES'
    report['status'] = report['candidate_status'] if report['coverage_complete'] else 'PARTIAL_COVERAGE_INCONCLUSIVE'
    with (output / 'reveal_report.json').open('x', encoding='utf-8') as handle:
        json.dump(report, handle, indent=2, allow_nan=False)
    print(json.dumps({key: report[key] for key in ('status', 'candidate_status', 'seconds')}))
    return 2 if not report['coverage_complete'] else int(candidates)


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[sys.argv.index('--') + 1:]))
