"""DIR-04A-EXEC v3: Build S03_v3 (detail keeping all 3 bays framed) and render S01_v1 & S03_v3.

Preserves existing S01_v1, S03_v1/v2, and hardened DIR-03A .blends untouched.
"""
import hashlib
import json
import math
import sys
import time
from pathlib import Path

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

R = Path("D:/history-indian-subcontinent").resolve()
SRC_HARDENED_BLEND = R / "production/generated/blender/pilot_dir03a_cutaway_v1_hardened_20261126.blend"
EXPECTED_HARDENED_SHA256 = "fa5322dd3e4848bd9e6b46359849f5fa6b70d47f3c7a4f83953e450c15c4720e"

S01_BLEND = R / "production/generated/blender/pilot_dir04a_s01_establishing_v1_20261127.blend"
S03_BLEND = R / "production/generated/blender/pilot_dir04a_s03_detail_v3_20261127.blend"
OUT_ROOT = R / "production/generated/validation/pilot_dir04a_20261127"

HARD_RENDER_CAP_S = 720.0
SHOT_FRAMES = 72
SEED = 271126

BAY_CENTERS = {
    "bay_01": Vector((-1.59, 0.0, -0.10)),
    "bay_02": Vector((0.0, 0.0, -0.10)),
    "bay_03": Vector((1.59, 0.0, -0.10)),
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


for p in [SRC_HARDENED_BLEND, S01_BLEND, S03_BLEND, OUT_ROOT]:
    assert p.resolve().is_relative_to(R), f"Path escapes authorized root: {p}"

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
BUILD_S03_V3 = "--build-s03-v3" in argv
PREVIEW_BOTH = "--preview-both" in argv
FULL_S01 = "--full-s01" in argv
FULL_S03 = "--full-s03" in argv
assert sum([BUILD_S03_V3, PREVIEW_BOTH, FULL_S01, FULL_S03]) == 1, "Pass exactly one mode flag"


def verify_hygiene(scene):
    assert scene.render.use_sequencer is False, "Expected use_sequencer=False"
    se = scene.sequence_editor
    strips = list(getattr(se, "strips_all", getattr(se, "sequences_all", []))) if se is not None else []
    assert len(strips) == 0, f"Unexpected VSE strips: {strips}"
    assert len(bpy.data.images) == 0 and len(bpy.data.libraries) == 0
    for mat in bpy.data.materials:
        if mat.node_tree:
            bad = [n.name for n in mat.node_tree.nodes if n.type in ("TEX_IMAGE", "UVMAP")]
            assert not bad, f"Unexpected TEX_IMAGE/UVMAP nodes in {mat.name}: {bad}"
    for cname in ("pilot_cover_01", "pilot_cover_02", "pilot_cover_03"):
        cov = scene.objects[cname]
        assert len(cov.data.uv_layers) == 0, f"Unused UVMap found on {cname}"


def set_bezier_ease(anim_data):
    action = anim_data.action if anim_data else None
    if not action:
        return
    fcurves = getattr(action, "fcurves", None)
    if fcurves is None and hasattr(action, "layers"):
        fcurves = []
        for layer in action.layers:
            for strip in layer.strips:
                for bag in getattr(strip, "channelbags", []):
                    fcurves.extend(bag.fcurves)
    for fc in (fcurves or []):
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.handle_left_type = "AUTO_CLAMPED"
            kp.handle_right_type = "AUTO_CLAMPED"


def set_linear_keys(anim_data):
    action = anim_data.action if anim_data else None
    if not action:
        return
    fcurves = getattr(action, "fcurves", None)
    if fcurves is None and hasattr(action, "layers"):
        fcurves = []
        for layer in action.layers:
            for strip in layer.strips:
                for bag in getattr(strip, "channelbags", []):
                    fcurves.extend(bag.fcurves)
    for fc in (fcurves or []):
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"


def configure_render(scene, frame_end=SHOT_FRAMES):
    scene.render.engine = "CYCLES"
    scene.cycles.device = "GPU"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "OPTIX"
    prefs.get_devices()
    optix = []
    for d in prefs.devices:
        d.use = (d.type == "OPTIX")
        if d.use:
            optix.append(d.name)
    assert optix, "No OptiX GPU device active"

    scene.frame_start = 1
    scene.frame_end = frame_end
    scene.render.fps = 24
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.use_sequencer = False

    scene.cycles.samples = 24
    scene.cycles.use_adaptive_sampling = False
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.use_animated_seed = False
    scene.cycles.seed = SEED
    scene.cycles.max_bounces = 2
    scene.cycles.diffuse_bounces = 1
    scene.cycles.glossy_bounces = 1
    scene.cycles.transmission_bounces = 0
    scene.cycles.volume_bounces = 0
    scene.cycles.transparent_max_bounces = 16
    return optix


def measure_frame_landmarks(scene, frame, target_vec, skip_transparent_covers=False):
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    deps = bpy.context.evaluated_depsgraph_get()
    cam = scene.camera

    bays = {}
    for k, pt in BAY_CENTERS.items():
        co = world_to_camera_view(scene, cam, pt)
        bays[k] = {"x": round(float(co.x), 5), "y": round(float(co.y), 5), "z": round(float(co.z), 5)}
    ordered = (0.0 < bays["bay_01"]["x"] < bays["bay_02"]["x"] < bays["bay_03"]["x"] < 1.0)
    in_active_y = all(0.05 < bays[k]["y"] < 0.95 and bays[k]["z"] > 0.0 for k in bays)

    vf = cam.data.view_frame(scene=scene)
    xs = [v.x for v in vf]
    ys = [v.y for v in vf]
    z_plane = vf[0].z
    x_min, x_max = min(xs), max(xs)
    y_min, y_max = min(ys), max(ys)

    corners = [("tl", 0, 36), ("tr", 1279, 36), ("bl", 0, 683), ("br", 1279, 683)]
    corner_hits = {}
    origin = cam.matrix_world.translation
    for label, px, py in corners:
        u = (px + 0.5) / 1280.0
        v_top = (py + 0.5) / 720.0
        local_pt = Vector((x_min + u * (x_max - x_min), y_max - v_top * (y_max - y_min), z_plane))
        world_pt = cam.matrix_world @ local_pt
        direction = (world_pt - origin).normalized()
        ray_o = origin
        hit, loc, obj = False, None, None
        for _ in range(8):
            h, l, _n, _i, o, _m = scene.ray_cast(deps, ray_o, direction, distance=80.0)
            if not h:
                hit, obj = False, None
                break
            if skip_transparent_covers and o is not None and o.name.startswith("pilot_cover_"):
                ray_o = l + direction * 1e-4
                continue
            hit, loc, obj = True, l, o
            break
        corner_hits[label] = {"hit": bool(hit), "object": obj.name if obj else None}

    vis = {}
    for idx in ("01", "02", "03"):
        mat = bpy.data.materials[f"pilot_cover_mat_{idx}"]
        vis[f"cover_{idx}"] = round(float(mat.node_tree.nodes["V5_visibility"].outputs[0].default_value), 6)

    fwd_xy = Vector((target_vec.x - origin.x, target_vec.y - origin.y))
    az_deg = round(math.degrees(math.atan2(fwd_xy.y, fwd_xy.x)), 3)

    return {
        "frame": frame,
        "camera_location": [round(float(v), 4) for v in origin],
        "lens_mm": round(float(cam.data.lens), 3),
        "azimuth_deg": az_deg,
        "bays": bays,
        "left_to_right_ordered": ordered,
        "bays_in_active_y": in_active_y,
        "active_corner_hits": corner_hits,
        "all_corners_hit_mesh": all(v["hit"] for v in corner_hits.values()),
        "cover_visibility": vis,
    }


def angle_diff_deg(a, b):
    d = abs(a - b) % 360.0
    return round(min(d, 360.0 - d), 3)


def do_build_s03_v3():
    assert S01_BLEND.is_file() and SRC_HARDENED_BLEND.is_file()
    assert not S03_BLEND.exists(), f"Refusing overwrite: {S03_BLEND}"
    cont_path = OUT_ROOT / "camera_continuity_projection_v3.json"
    assert not cont_path.exists(), f"Refusing overwrite: {cont_path}"

    src_before = sha256_file(SRC_HARDENED_BLEND)
    s01_before = sha256_file(S01_BLEND)
    assert src_before == EXPECTED_HARDENED_SHA256

    bpy.ops.wm.open_mainfile(filepath=str(S01_BLEND))
    verify_hygiene(bpy.context.scene)
    s01_target = Vector((0.0, 0.0, -0.10))
    s01_f1 = measure_frame_landmarks(bpy.context.scene, 1, s01_target)
    s01_f72 = measure_frame_landmarks(bpy.context.scene, SHOT_FRAMES, s01_target)

    bpy.ops.wm.open_mainfile(filepath=str(SRC_HARDENED_BLEND))
    verify_hygiene(bpy.context.scene)
    s02_target = Vector((0.0, 0.0, -0.16))
    s02_f1 = measure_frame_landmarks(bpy.context.scene, 1, s02_target)
    s02_f96 = measure_frame_landmarks(bpy.context.scene, 96, s02_target, skip_transparent_covers=True)

    scene = bpy.context.scene
    for idx in ("01", "02", "03"):
        mat = bpy.data.materials[f"pilot_cover_mat_{idx}"]
        nt = mat.node_tree
        nt.animation_data_clear()
        sock = nt.nodes["V5_visibility"].outputs[0]
        for f in (1, SHOT_FRAMES):
            sock.default_value = 0.0
            sock.keyframe_insert("default_value", frame=f)
        set_linear_keys(nt.animation_data)
        sock.default_value = 0.0

    cam = scene.camera
    cam.animation_data_clear()
    cam.data.animation_data_clear()
    s03_target = Vector((0.25, 0.0, -0.22))
    for f, loc_tuple, lens in [
        (1, (1.75, -2.65, 1.90), 37.0),
        (SHOT_FRAMES, (1.45, -2.50, 1.78), 38.5),
    ]:
        loc = Vector(loc_tuple)
        cam.location = loc
        cam.rotation_euler = (s03_target - loc).to_track_quat("-Z", "Y").to_euler()
        cam.data.lens = lens
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
        cam.data.keyframe_insert("lens", frame=f)
    set_bezier_ease(cam.animation_data)
    set_bezier_ease(cam.data.animation_data)

    optix = configure_render(scene, frame_end=SHOT_FRAMES)
    s03_f1 = measure_frame_landmarks(scene, 1, s03_target, skip_transparent_covers=True)
    s03_f72 = measure_frame_landmarks(scene, SHOT_FRAMES, s03_target, skip_transparent_covers=True)
    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(S03_BLEND))

    assert sha256_file(SRC_HARDENED_BLEND) == src_before
    assert sha256_file(S01_BLEND) == s01_before

    cut1_az = angle_diff_deg(s01_f72["azimuth_deg"], s02_f1["azimuth_deg"])
    cut2_az = angle_diff_deg(s02_f96["azimuth_deg"], s03_f1["azimuth_deg"])
    checks = {
        "s01_ordered_and_corners": (
            s01_f1["left_to_right_ordered"] and s01_f72["left_to_right_ordered"]
            and s01_f1["bays_in_active_y"] and s01_f72["bays_in_active_y"]
            and s01_f1["all_corners_hit_mesh"] and s01_f72["all_corners_hit_mesh"]
        ),
        "s02_ordered": s02_f1["left_to_right_ordered"] and s02_f96["left_to_right_ordered"],
        "s03_ordered_and_corners": (
            s03_f1["left_to_right_ordered"] and s03_f72["left_to_right_ordered"]
            and s03_f1["bays_in_active_y"] and s03_f72["bays_in_active_y"]
            and s03_f1["all_corners_hit_mesh"] and s03_f72["all_corners_hit_mesh"]
        ),
        "cut1_azimuth_gt_30": cut1_az > 30.0,
        "cut2_azimuth_gt_30": cut2_az > 30.0,
        "cut1_cover_state_match": (
            all(v == 1.0 for v in s01_f72["cover_visibility"].values())
            and all(v == 1.0 for v in s02_f1["cover_visibility"].values())
        ),
        "cut2_cover_state_match": (
            all(v == 0.0 for v in s02_f96["cover_visibility"].values())
            and all(v == 0.0 for v in s03_f1["cover_visibility"].values())
        ),
    }

    report = {
        "hardened_base_blend": str(SRC_HARDENED_BLEND),
        "hardened_base_sha256": src_before,
        "s01": {"blend": str(S01_BLEND), "blend_sha256": s01_before, "frame_1": s01_f1, "frame_72": s01_f72},
        "s02_reference_from_hardened": {"frame_1": s02_f1, "frame_96": s02_f96},
        "s03": {"blend": str(S03_BLEND), "blend_sha256": sha256_file(S03_BLEND), "optix_devices": optix, "frame_1": s03_f1, "frame_72": s03_f72},
        "cut_azimuth_separation_deg": {"cut1_s01_to_s02": cut1_az, "cut2_s02_to_s03": cut2_az},
        "continuity_checks": checks,
        "all_checks_passed": all(checks.values()),
    }
    with cont_path.open("x", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    print(json.dumps({"all_checks_passed": report["all_checks_passed"], "checks": checks, "cut_azimuth_deg": report["cut_azimuth_separation_deg"]}, indent=2))
    assert report["all_checks_passed"], f"Continuity check failed: {checks}"


def render_frames_from_blend(blend_path: Path, out_dir: Path, frames, label: str):
    assert blend_path.is_file(), f"Missing blend: {blend_path}"
    assert not out_dir.exists(), f"Refusing overwrite of existing dir: {out_dir}"
    blend_before = sha256_file(blend_path)
    out_dir.mkdir(parents=True, exist_ok=False)

    bpy.ops.wm.open_mainfile(filepath=str(blend_path))
    bpy.context.preferences.filepaths.use_auto_save_temporary_files = False
    bpy.context.preferences.filepaths.temporary_directory = str(OUT_ROOT)

    scene = bpy.context.scene
    verify_hygiene(scene)
    optix = configure_render(scene, frame_end=SHOT_FRAMES)

    timings = []
    t0 = time.perf_counter()
    for f in frames:
        scene.frame_set(f)
        out_png = out_dir / f"{f:04d}.png"
        assert not out_png.exists(), f"Refusing overwrite: {out_png}"
        scene.render.filepath = str(out_png)
        ta = time.perf_counter()
        bpy.ops.render.render(write_still=True)
        timings.append({"frame": f, "seconds": round(time.perf_counter() - ta, 3)})

    total_s = round(time.perf_counter() - t0, 2)
    blend_after = sha256_file(blend_path)
    assert blend_after == blend_before, f"{label} .blend mutated unexpectedly during render!"

    return {
        "label": label,
        "blend": str(blend_path),
        "blend_sha256": blend_after,
        "optix_devices": optix,
        "samples": scene.cycles.samples,
        "denoiser": scene.cycles.denoiser,
        "seed": scene.cycles.seed,
        "rendered_count": len(frames),
        "rendered_frames": frames,
        "total_seconds": total_s,
        "avg_frame_seconds": round(sum(x["seconds"] for x in timings) / len(timings), 3),
        "first_frame_sha256": sha256_file(out_dir / f"{frames[0]:04d}.png"),
        "last_frame_sha256": sha256_file(out_dir / f"{frames[-1]:04d}.png"),
        "per_frame": timings,
    }


def do_preview_both():
    metrics_path = OUT_ROOT / "preview_metrics.json"
    assert not metrics_path.exists(), f"Refusing overwrite: {metrics_path}"
    s01_frames = [1, 18, 36, 54, 68, 69, 70, 71, 72]
    s03_frames = [1, 2, 3, 4, 5, 18, 36, 54, 72]

    s01_res = render_frames_from_blend(S01_BLEND, OUT_ROOT / "s01_preview", s01_frames, "s01_preview")
    s03_res = render_frames_from_blend(S03_BLEND, OUT_ROOT / "s03_preview", s03_frames, "s03_preview")
    total_preview = round(s01_res["total_seconds"] + s03_res["total_seconds"], 2)
    assert total_preview <= HARD_RENDER_CAP_S, f"Preview exceeded hard cap: {total_preview}s"

    payload = {
        "pilot_id": "DIR-04A",
        "mode": "preview_both",
        "attempt": 1,
        "total_preview_seconds": total_preview,
        "hard_render_cap_seconds": HARD_RENDER_CAP_S,
        "s01": s01_res,
        "s03": s03_res,
    }
    with metrics_path.open("x", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    print(json.dumps({"total_preview_seconds": total_preview, "s01_avg": s01_res["avg_frame_seconds"], "s03_avg": s03_res["avg_frame_seconds"]}, indent=2))


def do_full(shot: str):
    preview_path = OUT_ROOT / "preview_metrics.json"
    assert preview_path.is_file(), "Run --preview-both before full render"
    prev = json.loads(preview_path.read_text(encoding="utf-8"))
    spent_so_far = float(prev["total_preview_seconds"])

    s01_metrics_path = OUT_ROOT / "s01_render_metrics.json"
    s03_metrics_path = OUT_ROOT / "s03_render_metrics.json"
    if shot == "s01":
        assert not s01_metrics_path.exists()
        est = float(prev["s01"]["avg_frame_seconds"]) * SHOT_FRAMES
        assert spent_so_far + est <= HARD_RENDER_CAP_S, f"Projected render {spent_so_far + est:.1f}s exceeds {HARD_RENDER_CAP_S}s cap!"
        res = render_frames_from_blend(S01_BLEND, OUT_ROOT / "s01_frames", list(range(1, SHOT_FRAMES + 1)), "s01_full")
        assert spent_so_far + res["total_seconds"] <= HARD_RENDER_CAP_S, "Hard 720s cap breached!"
        with s01_metrics_path.open("x", encoding="utf-8") as fh:
            json.dump(res, fh, indent=2)
    else:
        assert s01_metrics_path.is_file(), "Run --full-s01 before --full-s03"
        assert not s03_metrics_path.exists()
        s01_done = json.loads(s01_metrics_path.read_text(encoding="utf-8"))
        spent_so_far += float(s01_done["total_seconds"])
        est = float(prev["s03"]["avg_frame_seconds"]) * SHOT_FRAMES
        assert spent_so_far + est <= HARD_RENDER_CAP_S, f"Projected cumulative {spent_so_far + est:.1f}s exceeds {HARD_RENDER_CAP_S}s cap!"
        res = render_frames_from_blend(S03_BLEND, OUT_ROOT / "s03_frames", list(range(1, SHOT_FRAMES + 1)), "s03_full")
        cum_s = round(spent_so_far + res["total_seconds"], 2)
        assert cum_s <= HARD_RENDER_CAP_S, f"Cumulative render {cum_s}s exceeded {HARD_RENDER_CAP_S}s cap!"
        res["cumulative_render_wall_seconds"] = cum_s
        with s03_metrics_path.open("x", encoding="utf-8") as fh:
            json.dump(res, fh, indent=2)

    print(json.dumps({"shot": shot, "total_seconds": res["total_seconds"], "first_frame_sha256": res["first_frame_sha256"], "last_frame_sha256": res["last_frame_sha256"]}, indent=2))


if BUILD_S03_V3:
    do_build_s03_v3()
elif PREVIEW_BOTH:
    do_preview_both()
elif FULL_S01:
    do_full("s01")
elif FULL_S03:
    do_full("s03")
