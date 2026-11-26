# QA Increment 2.4 — Bounded Pixel Validation Engineering Report

- **Date:** `2026-11-26` (local)
- **Branch:** `qa/increment-2-4-pixel-validation` (branched cleanly from `d47bca70`; canonical `main` `4977205ca33ae5d6ed0c4134f5fde931ec4f34a6` untouched; zero production modifications, zero merges to `main`, `$0.00` paid API spend)
- **Evidence Index:** [QA-INCREMENT-2-4-PIXEL-EVIDENCE-2026-11-26.json](QA-INCREMENT-2-4-PIXEL-EVIDENCE-2026-11-26.json)
- **Scope Note:** `qa_reveal.py`, `qa_scene.py`, and `qa_audio_periodicity.py` were not modified, so completed V11/Increment 2.2 regressions were not repeated. This report is submitted to **QA Head** for independent acceptance review and does not block Prototype B completion.

---

## Executive Summary of Validated Capabilities vs Remaining Limitations

| Area | Validated Capability | Remaining Limitation |
|---|---|---|
| **V13 P0-C (All 6 Covers)** | **148/148 cover-frame observations** across `V7_explanatory_cover_00..05` (`13` surfaces, `7` pairs) pass `NO_CANDIDATES_IN_SAMPLES` (`coverage_complete: true`, exit `0`, `0` findings) under [PROTOTYPE-B-PIXEL-REVEAL-V2.json](../../director/benchmarks/PROTOTYPE-B-PIXEL-REVEAL-V2.json). | `cover_05` `floor` (`Settling_sump_deeper_floor`) is geometrically occluded on `f71–84` (`0–15 px < 24`) and requires persistent interior anchor selection on `f85` (`24 px`) to avoid late rim drop-off on `f92–94`. |
| **Visibility-Aware Contracts** | Explicit `open_visible` domain (`P0-C`) and `required_visible_from` + `overhang_halo` (`P0-D`) eliminate false coverage incompleteness (`incomplete_sampled_frames: []` on both V12 & V13) while **failing closed** (`exit 2` / `PARTIAL_COVERAGE_INCONCLUSIVE`) when frames or required visibility floors are missing. | Does not auto-discover visibility schedules for arbitrary new camera paths; scene geometry contracts must declare frame windows explicitly. |
| **P0-D Parallax & Baked Overhang (Capped at 2 Attempts)** | Attempt 1 (`BAKED_COVER_BOUNDARY_OVERHANG` within `32px` Voronoi halo) + Attempt 2 (`slab_3d_parallax_envelope_px`) dropped V12 `UNEXPECTED_TEXTURE_DEVIATION` to `0 px` on `ground_0_0/0_3/0_4/1_0/1_4/2_4` (and `12/0/0 px` on `ground_3_0`), proving `0.21–0.76 px` 3D slab parallax vs `3–35 px` baked AI-plate overhang. | Deferred after the 2-attempt cap: `ground_3_0 f96` retains `12 px` beyond the `32px` halo radius, and pixels within `0.21–0.76 px` cannot cleanly separate sub-pixel 3D height parallax from baked edge paint by geometry alone. |
| **Independent Clean Texture Holdout** | Synthesized a `$0` deterministic non-Laplace clean earth holdout plate ([qa_build_clean_holdout.py](../../production/scripts/director/qa_build_clean_holdout.py)) that preserves **4.0–5.4x** `RESIDUAL_COVER_PROJECTION` separation (`20,465–21,503 px` on V12 vs `3,879–5,202 px` on V13) and `499 vs 0 px` `DELAYED_MATERIAL_TRANSITION`. | **Widespread false positives on V13 (`10.72–12.97%` of ground pixels; `candidate_count = 326`)**: non-Laplace patch cloning over the `400,585 px` hole (`halo_px = 36`) creates local earth albedo jumps exceeding the frozen `0.06` linear-RGB pixel threshold. Unsuitable as a standalone automated pass/fail gate without an independent artist-clean plate. |
| **Unit Tests** | **33/33** synthetic & pipeline tests pass (`0.184s`), including 4 new fail-safe visibility, expected-occluded, overhang/parallax split, and holdout tests. | Synthetic controls validate detector logic, not scene lighting calibration. |

---

## Detailed Findings & Empirical Metrics

### 1. Full 6-Cover V13 P0-C & V12 Control Validation
Using `prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend` (`3c5c533b...`) and canonical V13 native PNGs (`production/generated/validation/prototypeB_clean_cutaway_v13_20261126/frames/`, `0096`: `e5d06f7d...`, `0152`: `8ca8ace7...`, `0204`: `f9ec2418...`):
- **`reveal_v13_all6_v3` (Exit `0`, `coverage_complete: true`, `135.65s`, `296` hash-reused PNGs):**
  - `V7_explanatory_cover_00` (`f17..44`, `28/28`): `brick`, `floor` (`open_visible`, `min_visible_fraction=0.20`), and `brick/floor` pair all `NO_CANDIDATES_IN_SAMPLES` (`0` findings).
  - `V7_explanatory_cover_01` (`f31..54`, `24/24`): `brick`, `floor` (`open_visible`, `min_visible_fraction=0.20`), and pair all `NO_CANDIDATES_IN_SAMPLES`.
  - `V7_explanatory_cover_02` (`f41..64`, `24/24`): `brick`, `floor` (`open_visible`, `min_visible_fraction=0.25`), and pair all `NO_CANDIDATES_IN_SAMPLES`.
  - `V7_explanatory_cover_03` (`f51..74`, `24/24`): `brick`, `floor` (`open_visible`, `min_visible_fraction=0.30`), and pair all `NO_CANDIDATES_IN_SAMPLES`.
  - `V7_explanatory_cover_04` (`f61..84`, `24/24`): `brick`, `sump_brick`, `floor`, and both pairs all `NO_CANDIDATES_IN_SAMPLES`.
  - `V7_explanatory_cover_05` (`f71..94`, `24/24`): `brick` (`24/24`) and `floor` (`14` verified `EXPECTED_GEOMETRICALLY_OCCLUDED` `f71..84` with `0–15` valid px `< 24`, plus `10` measured `f85..94` with `24–236` valid px `0.043–0.207 >= 0.03` and persistent tracked 3x3 anchor) both pass `NO_CANDIDATES_IN_SAMPLES`.
- **`reveal_v12_v2_ctrl` (Exit `2` on scoped subset, `candidate_status: CANDIDATES`, `34.64s`, `58` reused / `2` fresh renders):**
  - Under the same V2 contract, `cover_01` `floor` measures cleanly over `open_visible` (`visible_fraction = 0.270–0.273`, `support_fraction = 1.000`) while continuing to catch V12's `SPLIT_RATE_REVEAL` regressions on `cover_01` (`f37, 43, 44`: `+0.116` to `+0.251`) and `cover_04` (`f67..79`: `+0.115` to `+0.252`).

### 2. P0-D Projector-Parallax Investigation (2 Bounded Attempts)
- **Root Cause Proven:** Comparing rendered `actual`, `clean`, `baked_open_plate`, and `covered_plate` across V12 `f96, f152, f204` showed that `99.8–100.0%` of out-of-projector ground deviations (`ground_1_0` `1,962–2,613 px`, `ground_1_4` `2,723–3,024 px`, `ground_3_0` `636–1,986 px`, outer rings of `ground_1_1/1_3/3_1`) matched `baked_open_plate` or `covered_plate` extending outside the CAD cover/continuation meshes.
- **Attempt 1 (`BAKED_COVER_BOUNDARY_OVERHANG`):** Nearest-cover Voronoi halo attribution (`overhang_radius_px = 32` around 3D cover projection + camera screen silhouettes) preserves fail-safe `UNEXPECTED_TEXTURE_DEVIATION` outside the halo while attributing painted slab fringes cleanly to their nearest cover/continuation object (`candidate_count` on V12 rose from `178` to `331`; V13 remained `0/600,447+ px` = `0.00%` deviation under canonical `v8_r8`).
- **Attempt 2 (`slab_3d_parallax_envelope_px`):** Exact projector-to-native bounding-corner ray projection onto `Z = 0` ground measured true 3D height parallax across all 17 slabs as `0.21–0.76 px` (`f96`: `0.21–0.43 px`, `f204`: `0.36–0.76 px`), confirming `0–1 px` inside the 3D parallax envelope vs `~100%` (`>99.9%`) strictly beyond the 3D slab silhouette (`BAKED_COVER_BOUNDARY_OVERHANG` distances `3–35 px`). Per cap, further sub-pixel parallax modeling is deferred.
- **Visibility-Aware P0-D (`QA-INCREMENT-2-4-P0D-CONTRACT-2026-11-26.json`):** `required_visible_from: {"ground_0_1": 120}`, `visibility_exempt_from: {"ground_2_4": 152}`, and `support_domain` (`projector` vs `overhang_halo` vs `projector_or_overhang`) reduced `incomplete_sampled_frames` from `[96, 152, 204]` to `[]` on both `texture_v12_v2` (`144.05s`) and `texture_v13_v3` (`132.21s`) while preserving exit `2` (`PARTIAL_COVERAGE_INCONCLUSIVE`) because `108/111` frames (`f94..204`) remain unsampled.

### 3. Runtime & Economic Assessment (`111`-Frame P0-D vs `148`-Frame P0-C)

| Workflow Mode | Renders | Cycles OptiX GPU Time | Mask/Voronoi/Measure Time | Total Projected Time | Disk Footprint | Assessment |
|---|---:|---:|---:|---:|---:|---|
| **P0-C Sparse (`30` obs / `5` per cover)** | `60` | `~3.2 min` (`3.211s`/render) | `~15s` | **`~3.5 min`** | `~78 MB` | Fast screening; cannot rule out 1-frame jumps in gaps. |
| **P0-C Full 6 Covers (`148` obs, cold)** | `296` | `~15.8 min` | `~1.3 min` (`0.51s`/obs) | **`~17.1 min`** | `~387 MB` | **Practical** as a final regression certification gate. |
| **P0-C Full 6 Covers (`--reuse-dir` cached)** | `0` (`296` reused) | `0.0s` | `135.65s` | **`2.26 min`** | `2.8 MB` | **Highly practical** for contract/policy re-scoring. |
| **P0-D Tiered (`111` timing + `3` B1 keyframes)** | `12` (`4/frame`) | `~0.68 min` (`3.384s`/render) | `~2.3 min` (`46.9s`/frame) | **`~3.0 min`** | `~16 MB` (+masks) | **Recommended** post-reveal QA workflow (`~2.2 min` reused). |
| **P0-D Full Every Frame (`111` frames `f94..204`, cold)** | `444` | `~25.0 min` | `~86.7 min` (`46.9s`/frame) | **`~111.7 min`** | `~582 MB` (+masks) | **Not economically practical** for routine QA; `plate_timing()` already validates `111/111` packed hashes & `visibility_proxy` in `<2s`. |

---

## Tracked Deliverable Paths & Evidence Locations
- Contracts: [PROTOTYPE-B-PIXEL-REVEAL-V2.json](../../director/benchmarks/PROTOTYPE-B-PIXEL-REVEAL-V2.json), [QA-INCREMENT-2-4-P0D-CONTRACT-2026-11-26.json](QA-INCREMENT-2-4-P0D-CONTRACT-2026-11-26.json)
- Scripts & Tests: [qa_render_reference.py](../../production/scripts/director/qa_render_reference.py), [qa_pixel_reveal.py](../../production/scripts/director/qa_pixel_reveal.py), [qa_pixel_texture.py](../../production/scripts/director/qa_pixel_texture.py), [qa_build_clean_holdout.py](../../production/scripts/director/qa_build_clean_holdout.py), [test_qa_render_reference.py](../../production/scripts/director/test_qa_render_reference.py), [test_qa_pixel_texture.py](../../production/scripts/director/test_qa_pixel_texture.py)
- Local Validation Artifacts (gitignored): `production/generated/validation/qa_increment_2_4_engineering_20261126/` (`reveal_v13_all6_v3/`, `reveal_v12_v2_ctrl/`, `texture_v12_v2/`, `texture_v13_v3/`, `holdout/`, `texture_v12_holdout/`, `texture_v13_holdout/`)
