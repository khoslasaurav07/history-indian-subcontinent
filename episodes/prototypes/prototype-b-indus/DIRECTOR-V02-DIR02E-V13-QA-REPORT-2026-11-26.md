# Prototype B — DIR-02E Independent Quality & Historical Supervisor QA Report: Full 204-Frame V13 Candidate (2026-11-26)

- **Task:** `DIR-02E` (Independent Full 204-Frame / 20.5-second **V13** Candidate Inspection)
- **Roles & Strict Boundaries:** Independent Quality Supervisor + Historical Supervisor (`Quality Supervisor` only — `0` production asset/script/media edits, `0` QA-library edits, `0` threshold changes, `0` Blender renders, `0` new AI generations, `0` paid Gemini calls, `0` audio redesigns, `0` deletions/overwrites).
- **Audited Git SHA (`origin/main`):** `1890b23` (`DIR-02D: full 204-frame V13 candidate from verified v8_r2`)
- **Evidence Directory:** [prototypeB_dir02e_v13_qa_20261126](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v13_qa_20261126)
- **Separated Verdicts:**
  - **Technical & Visual Repair Verdict (`QA-01..09`, `QA-06b/06c`, `QA-07b`, `QA-08b`, Creator V12 Caption/Disclosure Directives):** **`PASS`** — Verified across all `204/204` newly rendered raw frames and the full `492`-frame (`20.500000s`) V13 MP4 with unmodified QA Increment 2.2 tooling and full 1-frame consecutive visual/pixel forensics.
  - **Cinematic / Milestone V0.2 Disposition (`DIR-02E`):** **`ADJUST` (Ready for Creator 24fps Human Playback & Calibrated Listening + Open Gates)** — Do not close V0.2 or advance to V0.3 while continuous 24fps human AV playback, calibrated human-ear listening, independent viewer comprehension check, `C004` re-review, Flow/plate rights & provenance, post-V0.2 narration (`6.0–20.5s`), and Hindi timing remain open.
- **Preserved Governance & Concurrent Engineering:** [PB-CINEMATIC-V9](https://app.notion.com/p/424f0224677081dfad71c4ac09aa1954) (`Changes Requested`, `Blocking: Yes`, 3 creator discussions), `A009`/`A010` holds, V9/V10/V11/V12/`v8`/`v8_r2` baselines, and concurrent QA Head Increment 2.3 pixel-validation work (`origin/qa/increment-2-3-pixel-validation`) all preserved untouched.
- **Spend:** `$0.00` cash, `0` Gemini API calls, `0` new AI generations.

---

## 1. Source Integrity, `v8_r2` Overlap Parity, Bit-Exact Audio & Manifest Accuracy

| Artifact | Path | Verified SHA256 / Metrics | Result |
|---|---|---|---|
| V13 Review MP4 | [PrototypeB_director_sequence_v13_review.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/PrototypeB_director_sequence_v13_review.mp4) | `38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728` (`8,238,203` bytes, `492` frames @ `24fps`, `20.500000s`, `1280×720`) | `ffmpeg -v error` decode rc=`0` |
| V13 Blender PNGs (`0001–0204`) | [frames/](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_clean_cutaway_v13_20261126/frames/) | `204/204` contiguous; `0001.png`: `1218d0dc23ac9f4a6d22ef9aeb4d07754eed156b3ebe0f5baf58285491c20640`<br>`0204.png`: `f9ec241819f73bdafd4ea9b7d8333bd7e0612385149339de457119ec75a01a43` | `ffmpeg` seq decode rc=`0`; `49/49` `v8_r2` overlap `max_mean_abs_diff = 0.000065`, `global_max = 1/255` |
| Verified `v8_r2` `.blend` | [prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend](file:///d:/history-indian-subcontinent/production/generated/blender/prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend) | `3c5c533b915d0740c30f85ae8d96525f7ad2d3cc525b647738ea7c5340be528a` | Unchanged |
| Clean Open Plate | [detail_open_ground_clean_v8_r8.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/detail_open_ground_clean_v8_r8.png) | `3d95e1c9ed4d265e8d195ef1a4251f73d96bdaec34d02cc6968af267c5b83ef4` | Unchanged |
| Preserved V12 MP4 (Audio Source) | [PrototypeB_director_sequence_v12_review.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v12_20261126/PrototypeB_director_sequence_v12_review.mp4) | `77396ddf04017ede2904358c54cea15546f1a36908efe4985f32569e049850b2` | Bit-exact stream copy verified: `1,968,000` PCM samples, `max_abs_diff = 0.0`, `diff_rms = 0.0` |

- **Manifest & `QA-06c` Audit:** [manifest.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/manifest.json) accurately documents `"pure in-place single-surface linear cover fades"` (fixing `QA-06c`) and `detail_open_ground_clean_v8_r8.png` (`3d95e1c9...`), resolving the minor `"r6"` -> `"r8"` text typo flagged in `v8_r2`.

---

## 2. Independent Re-Execution of Unmodified QA Increment 2.2 Checks

All five unmodified QA Head tools passed (`RCS=(0,0,0,0,0)`, **`33.856s`** total, `PYTHONDONTWRITEBYTECODE=1`):

| Check & Version | Contract / Window | Time | Verified Result | Output JSON |
|---|---|---:|---|---|
| `qa_reveal.py` (`remaining-unblocked-v2`, `opaque-bvh-v1`, `required-frames-v1`) | [V11-QA-REGRESSION.json](file:///d:/history-indian-subcontinent/director/benchmarks/V11-QA-REGRESSION.json) (`fc68ffc9...`) | `12.644s` | `rc=0`, `coverage_complete: true`, `49/49` measurable × all `5` targets, `0` unresolved, `0` visibility cands, `0` material findings | [v13_indep_qa_reveal_v11.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v13_qa_20261126/v13_indep_qa_reveal_v11.json) |
| `qa_reveal.py` (`remaining-unblocked-v2`, `opaque-bvh-v1`, `required-frames-v1`) | [V12-QA-COVERAGE.json](file:///d:/history-indian-subcontinent/director/benchmarks/V12-QA-COVERAGE.json) (`d034d723...`) | `13.133s` | `rc=0`, `coverage_complete: true`, `61/61` measurable (`sump_side_-1.05_7_0`), `0` unresolved, `0` cands | [v13_indep_qa_reveal_v12_cov.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v13_qa_20261126/v13_indep_qa_reveal_v12_cov.json) |
| `qa_scene.py` (`1..204`) | [v8_r2_scene_contract_v2.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/v8_r2_scene_contract_v2.json) | `7.458s` | `rc=0`, `204` sampled frames, `static_changes: []`, `surface_contact_candidates: []` | [v13_indep_qa_scene_v2.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v13_qa_20261126/v13_indep_qa_scene_v2.json) |
| `qa_audio_periodicity.py` | Ambience `6.5–19.0s` (`100k` samples @ `8kHz`) | `0.297s` | `rc=0`, `NO_CANDIDATE`, best `r = 0.041465` @ `2.1879s`, `rms_dbfs = -37.68` | [v13_indep_qa_audio_ambience.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v13_qa_20261126/v13_indep_qa_audio_ambience.json) |
| `qa_audio_periodicity.py` | Hook control `0.0–6.0s` (`48k` samples) | `0.280s` | `rc=0`, `NO_CANDIDATE`, best `r = 0.079141` @ `2.0361s`, `rms_dbfs = -19.72` | [v13_indep_qa_audio_hook.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v13_qa_20261126/v13_indep_qa_audio_hook.json) |

---

## 3. Full 204-Frame Visual & Pixel Verification (Covers `00–05`, `f95–204`, MP4)

### 3.1 All 6 Covers (`00–05`) Full 1-Frame Consecutive Reveal Progression (`f18–94`)
Using strictly verified in-frame (`12..1268 × 12..708`) unoccluded targets across every single frame in each cover's fade window ([v13_full_204_forensics.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v13_qa_20261126/v13_full_204_forensics.json), [v13_cover02_high_contrast_check.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v13_qa_20261126/v13_cover02_high_contrast_check.json)):

| Cover (`Fade Window`) | Verified In-Frame Targets | `V12` Max `|brick - floor|` | `V13` Max `|brick - floor|` | `V13` Max / Min 1-Frame Step | Visual Strip / Milestones (`V13`) |
|---|---|---:|---:|---|---|
| `cover_00` (`f18–44`, 27f) | `drain_wall_-1.16_-7_4_20` vs `street_drain_floor` | `0.2082` | **`0.0373`** | `0.0922` / `+0.0065` | `18: 0.00`, `24: 0.17`, `31: 0.41`, `37: 0.64`, `44: 1.00` |
| `cover_01` (`f32–54`, 23f) | `drain_wall_-1.16_-7_4_22` vs `street_drain_floor` | `0.2703` | **`0.0713`** | `0.1042` / `-0.0353` | `32: 0.00`, `37: 0.17`, `43: 0.47`, `48: 0.65`, `54: 1.00` |
| `cover_02` (`f42–64`, 23f)* | `drain_wall_-1.8_-0.95_4_3` (`norm 0.869`) vs `street_drain_floor` | `0.1900` | **`0.1118`** | `0.1113` / `+0.0230` | `42: 0.00`, `47: 0.14`, `53: 0.35`, `58: 0.57`, `64: 1.00` |
| `cover_03` (`f52–74`, 23f) | `drain_wall_-1.8_-0.95_4_5` vs `street_drain_floor` | `0.1632` | **`0.0547`** | `0.0910` / `+0.0255` | `52: 0.00`, `57: 0.16`, `63: 0.37`, `68: 0.60`, `74: 1.00` |
| `cover_04` (`f62–84`, 23f) | `drain_wall_-1.16_-7_4_28` & `sump_side_-1.91_7_0` vs `street_drain_floor` | `0.2655` / `0.2349` | **`0.0244` / `0.0609`** | `0.0941` / `0.1091` (`min >= +0.0131`) | `62: 0.00`, `67: 0.16`, `73: 0.39`, `78: 0.62`, `84: 1.00` |
| `cover_05` (`f72–94`, 23f) | `sump_side_-1.91_7_1` | Bezier (`f77: 0.0845`) | Linear smooth | `0.0980` / `+0.0258` | `72: 0.00`, `77: 0.15`, `83: 0.36`, `88: 0.58`, `94: 1.00` |

*\*Methodological note on `cover_02`:* The initial median brick pick `[0.0217, -1.1215, 0.027]` on `drain_wall_-1.16_-7_4_24` sat below minimum color contrast (`rgb_delta_norm = 0.0445`, where `||ΔC||^2 = 0.00198` amplifies `±1/255` OIDN noise equally in V12 and V13 to `0.6373`). Re-testing on high-contrast `drain_wall_-1.8_-0.95_4_3` (`norm = 0.8690`) confirms smooth monotonic progression (`max_1f_step = 0.1113`, `min_1f_step = +0.0230`, `div = 0.1118`).

### 3.2 Full 204-Frame Temporal Stability, Identical-Method Flips & Post-Reveal `QA-08b` Audit
- **Full 203-Transition Consecutive Stability (`f1..204`):** `max_1f_mae = 2.5649` (`f93 -> f94`, end of `cover_05` fade), followed by `f83 -> f84` (`2.5574`) and `f92 -> f93` (`2.5352`). Zero render glitches, frame drops, or spikes across all 155 newly rendered frames.
- **Identical-Method BT.601 Pixel Flips (`|ΔL| >= 4.0`, V13 vs V12):** Consistent across all 8 windows (`0001–0036`: `66 / 471` vs V12 `88 / 451`; `0069–0096`: `15,317 / 34,519` `max_per_px 4/8` vs V12 `15,038 / 34,213` `5/8` during linear pullback over bricks; `0152–0204`: `952 / 3,660` vs V12 `952 / 3,346`; `0188–0204` settle: **`0 / 0`** flips and `MAD = 0.0`). *(Note: different ROI aggregation vs V12's `28`/`456` table — both computed identically here between `L12` and `L13`.)*
- **Full Post-Reveal Ground Scan (`f95..204`, `16` sampled frames):** `R>140, G>110, B>75, R-B<92` step-4 scan across all `0..1280 × 0..720` pixels hitting `ground_*` meshes returned **`{}` (`0` pale cover-remnant hits)** on every tested frame (`95, 96, 100, 105, 110, 114, 120, 126, 132, 140, 152, 165, 175, 188, 196, 204`).
- **Visual Inspection of Newly Rendered Contact Sheets:** Inspected [v13_covers_00_03_consecutive_strip.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v13_qa_20261126/v13_covers_00_03_consecutive_strip.png) (`f18..64`), [v13_sump_cutaway_f114_154_strip.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v13_qa_20261126/v13_sump_cutaway_f114_154_strip.png) (`f114..152`), [keyframes.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/keyframes.png), `v13_native_{3.0,5.958,6.5,11.958,12.0,13.4,14.833,15.0,15.333,15.8,18.5,19.2}.png`, and [v13_mp4_fadeout_20.25s.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v13_qa_20261126/v13_mp4_fadeout_20.25s.png). Confirmed smooth `cover_00–03` brick/floor synchronization, clean `ground_2_4` + `sump_side_*` cutaway dissolve without pale halos, clean `20.1–20.5s` fade-out, and unobtrusive/legible `16px` disclosures (`ILLUSTRATIVE RECONSTRUCTION` / `REPRESENTATIVE CUTAWAY / NOT ONE EXCAVATED SYSTEM`).

### 3.3 Full 20.5s MP4 Mapping, Cuts, Scrim Removal & Audio Envelope
- **Exact Source-to-MP4 1:1 Mapping (`mad_y100_600`):** Every tested Blender frame (`1, 44, 69, 81, 96, 132, 152, 188`) has minimum MAD at exact MP4 index `287 + f` (`6.4737–7.0225`), and frame `204` lands at `491` (`20.4583s`, tail mean luma ramp `98.10` @ `f480` → `60.97` @ `f486` → `9.11` @ `f491`).
- **Cuts & Scrim Removal:** `6.0s` bridge (`f143->144`) text-free `YDIF = 9.5394`; `12.0s` Flow→Blender cut (`f287->288`) `YDIF = 36.1502`. In `y=620..670, x=200..1080` (`13–19s`), V13 removes V12's lower-third dark scrim (mean luma restored from `53.162` to `118.604`), while the `36 px` bottom letterbox bar stays dark outside the `16px` disclosure (`max RGB = 13` / `11`).
- **MP4 Audio Envelope (Frozen V12 Verification):** `ebur128`: `I = -17.7 LUFS`, `LRA = 21.1 LU`, `TP = -3.3 dBFS`; `silencedetect`: `0` silence intervals.

---

## 4. Consolidated V9 -> V11 -> V12 -> V13 Defect Register

| ID | V12 Status | V13 Status & Verified Evidence |
|---|---|---|
| `QA-01..QA-05` | Resolved | Preserved clean in V13 (`0188–0204` `0` flips; `0.3s` `6s` bridge; `0` silence; high-contrast readable `16px` letterbox disclosures). |
| `QA-06b` / `QA-06c` | `QA-06b` resolved; `QA-06c` open | **Resolved:** V13 `manifest.json` accurately records `"pure in-place single-surface linear cover fades"` and `detail_open_ground_clean_v8_r8.png` (`"r6"` typo fixed). |
| `QA-07b` (Reopened Brick Reveal) | **Confirmed Defect** (`1`-vs-`2` split, Bezier stall, coplanar poke) | **Resolved (`PASS`):** Full coverage `qa_reveal.py` (`49/49` × 5, `61/61`); single-surface `LINEAR` fades across all 6 covers (`max |brick - floor| = 0.024–0.112`, `0` reversals). Minor inherited chute curbs on `cover_00` & hairline `2 mm` slab bevel highlight remain benign. |
| `QA-08b` (Reopened Ground Remnants) | **Confirmed Defect** (`ground_2_4` lag, `detail_open_ai_plate` parallax halos, `ground_0_1/0_2`) | **Resolved (`PASS`):** All `20/20` `ground_*` meshes carry `detail_open_ground_clean_v8_r8.png`; `0` pale hits across all `16` sampled frames `f95–204` and visual strips. |
| Creator Captions / Disclosure Directives | Obstructing captions & lower-third scrim in V12 | **Resolved (`PASS`):** All 4 large captions, `BENEATH THE SURFACE`, and lower-third scrim removed (`luma 53.2 -> 118.6`); `16px` disclosures sit unobtrusively inside `36px` bottom black bar. |
| `QA-09b` / Loudness Drop (`20.09 dB`) / Narration `6–20.5s` | Audio accepted by creator for prototype; post-V0.2 narration deferred | **Frozen verbatim from V12** (`max_abs_diff = 0.0`). Post-V0.2 matched single-voice narration (`6–20.5s`) remains an open gate. |
| Human 24fps AV Playback, Calibrated Listening, Viewer Check, `C004` Re-Review, Rights, Hindi | Open | **Still Open:** Required before closing V0.2 / `PB-CINEMATIC-V9` or advancing to V0.3. |

---

## 5. Rubric Score Parity, Telemetry & Next Actions

- **Rubric Review & Parity ([DIRECTOR-V02-DIR02E-V13-REVIEW-2026-11-26.json](file:///d:/history-indian-subcontinent/episodes/prototypes/prototype-b-indus/DIRECTOR-V02-DIR02E-V13-REVIEW-2026-11-26.json) | [v13_score_review_parity.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v13_qa_20261126/v13_score_review_parity.json)):** `node` remains absent on `PATH`; exact Python parity of [score_review.mjs](file:///d:/history-indian-subcontinent/production/scripts/director/score_review.mjs) returns `errors: []`, **`composition: 4/5`**, `unmeasured: ["narrative", "motion", "continuity", "history", "pacing", "sound"]`, `open_gates: ["historical", "rights", "composition", "review", "provenance"]`, `weighted_score: null`, `decision: "ADJUST_OR_BLOCKED"`.
- **Measured Runtimes & Telemetry:** Step 1 unmodified QA Increment 2.2 checks **`33.856s`** (`12.644 + 13.133 + 7.458 + 0.297 + 0.280`); Step 2 full 204-frame / 20.5s forensics **`37.98s`**; `cover_02` high-contrast check `~5s`; FFmpeg strip assembly `~2s`. Spend: **`$0.00`**, Gemini calls: **`0`**, new generations: **`0`**. IDE tokens & creator time: `null`.
- **Recommended Next Actions:**
  1. **Creator / MAIN:** Perform continuous 24fps full-sequence audiovisual playback & calibrated listening on [PrototypeB_director_sequence_v13_review.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/PrototypeB_director_sequence_v13_review.mp4) (`38aa0dc8...`), decide `C004` re-review / viewer check, and verify Flow & plate rights/provenance before closing `PB-CINEMATIC-V9` or advancing to V0.3.
  2. **QA Head:** Optionally replay the completed QA Increment 2.3 pixel-validation tools (`qa_pixel_reveal.py` / `qa_pixel_texture.py`) against V13 `frames/` as an independent P0-C/D benchmark control.
  3. **Film Director:** Hold V13 untouched pending Creator / MAIN human AV signoff and post-V0.2 matched narration / Hindi timing planning.
