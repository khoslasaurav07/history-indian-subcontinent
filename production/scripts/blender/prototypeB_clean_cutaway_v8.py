"""Prototype B: bounded visual repair (v8) for reopened V12 defects.

Fixes:
1. QA-07b (Premature / split-rate brick reveal during cover fades):
   - Eliminates 1-vs-2 surface crossing asymmetry by culling backfaces inside
     reset_fade_material() via Geometry.Backfacing * V5_visibility.
   - Expands cover_04/05 Y bounds (-1.984 .. -0.976) to eliminate coplanar /
     bevel poke-through on sump_side_-1.91_7_* and sump_side_-1.05_7_*.
   - Tightens bevel (0.008 -> 0.004 m) and interior cover X-seams (8mm -> 2mm)
     on cover_01..05 while preserving cover_00 unwarped and chute X clearance.
   - Uses LINEAR V5_visibility interpolation for smooth progressive reveals.
2. QA-08b (Residual projected cover textures on ground & rim after cover reveal):
   - Reassigns ALL remaining ground_* meshes (incl. ground_2_4, ground_0_0..0_4,
     ground_3_3/3_4, ground_4_0..4_4) off detail_covered_ai_plate.png onto
     V4_projected_drain_interior.
   - Packs clean versioned open plate detail_open_ground_clean_v8_r5.png (where
     continuation cover slab footprints & halos in detail_open_ai_plate.png are
     deterministically replaced with seamless Laplace-diffused terracotta earth)
     into V4_projected_drain_interior so Z=0 camera-vs-projector parallax never
     paints stone cover textures onto ground_1_1/1_0/3_1/3_0 or sump_low_end.001.

Preserves all V12 and earlier .blend/PNG artifacts untouched; writes exclusively to
production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/ and
production/generated/blender/prototypeB_clean_cutaway_v8_repair_preview_20261126.blend.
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
OUT_ROOT = R / "production/generated/validation/prototypeB_v12_visual_repair_preview_20261126"
CLEAN_OPEN_PLATE = OUT_ROOT / "detail_open_ground_clean_v8_r5.png"
OUT_BLEND = R / "production/generated/blender/prototypeB_clean_cutaway_v8_repair_preview_20261126.blend"

for p in [SRC_BLEND, V5_ASSETS, OUT_ROOT, CLEAN_OPEN_PLATE, OUT_BLEND]:
    assert p.resolve().is_relative_to(R), f"Path escapes authorized root: {p}"

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
SAVE_ONLY = "--save-only" in argv
FULL = "--full" in argv
PREVIEW = "--preview" in argv or (not FULL and not SAVE_ONLY)
PREVIEW_TAG = "frames_preview"
if "--tag" in argv:
    PREVIEW_TAG = argv[argv.index("--tag") + 1]
FRAMES_TAG = "frames"
if "--frames-tag" in argv:
    FRAMES_TAG = argv[argv.index("--frames-tag") + 1]

OUT_ROOT.mkdir(parents=True, exist_ok=True)
if not SAVE_ONLY:
    OUT_DIR = OUT_ROOT / (FRAMES_TAG if FULL else PREVIEW_TAG)
    OUT_DIR.mkdir(parents=True, exist_ok=False)

N_FRAMES = 204  # 8.50s @ 24fps (12.0s - 20.5s)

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

# Reload packed AI plate assets cleanly; use CLEAN_OPEN_PLATE for detail_open_ai_plate.png
clean_open_img = bpy.data.images.load(str(CLEAN_OPEN_PLATE), check_existing=True)
clean_open_img.colorspace_settings.name = "sRGB"
clean_open_img.pack()

for m in bpy.data.materials:
    if m.node_tree:
        for n in m.node_tree.nodes:
            if n.type == "TEX_IMAGE" and n.image:
                fname = Path(n.image.filepath).name
                if fname == "detail_open_ai_plate.png":
                    n.image = clean_open_img
                else:
                    cand = V5_ASSETS / fname
                    if cand.exists():
                        n.image = bpy.data.images.load(str(cand), check_existing=True)
                        n.image.pack()

# Cycles OptiX GPU (matched to V12 settings for isolated repair comparison)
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


def reset_fade_material(obj, lock_uv=False, single_surface=True):
    """Single-surface analytical fade: mixes Transparent BSDF using V5_visibility * (1 - Backfacing)."""
    if not obj.data.materials:
        return None
    m = obj.data.materials[0].copy()
    obj.data = obj.data.copy()
    obj.data.materials[0] = m
    if hasattr(m, "surface_render_method"):
        m.surface_render_method = "BLENDED"
    nt = m.node_tree
    val_node = next((n for n in nt.nodes if n.name == "V5_visibility" and n.type == "VALUE"), None)
    mix_node = next((n for n in nt.nodes if n.type == "MIX_SHADER"), None)
    if val_node is None:
        out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
        shader = out.inputs["Surface"].links[0].from_socket
        transp = nt.nodes.new("ShaderNodeBsdfTransparent")
        mix_node = nt.nodes.new("ShaderNodeMixShader")
        val_node = nt.nodes.new("ShaderNodeValue")
        val_node.name = "V5_visibility"
        val_node.outputs[0].default_value = 1.0
        nt.links.new(val_node.outputs[0], mix_node.inputs[0])
        nt.links.new(transp.outputs[0], mix_node.inputs[1])
        nt.links.new(shader, mix_node.inputs[2])
        nt.links.new(mix_node.outputs[0], out.inputs["Surface"])

    if single_surface and mix_node is not None:
        # Remove existing links to Mix Shader Factor and route V5_visibility * (1 - Backfacing)
        for lk in list(mix_node.inputs[0].links):
            nt.links.remove(lk)
        geom = nt.nodes.new("ShaderNodeNewGeometry")
        sub = nt.nodes.new("ShaderNodeMath")
        sub.operation = "SUBTRACT"
        sub.inputs[0].default_value = 1.0
        mul = nt.nodes.new("ShaderNodeMath")
        mul.operation = "MULTIPLY"
        nt.links.new(geom.outputs["Backfacing"], sub.inputs[1])
        nt.links.new(val_node.outputs[0], mul.inputs[0])
        nt.links.new(sub.outputs[0], mul.inputs[1])
        nt.links.new(mul.outputs[0], mix_node.inputs[0])

    if nt.animation_data:
        nt.animation_data_clear()

    if lock_uv:
        proj = s.objects.get("V4_fixed_texture_projector")
        if proj is not None:
            uv_name = "V8_locked_slab_uv"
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


def key_scalar_linear(nt, sock, keys):
    for f, v in keys:
        sock.default_value = v
        sock.keyframe_insert("default_value", frame=f)
    if nt.animation_data and nt.animation_data.action:
        action = nt.animation_data.action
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


# 1. Repair 2A: Reassign ALL ground_* meshes (incl. ground_2_4, ground_0_*, ground_3_3/3_4, ground_4_*)
#    to V4_projected_drain_interior (which now packs CLEAN_OPEN_PLATE).
open_mat = bpy.data.materials.get("V4_projected_drain_interior")
assert open_mat is not None, "Missing material V4_projected_drain_interior"
reassigned_ground = []
for gobj in sorted(s.objects, key=lambda x: x.name):
    if gobj.type == "MESH" and gobj.name.startswith("ground_"):
        gobj.data = gobj.data.copy()
        if gobj.data.materials:
            gobj.data.materials[0] = open_mat
        else:
            gobj.data.materials.append(open_mat)
        reassigned_ground.append(gobj.name)

# 2. Repair 1B: Eliminate coplanarity & bevel brick poke-through before UV locking
#    Preserve V7_explanatory_cover_00 unwarped; keep cover_01 -X clear of chute X_max (-0.895).
clearance_notes = [
    f"QA-08b all ground tiles assigned to clean open plate ({CLEAN_OPEN_PLATE.name}): {reassigned_ground}",
    "V7_explanatory_cover_00: intact/unwarped geometry, single-surface backface-culled linear fade",
]

for ci in range(6):
    cov = s.objects.get(f"V7_explanatory_cover_0{ci}")
    if cov is None:
        continue
    cov.data = cov.data.copy()
    # Reduce bevel width 0.008 -> 0.004m so brick rims cannot poke through beveled corners
    for mod in cov.modifiers:
        if mod.type == "BEVEL":
            mod.width = 0.004
    inv = cov.matrix_world.inverted()
    if ci == 1:
        # Keep -X clear of chute X_max=-0.895 while closing excess slot (-0.885 -> -0.892)
        for v in cov.data.vertices:
            w = cov.matrix_world @ v.co
            if w.x < -0.5:
                w.x = -0.892
                v.co = inv @ w
    elif ci in (2, 3, 4, 5):
        # Close interior X-seam gaps (8mm -> 2mm) by widening -X/+X seam faces by 3mm
        pts = [cov.matrix_world @ v.co for v in cov.data.vertices]
        x_lo, x_hi = min(p.x for p in pts), max(p.x for p in pts)
        x_mid = 0.5 * (x_lo + x_hi)
        for v in cov.data.vertices:
            w = cov.matrix_world @ v.co
            if w.x < x_mid:
                w.x -= 0.003
            elif ci < 5:
                w.x += 0.003
            if ci in (4, 5):
                # Expand Y bounds (-1.97..-0.99 -> -1.984..-0.976) to clear sump_side_*_7_* coplanarity
                if w.y < -1.48:
                    w.y = -1.984
                else:
                    w.y = -0.976
            v.co = inv @ w
    cov.data.update()

clearance_notes.append("V7_explanatory_cover_01..05: bevel 0.004m, interior X-seams closed to 2mm; cover_04/05 Y expanded to [-1.984, -0.976]")

# 3. Repair 1A/1C: Apply single-surface backface-culled shader + LINEAR fade timing
schedule = []
for o in sorted(list(s.objects), key=lambda x: x.name):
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
        a_sock = reset_fade_material(o, lock_uv=True, single_surface=True)
        nt = o.data.materials[0].node_tree
        if idx == 0:
            start, end = 18, 44
        else:
            start = 22 + idx * 10  # 32, 42, 52, 62, 72
            end = start + 22       # 54, 64, 74, 84, 94
        key_scalar_linear(nt, a_sock, [(1, 1.0), (start, 1.0), (end, 0.0), (N_FRAMES, 0.0)])
        schedule.append({"object": o.name, "mode": "in_place_single_surface_linear_fade", "start": start, "end": end, "dy": 0.0, "dz": 0.0})
    else:
        a_sock = reset_fade_material(o, lock_uv=False, single_surface=True)
        nt = o.data.materials[0].node_tree
        key_scalar_linear(nt, a_sock, [(1, 1.0), (114, 1.0), (152, 0.0), (N_FRAMES, 0.0)])
        schedule.append({"object": o.name, "mode": "single_surface_linear_fade", "start": 114, "end": 152})

# 4. Matched V12 zero-smear camera pullback (lens 44 -> 32, settle 188..204)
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

# Save new versioned repaired scene immediately (never overwriting V12)
assert not OUT_BLEND.exists(), f"Refusing overwrite: {OUT_BLEND}"
bpy.ops.wm.save_as_mainfile(filepath=str(OUT_BLEND))

if not SAVE_ONLY:
    if FULL:
        frames = list(range(1, N_FRAMES + 1))
    else:
        # Targeted low-cost preview: key fade stages + full 35-frame burst 62..96 + post-reveal stages
        frames = sorted(set(
            [1, 18, 25, 31, 37, 44, 52, 58, 60]
            + list(range(62, 97))
            + [114, 132, 152, 188, 204]
        ))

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
    metrics_path = OUT_ROOT / "render_metrics.json"
    with metrics_path.open("x", encoding="utf-8") as fh:
        json.dump({
            "mode": "full" if FULL else PREVIEW_TAG,
            "engine": s.render.engine,
            "samples": s.cycles.samples,
            "denoiser": s.cycles.denoiser,
            "fixed_seed": s.cycles.seed,
            "clean_open_plate": str(CLEAN_OPEN_PLATE),
            "blend_saved": str(OUT_BLEND),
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
        "blend_saved": str(OUT_BLEND),
        "rendered_count": len(frames),
        "total_seconds": total_s,
        "avg_frame_seconds": round(sum(x["seconds"] for x in timings) / len(timings), 3),
    }, indent=2))
