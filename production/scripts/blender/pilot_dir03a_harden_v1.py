"""DIR-03A-HARDEN: create isolated hardened derived test scene from frozen DIR-03A .blend.

Applies strictly two bounded template-hardening corrections without modifying any
geometry, transforms, procedural shaders, keyframes, lighting, or render settings:
1. Confirms 0 VSE strips and explicitly disables unused sequencer (use_sequencer = False)
   so P0-C (qa_pixel_blender.py) registration guard accepts the scene cleanly.
2. Confirms 0 TEX_IMAGE / UVMAP shader nodes and removes unused UVMap from
   pilot_cover_01..03 so Blender Bevel evaluation does not vary raw qa_scene.py digests.

Preserves frozen source .blend (bae22faf...) and all original DIR-03A outputs untouched.
"""
import hashlib
import json
from pathlib import Path

import bpy

R = Path("D:/history-indian-subcontinent").resolve()
SRC_BLEND = R / "production/generated/blender/pilot_dir03a_cutaway_v1_20261126.blend"
DERIVED_BLEND = R / "production/generated/blender/pilot_dir03a_cutaway_v1_hardened_20261126.blend"
OUT_ROOT = R / "production/generated/validation/pilot_dir03a_hardening_20261126"
AUDIT_PATH = OUT_ROOT / "equivalence_audit.json"

EXPECTED_SRC_SHA256 = "bae22faf3210065278abd527d19ab5232e51dca324f1c47b23f6f7815c710f36"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


for p in [SRC_BLEND, DERIVED_BLEND, OUT_ROOT, AUDIT_PATH]:
    assert p.resolve().is_relative_to(R), f"Path escapes authorized root: {p}"

assert SRC_BLEND.is_file(), f"Missing frozen DIR-03A .blend: {SRC_BLEND}"
assert not DERIVED_BLEND.exists(), f"Refusing overwrite of existing derived .blend: {DERIVED_BLEND}"
assert not AUDIT_PATH.exists(), f"Refusing overwrite of existing audit: {AUDIT_PATH}"

src_sha_before = sha256_file(SRC_BLEND)
assert src_sha_before == EXPECTED_SRC_SHA256, f"Source .blend SHA256 mismatch: {src_sha_before}"

OUT_ROOT.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(SRC_BLEND))
bpy.context.preferences.filepaths.use_auto_save_temporary_files = False
bpy.context.preferences.filepaths.temporary_directory = str(OUT_ROOT)


def eval_snapshot(scene):
    bpy.context.view_layer.update()
    deps = bpy.context.evaluated_depsgraph_get()
    objs = {}
    for obj in sorted(scene.objects, key=lambda o: o.name):
        entry = {
            "type": obj.type,
            "matrix": [[round(float(x), 7) for x in row] for row in obj.matrix_world],
            "hide_render": bool(obj.hide_render),
            "visible_camera": bool(getattr(obj, "visible_camera", True)),
            "visible_shadow": bool(getattr(obj, "visible_shadow", True)),
            "materials": [s.material.name if s.material else None for s in obj.material_slots],
        }
        if obj.type == "MESH":
            ev = obj.evaluated_get(deps)
            mesh = ev.to_mesh()
            try:
                g = hashlib.sha256(b"".join(f"{v.co.x:.6f},{v.co.y:.6f},{v.co.z:.6f};".encode() for v in mesh.vertices)).hexdigest()
                t = hashlib.sha256(b"".join(f"{tuple(p.vertices)};".encode() for p in mesh.polygons)).hexdigest()
                fm = hashlib.sha256(b"".join(f"{p.material_index};".encode() for p in mesh.polygons)).hexdigest()
                entry["mesh"] = {
                    "vertices": len(mesh.vertices),
                    "faces": len(mesh.polygons),
                    "geometry_sha256": g,
                    "topology_sha256": t,
                    "face_materials_sha256": fm,
                }
            finally:
                ev.to_mesh_clear()
        objs[obj.name] = entry

    vis_curves = {}
    mat_sigs = {}
    for mat in sorted(bpy.data.materials, key=lambda m: m.name):
        nodes_sig = []
        if mat.node_tree:
            for n in sorted(mat.node_tree.nodes, key=lambda x: x.name):
                nodes_sig.append((n.name, n.type))
            vis_node = mat.node_tree.nodes.get("V5_visibility")
            if vis_node:
                vals = []
                for f in (1, 15, 25, 31, 35, 47, 51, 57, 67, 96):
                    scene.frame_set(f)
                    vals.append((f, round(float(vis_node.outputs[0].default_value), 7)))
                vis_curves[mat.name] = vals
        mat_sigs[mat.name] = nodes_sig

    cam_curve = []
    cam = scene.camera
    for f in (1, 25, 48, 72, 96):
        scene.frame_set(f)
        cam_curve.append((
            f,
            [round(float(x), 7) for x in cam.location],
            [round(float(x), 7) for x in cam.rotation_euler],
            round(float(cam.data.lens), 7),
        ))
    scene.frame_set(1)

    render_sig = {
        "engine": scene.render.engine,
        "resolution": [scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage],
        "fps": scene.render.fps,
        "frame_start": scene.frame_start,
        "frame_end": scene.frame_end,
        "samples": scene.cycles.samples,
        "denoiser": scene.cycles.denoiser,
        "seed": scene.cycles.seed,
        "max_bounces": scene.cycles.max_bounces,
        "transparent_max_bounces": scene.cycles.transparent_max_bounces,
        "display_device": scene.display_settings.display_device,
        "view_transform": scene.view_settings.view_transform,
    }
    return {
        "objects": objs,
        "materials": mat_sigs,
        "vis_curves": vis_curves,
        "cam_curve": cam_curve,
        "render": render_sig,
    }


scene = bpy.context.scene
se = scene.sequence_editor
vse_strips = []
if se is not None:
    vse_strips = list(getattr(se, "strips_all", getattr(se, "sequences_all", [])))
assert len(vse_strips) == 0, f"Unexpected VSE strips in DIR-03A scene: {vse_strips}"

tex_nodes = [
    (m.name, n.name)
    for m in bpy.data.materials
    if m.node_tree
    for n in m.node_tree.nodes
    if n.type in ("TEX_IMAGE", "UVMAP")
]
assert not tex_nodes, f"Scene references TEX_IMAGE or UVMAP shader nodes: {tex_nodes}"
assert len(bpy.data.images) == 0 and len(bpy.data.libraries) == 0

pre = eval_snapshot(scene)
seq_before = bool(scene.render.use_sequencer)

# Apply strictly the two authorized hardening fixes
scene.render.use_sequencer = False
removed_uvs = {}
for cname in ("pilot_cover_01", "pilot_cover_02", "pilot_cover_03"):
    cov = scene.objects[cname]
    layers = [ul.name for ul in cov.data.uv_layers]
    for ul_name in layers:
        cov.data.uv_layers.remove(cov.data.uv_layers[ul_name])
    cov.data.update()
    removed_uvs[cname] = layers

post = eval_snapshot(scene)
seq_after = bool(scene.render.use_sequencer)

assert pre == post, "Equivalence check failed: unexpected difference in objects, shaders, animation, or render settings!"
assert seq_before is True and seq_after is False

bpy.ops.wm.save_as_mainfile(filepath=str(DERIVED_BLEND))
src_sha_after = sha256_file(SRC_BLEND)
assert src_sha_after == src_sha_before, "Frozen source .blend mutated unexpectedly!"

derived_sha = sha256_file(DERIVED_BLEND)
audit = {
    "pilot_id": "DIR-03A-HARDEN",
    "source_blend": str(SRC_BLEND),
    "source_blend_sha256": src_sha_after,
    "derived_blend": str(DERIVED_BLEND),
    "derived_blend_sha256": derived_sha,
    "script_sha256": sha256_file(Path(__file__).resolve()),
    "changes_applied": {
        "render.use_sequencer": {"before": seq_before, "after": seq_after, "vse_strip_count": len(vse_strips)},
        "unused_cover_uv_layers_removed": removed_uvs,
    },
    "equivalence_verified": {
        "objects_geometry_topology_matrices_materials_identical": True,
        "visibility_fcurves_identical": True,
        "camera_fcurves_identical": True,
        "render_settings_identical": True,
        "tex_image_and_uvmap_nodes": 0,
        "external_images_and_libraries": 0,
    },
}

with AUDIT_PATH.open("x", encoding="utf-8") as fh:
    json.dump(audit, fh, indent=2)

print(json.dumps({
    "source_blend_sha256": src_sha_after,
    "derived_blend": str(DERIVED_BLEND),
    "derived_blend_sha256": derived_sha,
    "use_sequencer": [seq_before, seq_after],
    "removed_uvs": removed_uvs,
    "equivalence_identical": True,
}, indent=2))
