"""Prototype B: clean flicker-free & collision-free Blender 5.2 cutaway (v6) for V11.

Preserves original .blend and v5 renders untouched; writes exclusively to
production/generated/validation/prototypeB_clean_cutaway_v6_20261125/.

Fixes QA-01 (EEVEE dithered-transparency drain-side flicker + cover_00/chute mesh clipping),
QA-02 (matched start framing to S04 Flow end frame + smooth motivated pullback),
QA-04 (lower-frame vertical clearance for scrim-backed captions), and QA-05 (eliminates static tail).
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
OUT_ROOT = R / "production/generated/validation/prototypeB_clean_cutaway_v6_20261125"
OUT_BLEND_V1 = R / "production/generated/blender/prototypeB_clean_cutaway_v6_detail_20261125.blend"
OUT_BLEND = R / "production/generated/blender/prototypeB_clean_cutaway_v6_detail_v2_20261125.blend"

for p in [SRC_BLEND, V5_ASSETS, OUT_ROOT, OUT_BLEND_V1, OUT_BLEND]:
    assert p.resolve().is_relative_to(R), f"Path escapes authorized root: {p}"

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
FULL = "--full" in argv
QUICK_PREVIEW = "--quick-preview" in argv
PREVIEW = "--preview" in argv or QUICK_PREVIEW or not FULL
PREVIEW_TAG = "preview"
if "--tag" in argv:
    PREVIEW_TAG = argv[argv.index("--tag") + 1]
FRAMES_TAG = "frames"
if "--frames-tag" in argv:
    FRAMES_TAG = argv[argv.index("--frames-tag") + 1]

OUT_ROOT.mkdir(parents=True, exist_ok=True)
OUT_DIR = OUT_ROOT / (FRAMES_TAG if FULL else PREVIEW_TAG)
OUT_DIR.mkdir(parents=True, exist_ok=False)

N_FRAMES = 204  # 8.50s @ 24fps (12.0s - 20.5s in V11)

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

# Reload packed AI plate assets cleanly if present
for m in bpy.data.materials:
    if m.use_nodes:
        for n in m.node_tree.nodes:
            if n.type == "TEX_IMAGE" and n.image:
                fname = Path(n.image.filepath).name
                cand = V5_ASSETS / fname
                if cand.exists():
                    n.image = bpy.data.images.load(str(cand), check_existing=True)
                    n.image.pack()

# Switch from EEVEE dithered transparency to Cycles OptiX (fixed seed, analytical transparency, no shadow flicker)
s.render.engine = "CYCLES"
s.cycles.device = "GPU"
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "OPTIX"
prefs.get_devices()
for d in prefs.devices:
    d.use = (d.type == "OPTIX")

s.cycles.samples = 32
s.cycles.use_adaptive_sampling = False
s.cycles.use_denoising = True
s.cycles.denoiser = "OPENIMAGEDENOISE"
s.cycles.use_animated_seed = False
s.cycles.seed = 251125
s.cycles.max_bounces = 2
s.cycles.diffuse_bounces = 1
s.cycles.glossy_bounces = 1
s.cycles.transmission_bounces = 1
s.cycles.volume_bounces = 0
s.cycles.transparent_max_bounces = 16


def reset_fade_material(obj, lock_uv=False):
    """Ensure clean Emission/Surface + Transparent BSDF analytical alpha mix without dithering."""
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
            uv_name = "V6_locked_slab_uv"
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


# 1. Preserve V7_explanatory_cover_00 intact (unwarped) and keep cover_01 clear of chute X_max
clearance_notes = [
    "V7_explanatory_cover_00: geometry preserved intact/unwarped; animated via in-place analytical cutaway fade (dy=0, dz=0) so it never moves through the brick chute"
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

# 2. Re-animate cover slabs and sump slice with zero shadow flicker & zero chute collision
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
            start = 24 + idx * 14
            end = start + 38
            key_scalar(a_sock, [(1, 1.0), (start + 10, 1.0), (end, 0.0), (N_FRAMES, 0.0)])
            for f, dy, dz in [(1, 0.0, 0.0), (start, 0.0, 0.0), (end, 0.14, 0.38), (N_FRAMES, 0.14, 0.38)]:
                o.location = rest + Vector((0.0, dy, dz))
                o.keyframe_insert("location", frame=f)
            set_bezier_ease(o.animation_data)
            schedule.append({"object": o.name, "mode": "lift_and_offset", "start": start, "end": end, "dy": 0.14, "dz": 0.38})
    else:
        a_sock = reset_fade_material(o, lock_uv=False)
        key_scalar(a_sock, [(1, 1.0), (114, 1.0), (152, 0.0), (N_FRAMES, 0.0)])
        schedule.append({"object": o.name, "mode": "analytical_fade", "start": 114, "end": 152})

# 3. Animate camera: matched S04 closing scale at frame 1, smooth pullback inside projector frustum (zero edge smear) to frame 188, calm settle to 204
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

if FULL:
    frames = list(range(1, N_FRAMES + 1))
elif QUICK_PREVIEW:
    frames = [1] + list(range(24, 37))
else:
    frames = [1] + list(range(24, 37)) + list(range(60, 73)) + list(range(126, 137)) + [196]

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
