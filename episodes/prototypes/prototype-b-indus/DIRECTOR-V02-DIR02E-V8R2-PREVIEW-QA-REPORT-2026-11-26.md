# Prototype B — DIR-02E Independent Inspection of `v8_r2` Bounded Visual Repair Preview (2026-11-26)

- **Task:** `DIR-02E` (Independent Quality Supervisor inspection of Film Director's targeted visual repair preview `v8_r2`)
- **Role & Strict Boundaries:** Independent Quality Supervisor (`Quality Supervisor` only — `0` production asset/script edits, `0` QA-library edits, `0` threshold relaxations, `0` full 204-frame renders, `0` new AI generations, `0` paid Gemini calls, `0` audio redesign, `0` deletions/overwrites).
- **Audited Git Commit (`origin/main`):** `804c349` (`DIR-02D: bounded V12 visual repair preview (v8_r2 QA-07b/08b/06c & captions)`)
- **Evidence Directory:** [prototypeB_dir02e_v8_r2_qa_20261126](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v8_r2_qa_20261126)
- **Prior Reopened Investigation:** [DIRECTOR-V02-DIR02E-V12-REOPENED-VISUAL-QA-2026-11-26.md](file:///d:/history-indian-subcontinent/episodes/prototypes/prototype-b-indus/DIRECTOR-V02-DIR02E-V12-REOPENED-VISUAL-QA-2026-11-26.md) (`149cafc`)
- **Governance Status:** Preserves V9/V10/V11/V12 originals, `PB-CINEMATIC-V9` (`Changes Requested`, untouched), `A009`/`A010` holds, and concurrent `origin/qa/increment-2-2` work. Does **not** authorize V13 or advance milestone V0.3 unilaterally.

---

## 1. Source Integrity, Completeness & Audio Parity

| Artifact | Path | Verified SHA256 | Integrity Check |
|---|---|---|---|
| `v8_r2` `.blend` | [prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend](file:///d:/history-indian-subcontinent/production/generated/blender/prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend) | `3c5c533b915d0740c30f85ae8d96525f7ad2d3cc525b647738ea7c5340be528a` | Clean load on Blender 5.2.3 LTS |
| Clean Open Plate | [detail_open_ground_clean_v8_r8.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/detail_open_ground_clean_v8_r8.png) | `3d95e1c9ed4d265e8d195ef1a4251f73d96bdaec34d02cc6968af267c5b83ef4` | Packed in `.blend` (`1672×941`) |
| `v8_r2` Preview MP4 (`f62–96`) | [PrototypeB_v12_repair_transition_preview_r2_f62_96.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/PrototypeB_v12_repair_transition_preview_r2_f62_96.mp4) | `a6cfd15c2d1c179069d6b60537f1aa78224e534c96ff4dafe9135ddf82d49c97` | `35` frames @ `24fps`, `1.458333s`, `ffmpeg -v error` rc=`0` |
| `v8_r2` Before/After MP4 | [PrototypeB_v12_repair_before_after_r2_f62_96.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/PrototypeB_v12_repair_before_after_r2_f62_96.mp4) | `43eb648f96f280ca4dfff079c3478acd97d1589839edb838febeec8139c6f793` | `ffmpeg -v error` rc=`0` |
| Preserved V12 MP4 | [PrototypeB_director_sequence_v12_review.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v12_20261126/PrototypeB_director_sequence_v12_review.mp4) | `77396ddf04017ede2904358c54cea15546f1a36908efe4985f32569e049850b2` | Unmodified; matches V12 baseline hash |

- **Frame Completeness:** `49/49` raw PNGs verified in [frames_preview_r2/](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/frames_preview_r2/) (`1, 18, 25, 31, 37, 44, 52, 58, 60, 62..96, 114, 132, 152, 188, 204`).
- **Frozen Audio Parity Check (No audio investigation beyond Director freeze claim):** Decoded PCM (`140,000` stereo samples @ `48kHz`) shows `-40.28 dB` RMS on V12 `[14.541667s, +1.458333s]` vs `-40.37 dB` RMS on `v8_r2` preview MP4 (`diff_rms = -66.6 dB`, matching AAC re-encode parity of the frozen V12 slice).

---

## 2. Independent Re-Execution of Unmodified QA Increment 2.2 Checks

All three unmodified QA Head checks passed (`exit 0`, total wall-clock **`21.801s`**, `PYTHONDONTWRITEBYTECODE=1`) against `3c5c533b...`:

| Check & Tool | Contract & Contract SHA256 | Result | Evidence Output |
|---|---|---|---|
| `qa_reveal.py` (`remaining-unblocked-v2`, `opaque-bvh-v1`, `required-frames-v1`) | [V11-QA-REGRESSION.json](file:///d:/history-indian-subcontinent/director/benchmarks/V11-QA-REGRESSION.json) (`fc68ffc9...`) | `rc=0`, `coverage_complete: true`, `49/49` measurable on all `5` targets, `0` unresolved, `0` visibility candidates, `0` material findings | [v8_r2_indep_qa_reveal_v11.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v8_r2_qa_20261126/v8_r2_indep_qa_reveal_v11.json) |
| `qa_reveal.py` (`remaining-unblocked-v2`, `opaque-bvh-v1`, `required-frames-v1`) | [V12-QA-COVERAGE.json](file:///d:/history-indian-subcontinent/director/benchmarks/V12-QA-COVERAGE.json) (`d034d723...`) | `rc=0`, `coverage_complete: true`, `61/61` measurable on `sump_side_-1.05_7_0`, `0` unresolved, `0` visibility candidates | [v8_r2_indep_qa_reveal_v12_cov.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v8_r2_qa_20261126/v8_r2_indep_qa_reveal_v12_cov.json) |
| `qa_scene.py` (`1..204`) | [v8_r2_scene_contract_v2.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/v8_r2_scene_contract_v2.json) | `rc=0`, `204` sampled frames, `static_changes: []` (`ground_2_0`, `ground_3_1`), `surface_contact_candidates: []` (`cover_01` vs `small_curb_-0.94_7`) | [v8_r2_indep_qa_scene_v2.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v8_r2_qa_20261126/v8_r2_indep_qa_scene_v2.json) |

*Explicit Tool Limitation (QA Increment 2.2):* `qa_reveal.py` and `qa_scene.py` remain geometric BVH / `opaque_proxy` (`0.5` threshold) / texture-filename checks and cannot alone certify smooth `0 < vis < 1` rendered alpha or baked open-plate pixels — requiring Section 3 & 4 below.

---

## 3. Independent `QA-07b` Verification Across All Six Covers (`00–05`)

### 3.1 Shader, Animation & Single-Surface Crossing-Parity Proof
Independent inspection ([v8_r2_indep_forensics.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v8_r2_qa_20261126/v8_r2_indep_forensics.json)) confirms all 6 covers (`V7_explanatory_cover_00..05`), `ground_2_4`, and `sump_side_*` implement `V5_visibility * (1 - Geometry.Backfacing)` into `Mix Shader`, `visible_shadow == False`, `LINEAR` keyframe curves (`00`: `18–44`; `01`: `32–54`; `02`: `42–64`; `03`: `52–74`; `04`: `62–84`; `05`: `72–94`; `ground_2_4`/`sump_side_*`: `114–152`), and locked `V8_locked_slab_uv` on all 6 covers. Across a 3 px camera-ray crossing audit (`00..05` start & mid frames):
- **`brick_ge2_front == 0` and `floor_ge2_front == 0`** across **all 6 covers** (up to `1,454` brick front-crossings and `860` floor front-crossings per cover, `0` double-face hits).
- **`cover_02..05` (`f42–94`): `brick_0_front == 0`** (eliminating V12's coplanar `sump_side_-1.05_7_0` early poke-through and interior `8 mm` seam leaks).
- **`cover_00` (`691` @ `f18`) & `cover_01` (`145` @ `f32`) `brick_0_front` rays:** Confirmed exclusively from the raised bathing-platform chute curbs (`small_curb_-1.26_4..7`, `small_curb_-0.94_5..7`, `Z = +0.05..+0.25`) intended to sit on top of `cover_00`/`01` (`1` grazing hit on `drain_wall_-1.8_-7_4_20` edge @ `f25`).

### 3.2 Complete In-Frame, Unoccluded Camera-Tracked RGB Progression (`v8_r2` vs `V12`)
Note two instrumentation bugs found in Director's own [repair_verification_metrics_r2.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/repair_verification_metrics_r2.json): (1) `sump_105_top` (`[1.40, -1.05, 0.032]`) projected **offscreen** (`y_top = 736..723 > 719`) across `f62–76` and was border-clamped, and (2) `c0_dw_18_4_0` (`[-1.38, -1.80, 0.027]`) sat **occluded behind** `small_curb_-1.26_7`.

Filtering exclusively for points verified strictly in-frame (`12 <= x <= 1268`, `12 <= y_top <= 708` across all sampled frames) and unoccluded behind each target cover ([v8_r2_progression_and_b1.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v8_r2_qa_20261126/v8_r2_progression_and_b1.json)):

| Cover (`Fade`) | Sampled Window (`frames_preview_r2`) | Verified In-Frame Targets | `V12` Max `|brick - floor|` | `v8_r2` Max `|brick - floor|` | `v8_r2` Max 1-Frame Step |
|---|---|---|---:|---:|---:|
| `cover_00` (`18–44`) | `18, 25, 31, 37, 44` | `drain_wall_-1.16_-7_4_20` vs `street_drain_floor` | `0.1684` | **`0.0374`** | `n/a` (sparse) |
| `cover_01` (`32–54`) | `31, 37, 44, 52` *(end-2)* | `drain_wall_-1.16_-7_4_22` vs `street_drain_floor` | `0.0588` | **`0.1166`** *(grazing floor shadow Δ=0.178)* | `n/a` (sparse) |
| `cover_02` (`42–64`) | `37, 44, 52, 58, 60, 62, 64` | `drain_wall_-1.16_-7_4_24` vs `street_drain_floor` | `0.2426` | **`0.0417`** | `n/a` (2f min) |
| `cover_03` (`52–74`) | `52, 58, 60, 62..74` | `drain_wall_-1.8_-0.95_4_5` vs `street_drain_floor` | `0.1632` | **`0.0547`** | `0.0910` / `0.0864` |
| `cover_04` (`62–84`) | `62..84` *(23 consecutive)* | `drain_wall_-1.16_-7_4_28` & `sump_side_-1.91_7_0` vs `street_drain_floor` | `0.2655` / `0.2349` | **`0.0244` / `0.0609`** | `0.0941` / `0.1091` / `0.0749` |
| `cover_05` (`72–94`) | `72..94` *(23 consecutive)* | `sump_side_-1.91_7_1` | Bezier stall (`f76: 0.0576`) | Smooth linear (`f76: 0.1203`, `f87: 0.5297`) | `0.0980` |

*Visual & Residual Geometric Observations (`QA-07b`):* Visually confirmed smooth, simultaneous brick + drain-floor fade across `qa_early_covers_f01_f60_grid.png`, `v8_r2_zoom_62_96_step.png`, and `mp4_check_f62/76/96.png`. Residual minor items matching V5/Director limitations: `small_curb_*` sits above `cover_00` (`f1–18`), `cover_00 -> cover_01` has a `2.87 cm` X-gap (`-0.9207` to `-0.892`), interior `2 mm` cover X-gaps (`01..05`) show a hairline `~2–3 px` slab bevel edge while one slab fades beside its opaque neighbor, and on `f0001` a narrow inherited brick course peeks outside the `-Y` border of `cover_00..03` (identical RGB `[241, 171, 111]` in `V12` vs `v8_r2` at `below_c2_rim`, slightly cleaner under expanded `cover_04`/`05`).

---

## 4. Independent `QA-08b` Verification Across All 20 `ground_*` Meshes & Read-Only B1 Diagnostics

1. **Exhaustive Material & Slot Audit:** All `20/20` `ground_*` meshes (`ground_0_0..4_4`, including `ground_2_4` and `ground_0_1/0_2`) have `0` mixed per-face slots, `0` references to `detail_covered_ai_plate.png`, and carry `detail_open_ground_clean_v8_r8.png` (`3d95e1c9...`).
2. **Read-Only B1 Cover-Hidden Cycles OptiX Renders (`v8_r2_diag_no_covers_f{096,152,204}.png`):**
   - Rendered cleanly in memory without modifying the `.blend`. Under the identical step-4 pale-limestone detector (`R>140, G>110, B>75, R-B<92`), **`v8_r2` returned `0` (`[]`) pale hits across ALL `ground_*` meshes in BOTH the `80..1180, 180..718` ROI and full-frame `0..1280, 0..720` scan at `f96`, `f152`, and `f204`** (compared against V12's reopened native findings: `ground_1_1` `54`, `ground_3_1` `56`, `ground_0_2` `52`, `ground_1_0` `20`, `ground_3_0` `13`, `ground_2_4` `10`, `ground_0_1` `6`).
   - Visual inspection of `v8_r2_diag_no_covers_f{096,152,204}.png` and `qa_post_reveal_inpaint_zooms.png` confirms zero limestone cover slabs or `~11 px` parallax halos around either continuation boundary. Minor nuance noted cleanly: under B1 (continuation slabs artificially hidden), a small pale sliver sits beneath the circular brick well base and the inpainted corridor looks slightly smoother than surrounding earth, **both** remaining cleanly occluded or unobjectionable beneath real 3D `covered_continuation_*` slabs in native `f0096`, `f0152`, `f0188`, and `f0204`.
3. **`ground_2_4` Earth Cutaway Timing (`f94–152`):** Because `ground_2_4` now carries `detail_open_ground_clean_v8_r8.png` (clean earth), its `f114–152` fade beside `sump_side_*` hides no limestone cover projection (`0` pale hits at `f96`), transitioning smoothly in `f0096 -> f0132 -> f0152`.
4. **Frame-1 (`12.0s` Flow Handoff) Diff Attribution (`f0001_diff_audit`):** `10,497` pixels (`1.139%` of frame) differ by `> 0.10` between `V12/0001.png` and `v8_r2/0001.png`, localized cleanly to `ground_1_3` (`985` step-4 hits), `ground_1_0` (`546`), `ground_1_4` (`488`), `ground_1_1` (`380`), `V7_explanatory_cover_04` (`132`), `cover_05` (`44`) — i.e., exclusively the removed pale continuation halos and `cover_04`/`05` Y expansion, introducing **zero** unexpected `12.0s` scene drift.

---

## 5. Presentation, `QA-06c` Manifest Audit & Remaining Open Gates

- **Presentation (`mp4_check_f62/76/96.png`):** Verified all large obstructing explanatory captions (`12.3–19.8s`), `BENEATH THE SURFACE`, and the lower-third scrim are absent; `REPRESENTATIVE CUTAWAY / NOT ONE EXCAVATED SYSTEM` sits cleanly in the `36 px` bottom black letterbox bar (`16px` `#D8D8D8`), completely clear of the sump/drain masonry and legible.
- **`QA-06c` Manifest Audit:** [manifest_r2.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/manifest_r2.json) removes the erroneous `"vertical lift"` claim (`"pure in-place single-surface linear cover fades"`). **Minor documentation discrepancy caught:** `manifest_r2.json` line 19 and `prototypeB_clean_cutaway_v8_r2.py` line 4 still say `"open plate r6"` / `"_r6.png"` even though the active verified packed image is **`detail_open_ground_clean_v8_r8.png`** (same minor typo Director noted). Fix wording cleanly during final V13 manifest assembly.
- **Remaining Open Gates (Out of Targeted Preview Scope):**
  1. Preview covers **`49/204` raw frames** and **`35` encoded MP4 frames (`f62–96` / `1.458s`)**; full 204-frame Blender render and full 20.5s Flow-to-Blender assembly (`V13`) have not yet run.
  2. Continuous 24fps full-sequence human audiovisual playback & calibrated listening (`20.09 dB` post-hook drop, `6–20.5s` narration deferral), `C004` re-review, Flow/plate rights & provenance, and Hindi timing remain open.

---

## 6. Independent Acceptance Recommendation & Runtime Telemetry

- **Visual Defect Disposition (`v8_r2` Bounded Preview):** **PASS (Conditional on full V13 verification).** Both reopened V12 defects (`QA-07b` abrupt/split-rate reveal and `QA-08b` residual ground cover projections) and creator caption/disclosure directives are **independently verified fixed** on `v8_r2`, with zero regressions in unmodified QA Increment 2.2 checks and only minor acceptable geometric nuances (`cover_00` chute curbs, `2 mm` inter-cover bevel seam, minor `"r6"` vs `"r8"` manifest text typo).
- **Recommendation:**
  - **MAIN / Creator:** `v8_r2` visual repairs satisfy the creator's V12 technical/caption review notes; **authorize full 204-frame V13 render** (with `manifest_v13.json` correcting `"r6"` -> `"r8"`, keeping frozen V12 audio unless creator opens audio later), then inspect full 204-frame V13 (`qa_reveal.py` + continuous AV playback) before closing `PB-CINEMATIC-V9` / V0.2.
  - **Film Director:** Fix the minor `"r6"` -> `"r8"` text note in script/manifest when building V13; no further cover shader or ground-plate rework is required unless creator objects to the `2 mm` slab-edge bevel highlight.
  - **QA Head:** Note that the reopened `QA-07b`/`QA-08b` forensic methods (multi-face crossing parity, unoccluded in-frame pixel progression across `0 < vis < 1`, and B1 cover-hidden ground remnant scan) cleanly discriminated `V12` failure vs `v8_r2` fix where `opaque-bvh-v1` + filename checks alone could not; use these acceptance criteria for P0-C/D in QA Increment 2.3+.
- **Measured Runtimes & Telemetry:** Unmodified Increment 2.2 replay **`21.801s`** (`task-345`); Blender forensics + 3 B1 OptiX diagnostic renders **`44.818s`** internal (`task-380`); 6-cover progression + apples-to-apples B1 supplement **`16.562s`** internal (`task-397`). Cash spend: **`$0.00`**, Gemini API calls: **`0`**, new AI generations: **`0`**. IDE tokens & creator active time: `null`.
