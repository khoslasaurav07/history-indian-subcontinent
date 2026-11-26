# Prototype B — DIR-02E Independent Quality Supervisor QA Report: V9 vs V11 vs V12 (2026-11-26)

- **Task:** `DIR-02E` (Independent Quality Review and QA Library Validation — V12 candidate)
- **Roles:** Independent Quality Supervisor + Historical Supervisor (`QA Head` owns reusable QA engineering; zero `.blend`/media/QA-library modifications, zero V13 generation, zero approval/hold changes)
- **Parent Git SHA (post-sync):** `be7d5c55293cc24e0215e4e772dcacc54bee804b` (`main` synced with `origin/main`; all untracked/modified local files preserved untouched)
- **Separated Verdicts:**
  - **Technical Repair Verdict (`QA-07`, `QA-08`, `QA-09`, `QA-06b`):** **REPAIRED IN RENDERED OUTPUT & AUDIO METRICS, BUT AUTOMATED `qa_reveal.py` COVERAGE FOR `sump_side_-1.05_7_0` IS `INCONCLUSIVE` (`14/49` MEASURABLE IN `f60–108`) DUE TO A QA-LIBRARY COPLANAR RAY STEP-PAST BUG.** Native consecutive frame inspection (`0062–0096` + `0001/0152/0204`) and a supplementary read-only opaque-only ray diagnostic (`61/61` measurable `f48–108`, `0` candidates) confirm `QA-07` and `QA-08` are visually resolved in V12, and `qa_audio_periodicity.py` confirms `QA-09` (`4.2s` loop) is resolved (`r=0.0415`).
  - **Cinematic / DIR-02E Disposition:** **`ADJUST`** (Do **not** issue `GO_CANDIDATE_ONLY` or advance to V0.3/lock/publication while continuous 24fps human playback, calibrated human-ear listening, independent viewer check, automated `qa_reveal.py` full `sump_side` coverage, `C004` creator re-review, Flow/image-gen rights & provenance, and Hindi timing remain incomplete).
- **Live Notion Reconciliation:**
  - Director task [`424f022467708179adf6c68accdeb1a0`](https://app.notion.com/p/424f022467708179adf6c68accdeb1a0): `In progress`, 0 comments, updated with `DIR-02D — V12 bounded repair pass`.
  - Review gate [`PB-CINEMATIC-V9`](https://app.notion.com/p/424f0224677081dfad71c4ac09aa1954): `Changes Requested`, `Blocking: Yes`, `Human Comments` blank, 3 unresolved creator inline discussions preserved untouched (no duplicate queue item created).
- **Spend:** `$0.00` cash, `0` Gemini API calls, `0` provider credits, `0` new AI generations, `0` deletions/overwrites.

---

## 1. Source Integrity, Frame Completeness, Mapping & Errata

All source integrity checks were executed independently and recorded in [v12_source_integrity.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_source_integrity.json) (`4.31s`):

1. **Candidate MP4 ([PrototypeB_director_sequence_v12_review.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v12_20261126/PrototypeB_director_sequence_v12_review.mp4)):**
   - **SHA256:** `77396ddf04017ede2904358c54cea15546f1a36908efe4985f32569e049850b2` (**matches** expected).
   - **FFprobe / full decode (`1.176s` probe, `0.293s` decode):** `8,296,160` bytes, `20.500000s`, `492` frames, `1280×720`, `24/1 fps`, H.264 High (`3,037,986 bps` video, `3,237,525 bps` total), AAC LC `48 kHz` stereo (`193,266 bps`), **`0` decode errors**.
2. **Blender V12 Source & Raw Frames:**
   - **Blend ([prototypeB_clean_cutaway_v7_detail_v5_20261126.blend](file:///d:/history-indian-subcontinent/production/generated/blender/prototypeB_clean_cutaway_v7_detail_v5_20261126.blend)):** `17,153,135` bytes, SHA256 `36dfe236e498bd2d900aa2944c802dadffa1c6f6b4eaab178ea85fe111baf933`.
   - **Raw PNGs ([frames/](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_clean_cutaway_v7_20261126/frames/)):** `204/204` contiguous `0001.png`–`0204.png`, all verified `1280×720` 8-bit RGB, `0` missing/corrupt/extra files, `0` FFmpeg sequence decode errors (`0.277s`). `0001.png` SHA256 `505998e2cb4a2cf5516d9ff514bb6aa16a4dfd0d05a5694c6475971f81f10216`; `0204.png` SHA256 `94a0e26fc2fb747387f12e8552e0588198437560cb390ec9dd4967ae3e29654c` (match `manifest.json`).
3. **Preserved Baselines & Originals (All SHA256 Verified Unchanged):**
   - V9 MP4 (`22.0s`): `1ad1eff08b00ac829b92a78005ddc8345cf56608c6ad64a940bfe453b9e23b8d`.
   - V11 MP4 (`20.5s`): `50456e4e061fd5288a9feb039676658e4ba7245873b5479803af36943ef08862`.
   - V11 `.blend`: `6e421445303173317405a7b53fecb4296732329ba10fad8bea0005d53393e9b7`.
   - `V11-QA-REGRESSION.json`: `fc68ffc97f5c63577bbf8efba0b3fe297cf1c89636e0577d248c06ca0b0a6f1a`.
   - Flow originals: `S02` (`1bc20827...`), `S04` (`2ef742da...`), `Flow_narrated_test_original.mp4` (`9700d7bc...`).
4. **Source-to-Video Timestamp Mapping (Text-Free MAD `y=100..600`):**
   - `raw f` maps 1:1 to V12 0-based frame `287 + f` (`t = 12.0 + (f - 1)/24`): `0001.png` → `288` (`12.0000s`, MAD `6.6775` vs `36.157` at `287`); `0069.png` → `356` (`14.8333s`, MAD `6.8355`); `0081.png` → `368` (`15.3333s`, MAD `6.8571`); `0096.png` → `383` (`15.9583s`, MAD `6.7356`); `0152.png` → `439` (`18.2917s`, MAD `6.8514`); `0204.png` → `491` (`20.4583s`, inside `20.1–20.5s` fade-to-black, MAD `98.3777` vs `87.3296` at `490`).
5. **`QA-06b` Erratum & V12 `manifest.json` Discrepancy:**
   - **`QA-06b` verified:** V11 `frames_v2/0001.png` (`1baccfbdab211c9c195492faebc09a23ac90c068fd97d9c90b19c16f0da74557`) and `0204.png` (`bb5673a371627d911fed7651552838224ba9499098c0a621049983ed8c42ea21`) match V11 `manifest.json` and the `DIR-02D` V12 repair report erratum; stale hashes remain only in historical [DIRECTOR-V02-DIR02D-V11-BUILD-2026-11-25.md](file:///d:/history-indian-subcontinent/episodes/prototypes/prototype-b-indus/DIRECTOR-V02-DIR02D-V11-BUILD-2026-11-25.md#L16).
   - **Confirmed V12 `manifest.json` discrepancy (`QA-06c`):** [manifest.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v12_20261126/manifest.json#L277) `edit[2].shot` states `"QA-07 immediate-fade vertical lift"`, whereas [prototypeB_clean_cutaway_v7.py](file:///d:/history-indian-subcontinent/production/scripts/blender/prototypeB_clean_cutaway_v7.py#L220-L230), [v12_scene_inspection.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_scene_inspection.json), and rendered frames all prove `V7_explanatory_cover_00..05` keep constant world transforms across all `204` frames (`dy=0.0, dz=0.0`, pure in-place analytical fades).

---

## 2. Independent Automated Regression Validation (Increment 2.1 `remaining-unblocked-v2`)

All QA Head tools ran unmodified (`git diff -- production/scripts/ director/benchmarks/V11-QA-REGRESSION.json` clean) without using `verify_v11_qa_benchmark.py` on V12.

### 2.1 `qa_reveal.py` — Unchanged V11 Contract vs Preserved V11 Known-Bad Benchmark
- **Command (`37.254s`):** `qa_reveal.py --contract director/benchmarks/V11-QA-REGRESSION.json` → [v12_qa_reveal_v11_contract.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_qa_reveal_v11_contract.json)
- **Verified Metadata:** `visibility_decision_version: "remaining-unblocked-v2"`, `source_sha256: 36dfe236...`, `contract_sha256: fc68ffc9...`.
- **Material Policy (`QA-08`, `f152–204`, `6` targets × `53` frames = `318` samples):** **`0` findings** (vs V11 **`318/318`**). All 6 tiles (`ground_2_0`, `ground_1_3`, `ground_1_4`, `ground_1_0`, `ground_3_0`, `ground_3_1`) report exclusively `V4_projected_drain_interior` / `detail_open_ai_plate.png`.
- **Visibility Continuity (`QA-07`, `f60–108`, `49` frames/target) vs V11 Benchmark ([v11_qa_reveal_inc2_1.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_qa_inc2_1_benchmark_20261126/v11_qa_reveal_inc2_1.json)):**

| Target (`f60–108`) | V11 Measurable | V11 Cands | V12 Measurable | V12 Unres | V12 Cands | V11 `f69,76,80,81,84,90,96` Vis | V12 `f69,76,80,81,84,90,96` Vis |
|---|---:|---:|---:|---:|---:|---|---|
| `sump_side_-1.05_7_0` | `49/49` (`0` unres) | `6` (`f77–78,81–84`) | **`14/49`** (`f60–73`) | **`816`** (`f74–108`) | `0` (**INCONCLUSIVE**) | `0, 10, 12, 3, 7, 26, 73` | `0, 195*, 236*, 249*, 284*, 346*, 410*` |
| `drain_wall_-1.8_-0.95_1_3` | `49/49` (`0` unres) | `4` (`f87–90`) | `49/49` | `0` | `0` (`PASS`) | `15, 27, 68, 66, 53, 29, 93` | `106, 102, 97, 99, 99, 94, 93` |
| `drain_wall_-1.8_-0.95_2_3` | `49/49` (`0` unres) | `1` (`f90`) | `49/49` | `0` | `0` (`PASS`) | `2, 26, 86, 83, 73, 46, 92` | `110, 103, 101, 102, 100, 94, 92` |
| `drain_wall_-1.8_-0.95_3_3` | `49/49` (`0` unres) | `0` (below `0.5` drop) | `49/49` | `0` | `0` (`PASS`) | `0, 8, 104, 102, 92, 63, 96` | `109, 105, 104, 103, 103, 100, 96` |
| `drain_wall_-1.8_-0.95_4_4` | `49/49` (`0` unres) | `8` (`f83–90`) | `49/49` | `0` | `0` (`PASS`) | `53, 94, 91, 78, 38, 0, 329` | `374, 363, 357, 356, 350, 338, 329` |

*\*Note: `sump_side_-1.05_7_0` in V12 had `2–47` unresolved rays per frame across `f74–108` (`11` of `260` eligible at `f81`); `reocclusion_candidates()` skipped all `35` frames (`f74–108`) because `row["unresolved"] > 0`.*

- **Root Cause of `sump_side_-1.05_7_0` `14/49` Coverage Gap (Proven Read-Only at `f81`):** Because V12 keeps `V7_explanatory_cover_04` in place (`dy=0, dz=0`), its face sits coplanar with `sump_side_-1.05_7_0` within `±1e-6 m`. Once `cover_04`'s `V5_visibility` drops below `0.5` at `f74`, `qa_reveal.py:L155` (`front_object`) skips `cover_04` by advancing `(location - origin).length + 0.00001` (`1e-5 m`), stepping **past** `sump_side_-1.05_7_0` and returning `front = None` (`unresolved += 1`). Worse, `qa_reveal.py:L300` still emitted `status: "NO_CANDIDATES_IN_SAMPLES"` because `14` earlier frames (`f60–73`) had `unresolved == 0`. **Automated `qa_reveal.py` certification of `sump_side_-1.05_7_0` (`f74–108`) is therefore `INCONCLUSIVE`.**

### 2.2 Adapted Expanded Contract (`f18–108` & `f1–204`) + Supplementary Read-Only `sump_side` Diagnostic
- **Adapted Contract ([v12_qa_reveal_expanded_contract.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_qa_reveal_expanded_contract.json) → [v12_qa_reveal_expanded.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_qa_reveal_expanded.json), `48.058s`):**
  - *Differences from `V11-QA-REGRESSION.json` (original preserved):* Expanded visibility window from `f60–108` (`49` frames) to `f18–108` (`91` frames) to cover V12's earlier `cover_00..05` fades (`18–94`); expanded blockers from `cover_03,04` to all six `V7_explanatory_cover_00..05`; expanded material rules from `f152–204` to `f1–204` requiring `detail_open_ai_plate.png` and added `covered_continuation_2.25_0` (`f1–204`, requiring `detail_covered_ai_plate.png`). Thresholds (`pixel_step=2`, `min_hits=2`, `opaque_threshold=0.5`, `relative_drop=0.5`, `blocker_gain=0.15`) unchanged.
  - *Results:* `material_findings: 0` across `1,428` samples (`7` objects × `204` frames); `drain_wall_1_3/2_3/3_3` `91/91` measurable (`0` unres, `0` cands); `drain_wall_4_4` `90/91` measurable (`1` unres at `f56` touching fading `cover_02`, `0` cands); `sump_side_-1.05_7_0` `26/91` measurable (`f48–73` measurable, `f18–47` offscreen, `816` unres `f74–108`, `0` cands).
- **Supplementary Read-Only Opaque-Only Diagnostic ([v12_sump_opaque_diag.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_sump_opaque_diag.json), `5.340s`):** Hiding meshes with `opaque_proxy < 0.5` in memory (no save) to prevent the `1e-5` coplanar step-past returned **`61/61` measurable frames (`f48–108`, `0` unresolved)**, `vis: 0→1→2→3` (`f71–73`), jumping to `175/175` (`100%`) at `f74` and growing monotonically to `439/439` at `f96`, with **`0` re-occlusion candidates**. *(Clearly labeled supplementary geometric proof, not an official `qa_reveal.py` pass.)*

### 2.3 `qa_scene.py` and `qa_audio_periodicity.py`
- **`qa_scene.py` (`2.069s` inventory, `11.013s` 204-frame contract):** `791` objects, `[1, 204]`, **`0` `Material.use_nodes` DeprecationWarnings** on Blender 5.2.3 LTS. `static_changes: 0` ([v12_scene_inspection.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_scene_inspection.json)); `surface_contact_candidates: 5,304` (vs V11 `2,708`, expected because in-place `cover_00..05` remain resting at their initial contacts across all 204 frames while fading).
- **`qa_audio_periodicity.py` (`1.161s` total):**
  - V12 ambience `6.5–19.0s` ([v12_qa_audio_periodicity.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_qa_audio_periodicity.json)): **`NO_CANDIDATE`**, best `r = 0.041465` at `lag = 2.1879s`, `rms_dbfs = -37.68` (vs V11 `PERIODICITY_CANDIDATE`, `r = 0.999861` at `4.2s`).
  - V12 hook control `0.0–6.0s` ([v12_qa_audio_periodicity_hook_ctrl.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_qa_audio_periodicity_hook_ctrl.json)): **`NO_CANDIDATE`**, best `r = 0.079141` at `lag = 2.0361s`.

---

## 3. Actual Rendered Appearance & Pixel-Flip Comparison

Inspected all `35` consecutive native frame crops `0062–0096` ([v12_zoom_62_96_step.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_zoom_62_96_step.png)), V11-vs-V12 early diff strip `0001/024/030/036` ([v12_early_diff_f001_024_036.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_early_diff_f001_024_036.png)), `0126–0136` + `0152/0204` rim comparison ([v12_zoom_126_136_152_204.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_zoom_126_136_152_204.png)), and `17` full-resolution V12 raw PNGs (`0001, 0024, 0036, 0062, 0069, 0074, 0077, 0081, 0084, 0092, 0096, 0126, 0132, 0136, 0152, 0188, 0204`) plus V11 `0001/0204`. All metrics saved in [v12_visual_metrics.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_visual_metrics.json) (`9.679s`).

1. **Bottom Sump Brick (`sump_side_-1.05_7_0`) & Drain Wall Bricks (`0062–0096`, incl. `0081` & `drain_wall_3_3`):**
   - **Resolved (`Frames/0062–0096`):** `cover_03` (`f52–74`), `cover_04` (`f62–84`), and `cover_05` (`f72–94`) dissolve monotonically in place (`dy=0, dz=0`). Neither `sump_side_-1.05_7_0` (at `f81` or adjacent frames) nor `drain_wall_1_3`/`2_3`/`3_3`/`4_4` ever pops in and disappears.
   - **Coplanar z-fighting check (`x=460..560, y=680..720`, `f62–96`):** Mean luminance transitions smoothly from `168.32` (`f62`) to `110.59` (`f84`), then `110.63 → 109.21` (`f85–96` under camera pullback), with zero single-frame spikes or rendering speckles.
2. **Rear & Outer Sump Material Appearance (`0152–0204`):**
   - **Resolved:** V11's pale rectangular cover-plate patch behind the rear-left sump (`ground_2_0`) and the pale vertical cutaway flap on the outer-right sump wall (`ground_1_3`/`ground_1_4`) are **completely eliminated** in `0152.png` and `0204.png`. Both borders render clean terracotta earth and exposed brick rims.
3. **Frame-1 Open-Plate Assignment & Texture Seams (`0001–0036`):**
   - **Intentional change / clean result (no confirmed defect):** Assigning `detail_open_ai_plate.png` from frame 1 produces an early pixel diff vs V11 along the cover borders (`f001` `rear_left_rim_mad: 7.931, max 89.0`; `outer_right_rim_mad: 3.407, max 102.0`). Visual inspection of `0001.png` vs V11 `0001.png` shows this actually *removes* V11's pale cover bleed on the outer-right border (`ground_1_3`/`1_4`) and exposes a clean, continuous ~6–12 px orange brick rim along the left edge of `cover_03`/`04`, matching `cover_05`'s brick curb. No broken seam appears before, during, or after the reveal.
4. **In-Place Analytical Cutaway Comprehension & Cycles `24`-Sample / `max_bounces=1` Quality:**
   - **Intentional change:** In-place analytical dissolves read cleanly as an architectural X-ray/cutaway rather than moving stone blocks hovering in space. (Only the `15.6–19.8s` caption text `"Covers lifted here..."` still references lifting — minor editorial mismatch.)
   - **Lighting & noise (`24` samples, `max_bounces=1` vs V11 `32` samples, `max_bounces=2`):** Unaffected courtyard wall (`x=750..1200, y=50..350`) is only `1.02–2.55` luma darker (`~1–2%`) with identical Laplacian noise std (`10.513` vs `10.581` at `f1`; `11.271` vs `11.297` at `f204`). Recessed drain interior (`x=360..480, y=420..540`) is `4.54–5.99` luma darker (`~3.4–4.4%`, expected from `diffuse_bounces 1→0`), with equal or lower Laplacian std (`6.587` vs `6.838` at `f1`; `12.536` vs `12.367` at `f204`) and no visible OIDN blotching or fireflies.
5. **Identical-Method Pixel-Flip Comparison (BT.601 luma `|ΔL| >= 4.0`, adjacent sign reversal):**

| Window | ROI | V11 `flips>=4` (`max`) | V12 `flips>=4` (`max`) | V11 `MAD` | V12 `MAD` | Interpretation |
|---|---|---:|---:|---:|---:|---|
| `0001–0036` | `drain_primary` (`320..820,260..620`) | `1` (`4`) | **`0`** (`2`) | `0.6024` | `0.6095` | Clean (`cover_00` in-place fade) |
| `0024–0036` | `drain_primary` | `0` (`2`) | **`0`** (`2`) | `0.9688` | `0.9819` | Clean |
| `0060–0072` | `drain_primary` | `2,017` (`9`) | **`0`** (`3`) | `3.1545` | `2.3296` | **100% eliminated** (`cover_03`/`04` no longer sweep) |
| `0069–0096` | `drain_primary` | `10,459` (`12`) | **`28`** (`5`) | `3.4224` | `2.2691` | **99.73% reduction** (remaining `28` from normal pullback over brick edges) |
| `0062–0096` | `sump_rim_lower` (`220..700,480..720`) | `14,746` (`12`) | **`456`** (`9`) | `4.5811` | `3.7260` | **96.91% reduction** |
| `0126–0136` | `drain_primary` / `sump_rim_lower` | `2` (`4`) / `27` (`4`) | `1` (`4`) / `27` (`4`) | `2.267` / `3.638` | `2.151` / `3.165` | Clean (`ground_2_4` fade + pullback) |
| `0152–0204` | `drain_primary` | `1` (`4`) | **`0`** (`3`) | `0.6873` | `0.6592` | Clean |
| `0188–0204` | Both ROIs | `0` (`0`) | **`0`** (`0`) | `0.0001` | `0.0000` | Zero static flicker |

*(Note: V12 repair report's `98` vs `2,817` used a different channel/aggregation than our `28` vs `10,459` (`0069–0096`) / `2,017` (`0060–0072`); under identical parameters, V12 reduces `0069–0096` `flips>=4` by `99.73%`.)*

---

## 4. Audiovisual & Cinematic Review

Inspected V12 native 720p stills (`3.0, 5.958, 6.5, 11.958, 12.0, 13.4, 15.333, 15.8, 18.5`, plus extracted [v12_native_19.2.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_native_19.2.png)), [keyframes.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v12_20261126/keyframes.png), deterministic AV metrics ([v12_av_metrics.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_av_metrics.json), `1.732s`), and multimodal screening of V12 MP4 + extracted [v12_ambience_5_20_5.wav](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_ambience_5_20_5.wav). **Continuous 24fps human playback and calibrated listening were NOT performed (`motion: false`, `audio: false`).**

- **Flow-to-Blender transition at `12.0s`:** Text-free `YDIF` peak at `12.0s` is `31.7285` (virtually identical to V11 `31.6903` and V9 `30.4186`, with much calmer surrounding motion `mean 3.491` vs V9 `6.964`). Scale and camera angle match `11.958s` well, though a lighting/rendering shift from sunlit Flow AI to schematic Cycles CG remains noticeable. At `6.0s`, the `0.3s` dip-to-dark bridge keeps peak `YDIF` at `17.8838` (vs V9 hard jump `39.6311`).
- **In-place reveal naturalness & final caption (`15.6–19.8s`, [v12_native_19.2.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_native_19.2.png)):** Dissolving covers read clearly and cleanly; `26px` white Arial on `black@0.62` (`y=633`) and `20px` `#EAEAEA` disclaimer in the `36px` bottom letterbox (`y=692`) have high legibility and clear hierarchy. *Residual layout/text notes (minor):* the full-width lower-third scrim (`y=616..676`, `12.3–19.8s`) dims the lower half of the open sump pit, and `"Covers lifted here only to explain the arrangement."` literally describes lifting rather than in-place fading.
- **Audio (`ebur128`, `silencedetect`, spectral/envelope check):** `I = -17.7 LUFS`, `LRA = 21.1 LU`, `TP = -3.3 dBFS`, **`0` silence events** (`-55 dB / 0.5s`).
  - **Post-hook drop (`QA-09b`, persists):** Speech hook (`1–4s`) averages `-18.05 dBFS` RMS; post-hook ambience (`6–19s`) averages `-38.14 dBFS` RMS — a **`20.09 dB` level drop** (`LRA 21.1 LU`), reflecting the deliberate **absence of narration after ~`5.7s`** (still deferred to post-V0.2 matched single-voice narration).
  - **3-segment ambience (`5.0–20.5s`):** `S04` (`6–10.8s`) retains gentle distant bird chirps (`11.3–24.6%` energy `>2500 Hz` at `7.1–8.5s`); `S02` (`10.8–15.6s`, `lowpass=1200 Hz`) and reversed `atempo=0.90` `S02` (`15.6–20.5s`, `lowpass=1100 Hz`) contain **`<=0.9%` energy `>2500 Hz`**, avoiding high-frequency reversed bird chirps. Multimodal WAV screening detected **no unexpected speech fragments** after `5.7s`, though soft low-mid courtyard footsteps/thuds (`300–1100 Hz`, `-22` to `-23.5 dBFS` peak at `13.7/14.3/16.8s`) appear played in reverse in `15.6–20.5s` (subtle/unverified without human listening).

---

## 5. V9 vs V11 vs V12 Comparison & Defect Status Register

| Defect / Gate ID | V9 Baseline (`22.0s`) | V11 Baseline (`20.5s`) | V12 Candidate (`20.5s`) | Per-Defect Status |
|---|---|---|---|---|
| `QA-01` (EEVEE drain flicker & `cover_00`/chute clip) | Open (`1,026` max flips) | Partially closed (fixed, but `QA-07`/`08` introduced) | Clean Cycles analytical fades; `0` flips `0001–0036` / `0188–0204` | **Resolved** |
| `QA-02` (`12–15s` shaky crop & `6s` hard cut) | Open (`YDIF 39.63` at `6s`) | Fixed (`0.3s` dip `17.88`, matched `12s` scale) | Preserved; `12s` Flow→CG lighting jump remains | **Resolved** (CG jump noted) |
| `QA-03` (Pink noise / silence dropout) | Open (`-58 dBFS` pink noise) | Eliminated silence, introduced `QA-09` loop | `0` silence; non-repeating bed (`-38.14 dBFS`) | **Resolved** |
| `QA-04` (Text contrast & slab-text collision) | Open (`2/5`) | Fixed (`black@0.62` scrims, `20px` letterbox) | Preserved; scrim overlaps lower sump (`y=616..676`); `"lifted"` wording | **Resolved** (minor wording/scrim note) |
| `QA-05` (Static dead tail) | Open (`~2.7s` static tail) | Fixed (`0.27s` settle + `0.4s` fade) | Preserved (`0` flips `0188–0204`) | **Resolved** |
| `QA-06` / `QA-06b` (Manifest / V11 hash erratum) | Stale V10 manifest | `QA-06b` stale `frames_v2` hashes in build MD L16 | `QA-06b` erratum documented; **new `QA-06c`**: V12 `manifest.json` says `"vertical lift"` instead of in-place fade | **`QA-06b` Resolved; `QA-06c` Regressed (Minor doc)** |
| `QA-07` (`f69–96` brick re-occlusion & `f81` sump edge) | N/A | **Confirmed Major** (`19` cands, `f81` `7→0`) | Rendered frames `0062–0096` & opaque-only diag (`0` cands) clean; official `qa_reveal.py` **`INCONCLUSIVE` on `sump_side`** (`14/49`) | **Resolved visually & geometrically; automated `qa_reveal` partial coverage** |
| `QA-08` (`ground_2_0/1_3/1_4/...` cover remnants) | N/A | **Confirmed Major** (`318/318` hits `f152–204`) | `0/1428` findings (`qa_reveal.py` `f1–204`) + clean `0152/0204` rims | **Resolved** |
| `QA-09` (`4.2s` looped `S04` ambience + `20 dB` drop) | N/A | **Confirmed Minor–Major** (`r=0.9999`, `LRA 20.7`) | Loop eliminated (`r=0.0415`); `20.09 dB` post-hook drop (`LRA 21.1`) & reversed `S02` footsteps unverified by human ear | **Loop Resolved; Loudness drop Persists; Reversed timbre Unknown** |
| **Human AV / Viewer / Rights / `C004` / Hindi** | Open | Open | Still unverified (`motion/audio/viewer/rights: false`) | **Unknown / Open** |

**Classification of New V12 Observations:**
- **Intentional changes:** In-place analytical cover fades (`dy=0, dz=0`); frame-1 `detail_open_ai_plate.png` assignment exposing clean brick border; `24`-sample / `max_bounces=1` render (`3.4–4.4%` darker drain interior, equal noise); 3-segment non-repeating ambience.
- **Confirmed minor defect (`QA-06c`):** `manifest.json` `edit[2].shot` incorrectly describes `"QA-07 immediate-fade vertical lift"` instead of in-place analytical fades.
- **Suspected minor editorial/layout notes (non-blocking for technical QA):** `15.6–19.8s` caption `"Covers lifted here..."` wording vs in-place dissolve; lower-third scrim (`y=616..676`) overlapping lower half of open sump pit.
- **Unknowns:** 24fps continuous playback feel (`motion: false`), human-ear reaction to `20.09 dB` drop & reversed `S02` footsteps (`audio: false`), viewer comprehension without `6–20.5s` narration (`viewer_check: false`), `C004` re-review, Flow/plate rights, Hindi timing.

---

## 6. QA Library Performance, Limitations & Tooling Findings for QA Head

1. **Coplanar Ray Step-Past Bug (`qa_reveal.py:L155`) — CONFIRMED TOOLING FAILURE:** When a faded mesh (`vis < 0.5`) stays coplanar (`±1e-6 m`) with a target (`V7_explanatory_cover_04` over `sump_side_-1.05_7_0`), `front_object()` advances `(location - origin).length + 0.00001`, overshooting the target and returning `None` (`816` unresolved rays in `f74–108`). *Suggested fix:* Exclude non-opaque (`opaque_proxy == False`) objects or advance only `1e-7` / re-test target `tree.ray_cast` depth without skipping past `depth + 0.0001`.
2. **Partial-Coverage Status Masking (`qa_reveal.py:L300, L333`) — CONFIRMED TOOLING FAILURE:** When `unresolved > 0` skips `35/49` frames (`f74–108`), `status` still reports `"NO_CANDIDATES_IN_SAMPLES"` whenever `measurable >= 1`, and stdout prints `"visibility_candidates": 0` with no coverage ratio. *Suggested fix:* Fail or return `"PARTIAL_COVERAGE_INCONCLUSIVE"` whenever `measurable_frames < total_rule_frames` or `unresolved > 0`.
3. **Contract Schedule Drift & `drain_wall_3_3` Sensitivity:** `V11-QA-REGRESSION.json` (`f60–108`, blockers `cover_03/04`) misses earlier V12 fades (`cover_00–02`, `f18–59`), requiring an adapted contract; additionally `drain_wall_3_3` had `0` V11 candidates under `relative_drop=0.5` despite creator/native visibility drop, warranting threshold review.
4. **Audio Transform Blind Spot (`qa_audio_periodicity.py`):** Forward waveform Pearson correlation reports `r=0.0415` on V12 and `r=0.0682` (even reversed/un-tempoed `r=0.0548`) when a clip is reversed + `atempo=0.90` + lowpassed, so sample-level correlation cannot detect perceptually similar reversed ambient textures.
5. **`Material.use_nodes` Verified Resolved; `node` Absence Persists:** `qa_scene.py` ran with `0` `Material.use_nodes` deprecation warnings on Blender `5.2.3 LTS`. `node` remains absent on `PATH`, so `score_review.mjs` required an independent Python parity calculation ([v12_score_review_parity.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_dir02e_v12_qa_20261126/v12_score_review_parity.json)).

---

## 7. Rubric Scoring, Governance Preservation, Coverage & Telemetry

- **Review JSON & Parity Check:** [DIRECTOR-V02-DIR02E-V12-REVIEW-2026-11-26.json](file:///d:/history-indian-subcontinent/episodes/prototypes/prototype-b-indus/DIRECTOR-V02-DIR02E-V12-REVIEW-2026-11-26.json) verified via exact Python parity of [score_review.mjs](file:///d:/history-indian-subcontinent/production/scripts/director/score_review.mjs): `errors: []`, **`composition: 4/5`** (up from V9 `2/5` and V11 `3/5`), `unmeasured: ["narrative", "motion", "continuity", "history", "pacing", "sound"]`, `open_gates: ["historical", "rights", "composition", "review", "provenance"]`, `weighted_score: null`, `decision: "ADJUST_OR_BLOCKED"`.
- **Governance Preserved:** `PB-CINEMATIC-V9` (`Changes Requested`, 3 unresolved creator discussions), `A009`/`A010` holds, `C001`/`C004`/`C007`/`C008`/`C009` claim boundaries, `C004` re-review requirement, Flow/plate rights/provenance gates, and Hindi timing requirement all preserved untouched; zero duplicate review rows created.
- **Telemetry:**
  - **Environment:** Gemini 4 Neon (High) via Antigravity IDE | Blender `5.2.3 LTS` (`e13b728c6880`) | `.venv` Python `3.12.10` (`numpy`, `google-genai 3.6.1`) | FFmpeg/FFprobe | `node` absent.
  - **Tool runtimes:** Step 1 integrity `4.31s`; `qa_reveal.py` (V11 contract) `37.254s`; `qa_reveal.py` (expanded) `48.058s`; `run_sump_opaque_diag.py` `5.340s`; `qa_scene.py` inventory `2.069s` + contract `11.013s`; `qa_audio_periodicity.py` `1.161s`; Step 3 visual metrics `9.679s`; Step 4 AV metrics `1.732s` (total measured tool time `~120.6s`).
  - **Cost / Tokens / Time:** `$0.00` spend, `0` Gemini API calls, `0` new generations; IDE tokens `null`; creator active time `null`; agent wall-clock `~12` minutes (`2026-11-26 10:28–10:40 CST`).

---

## 8. Recommended Next Actions

1. **To QA Head:** Fix the `qa_reveal.py:L155` coplanar `advance = +0.00001 m` step-past bug and `qa_reveal.py:L300` partial-coverage masking (`unresolved > 0` / `measurable < expected` must return `PARTIAL_COVERAGE_INCONCLUSIVE` instead of `NO_CANDIDATES_IN_SAMPLES`); consider a Python parity helper for `score_review.mjs`.
2. **To Creator / Film Director (`ADJUST`, no autonomous V13):** Perform continuous 24fps human playback + calibrated human-ear listening (checking the `20.09 dB` post-hook drop and `15.6–20.5s` reversed `S02` ambience) and independent viewer check on V12; correct the minor `manifest.json` `edit[2].shot` wording (`QA-06c`) and decide whether `"Covers lifted..."` / lower-third scrim placement needs adjustment or can ride into the post-V0.2 matched narration pass (`6–20.5s`).
3. **To MAIN:** Keep `V0.2` active (`ADJUST`) until human AV/viewer checks, `qa_reveal.py` full `sump_side` coverage, `C004` re-review, Flow/image-gen rights/provenance, and Hindi timing are resolved.
