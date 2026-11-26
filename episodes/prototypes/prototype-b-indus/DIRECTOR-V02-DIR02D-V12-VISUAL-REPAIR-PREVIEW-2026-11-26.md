# Prototype B — DIR-02D Bounded Repair of Reopened V12 Visual Defects (Targeted Preview `v8_r2`)

- **Task:** `DIR-02D` (Bounded Visual Repair Preview only — **NO** full 204-frame V13 render or autonomous cinematic cycle)
- **Role:** AI Film Director (Prototype B)
- **Parent / Reconciled Git SHA:** `149cafcd4a6d123da0e2cd83f2bc32f13f48cccf` (`origin/main` synced cleanly; QA Head `qa_reveal.py` / `qa_scene.py`, `DIRECTOR-V02-DIR02E-V12-REOPENED-VISUAL-QA-2026-11-26.md`, V12/V11/V9 baselines, `PB-CINEMATIC-V9` `Changes Requested`, and `A009`/`A010` holds preserved untouched)
- **Attempt Accounting:** Attempt 1 (`v8`, `detail_open_ground_clean_v8_r5.png`) -> 1 bounded polish (`v8_r2`, `detail_open_ground_clean_v8_r8.png` removing a residual `~15 px` bottom-left corner pale smudge). Total `2` of `3` allowed method attempts used.
- **Spend:** `$0.00` cash, `0` Gemini API calls, `0` provider credits, `0` new AI generations, `0` audio edits, `0` deletions/overwrites.

---

## 1. Reconciled Root Causes & Implemented Bounded Repairs

### Repair 1 — Smooth Progressive Brick Reveal (`QA-07b`)
- **Reproduced V12 Root Causes (matched across independent Film Director forensics & parallel QA Agent report):**
  1. **Double-surface backface opacity split (`1 - v` vs `(1 - v)^2`):** `V7_explanatory_cover_00..05` were closed 6-face boxes (`Z = -0.025..+0.095`) shading both front and back faces equally (`Mix Shader(Transparent BSDF, Emission, V5_visibility)`). Drain/sump floor rays (`1,690–2,305` rays/cover) crossed **2** faces (revealing as `(1 - v)^2`, e.g. `15.2%` at `f72`), whereas top-course bricks (`drain_wall_*_4_*` `Z_max = +0.027`, `sump_side_*_7_*` `Z_max = +0.032`) interpenetrated inside the slab and crossed only **1** face (`1 - v`), revealing `2×` faster at midpoint and `4.3×–8.4×` faster at onset.
  2. **Coplanarity & bevel poke-through (`0` cover crossings):** `cover_04`/`05` (`Y = [-1.97, -0.99]`) were coplanar with `sump_side_-1.91_7_*` (`Y_min = -1.970`) and `sump_side_-1.05_7_*` (`Y_max = -0.990`), and `Soft masonry edges` beveled inward (`0.008 m`), exposing `sump_side_-1.05_7_0` before `cover_04` at **`96.3%` full visibility by `f70`** (`cover_04` still `70%` opaque) and leaking `30–48` unoccluded rays through interior `8 mm` cover X-gaps.
  3. **Bezier easing:** Default `BEZIER` keyframes delayed early transparency (`0.023` by `f64`).
- **Fixes Applied in [prototypeB_clean_cutaway_v8_r2.py](file:///d:/history-indian-subcontinent/production/scripts/blender/prototypeB_clean_cutaway_v8_r2.py):**
  - Added single-surface culling inside `reset_fade_material()` (`V5_visibility * (1.0 - Geometry.Backfacing)`) so backfaces render 100% transparent, forcing `brick_ge2_front = 0` and `floor_ge2_front = 0` across all six covers (`f1–94`).
  - Expanded `cover_04`/`05` Y vertices to `[-1.984, -0.976]` (`±14 mm` outside `sump_side_*_7_*`), reduced bevel `0.008 -> 0.004 m`, closed interior cover X-seams `8 mm -> 2 mm`, kept `cover_00` unwarped and `cover_01` `-X = -0.892` (`> chute X_max = -0.895`), locked UVs post-adjustment, and switched `V5_visibility` interpolation to `LINEAR`.

### Repair 2 — Eliminate Residual Projected Cover Textures (`QA-08b`)
- **Reproduced V12 Root Causes:**
  1. `ground_2_4` (`V4_projection_detail.008` → `detail_covered_ai_plate.png`) held `vis = 1.0` until `f114` and faded `f114–152`, leaving a pale cover border beside the open sump (`58` frames after `cover_05` ended at `f94`), while `ground_0_0..0_4`, `ground_3_3`/`3_4`, `ground_4_0..4_4` also remained on `detail_covered_ai_plate.png`.
  2. `detail_open_ai_plate.png` baked continuation limestone cover slabs onto projector space; under camera pullback (`lens 44 → 32`), `Z = 0` parallax bleed projected pale slab pixels onto `ground_1_1`, `ground_1_0`, `ground_3_1`, `ground_3_0`, `cutaway_earth_section`, and `sump_low_end.001` (`f96–204`).
- **Fixes Applied:**
  - Reassigned **all** `20` `ground_*` meshes (`ground_0_0..4_4`, including `ground_2_4`) to `V4_projected_drain_interior`.
  - Generated deterministic `$0` clean versioned open plate [detail_open_ground_clean_v8_r8.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/detail_open_ground_clean_v8_r8.png) via projector ray-masking + `5 px` morphological closing + Laplace harmonic boundary diffusion (leaving all masonry/wall/well/platform pixels untouched) and packed it into `V4_projected_drain_interior`.

### Repair 3 — Presentation Constraints, Frozen Audio & `QA-06c` Correction
- Removed `BENEATH THE SURFACE` box/text, all 4 large explanatory captions (`12.3–19.8s`), and the lower-third scrim (`y=616..676`).
- Retained required historical cutaway disclosure (`REPRESENTATIVE CUTAWAY / NOT ONE EXCAVATED SYSTEM`) as small, unobtrusive, legible text (`16px` Arial `#D8D8D8` at `y=694`) inside the `36px` bottom letterbox bar ([preview_r2_mp4_native_mid.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/preview_r2_mp4_native_mid.png)).
- Froze V12 audio verbatim (copied exact `14.5417s..16.0000s` stream slice from preserved `PrototypeB_director_sequence_v12_review.mp4`).
- Corrected `QA-06c` manifest wording (`"pure in-place single-surface linear cover fades"`, removing `"vertical lift"`) in [manifest_r2.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/manifest_r2.json).

---

## 2. Quantitative & QA Head Verification (`v8_r2` vs `V12`)

### 2.1 `cover_04` Reveal Progress (`f62–84`, Linear RGB Projection: `0 = Covered f62`, `1 = Revealed f84`)

| Frame (`V5_vis` V8) | Surface | V12 Progress | `v8_r2` Progress | Note |
|---|---|---:|---:|---|
| `f66` (`0.818`) | `floor_mid` | `0.011` | **`0.124`** | Smooth onset begins together |
| `f66` (`0.818`) | `sump_191_top` | `0.063` | **`0.127`** | Bricks track floor (`+0.003`) |
| `f66` (`0.818`) | `drain_wall_18_4_7` | `0.063` | **`0.134`** | Bricks track floor (`+0.010`) |
| `f70` (`0.636`) | `floor_mid` | `0.072` | **`0.259`** | Linear progress (was Bezier `2×` lag) |
| `f70` (`0.636`) | `sump_191_top` / `drain_wall_18_4_7` | `0.210` / `0.214` | **`0.260` / `0.262`** | Within `±0.003` of `floor_mid` |
| `f70` (`0.636`) | `sump_105_top` | `0.142` | **`0.316`** | At `f70`, V12 `sump_105_side` hit before `cover_04` (`0.963`); in `v8_r2` all `sump_105` rays hit `cover_04 F` first (`5.720 m` vs `5.797 m`) |
| `f76` (`0.364`) | `floor_mid` / `sump_191_top` / `drain_wall_18_4_7` | `0.392` / `0.565` / `0.575` | **`0.506` / `0.500` / `0.507`** | Uniform reveal (`±0.006`, V12 split `0.183` eliminated) |

*(Note: `sump_105_top` color vector in `f72–78` transiently overshoots green/blue mid-mix relative to endpoint distance `[cover->brick]` in RGB projection, whereas visual inspection of all 35 consecutive frames in [v8_r2_zoom_62_96_step.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/v8_r2_zoom_62_96_step.png) and [repair_verification_metrics_r2.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/repair_verification_metrics_r2.json) confirms cohesive, smooth shading without early pop-through.)*

### 2.2 Unmodified QA Head Checks on `v8_r2` (`PYTHONDONTWRITEBYTECODE=1`, Exit Code `0`)

| Check | Contract | Measured Result | Output JSON |
|---|---|---|---|
| `qa_reveal.py` (`opaque-bvh-v1`) | [V11-QA-REGRESSION.json](file:///d:/history-indian-subcontinent/director/benchmarks/V11-QA-REGRESSION.json) | `rc=0`, `coverage_complete: true`, `49/49` all 5 targets, `0` unresolved, `0` visibility candidates, `0` material findings | [v8_r2_qa_reveal_v11_contract.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/v8_r2_qa_reveal_v11_contract.json) |
| `qa_reveal.py` (`opaque-bvh-v1`) | [V12-QA-COVERAGE.json](file:///d:/history-indian-subcontinent/director/benchmarks/V12-QA-COVERAGE.json) | `rc=0`, `coverage_complete: true`, `61/61` (`sump_side_-1.05_7_0`), `0` unresolved, `0` candidates, `0` material findings | [v8_r2_qa_reveal_v12_coverage.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/v8_r2_qa_reveal_v12_coverage.json) |
| `qa_scene.py --inventory` | Scene inventory (`1..204`) | `rc=0` | [v8_r2_qa_scene_inventory.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/v8_r2_qa_scene_inventory.json) |
| `qa_scene.py --contract` | [v8_r2_scene_contract_v2.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/v8_r2_scene_contract_v2.json) | `rc=0`, `static_changes: 0` (`ground_2_0`, `ground_3_1`), `contact_candidates: 0` (`cover_01` vs `small_curb_-0.94_7`) | [v8_r2_qa_scene_inspection_v2.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/v8_r2_qa_scene_inspection_v2.json) |

---

## 3. Targeted Deliverables & Artifacts

- **Repaired Blender Script & Scene (`v8_r2`):**
  - Script: [prototypeB_clean_cutaway_v8_r2.py](file:///d:/history-indian-subcontinent/production/scripts/blender/prototypeB_clean_cutaway_v8_r2.py) (supersedes initial attempt [prototypeB_clean_cutaway_v8.py](file:///d:/history-indian-subcontinent/production/scripts/blender/prototypeB_clean_cutaway_v8.py))
  - Scene `.blend`: [prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend](file:///d:/history-indian-subcontinent/production/generated/blender/prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend) (`SHA256: 3c5c533b915d0740c30f85ae8d96525f7ad2d3cc525b647738ea7c5340be528a`)
  - Clean open plate: [detail_open_ground_clean_v8_r8.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/detail_open_ground_clean_v8_r8.png)
- **Targeted Low-Cost Previews & Before/After Native Frame Comparisons:**
  - `49` raw PNGs (`1, 18, 25, 31, 37, 44, 52, 58, 60, 62..96, 114, 132, 152, 188, 204`): [frames_preview_r2/](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/frames_preview_r2/)
  - Presentation & side-by-side comparison scripts: [prototypeB_v12_repair_preview_r2.py](file:///d:/history-indian-subcontinent/production/scripts/video/prototypeB_v12_repair_preview_r2.py)
  - 35-frame `f62..96` repaired preview MP4 (`1.458s` @ `24fps`, `0` decode errors, frozen V12 audio, unobtrusive `16px` disclosure): [PrototypeB_v12_repair_transition_preview_r2_f62_96.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/PrototypeB_v12_repair_transition_preview_r2_f62_96.mp4) (`SHA256: a6cfd15c2d1c179069d6b60537f1aa78224e534c96ff4dafe9135ddf82d49c97`)
  - Side-by-side V12-vs-`v8_r2` comparison MP4 (`f62..96`): [PrototypeB_v12_repair_before_after_r2_f62_96.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/PrototypeB_v12_repair_before_after_r2_f62_96.mp4) (`SHA256: 43eb648f96f280ca4dfff079c3478acd97d1589839edb838febeec8139c6f793`)
  - Key comparison contact sheet: [v12_vs_v8_r2_key_comparison.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/v12_vs_v8_r2_key_comparison.png)
  - 35-frame zoomed reveal strip (`f62–96`): [v8_r2_zoom_62_96_step.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/v8_r2_zoom_62_96_step.png)
  - Post-reveal continuation rim comparison (`f96, f152, f204`): [v12_vs_v8_r2_rim_compare.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/v12_vs_v8_r2_rim_compare.png)
  - Individual before/after PNGs (`f0001..0204`): [comparisons_r2/](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/comparisons_r2/)
  - Preserved V12 MP4 verified untouched (`SHA256: 77396ddf04017ede2904358c54cea15546f1a36908efe4985f32569e049850b2`).

---

## 4. Runtime, Limitations & Reusable Component Opportunity

- **Measured Runtimes (`2026-11-26`):**
  - Attempt 1 (`v8`, `49` Cycles OptiX frames `1280×720 × 24` samples): **`152.18s`** (`3.103s`/frame) — [render_metrics.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/render_metrics.json).
  - Attempt 2 (`v8_r2`, `49` Cycles OptiX frames): **`158.09s`** (`3.224s`/frame) — [render_metrics_r2.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/render_metrics_r2.json).
  - Verification & FFmpeg assembly (`prototypeB_v12_repair_preview_r2.py`): **`39.431s`**.
  - Provider/IDE token counts: `null` | Creator active time: `null` | Cash/credit spend: `$0.00` / `0`.
- **Remaining Limitations:**
  - **Targeted preview only:** Only `49/204` Blender frames were rendered; no full-sequence 204-frame V13 render or full 20.5s MP4 re-encode was performed pending creator/MAIN review.
  - Because `V7_explanatory_cover_00` (`f18–44`) was intentionally left unwarped with the bathing-platform chute mouth (`small_curb_*_6/7`, `Z = +0.05..+0.25`) sitting on top of the street drain inlet, the protruding chute curb bricks remain visible above `cover_00` from `f1`, matching `V5` geometry.
  - Interior vertical seams (`2 mm` X-gap) between adjacent covers (`03/04`, `04/05`) show a thin slab-edge plane (`~2–4 px` wide) while one slab fades beside its still-opaque neighbor, reading as a physical stone slab thickness edge rather than an infinitely thin sheet.
  - Existing open gates remain open: independent QA Head/Quality Supervisor verification of `v8_r2`, continuous 24fps full-sequence human playback & calibrated listening (`20.09 dB` post-hook drop, `6–20.5s` narration deferral), `C004` re-review, Flow/plate rights & provenance, and Hindi timing.
- **Reusable Production-Component Opportunity:**
  - Extract `reset_fade_material(single_surface=True, lock_uv=True)` + projector-ray Laplace continuation masking into a lightweight reusable Blender helper (`SingleSurfaceCutawayFade` + `ProjectorShadowMaskInpaint`) for future camera-projected AI plate cutaways where 3D cutaway slabs overlap recessed brickwork or parallaxed background props.
