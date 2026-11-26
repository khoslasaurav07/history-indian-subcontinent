"""Prototype B: full 204-frame Blender render for V13 from verified v8_r2 scene.

Renders all 204 frames (0001.png-0204.png, 12.0s-20.5s @ 24fps) read-only from the
independently QA-verified v8_r2 scene:
- production/generated/blender/prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend

That verified scene packs detail_open_ground_clean_v8_r8.png across all 20 ground_*
meshes (QA-08b) and uses pure in-place single-surface linear cover fades (QA-07b).
This script explicitly corrects the minor "r6" -> "r8" documentation typo present in
the audited v8_r2 preview docstring/manifest while preserving all v8_r2 files untouched.
"""
import hashlib
import json
import time
from pathlib import Path

import bpy

R = Path("D:/history-indian-subcontinent").resolve()
SRC_BLEND = R / "production/generated/blender/prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend"
CLEAN_OPEN_PLATE = R / "production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/detail_open_ground_clean_v8_r8.png"
OUT_ROOT = R / "production/generated/validation/prototypeB_clean_cutaway_v13_20261126"
OUT_DIR = OUT_ROOT / "frames"

EXPECTED_BLEND_SHA256 = "3c5c533b915d0740c30f85ae8d96525f7ad2d3cc525b647738ea7c5340be528a"
EXPECTED_PLATE_SHA256 = "3d95e1c9ed4d265e8d195ef1a4251f73d96bdaec34d02cc6968af267c5b83ef4"
N_FRAMES = 204


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


for p in [SRC_BLEND, CLEAN_OPEN_PLATE, OUT_ROOT, OUT_DIR]:
    assert p.resolve().is_relative_to(R), f"Path escapes authorized root: {p}"

assert SRC_BLEND.is_file(), f"Missing verified source .blend: {SRC_BLEND}"
assert CLEAN_OPEN_PLATE.is_file(), f"Missing clean open plate: {CLEAN_OPEN_PLATE}"

src_blend_sha_before = sha256_file(SRC_BLEND)
assert src_blend_sha_before == EXPECTED_BLEND_SHA256, (
    f"Source .blend SHA256 mismatch: {src_blend_sha_before} != {EXPECTED_BLEND_SHA256}"
)
clean_plate_sha = sha256_file(CLEAN_OPEN_PLATE)
assert clean_plate_sha == EXPECTED_PLATE_SHA256, (
    f"Clean open plate SHA256 mismatch: {clean_plate_sha} != {EXPECTED_PLATE_SHA256}"
)

assert not OUT_DIR.exists(), f"Refusing overwrite of existing frames directory: {OUT_DIR}"
METRICS_PATH = OUT_ROOT / "render_metrics.json"
assert not METRICS_PATH.exists(), f"Refusing overwrite of existing metrics: {METRICS_PATH}"

OUT_ROOT.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=False)

bpy.ops.wm.open_mainfile(filepath=str(SRC_BLEND))
bpy.context.preferences.filepaths.use_auto_save_temporary_files = False
bpy.context.preferences.filepaths.temporary_directory = str(OUT_ROOT)

s = bpy.context.scene

# Pre-render ground material & clean open plate assertions (detail_open_ground_clean_v8_r8.png)
open_mat = bpy.data.materials.get("V4_projected_drain_interior")
assert open_mat is not None and open_mat.node_tree is not None, "Missing V4_projected_drain_interior"
open_tex_names = [
    (Path(n.image.filepath).name if n.image.filepath else "", n.image.name)
    for n in open_mat.node_tree.nodes
    if n.type == "TEX_IMAGE" and n.image is not None
]
assert any("detail_open_ground_clean_v8_r8" in (fn + "::" + nm) for fn, nm in open_tex_names), (
    f"V4_projected_drain_interior does not reference detail_open_ground_clean_v8_r8.png: {open_tex_names}"
)

ground_objs = sorted([o for o in s.objects if o.type == "MESH" and o.name.startswith("ground_")], key=lambda x: x.name)
assert len(ground_objs) == 20, f"Expected 20 ground_* meshes, found {len(ground_objs)}"
for gobj in ground_objs:
    mats = list(gobj.data.materials)
    assert len(mats) == 1 and mats[0] is not None, f"{gobj.name} unexpected material slots: {mats}"
    m = mats[0]
    tex_imgs = [
        (Path(n.image.filepath).name if n.image.filepath else "", n.image.name, n.image.packed_file is not None)
        for n in m.node_tree.nodes
        if n.type == "TEX_IMAGE" and n.image is not None
    ]
    assert tex_imgs and all(
        "detail_open_ground_clean_v8_r8" in (fn + "::" + nm)
        and "detail_covered_ai_plate" not in (fn + "::" + nm)
        and "v8_r6" not in (fn + "::" + nm)
        and packed
        for fn, nm, packed in tex_imgs
    ), f"Ground mesh {gobj.name} has invalid image references: {tex_imgs}"

# Pre-render cover single-surface shader & shadow assertions
for ci in range(6):
    cov = s.objects.get(f"V7_explanatory_cover_0{ci}")
    assert cov is not None, f"Missing cover V7_explanatory_cover_0{ci}"
    assert cov.visible_shadow is False, f"{cov.name} visible_shadow should be False"
    nt = cov.data.materials[0].node_tree
    assert any(n.name == "V5_visibility" and n.type == "VALUE" for n in nt.nodes), f"{cov.name} missing V5_visibility"
    assert any(n.type == "NEW_GEOMETRY" for n in nt.nodes), f"{cov.name} missing ShaderNodeNewGeometry backface culling"

# Ensure Cycles OptiX GPU & locked render parameters match verified v8_r2 configuration
s.render.engine = "CYCLES"
s.cycles.device = "GPU"
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "OPTIX"
prefs.get_devices()
optix_devices = []
for d in prefs.devices:
    d.use = (d.type == "OPTIX")
    if d.use:
        optix_devices.append(d.name)
assert optix_devices, "No OptiX GPU devices enabled"

assert s.frame_start == 1 and s.frame_end == N_FRAMES, f"Unexpected frame range: {s.frame_start}..{s.frame_end}"
assert s.render.fps == 24, f"Unexpected fps: {s.render.fps}"
assert s.render.resolution_x == 1280 and s.render.resolution_y == 720 and s.render.resolution_percentage == 100
assert s.render.image_settings.file_format == "PNG" and s.render.image_settings.color_mode == "RGB"
assert s.cycles.samples == 24
assert s.cycles.use_denoising is True and s.cycles.denoiser == "OPENIMAGEDENOISE"
assert s.cycles.use_animated_seed is False and s.cycles.seed == 251126
assert s.cycles.transparent_max_bounces == 16

timings = []
t0 = time.perf_counter()
for f in range(1, N_FRAMES + 1):
    s.frame_set(f)
    out_png = OUT_DIR / f"{f:04d}.png"
    assert not out_png.exists(), f"Refusing overwrite: {out_png}"
    s.render.filepath = str(out_png)
    ta = time.perf_counter()
    bpy.ops.render.render(write_still=True)
    timings.append({"frame": f, "seconds": round(time.perf_counter() - ta, 3)})

total_s = round(time.perf_counter() - t0, 2)

src_blend_sha_after = sha256_file(SRC_BLEND)
assert src_blend_sha_after == src_blend_sha_before, "Source .blend was modified unexpectedly!"

rendered_pngs = sorted(OUT_DIR.glob("*.png"))
assert len(rendered_pngs) == N_FRAMES, f"Expected {N_FRAMES} PNGs, found {len(rendered_pngs)}"

metrics = {
    "candidate": "Prototype B Clean Cutaway V13 Full Render (204 frames from verified v8_r2)",
    "source_blend": str(SRC_BLEND),
    "source_blend_sha256": src_blend_sha_after,
    "source_blend_unchanged": True,
    "clean_open_plate_verified": str(CLEAN_OPEN_PLATE),
    "clean_open_plate_sha256": clean_plate_sha,
    "documentation_correction": "Corrects minor r6->r8 text typo in audited v8_r2 docstring/manifest_r2.json; verified scene packs detail_open_ground_clean_v8_r8.png.",
    "ground_mesh_count": len(ground_objs),
    "engine": s.render.engine,
    "optix_devices": optix_devices,
    "samples": s.cycles.samples,
    "denoiser": s.cycles.denoiser,
    "fixed_seed": s.cycles.seed,
    "transparent_max_bounces": s.cycles.transparent_max_bounces,
    "resolution": [s.render.resolution_x, s.render.resolution_y],
    "fps": s.render.fps,
    "rendered_count": len(rendered_pngs),
    "first_0001_sha256": sha256_file(OUT_DIR / "0001.png"),
    "last_0204_sha256": sha256_file(OUT_DIR / "0204.png"),
    "total_seconds": total_s,
    "avg_frame_seconds": round(sum(x["seconds"] for x in timings) / len(timings), 3),
    "per_frame": timings,
}

with METRICS_PATH.open("x", encoding="utf-8") as fh:
    json.dump(metrics, fh, indent=2)

print(json.dumps({
    "out_dir": str(OUT_DIR),
    "rendered_count": metrics["rendered_count"],
    "total_seconds": metrics["total_seconds"],
    "avg_frame_seconds": metrics["avg_frame_seconds"],
    "first_0001_sha256": metrics["first_0001_sha256"],
    "last_0204_sha256": metrics["last_0204_sha256"],
}, indent=2))
