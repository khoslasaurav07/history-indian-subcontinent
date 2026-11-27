"""DIR-03A V0.3 Option A Pilot: original procedural covered-channel schematic cutaway.

Standalone 4.0-second (96 frames @ 24fps, 1280x720) nonhistorical illustrative
cutaway built exclusively from original Blender procedural primitives and shaders
($0.00 incremental spend, zero external textures, zero AI plates, zero V13 assets,
zero held A009/A010 assets, zero historical claims).

Modes:
  --save-only   Build scene from factory empty and save new versioned .blend only.
  --preview     Open saved .blend read-only and render 31-frame cheap preview.
  --full        Open saved .blend read-only and render all 96 frames (0001..0096).
"""
import hashlib
import json
import sys
import time
from pathlib import Path

import bpy
import bmesh
from mathutils import Vector

R = Path("D:/history-indian-subcontinent").resolve()
OUT_BLEND = R / "production/generated/blender/pilot_dir03a_cutaway_v1_20261126.blend"
OUT_ROOT = R / "production/generated/validation/pilot_dir03a_20261126"

N_FRAMES = 96  # 4.000s @ 24fps


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


for p in [OUT_BLEND, OUT_ROOT]:
    assert p.resolve().is_relative_to(R), f"Path escapes authorized root: {p}"

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
SAVE_ONLY = "--save-only" in argv
FULL = "--full" in argv
PREVIEW = "--preview" in argv or (not SAVE_ONLY and not FULL)


def make_box(name, x0, x1, y0, y1, z0, z1, mat, collection):
    mesh = bpy.data.meshes.new(name + "_mesh")
    bm = bmesh.new()
    cx, cy, cz = 0.5 * (x0 + x1), 0.5 * (y0 + y1), 0.5 * (z0 + z1)
    sx, sy, sz = (x1 - x0), (y1 - y0), (z1 - z0)
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= sx
        v.co.y *= sy
        v.co.z *= sz
    uv_layer = bm.loops.layers.uv.new("UVMap")
    for f in bm.faces:
        for loop in f.loops:
            co = loop.vert.co
            loop[uv_layer].uv = (co.x + co.z * 0.35, co.y + co.z * 0.35)
    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new(name, mesh)
    obj.location = (cx, cy, cz)
    obj.data.materials.append(mat)
    collection.objects.link(obj)
    return obj


def make_procedural_mat(name, color_a, color_b, scale=9.0, roughness=0.78, bump_strength=0.14):
    mat = bpy.data.materials.new(name=name)
    if hasattr(mat, "use_nodes"):
        mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = roughness

    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = 6.0
    noise.inputs["Roughness"].default_value = 0.65

    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.28
    ramp.color_ramp.elements[0].color = (*color_a, 1.0)
    ramp.color_ramp.elements[1].position = 0.74
    ramp.color_ramp.elements[1].color = (*color_b, 1.0)

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = bump_strength
    bump.inputs["Distance"].default_value = 0.01

    nt.links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_single_surface_cover_mat(name):
    """Procedural pale slab material with single-surface Backfacing-culled linear fade."""
    mat = make_procedural_mat(
        name,
        color_a=(0.64, 0.57, 0.45),
        color_b=(0.79, 0.72, 0.59),
        scale=11.0,
        roughness=0.74,
        bump_strength=0.10,
    )
    if hasattr(mat, "surface_render_method"):
        mat.surface_render_method = "BLENDED"
    nt = mat.node_tree
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")

    transp = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    val = nt.nodes.new("ShaderNodeValue")
    val.name = "V5_visibility"
    val.outputs[0].default_value = 1.0

    geom = nt.nodes.new("ShaderNodeNewGeometry")
    sub = nt.nodes.new("ShaderNodeMath")
    sub.operation = "SUBTRACT"
    sub.inputs[0].default_value = 1.0
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"

    nt.links.new(geom.outputs["Backfacing"], sub.inputs[1])
    nt.links.new(val.outputs[0], mul.inputs[0])
    nt.links.new(sub.outputs[0], mul.inputs[1])
    nt.links.new(mul.outputs[0], mix.inputs[0])
    nt.links.new(transp.outputs[0], mix.inputs[1])
    nt.links.new(bsdf.outputs["BSDF"], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return mat, val.outputs[0]


def key_scalar_linear(nt, sock, keys):
    for f, v in keys:
        sock.default_value = v
        sock.keyframe_insert("default_value", frame=f)
    action = nt.animation_data.action if nt.animation_data else None
    if action:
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


def configure_render(scene):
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
    scene.frame_end = N_FRAMES
    scene.render.fps = 24
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"

    scene.cycles.samples = 24
    scene.cycles.use_adaptive_sampling = False
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.use_animated_seed = False
    scene.cycles.seed = 261126
    scene.cycles.max_bounces = 2
    scene.cycles.diffuse_bounces = 1
    scene.cycles.glossy_bounces = 1
    scene.cycles.transmission_bounces = 0
    scene.cycles.volume_bounces = 0
    scene.cycles.transparent_max_bounces = 16
    return optix


def build_and_save():
    assert not OUT_BLEND.exists(), f"Refusing overwrite of existing .blend: {OUT_BLEND}"
    OUT_BLEND.parent.mkdir(parents=True, exist_ok=True)
    OUT_ROOT.mkdir(parents=True, exist_ok=True)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.use_auto_save_temporary_files = False
    bpy.context.preferences.filepaths.temporary_directory = str(OUT_ROOT)

    scene = bpy.context.scene
    col = scene.collection

    # Soft warm ambient world
    world = bpy.data.worlds.new("pilot_world")
    scene.world = world
    if hasattr(world, "use_nodes"):
        world.use_nodes = True
    w_bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
    w_bg.inputs["Color"].default_value = (0.36, 0.32, 0.27, 1.0)
    w_bg.inputs["Strength"].default_value = 0.85

    # View transform matching prototype B color pipeline
    scene.view_settings.view_transform = "AgX" if "AgX" in [e.identifier for e in scene.view_settings.bl_rna.properties["view_transform"].enum_items] else "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.0

    # Primary warm directional sun + cool sky fill
    sun_data = bpy.data.lights.new("pilot_sun", type="SUN")
    sun_data.energy = 3.4
    sun_data.angle = 0.06
    sun_data.color = (1.0, 0.93, 0.82)
    sun = bpy.data.objects.new("pilot_sun", sun_data)
    sun.location = (3.5, -2.5, 5.0)
    sun.rotation_euler = (Vector((-0.5, 0.2, 0.0)) - sun.location).to_track_quat("-Z", "Y").to_euler()
    col.objects.link(sun)

    fill_data = bpy.data.lights.new("pilot_fill", type="AREA")
    fill_data.energy = 55.0
    fill_data.size = 4.0
    fill_data.color = (0.88, 0.92, 1.0)
    fill = bpy.data.objects.new("pilot_fill", fill_data)
    fill.location = (-3.2, -3.5, 4.2)
    fill.rotation_euler = (Vector((0.0, 0.0, -0.2)) - fill.location).to_track_quat("-Z", "Y").to_euler()
    col.objects.link(fill)

    mat_ground = make_procedural_mat("pilot_ground_mat", (0.29, 0.21, 0.14), (0.39, 0.30, 0.20), scale=7.5, roughness=0.90, bump_strength=0.16)
    mat_wall = make_procedural_mat("pilot_wall_mat", (0.37, 0.16, 0.10), (0.50, 0.24, 0.14), scale=14.0, roughness=0.82, bump_strength=0.18)
    mat_floor = make_procedural_mat("pilot_floor_mat", (0.08, 0.08, 0.09), (0.14, 0.13, 0.12), scale=12.0, roughness=0.52, bump_strength=0.12)

    # Static earth aprons cleanly flanking the recessed channel (no overlap)
    make_box("pilot_ground_north", -4.5, 4.5, 0.65, 3.5, -0.50, 0.00, mat_ground, col)
    make_box("pilot_ground_south", -4.5, 4.5, -3.5, -0.65, -0.50, 0.00, mat_ground, col)
    make_box("pilot_ground_west", -4.5, -2.40, -0.648, 0.648, -0.50, 0.00, mat_ground, col)
    make_box("pilot_ground_east", 2.40, 4.5, -0.648, 0.648, -0.50, 0.00, mat_ground, col)

    # 3 segmented channel bays + 3 procedural covers (+4mm Z clearance, 2mm X clearance)
    bays = [
        ("01", -2.37, -0.81, -2.38, -0.804, 15, 35),
        ("02", -0.79, 0.79, -0.796, 0.796, 31, 51),
        ("03", 0.81, 2.37, 0.804, 2.38, 47, 67),
    ]
    schedule = []
    for tag, bx0, bx1, cx0, cx1, fade_start, fade_end in bays:
        make_box(f"pilot_wall_north_{tag}", bx0, bx1, 0.45, 0.646, -0.418, 0.00, mat_wall, col)
        make_box(f"pilot_wall_south_{tag}", bx0, bx1, -0.646, -0.45, -0.418, 0.00, mat_wall, col)
        make_box(f"pilot_floor_{tag}", bx0, bx1, -0.446, 0.446, -0.50, -0.42, mat_floor, col)

        cov_mat, vis_sock = make_single_surface_cover_mat(f"pilot_cover_mat_{tag}")
        cov = make_box(f"pilot_cover_{tag}", cx0, cx1, -0.66, 0.66, 0.004, 0.084, cov_mat, col)
        cov.visible_shadow = False
        bev = cov.modifiers.new(name="Bevel", type="BEVEL")
        bev.width = 0.006
        bev.segments = 2
        key_scalar_linear(cov_mat.node_tree, vis_sock, [(1, 1.0), (fade_start, 1.0), (fade_end, 0.0), (N_FRAMES, 0.0)])
        schedule.append({"object": cov.name, "fade": [fade_start, fade_end], "mode": "in_place_single_surface_linear_fade"})

    # Restrained camera drift across 96 frames
    cam_data = bpy.data.cameras.new("pilot_camera")
    cam_data.clip_start = 0.1
    cam_data.clip_end = 100.0
    cam = bpy.data.objects.new("pilot_camera", cam_data)
    col.objects.link(cam)
    scene.camera = cam

    target = Vector((0.0, 0.0, -0.16))
    for frame, loc, lens in [
        (1, Vector((-2.15, -3.55, 2.85)), 34.0),
        (N_FRAMES, Vector((-1.65, -3.20, 2.65)), 36.0),
    ]:
        cam.location = loc
        cam.rotation_euler = (target - loc).to_track_quat("-Z", "Y").to_euler()
        cam.data.lens = lens
        cam.keyframe_insert("location", frame=frame)
        cam.keyframe_insert("rotation_euler", frame=frame)
        cam.data.keyframe_insert("lens", frame=frame)

    set_bezier_ease(cam.animation_data)
    set_bezier_ease(cam.data.animation_data)

    optix = configure_render(scene)
    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT_BLEND))
    blend_sha = sha256_file(OUT_BLEND)
    print(json.dumps({
        "mode": "save_only",
        "blend": str(OUT_BLEND),
        "blend_sha256": blend_sha,
        "optix_devices": optix,
        "schedule": schedule,
    }, indent=2))


def render_from_saved_blend(full_mode: bool):
    assert OUT_BLEND.is_file(), f"Run --save-only first; missing .blend: {OUT_BLEND}"
    blend_sha_before = sha256_file(OUT_BLEND)
    out_dir = OUT_ROOT / ("frames" if full_mode else "frames_preview")
    metrics_path = OUT_ROOT / ("render_metrics.json" if full_mode else "preview_metrics.json")
    assert not out_dir.exists(), f"Refusing overwrite of existing output dir: {out_dir}"
    assert not metrics_path.exists(), f"Refusing overwrite of existing metrics file: {metrics_path}"

    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=False)

    bpy.ops.wm.open_mainfile(filepath=str(OUT_BLEND))
    bpy.context.preferences.filepaths.use_auto_save_temporary_files = False
    bpy.context.preferences.filepaths.temporary_directory = str(OUT_ROOT)

    scene = bpy.context.scene
    optix = configure_render(scene)

    # Confirm zero external image textures exist in procedural pilot scene
    for mat in bpy.data.materials:
        if mat.node_tree:
            img_nodes = [n for n in mat.node_tree.nodes if n.type == "TEX_IMAGE"]
            assert not img_nodes, f"External TEX_IMAGE prohibited in procedural DIR-03A scene: {mat.name}"

    if full_mode:
        frames = list(range(1, N_FRAMES + 1))
    else:
        frames = sorted(set([1] + list(range(14, 41)) + [51, 67, 96]))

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
    blend_sha_after = sha256_file(OUT_BLEND)
    assert blend_sha_after == blend_sha_before, "Source .blend changed unexpectedly during render!"

    payload = {
        "pilot_id": "DIR-03A",
        "mode": "full" if full_mode else "preview",
        "blend": str(OUT_BLEND),
        "blend_sha256": blend_sha_after,
        "engine": scene.render.engine,
        "optix_devices": optix,
        "samples": scene.cycles.samples,
        "denoiser": scene.cycles.denoiser,
        "seed": scene.cycles.seed,
        "resolution": [scene.render.resolution_x, scene.render.resolution_y],
        "fps": scene.render.fps,
        "rendered_count": len(frames),
        "rendered_frames": frames,
        "total_seconds": total_s,
        "avg_frame_seconds": round(sum(x["seconds"] for x in timings) / len(timings), 3),
        "first_frame_sha256": sha256_file(out_dir / f"{frames[0]:04d}.png"),
        "last_frame_sha256": sha256_file(out_dir / f"{frames[-1]:04d}.png"),
        "per_frame": timings,
    }
    with metrics_path.open("x", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)

    print(json.dumps({
        "mode": payload["mode"],
        "out_dir": str(out_dir),
        "rendered_count": payload["rendered_count"],
        "total_seconds": payload["total_seconds"],
        "avg_frame_seconds": payload["avg_frame_seconds"],
        "first_frame_sha256": payload["first_frame_sha256"],
        "last_frame_sha256": payload["last_frame_sha256"],
    }, indent=2))


if SAVE_ONLY:
    build_and_save()
else:
    render_from_saved_blend(FULL)
