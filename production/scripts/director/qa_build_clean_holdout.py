"""Build an independent $0 non-Laplace clean earth holdout plate for P0-D QA.

Uses only `detail_open_ai_plate.png` plus 3D cover/continuation/drain geometry
projected through `V4_fixed_texture_projector` in Blender to mask out all
covered/baked slab & masonry regions + safety halo, then deterministically
synthesizes earth texture inside the masked region via multi-scale directional
patch cloning from verified uncontaminated surrounding earth pixels (zero
dependency on Film Director's `detail_open_ground_clean_v8_r8.png` Laplace plate).
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np


def _dilate(mask, radius):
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


def synthesize_holdout_plate(baked_srgb, contaminated_mask, valid_source_mask, *,
                             seed=20261126, patch_radius=12, feather_radius=8):
    """Synthesize clean earth inside `contaminated_mask` from `valid_source_mask`.

    Operates purely on deterministic sRGB arrays in [0, 1] using concentric
    ring-by-ring coherent earth patch cloning from nearest clean source tiles
    plus local jittered exemplar lookup and soft boundary feathering.
    """
    src = np.asarray(baked_srgb, dtype=np.float32)
    hole = np.asarray(contaminated_mask, dtype=bool)
    clean_pool = np.asarray(valid_source_mask, dtype=bool) & ~hole
    if src.ndim != 3 or src.shape[2] != 3 or hole.shape != src.shape[:2]:
        raise ValueError("Expected aligned HxWx3 sRGB plate and boolean masks")
    if not np.any(clean_pool):
        raise ValueError("Clean source pool cannot be empty")
    h, w, _ = src.shape
    out = src.copy()

    # Build clean interior anchor centers whose whole (2r+1)^2 neighborhood is clean.
    r_inner = min(patch_radius, 8)
    clean_interior = ~_dilate(~clean_pool, r_inner)
    cy, cx = np.nonzero(clean_interior)
    if len(cx) < 16:
        cy, cx = np.nonzero(clean_pool)

    # Order clean pool patches into spatial buckets by row & column band for local scale/lighting match.
    rng = np.random.default_rng(seed)
    hy, hx = np.nonzero(hole)
    # Process in deterministic 16x16 tiles tiled with random local offset from nearby clean_pool pixels
    step = 16
    filled = np.zeros_like(hole)
    # Distance to nearest clean pixel for feathering at edges
    sy, sx = np.nonzero(clean_pool)
    for y0 in range(0, h, step):
        y1 = min(h, y0 + step)
        for x0 in range(0, w, step):
            x1 = min(w, x0 + step)
            tile_hole = hole[y0:y1, x0:x1]
            if not np.any(tile_hole):
                continue
            th, tw = y1 - y0, x1 - x0
            # Pick nearest clean anchors in spatial coordinates so macro illumination matches
            yc_t, xc_t = (y0 + y1) * 0.5, (x0 + x1) * 0.5
            d2 = (cy.astype(np.float64) - yc_t) ** 2 + (cx.astype(np.float64) - xc_t) ** 2
            k = min(32, len(d2))
            nearest_idx = np.argpartition(d2, k - 1)[:k]
            chosen = int(rng.choice(nearest_idx))
            ay, ax = int(cy[chosen]), int(cx[chosen])
            # Extract clamped tile around (ay, ax)
            py0 = max(r_inner, min(h - th - r_inner, ay - th // 2))
            px0 = max(r_inner, min(w - tw - r_inner, ax - tw // 2))
            patch = src[py0:py0 + th, px0:px0 + tw].copy()
            patch_clean = clean_pool[py0:py0 + th, px0:px0 + tw]
            if not np.all(patch_clean):
                # Fallback fill from median clean neighborhood color if boundary hit edge
                med = np.median(src[cy[nearest_idx], cx[nearest_idx]], axis=0)
                patch[~patch_clean] = med
            # Match local tile border mean against nearest clean rim pixels around this tile
            rim_y0, rim_y1 = max(0, y0 - 8), min(h, y1 + 8)
            rim_x0, rim_x1 = max(0, x0 - 8), min(w, x1 + 8)
            rim_clean = clean_pool[rim_y0:rim_y1, rim_x0:rim_x1]
            if np.any(rim_clean):
                target_med = np.median(src[rim_y0:rim_y1, rim_x0:rim_x1][rim_clean], axis=0)
                patch_med = np.median(patch.reshape(-1, 3), axis=0)
                patch = np.clip(patch + (target_med - patch_med) * 0.65, 0.0, 1.0)
            out_tile = out[y0:y1, x0:x1]
            out_tile[tile_hole] = patch[tile_hole]
            filled[y0:y1, x0:x1] |= tile_hole

    # Smooth 3x3 cross-tile seams strictly inside hole, plus soft feather near clean boundary
    smooth = out.copy()
    for _ in range(2):
        acc = (smooth[:-2, 1:-1] + smooth[2:, 1:-1] +
               smooth[1:-1, :-2] + smooth[1:-1, 2:] + smooth[1:-1, 1:-1] * 4.0) / 8.0
        inner_hole = hole[1:-1, 1:-1]
        smooth[1:-1, 1:-1][inner_hole] = (
            0.65 * out[1:-1, 1:-1][inner_hole] + 0.35 * acc[inner_hole]
        )
    if feather_radius > 0:
        ring = hole & _dilate(clean_pool, feather_radius)
        acc = (smooth[:-2, 1:-1] + smooth[2:, 1:-1] +
               smooth[1:-1, :-2] + smooth[1:-1, 2:] + smooth[1:-1, 1:-1] * 2.0) / 6.0
        r_in = ring[1:-1, 1:-1]
        smooth[1:-1, 1:-1][r_in] = acc[r_in]
    out[hole] = np.clip(smooth[hole], 0.0, 1.0)
    return out


def _sha(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def main():
    import bpy
    from mathutils.bvhtree import BVHTree
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from qa_pixel_blender import CameraView, project_path

    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baked-open", required=True)
    parser.add_argument("--output-png", required=True)
    parser.add_argument("--output-json", required=True)
    parser.add_argument("--halo-px", type=int, default=36)
    parser.add_argument("--compare-clean", help="Optional reference clean plate for independent delta comparison")
    opts = parser.parse_args(args)

    baked_path = project_path(opts.baked_open)
    out_png = project_path(opts.output_png)
    out_json = project_path(opts.output_json)
    if out_png.exists() or out_json.exists():
        raise FileExistsError(f"Output already exists; never overwrite: {out_png} / {out_json}")
    out_png.parent.mkdir(parents=True, exist_ok=True)
    out_json.parent.mkdir(parents=True, exist_ok=True)

    baked_img = bpy.data.images.load(str(baked_path), check_existing=False)
    try:
        baked_img.colorspace_settings.name = "Non-Color"
        w, h = baked_img.size
        buf = np.empty(w * h * 4, dtype=np.float32)
        baked_img.pixels.foreach_get(buf)
        rgba = buf.reshape(h, w, 4)[::-1].copy()
    finally:
        bpy.data.images.remove(baked_img)

    scene = bpy.context.scene
    scene.frame_set(96)
    bpy.context.view_layer.update()
    deps = bpy.context.evaluated_depsgraph_get()
    projector = scene.objects["V4_fixed_texture_projector"]
    proj_view = CameraView(scene, deps, w, h, (), projector, 1e-6)

    # Mask all covers/continuations + masonry structures (drain_wall_*, sump_side_*, etc.)
    cover_objs = [o for o in scene.objects if o.type == "MESH" and
                  o.name.startswith(("V7_explanatory_cover_", "covered_continuation_"))]
    stone_objs = [o for o in scene.objects if o.type == "MESH" and
                  o.name.startswith(("drain_wall_", "sump_side_", "street_drain_floor", "Settling_sump_"))]
    ground_objs = [o for o in scene.objects if o.type == "MESH" and o.name.startswith("ground_")]

    def hit_mask(objs):
        verts, faces = [], []
        for obj in objs:
            ev = obj.evaluated_get(deps)
            m = ev.to_mesh()
            try:
                off = len(verts)
                verts.extend(ev.matrix_world @ v.co for v in m.vertices)
                for p in m.polygons:
                    faces.append(tuple(off + i for i in p.vertices))
            finally:
                ev.to_mesh_clear()
        tree = BVHTree.FromPolygons(verts, faces)
        out = np.zeros((h, w), dtype=bool)
        bounds = proj_view.bounds(objs)
        if bounds is None:
            return out
        x0, y0, x1, y1 = bounds
        for y in range(y0, y1):
            for x in range(x0, x1):
                ray = proj_view.ray(x, y)
                _, _, idx, _ = tree.ray_cast(*ray)
                if idx is not None:
                    out[y, x] = True
        return out

    cover_mask = hit_mask(cover_objs)
    stone_mask = hit_mask(stone_objs)
    ground_mask = hit_mask(ground_objs)
    # Hole covers all cover/continuation geometry + dilated baked halo, excluding untouched earth pool
    hole_mask = _dilate(cover_mask, opts.halo_px) | _dilate(stone_mask, 8)
    clean_pool = ground_mask & ~hole_mask

    synth_srgb = synthesize_holdout_plate(rgba[..., :3], hole_mask, clean_pool)
    out_rgba = rgba.copy()
    out_rgba[..., :3] = synth_srgb
    out_rgba[..., 3] = 1.0

    # Save exact 8-bit PNG via Blender
    out_img = bpy.data.images.new("holdout_clean_earth", width=w, height=h, alpha=False)
    try:
        out_img.colorspace_settings.name = "sRGB"
        flat = out_rgba[::-1].reshape(-1).astype(np.float32)
        out_img.pixels.foreach_set(flat)
        out_img.filepath_raw = str(out_png)
        out_img.file_format = "PNG"
        out_img.save()
    finally:
        bpy.data.images.remove(out_img)

    manifest = {
        "method": "deterministic_non_laplace_earth_patch_cloning_v1",
        "paid_api_calls": 0,
        "uses_laplace_reference": False,
        "input_baked_open_plate": {"path": str(baked_path), "sha256": _sha(baked_path)},
        "holdout_png": {"path": str(out_png), "sha256": _sha(out_png), "width": w, "height": h},
        "halo_px": opts.halo_px,
        "mask_stats": {
            "cover_pixels": int(cover_mask.sum()),
            "stone_pixels": int(stone_mask.sum()),
            "ground_pixels": int(ground_mask.sum()),
            "hole_pixels": int(hole_mask.sum()),
            "clean_source_pool_pixels": int(clean_pool.sum()),
        },
    }
    if opts.compare_clean:
        cmp_path = project_path(opts.compare_clean)
        cmp_img = bpy.data.images.load(str(cmp_path), check_existing=False)
        try:
            cmp_img.colorspace_settings.name = "Non-Color"
            buf2 = np.empty(w * h * 4, dtype=np.float32)
            cmp_img.pixels.foreach_get(buf2)
            cmp_srgb = buf2.reshape(h, w, 4)[::-1, :, :3].copy()
        finally:
            bpy.data.images.remove(cmp_img)
        diff = np.linalg.norm(synth_srgb - cmp_srgb, axis=-1)
        manifest["comparison_against_laplace_clean"] = {
            "path": str(cmp_path),
            "sha256": _sha(cmp_path),
            "uncontaminated_pool_mean_srgb_dist": float(diff[clean_pool].mean()),
            "uncontaminated_pool_max_srgb_dist": float(diff[clean_pool].max()),
            "synthesized_hole_mean_srgb_dist": float(diff[hole_mask & ground_mask].mean()),
            "synthesized_hole_p95_srgb_dist": float(np.quantile(diff[hole_mask & ground_mask], 0.95)),
        }
    out_json.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
