# Prototype B — DIR-02E Reopened V12 Visual Defect Investigation (2026-11-26)

- **Task:** `DIR-02E` (Reopened Visual Defect Investigation following creator human review of V12)
- **Role:** Independent Quality Supervisor (`Quality Supervisor` only — zero production repairs, zero full candidate renders, zero QA-library edits, zero threshold changes, zero paid Gemini calls, zero audio investigation)
- **Parent Git SHA:** `df4e50b09e1f241b9e656ae3ffe905b32a958323` (`origin/main` reconciled; QA Head branch `origin/qa/increment-2-2` preserved untouched)
- **Evidence Directory:** [prototypeB_dir02e_v12_reopened_qa_20261126](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_reopened_qa_20261126)
- **Limitation (Creator Screenshot):** No attached creator screenshot was present in this chat session; investigation relied exclusively on native raw Blender PNGs, the preserved V12 `.blend` and MP4, reference AI plates, and read-only in-memory Blender Cycles diagnostic renders (never saving into preserved scenes).
- **Governance Status:** Supersedes earlier provisional visual closure of `QA-07` and `QA-08` in [DIRECTOR-V02-DIR02E-V12-QA-REPORT-2026-11-26.md](file:///d:/history-indian-subcontinent/episodes/prototypes/prototype-b-indus/DIRECTOR-V02-DIR02E-V12-QA-REPORT-2026-11-26.md). Preserves V12, V11, V9, `PB-CINEMATIC-V9` (`Changes Requested`), `A009`/`A010` holds, and all creator review records untouched.

---

## 1. Preserved Source Hashes & Creator Review Summary

| Artifact | Path | Verified SHA256 |
|---|---|---|
| V12 `.blend` | [prototypeB_clean_cutaway_v7_detail_v5_20261126.blend](file:///d:/history-indian-subcontinent/production/generated/blender/prototypeB_clean_cutaway_v7_detail_v5_20261126.blend) | `36dfe236e498bd2d900aa2944c802dadffa1c6f6b4eaab178ea85fe111baf933` |
| V12 MP4 | [PrototypeB_director_sequence_v12_review.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v12_20261126/PrototypeB_director_sequence_v12_review.mp4) | `77396ddf04017ede2904358c54cea15546f1a36908efe4985f32569e049850b2` |
| Covered AI Plate | [detail_covered_ai_plate.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_lived_in_v5_20261107/assets/detail_covered_ai_plate.png) | `dd54472dcb1d4360ad39569269e012e6084d3f338b91bee912cfcd6e026c9937` |
| Open AI Plate | [detail_open_ai_plate.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_lived_in_v5_20261107/assets/detail_open_ai_plate.png) | `59ee79fcb57103e4184a02c3363eae18cac84bf2ef3558fbe1e99f16d949704c` |
| Raw `0001.png` / `0204.png` | [frames/](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_clean_cutaway_v7_20261126/frames/) | `505998e2cb4a2cf5516d9ff514bb6aa16a4dfd0d05a5694c6475971f81f10216` / `94a0e26fc2fb747387f12e8552e0588198437560cb390ec9dd4967ae3e29654c` |

**Creator Human Review Baseline Recorded:** Slab fades/explanatory technique acceptable for prototype; audio volume/ambience acceptable (`0` audio investigation here); explanatory captions obstruct drainage structure and should be removed; illustration disclosures should be smaller, unobtrusive, and readable; overall prototype engagement **`6/10`**; **rejected provisional closure of `QA-07` and `QA-08`** (bricks appear too early/abruptly when cover starts fading, and cover projections remain on the ground after covers disappear).

---

## 2. Task A — Reopened `QA-07b`: Premature / Split-Rate Brick Appearance During Cover Fades

- **Defect ID:** `QA-07b` (Reopened `QA-07` — Early/non-progressive brick appearance relative to drain interior & cover fade)
- **Affected Objects:**
  - Covers: `V7_explanatory_cover_00` (`f18–44`, `12.708s–13.792s`), `cover_01` (`f32–54`, `13.292s–14.208s`), `cover_02` (`f42–64`, `13.708s–14.625s`), `cover_03` (`f52–74`, `14.125s–15.042s`), `cover_04` (`f62–84`, `14.542s–15.458s`), `cover_05` (`f72–94`, `14.958s–15.875s`).
  - Top-course interpenetrating bricks (`Z = -0.037..+0.027` or `-0.032..+0.032`): `drain_wall_-1.8_-0.95_4_0..7`, `drain_wall_-1.16_-7_4_19..28`, `drain_wall_-1.8_2.2_4_0`, `drain_wall_-1.16_2.2_4_0`, `sump_side_-1.91_7_0..2`, `sump_side_-1.05_7_0..2`.
  - Pre-fade protruding bricks (`0` cover crossings): `small_curb_-1.26_5/6`, `small_curb_-0.94_5/6` (`Z = +0.05..+0.25`) under `cover_00`/`01`, and outer `-Y` brick/gap edges (`3.57 cm` gap `cover_00 -> cover_01`; `0.8 cm` gaps `cover_01..05`).
- **Frame Ranges & V12 Timestamps:** `f1–94` (`12.000s–15.875s`), especially fade-onset frames `f18–26` (`cover_00`), `f32–40` (`01`), `f42–50` (`02`), `f52–60` (`03`), `f62–70` (`04`), and `f72–80` (`05`).
- **Expected vs Actual Behavior:**
  - *Expected:* Bricks beneath an opaque cover (`vis = 1.0`) should remain `0%` visible before fade onset, and once fading begins, both the brick rim and the drain interior behind the cover should progressively emerge together at the cover's opacity rate (`1 - vis`).
  - *Actual (Reproducible via two proven mechanisms):*
    1. **No single-frame `0%→100%` shader pop** occurs on covered faces (`V5_visibility` follows a smooth 22–26 frame `BEZIER` curve, `max_step = 0.069–0.099` per frame in [taskA_metrics.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_reopened_qa_20261126/taskA_metrics.json)).
    2. **However, top-course bricks reveal `4.3×–8.4×` faster at fade onset and `~2×` faster at midpoint than the drain walls/floor beneath the same cover (`1 - vis` vs `(1 - vis)^2`):** Every `V7_explanatory_cover_*` is a closed 6-face box (`Z = -0.025..+0.095`) using `Mix Shader(Transparent BSDF, Emission, V5_visibility)` on *all* faces. Because top-course drain/sump bricks (`Z_max = +0.027..+0.032`) interpenetrate `5.2–5.7 cm` **inside** the cover box (`Z > -0.025`), camera rays hitting those bricks cross only **1** cover face (linear transmission `1 - vis`), whereas rays hitting lower brick courses (`Z < -0.025`) or the drain floor cross **2** cover faces (top + bottom, squared transmission `(1 - vis)^2`, effective cover opacity `1 - (1 - vis)^2`). At `f62` on `cover_03`, `342/671` (`51%`) of brick rays cross `1` face while `457/457` (`100%`) of floor rays cross `2` faces.
    3. **Pre-fade exposed edges (`0` crossings):** `small_curb_*_5/6` (`15.5 cm` above `cover_00`), the `3.57 cm` X-gap between `cover_00` and `cover_01`, and outer `-Y` brick edges protrude outside the cover footprints and are `100%` visible before `vis` leaves `1.0`.
- **Quantitative Camera-Tracked Measurements (`taskA_metrics.json`, raw PNGs; MP4 matches within `0.01` outside caption scrim):**

| Cover (`Fade Window`) | Early Onset (`vis ≈ 0.817`) `brick_1cross` Linear vs `floor_2cross` Linear | Lead Ratio | Midpoint (`vis = 0.500`) `brick_1cross` vs `brick_2cross` / `floor_2cross` |
|---|---|---|---|
| `cover_00` (`f18–44`, `vis=0.822` @ `f25`) | `13.8%` vs `1.5%` (`f24` `9.3%` vs `1.5%`) | **`6.2×`** (`f24`) | `43.2%` vs `24.1%` / `22.3%` (`f31`) |
| `cover_01` (`f32–54`, `vis=0.817` @ `f38`) | `16.3%` vs `3.2%` | **`5.1×`** | `45.5%` vs `24.2%` / `23.5%` (`f43`) |
| `cover_02` (`f42–64`, `vis=0.817` @ `f48`) | `15.8%` vs `3.1%` | **`5.1×`** | `45.0%` vs `24.1%` / `23.0%` (`f53`) |
| `cover_03` (`f52–74`, `vis=0.817` @ `f58`) | `16.8%` vs `2.0%` | **`8.4×`** | `44.3%` vs `24.5%` / `21.3%` (`f63`) |
| `cover_04` (`f62–84`, `vis=0.817` @ `f68`) | `16.8%` vs `2.8%` | **`6.0×`** | `48.0%` vs `23.8%` / `22.6%` (`f73`) |
| `cover_05` (`f72–94`, `vis=0.817` @ `f78`) | `17.5%` vs `4.1%` | **`4.3×`** | `48.8%` vs `23.8%` / `26.1%` (`f83`) |

- **Evidence Artifacts:** [taskA_covers_onset_grid.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_reopened_qa_20261126/taskA_covers_onset_grid.png) (`6×8` onset contact sheet across all 6 covers), [taskA_diag_single_vs_double_f62_f74.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_reopened_qa_20261126/taskA_diag_single_vs_double_f62_f74.png) (read-only in-memory single-top-plane diagnostic render at `f62`/`f74` proving elimination of the `1`-vs-`2` crossing split), and [taskA_metrics.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_reopened_qa_20261126/taskA_metrics.json).
- **Root Cause & Confidence:** **Confirmed (High Confidence).** Solid 6-face cover boxes (`Z = -0.025..+0.095`) interpenetrate top-course bricks (`Z_max = +0.027..+0.032`) while applying `Mix Shader` to all 6 faces, splitting brick transmission (`1 - vis`) from drain-floor transmission (`(1 - vis)^2`), compounded by `0`-crossing protruding curb/wall edges and the `3.57 cm` `cover_00`/`01` gap.

---

## 3. Task B — Reopened `QA-08b`: Residual Cover Projections on Ground After Covers Disappear

- **Defect ID:** `QA-08b` (Reopened `QA-08` — Residual cover projections remaining on ground surfaces after covers vanish)
- **Affected Objects, Materials & Images:**
  1. **`ground_2_4`** (`V4_projection_detail.008` → `detail_covered_ai_plate.png`), **`f94–151` (`15.875s–18.250s`)**.
  2. **`ground_1_1`**, **`ground_1_0`**, **`ground_3_1`**, **`ground_3_0`** (and border of `ground_1_3`/`ground_2_0`, `V4_projected_drain_interior` → **`detail_open_ai_plate.png`**), **`f1–204` (`12.000s–20.458s`)**.
  3. **`ground_0_1`**, **`ground_0_2`** (plus offscreen `ground_3_3`/`ground_3_4`, `V4_projection_detail` → `detail_covered_ai_plate.png`), **`f1–204`**.
  *(Exhaustive face-slot audit confirmed `0` objects with mixed per-face material slots in [taskB_metrics.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_reopened_qa_20261126/taskB_metrics.json).)*
- **Expected vs Actual Behavior:**
  - *Expected:* Once `cover_05` finishes fading at `f94` (`15.875s`), no ground mesh around the revealed drain/sump or continuation borders should display pale stone cover-slab projections.
  - *Actual (Reproducible via three proven mechanisms):*
    1. **`ground_2_4` lags `58` frames (`2.42s`) behind `cover_05` (`f94–151`):** `ground_2_4` carries `detail_covered_ai_plate.png` (`vis = 1.0` through `f114` / `16.708s`, fading `f114–152`). Across `f94–151` (visible in `frames/0096.png`, `0114.png`, `0120.png`), `ground_2_4` renders a pale cover-slab projection across the foreground sump opening (`10` step-4 hits at `x=528..552, y=702..714`, `max_dp = 34.3` at `f96`).
    2. **`detail_open_ai_plate.png` itself bakes pale limestone cover slabs onto `Z = 0` ground meshes (`f1–204`):** Direct plate audit and read-only **B1 diagnostic renders** (`taskB_diag_no_covers_f096/152/204.png`, hiding ALL `V7_explanatory_cover_*` and ALL `covered_continuation_*` 3D meshes in memory) prove that `detail_open_ai_plate.png` paints the covered continuation slabs at **both** ends (`RGB ~ [234, 162, 104]` top-right; `[225, 156, 104]` bottom-left). Fixed projector `V4_fixed_texture_projector` projects those baked slabs onto flat `Z = 0` ground tiles **`ground_1_1` (`54` pale hits in B204)**, **`ground_1_0` (`20` hits)**, **`ground_3_1` (`56` hits)**, and **`ground_3_0` (`13` hits)**. Furthermore, because the 3D `covered_continuation_*` slabs sit at `Z = -0.025..+0.095` while the camera pulls back (`lens 44 → 32`), **`Z = 0` ground tiles receive the baked slab projection shifted `~11.3 px` vertically and `~1.6–6.4 px` horizontally at `f204`**, creating a visible pale cover-projection halo/ledge on the ground beside the continuation slabs.
    3. **Unreassigned outer ground tiles (`f1–204`):** `ground_0_1` (`6` hits) and `ground_0_2` (`52` hits, `x=1120..1204, y=24..72`) retain `V4_projection_detail` (`detail_covered_ai_plate.png`) at the upper-right continuation border (`ground_3_3`/`3_4` sit below `y = 720`).
- **Evidence Artifacts:** [taskB_diag_no_covers_f096.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_reopened_qa_20261126/taskB_diag_no_covers_f096.png), [taskB_diag_no_covers_f152.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_reopened_qa_20261126/taskB_diag_no_covers_f152.png), [taskB_diag_no_covers_f204.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_reopened_qa_20261126/taskB_diag_no_covers_f204.png), [taskB_zoom_remnants_grid.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_reopened_qa_20261126/taskB_zoom_remnants_grid.png), and [taskB_metrics.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_reopened_qa_20261126/taskB_metrics.json).
- **Root Cause & Confidence:** **Confirmed (High Confidence).** Combined effect of (1) `ground_2_4` keeping `detail_covered_ai_plate.png` until `f152` (`58` frames after `cover_05`), (2) `detail_open_ai_plate.png` baking continuation cover textures that project with `~11 px` camera-vs-projector parallax onto flat `Z=0` ground meshes (`ground_1_1`, `ground_1_0`, `ground_3_1`, `ground_3_0`), and (3) `ground_0_1`/`ground_0_2` remaining on `detail_covered_ai_plate.png`.

---

## 4. Task C — QA Detection Methodology & Role-Specific Handoff

### 4.1 Why Existing QA Libraries Missed Both Defects
1. **`qa_reveal.py` missed `QA-07b`:** `opaque_proxy()` reduces cover visibility to a binary step at `opaque_threshold = 0.5`, ignoring rendered transparency across `0 < vis < 1`; it neither detects cover-box interpenetration (`1` vs `2` face crossings) nor tracks pixel color progression in rendered PNGs. `qa_scene.py` logs raw BVH overlaps (`5,304` contacts) without separating surface resting from `5.2 cm` vertical interpenetration.
2. **`qa_reveal.py` missed `QA-08b`:** `V11-QA-REGRESSION.json` inspected only 6 named tiles starting at `f152` (missing `ground_2_4` across `f94–151` and `ground_0_1`/`0_2`), and `source_images()` checked only filename identity (`detail_open_ai_plate.png`), assuming the open plate is cover-free and ignoring baked continuation slabs + `Z=0` parallax bleed.

### 4.2 Proposed Reusable Regression Tests (To QA Head)
1. **Volumetric Cover-Interpenetration & Crossing-Parity Check (`qa_reveal.py` / `qa_scene.py`):** Count cover surface crossings per target brick ray vs drain-floor rays; fail/warn whenever `brick` and `floor` differ in cover crossings (`1` vs `2`) or when `brick.Z_max > cover.Z_min` or `0`-crossing brick edges protrude at `vis = 1.0`.
2. **Rendered Progressive-Alpha Verification:** Track world points of covered bricks and drain floor into rendered PNGs (`world_to_camera_view`) across `start..end`; assert `actual_linear(start-1) ≈ 0` and `|actual_linear(brick) - actual_linear(floor)| <= 0.10` throughout the fade.
3. **All-Ground Post-Reveal Texture & Plate-Parallax Audit:** Require ALL visible `ground_*` meshes to clear `detail_covered_ai_plate.png` by the end of the cover reveal (`f94`, not `f152`), and run a cover/continuation-hidden diagnostic projection/render check verifying no `Z = 0` ground mesh receives baked stone-cover pixels from `detail_open_ai_plate.png` or parallax bleed around `covered_continuation_*`.

### 4.3 Production-Specific Findings (To Film Director)
1. **Fix `QA-07b`:** Replace 6-face interpenetrating cover boxes (`Z = -0.025..+0.095`) with non-interpenetrating single-top-surface or backface-culled slabs above `Z > +0.035` (`max(brick.Z_max) = +0.032`, aside from chute `small_curb_*`), close the `3.57 cm` `cover_00 -> cover_01` X-gap and `-Y` lip protrusions so bricks/floor fade identically at `1 - vis`.
2. **Fix `QA-08b`:** Move `ground_2_4` (and `sump_side_*` if intended) fade earlier or switch `ground_2_4` to an open plate before `f94`; paint/mask the continuation cover slabs out of a versioned open ground plate (or restrict `covered_continuation_*` projections so `detail_open_ai_plate.png` does not bake pale stone slabs onto `ground_1_1`, `ground_1_0`, `ground_3_1`, `ground_3_0`); switch `ground_0_1`/`ground_0_2` if needed.
3. **Creator Editorial Directives (Non-QA-Library):** Remove the explanatory captions obstructing the drainage structure (`12.3–19.8s`), and make required illustration disclosures smaller, unobtrusive, and readable. Keep audio unchanged per creator acceptance.

---

## 5. Runtime, Telemetry & Unresolved Questions

- **Measured Tool Runtimes:** `run_taskA_abrupt_reveal.py` **`39.637s`** (`36.847s` internal, including 2 Cycles diagnostic renders `f62`/`f74`); `run_taskB_cover_remnants.py` **`16.639s`** (`14.060s` internal, including 3 Cycles diagnostic renders `f96`/`f152`/`f204`); supplementary plate-parallax & hash checks `~8s`.
- **Wall-Clock / Spend / Tokens:** Agent wall-clock `~22 min` (`2026-11-26 11:08–11:30 CST`); `$0.00` spend; `0` Gemini API calls; `0` new AI generations; IDE tokens `null`; creator active time `null`.
- **Unresolved Questions:** (1) Exact pixel crop the creator circled in their unattached screenshot (if different from `ground_2_4` `f94–151` and `detail_open_ai_plate.png` `Z=0` continuation parallax on `ground_1_1`/`1_0`/`3_1`/`3_0`), and (2) whether `sump_side_*` (`f114–152` cutaway fade) should remain timed after the cover reveal or synchronize with `cover_04`/`05`.
