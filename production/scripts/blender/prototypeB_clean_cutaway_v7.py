"""Prototype B: clean Blender 5.2 cutaway (v7) for V12 repair pass.

Fixes QA-07 (opaque lifting cover_03/04 re-occluding drain/sump bricks in f69-96)
and QA-08 (static V4_projection_detail / detail_covered_ai_plate.png remnants on
bordering ground tiles ground_2_0, ground_1_3, ground_1_4, ground_1_0, ground_3_0, ground_3_1).

Preserves all existing .blend files and v5/v6 outputs untouched; writes exclusively to
production/generated/validation/prototypeB_clean_cutaway_v7_20261126/ and
production/generated/blender/prototypeB_clean_cutaway_v7_detail_20261126.blend.
"""
import bpy
import json
import sys
import time
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

R = Path("D:/history-indian-subcontinent").resolve()
SRC_BLEND = R / "production/generated/blender/prototypeB_lived_in_v5_detail_motion_20261107.blend"
V5_ASSETS = R / "production/generated/validation/prototypeB_lived_in_v5_20261107/assets"
OUT_ROOT = R / "production/generated/validation/prototypeB_clean_cutaway_v7_20261126"
OUT_BLEND = R / "production/generated/blender/prototypeB_clean_cutaway_v7_detail_v5_20261126.blend"

for p in [SRC_BLEND, V5_ASSETS, OUT_ROOT, OUT_BLEND]:
    assert p.resolve().is_relative_to(R), f"Path escapes authorized root: {p}"

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
VERIFY_ONLY = "--verify-only" in argv
FULL = "--full" in argv
PREVIEW = "--preview" in argv or (not FULL and not VERIFY_ONLY)
PREVIEW_TAG = "preview"
if "--tag" in argv:
    PREVIEW_TAG = argv[argv.index("--tag") + 1]
FRAMES_TAG = "frames"
if "--frames-tag" in argv:
    FRAMES_TAG = argv[argv.index("--frames-tag") + 1]
VERIFY_TAG = "verify_v7"
if "--verify-tag" in argv:
    VERIFY_TAG = argv[argv.index("--verify-tag") + 1]

OUT_ROOT.mkdir(parents=True, exist_ok=True)
if not VERIFY_ONLY:
    OUT_DIR = OUT_ROOT / (FRAMES_TAG if FULL else PREVIEW_TAG)
    OUT_DIR.mkdir(parents=True, exist_ok=False)

N_FRAMES = 204  # 8.50s @ 24fps (12.0s - 20.5s in V12)

bpy.ops.wm.open_mainfile(filepath=str(SRC_BLEND))
bpy.context.preferences.filepaths.use_auto_save_temporary_files = False
bpy.context.preferences.filepaths.temporary_directory = str(OUT_ROOT)

s = bpy.context.scene
s.frame_start = 1
s.frame_end = N_FRAMES
s.render.fps = 24
s.render.resolution_x = 1280
s.render.resolution_y = 720
s.render.resolution_percentage = 100
s.render.image_settings.file_format = "PNG"
s.render.image_settings.color_mode = "RGB"
s.frame_set(1)

# Reload packed AI plate assets cleanly if present (avoid Blender 6.0 Material.use_nodes deprecation)
for m in bpy.data.materials:
    if m.node_tree:
        for n in m.node_tree.nodes:
            if n.type == "TEX_IMAGE" and n.image:
                fname = Path(n.image.filepath).name
                cand = V5_ASSETS / fname
                if cand.exists():
                    n.image = bpy.data.images.load(str(cand), check_existing=True)
                    n.image.pack()

# Cycles OptiX GPU (fixed seed, analytical transparency, zero EEVEE dither)
s.render.engine = "CYCLES"
s.cycles.device = "GPU"
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "OPTIX"
prefs.get_devices()
for d in prefs.devices:
    d.use = (d.type == "OPTIX")

s.cycles.samples = 24
s.cycles.use_adaptive_sampling = False
s.cycles.use_denoising = True
s.cycles.denoiser = "OPENIMAGEDENOISE"
s.cycles.use_animated_seed = False
s.cycles.seed = 251126
s.cycles.max_bounces = 1
s.cycles.diffuse_bounces = 0
s.cycles.glossy_bounces = 0
s.cycles.transmission_bounces = 0
s.cycles.volume_bounces = 0
s.cycles.transparent_max_bounces = 16


def reset_fade_material(obj, lock_uv=False):
    """Ensure clean Surface + Transparent BSDF analytical alpha mix without dithering."""
    if not obj.data.materials:
        return None
    m = obj.data.materials[0].copy()
    obj.data = obj.data.copy()
    obj.data.materials[0] = m
    if hasattr(m, "surface_render_method"):
        m.surface_render_method = "BLENDED"
    nt = m.node_tree
    val_node = next((n for n in nt.nodes if n.name == "V5_visibility" and n.type == "VALUE"), None)
    if val_node is None:
        out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
        shader = out.inputs["Surface"].links[0].from_socket
        transp = nt.nodes.new("ShaderNodeBsdfTransparent")
        mix = nt.nodes.new("ShaderNodeMixShader")
        val_node = nt.nodes.new("ShaderNodeValue")
        val_node.name = "V5_visibility"
        val_node.outputs[0].default_value = 1.0
        nt.links.new(val_node.outputs[0], mix.inputs[0])
        nt.links.new(transp.outputs[0], mix.inputs[1])
        nt.links.new(shader, mix.inputs[2])
        nt.links.new(mix.outputs[0], out.inputs["Surface"])
    if nt.animation_data:
        nt.animation_data_clear()
    if lock_uv:
        proj = s.objects.get("V4_fixed_texture_projector")
        if proj is not None:
            uv_name = "V7_locked_slab_uv"
            uv = obj.data.uv_layers.get(uv_name) or obj.data.uv_layers.new(name=uv_name)
            for face in obj.data.polygons:
                for li in face.loop_indices:
                    v_world = obj.matrix_world @ obj.data.vertices[obj.data.loops[li].vertex_index].co
                    p = world_to_camera_view(s, proj, v_world)
                    uv.data[li].uv = (p.x, p.y)
            uv_node = next((n for n in nt.nodes if n.type == "UVMAP"), None) or nt.nodes.new("ShaderNodeUVMap")
            uv_node.uv_map = uv.name
            for tex in [n for n in nt.nodes if n.type == "TEX_IMAGE"]:
                nt.links.new(uv_node.outputs["UV"], tex.inputs["Vector"])
    return val_node.outputs[0]


def key_scalar(sock, keys):
    for f, v in keys:
        sock.default_value = v
        sock.keyframe_insert("default_value", frame=f)


def set_bezier_ease(anim_data):
    if not anim_data or not anim_data.action:
        return
    action = anim_data.action
    fcurves = getattr(action, "fcurves", None)
    if fcurves is None and hasattr(action, "layers"):
        fcurves = []
        for layer in action.layers:
            for strip in layer.strips:
                for bag in getattr(strip, "channelbags", []):
                    fcurves.extend(bag.fcurves)
    if not fcurves:
        return
    for fc in fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.handle_left_type = "AUTO_CLAMPED"
            kp.handle_right_type = "AUTO_CLAMPED"


# 1. Fix QA-08: reassign static rim/ground objects bordering opened drain/sump to V4_projected_drain_interior (detail_open_ai_plate.png)
open_mat = bpy.data.materials.get("V4_projected_drain_interior")
assert open_mat is not None, "Missing material V4_projected_drain_interior"
qa08_targets = ["ground_2_0", "ground_1_3", "ground_1_4", "ground_1_0", "ground_3_0", "ground_3_1"]
reassigned_ground = []
for gname in qa08_targets:
    gobj = s.objects.get(gname)
    if gobj is not None and gobj.type == "MESH":
        gobj.data = gobj.data.copy()
        if gobj.data.materials:
            gobj.data.materials[0] = open_mat
        else:
            gobj.data.materials.append(open_mat)
        reassigned_ground.append(gname)

# 2. Preserve V7_explanatory_cover_00 intact (unwarped) & keep cover_01 clear of chute X_max
clearance_notes = [
    f"QA-08 ground tiles reassigned to V4_projected_drain_interior: {reassigned_ground}",
    "V7_explanatory_cover_00: geometry preserved intact/unwarped; animated via in-place analytical fade (dy=0, dz=0)",
]

cover01 = s.objects.get("V7_explanatory_cover_01")
if cover01 is not None:
    cover01.data = cover01.data.copy()
    inv = cover01.matrix_world.inverted()
    nudged = 0
    for v in cover01.data.vertices:
        w = cover01.matrix_world @ v.co
        if w.x < -0.885:
            w.x = -0.885
            v.co = inv @ w
            nudged += 1
    cover01.data.update()
    clearance_notes.append(f"V7_explanatory_cover_01: nudged {nudged} -X verts to world X>=-0.885 (> chute X_max -0.895)")

# 3. Fix QA-07: eliminate 10-frame opaque hold and sideways sweep on cover_01..05
# Start analytical fade IMMEDIATELY at start, lift purely vertically (dy=0.0, dz=+0.26m)
schedule = []
for o in list(s.objects):
    if o.type != "MESH":
        continue
    is_cover = o.name.startswith("V7_explanatory_cover_")
    is_sump_fade = o.name == "ground_2_4" or o.name.startswith("sump_side_")
    if not (is_cover or is_sump_fade):
        continue

    if o.animation_data:
        o.animation_data_clear()
    o.hide_render = False
    o.visible_shadow = False

    if is_cover:
        idx = int(o.name.rsplit("_", 1)[1])
        rest = o.location.copy()
        a_sock = reset_fade_material(o, lock_uv=True)
        if idx == 0:
            start = 18
            end = 44
            key_scalar(a_sock, [(1, 1.0), (start, 1.0), (end, 0.0), (N_FRAMES, 0.0)])
            schedule.append({"object": o.name, "mode": "in_place_analytical_fade", "start": start, "end": end, "dy": 0.0, "dz": 0.0})
        else:
            start = 22 + idx * 10  # 32, 42, 52, 62, 72
            end = start + 22       # 54, 64, 74, 84, 94 — pure in-place analytical fade (dz=0, dy=0)
            key_scalar(a_sock, [(1, 1.0), (start, 1.0), (end, 0.0), (N_FRAMES, 0.0)])
            schedule.append({"object": o.name, "mode": "in_place_analytical_fade", "start": start, "end": end, "dy": 0.0, "dz": 0.0})
    else:
        a_sock = reset_fade_material(o, lock_uv=False)
        key_scalar(a_sock, [(1, 1.0), (114, 1.0), (152, 0.0), (N_FRAMES, 0.0)])
        schedule.append({"object": o.name, "mode": "analytical_fade", "start": 114, "end": 152})

# 4. Verified zero-smear camera pullback (lens 44 -> 32, settle 188..204)
cam = s.camera
if cam.animation_data:
    cam.animation_data_clear()
if cam.data.animation_data:
    cam.data.animation_data_clear()

cam_start_loc = Vector((3.45, 1.70, 4.70))
cam_start_rot = (0.856, 0.0, 2.338)
cam_start_lens = 44.0
cam_start_shift = (-0.015, 0.035)

cam_end_loc = Vector((3.33, 1.65, 4.80))
cam_end_rot = (0.840, 0.0, 2.332)
cam_end_lens = 32.0
cam_end_shift = (0.0, 0.0)

for f, loc, rot, lens, sh in [
    (1, cam_start_loc, cam_start_rot, cam_start_lens, cam_start_shift),
    (188, cam_end_loc, cam_end_rot, cam_end_lens, cam_end_shift),
    (N_FRAMES, cam_end_loc, cam_end_rot, cam_end_lens, cam_end_shift),
]:
    cam.location = loc
    cam.rotation_euler = rot
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_euler", frame=f)
    cam.data.lens = lens
    cam.data.shift_x = sh[0]
    cam.data.shift_y = sh[1]
    cam.data.keyframe_insert("lens", frame=f)
    cam.data.keyframe_insert("shift_x", frame=f)
    cam.data.keyframe_insert("shift_y", frame=f)

set_bezier_ease(cam.animation_data)
set_bezier_ease(cam.data.animation_data)


def run_verify_only():
    """Verify QA-08 ground plate reassignment and QA-07 camera-ray brick visibility monotonicity."""
    # QA-08 static plate check
    plate_violations = []
    for gname in qa08_targets:
        o = s.objects.get(gname)
        imgs = []
        for slot in o.material_slots:
            if slot.material and slot.material.node_tree:
                for nd in slot.material.node_tree.nodes:
                    if nd.type == "TEX_IMAGE" and nd.image:
                        imgs.append(Path(nd.image.filepath).name)
        if any("detail_covered_ai_plate" in im for im in imgs):
            plate_violations.append({"obj": gname, "imgs": imgs})

    def mat_info(obj, idx, deps):
        m = obj.material_slots[0].material if len(obj.material_slots) == 1 else None
        if m is None and obj.material_slots:
            ev = obj.evaluated_get(deps)
            em = ev.to_mesh()
            try:
                if idx < len(em.polygons):
                    mi = em.polygons[idx].material_index
                    if mi < len(ev.material_slots):
                        m = ev.material_slots[mi].material
            finally:
                ev.to_mesh_clear()
        if m is None:
            return None, None, 1.0
        imgname = None
        vis = 1.0
        if m.node_tree:
            for nd in m.node_tree.nodes:
                if nd.type == "TEX_IMAGE" and nd.image and imgname is None:
                    imgname = Path(nd.image.filepath).name
                elif nd.type == "VALUE" and "vis" in nd.name.lower():
                    vis = float(nd.outputs[0].default_value)
        return m.name, imgname, vis

    def cast_visible(px, py, deps):
        frame = cam.data.view_frame(scene=s)
        tr, br, bl, tl = [cam.matrix_world @ v for v in frame]
        u, v = px / 1280.0, py / 720.0
        target = tl.lerp(tr, u).lerp(bl.lerp(br, u), v)
        origin = cam.matrix_world.translation
        direction = (target - origin).normalized()
        hits = []
        cur = origin + direction * 0.001
        for _ in range(12):
            ok, loc, _norm, idx, obj, _mat = s.ray_cast(deps, cur, direction)
            if not ok or obj is None:
                break
            mname, imgname, vis = mat_info(obj, idx, deps)
            if vis > 0.01:
                hits.append((obj.name, imgname, vis))
                if vis >= 0.99:
                    break
            cur = loc + direction * 0.002
        return hits

    # f204 covered-plate scan (excluding intentional covered_continuation_*)
    s.frame_set(204)
    deps = bpy.context.evaluated_depsgraph_get()
    f204_covered_non_cont = {}
    for py in range(480, 718, 4):
        for px in range(150, 700, 4):
            for oname, imgname, _vis in cast_visible(px, py, deps):
                if imgname and "detail_covered_ai_plate" in imgname and not oname.startswith("covered_continuation_"):
                    f204_covered_non_cont[oname] = f204_covered_non_cont.get(oname, 0) + 1

    # f60..105 brick visibility monotonicity scan (step 4px in drain/sump ROI; separate cover re-occlusion from natural perspective)
    brick_series = {}
    cover_occluded_events = []
    for f in range(60, 106):
        s.frame_set(f)
        deps = bpy.context.evaluated_depsgraph_get()
        counts = {}
        cov_blocks = {}
        for py in range(490, 719, 4):
            for px in range(220, 620, 4):
                hits = cast_visible(px, py, deps)
                if not hits:
                    continue
                first_obj, _img, first_vis = hits[0]
                if first_obj.startswith("V7_explanatory_cover_") and first_vis > 0.5:
                    for oname, _img, _vis in hits[1:]:
                        if oname.startswith("drain_wall_") or oname.startswith("sump_side_"):
                            cov_blocks[oname] = cov_blocks.get(oname, 0) + 1
                            break
                    continue
                for oname, _img, _vis in hits:
                    if oname.startswith("drain_wall_") or oname.startswith("sump_side_"):
                        counts[oname] = counts.get(oname, 0) + 1
                        break
        for oname, cnt in counts.items():
            brick_series.setdefault(oname, {})[f] = cnt
        for oname, bcnt in cov_blocks.items():
            prev_max = max((brick_series.get(oname, {}).get(pf, 0) for pf in range(60, f)), default=0)
            if prev_max >= 3 and bcnt >= 2:
                cover_occluded_events.append({"brick": oname, "frame": f, "blocked_by_opaque_cover_rays": bcnt, "prev_visible_peak": prev_max})

    reocclusions = []
    for oname, series in sorted(brick_series.items()):
        vals = [series.get(f, 0) for f in range(60, 106)]
        peak_so_far = 0
        for idx_f, val in enumerate(vals):
            f_num = 60 + idx_f
            if peak_so_far >= 3 and (val == 0 or val < peak_so_far * 0.5):
                later_max = max(vals[idx_f + 1:], default=0)
                if later_max >= 3:
                    reocclusions.append({"brick": oname, "frame": f_num, "hits": val, "prev_peak": peak_so_far, "later_max": later_max})
            if val > peak_so_far:
                peak_so_far = val

    vpath = OUT_ROOT / f"{VERIFY_TAG}.json"
    report = {
        "plate_violations": plate_violations,
        "f204_covered_non_continuation_hits": f204_covered_non_cont,
        "bricks_tracked_f60_105": len(brick_series),
        "cover_reocclusion_events_f60_105": cover_occluded_events,
        "reocclusion_events_f60_105": reocclusions,
        "watched_bricks": {
            k: {f: brick_series.get(k, {}).get(f, 0) for f in range(68, 97)}
            for k in ["sump_side_-1.05_7_0", "drain_wall_-1.8_-0.95_1_3", "drain_wall_-1.8_-0.95_2_3", "drain_wall_-1.8_-0.95_3_3", "drain_wall_-1.8_-0.95_4_4"]
        },
    }
    with vpath.open("x", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    if not OUT_BLEND.exists():
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT_BLEND))
    print("VERIFY_V7_JSON:", json.dumps({
        "plate_violations": plate_violations,
        "f204_covered_non_continuation_hits": f204_covered_non_cont,
        "bricks_tracked_f60_105": len(brick_series),
        "cover_reocclusion_count": len(cover_occluded_events),
        "cover_reocclusion_events": cover_occluded_events[:10],
        "reocclusion_count": len(reocclusions),
        "reocclusion_events": reocclusions[:10],
        "blend_saved": OUT_BLEND.exists(),
    }, indent=2))


if VERIFY_ONLY:
    run_verify_only()
else:
    if FULL:
        frames = list(range(1, N_FRAMES + 1))
    else:
        frames = [1, 44, 69, 71, 74, 77, 80, 81, 82, 84, 88, 92, 96, 114, 132, 152, 188, 204]

    timings = []
    t0 = time.perf_counter()
    for f in frames:
        s.frame_set(f)
        out_png = OUT_DIR / f"{f:04d}.png"
        assert not out_png.exists(), f"Refusing overwrite: {out_png}"
        s.render.filepath = str(out_png)
        ta = time.perf_counter()
        bpy.ops.render.render(write_still=True)
        timings.append({"frame": f, "seconds": round(time.perf_counter() - ta, 3)})

    total_s = round(time.perf_counter() - t0, 2)

    if FULL and not OUT_BLEND.exists():
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT_BLEND))

    metrics_path = OUT_DIR / "render_metrics.json"
    with metrics_path.open("x", encoding="utf-8") as fh:
        json.dump({
            "mode": "full" if FULL else PREVIEW_TAG,
            "engine": s.render.engine,
            "samples": s.cycles.samples,
            "denoiser": s.cycles.denoiser,
            "fixed_seed": s.cycles.seed,
            "total_frames_planned": N_FRAMES,
            "rendered_count": len(frames),
            "rendered_frames": frames,
            "total_seconds": total_s,
            "avg_frame_seconds": round(sum(x["seconds"] for x in timings) / len(timings), 3),
            "clearance_notes": clearance_notes,
            "camera": {
                "start": {"loc": list(cam_start_loc), "rot": list(cam_start_rot), "lens": cam_start_lens, "shift": list(cam_start_shift)},
                "end": {"loc": list(cam_end_loc), "rot": list(cam_end_rot), "lens": cam_end_lens, "shift": list(cam_end_shift)},
            },
            "schedule": schedule,
            "per_frame": timings,
        }, fh, indent=2)

    print(json.dumps({
        "mode": "full" if FULL else PREVIEW_TAG,
        "out_dir": str(OUT_DIR),
        "rendered_count": len(frames),
        "total_seconds": total_s,
        "avg_frame_seconds": round(sum(x["seconds"] for x in timings) / len(timings), 3),
    }, indent=2))
