# V0.4 Pilot `DIR-04A-EXEC` — Independent Quality Supervisor Review (2026-11-27)

- **Role & Routing (`DIR-D013`):** Independent Quality Supervisor read-only audit of `DIR-04A-EXEC` (`37d4c7099939dbf0b5b160838c810aaefef0afa7`, decision `DIR-D012`), routed to **QA Head (`DIR-04A-QA`)** for formal candidate clearance to **MAIN** (no self-certification, no direct bypass to `MAIN`).
- **Audit Scope & Spend:** `$0.00` incremental spend, `0` new Blender renders, `0` paid API calls, `0` QA-library edits, `0` production/script/media edits, `0` deletions/overwrites (`ide_tokens: null`, `creator_active_minutes: null`).
- **Verdict to QA Head (`DIR-04A-QA`):** **`PASS` on bounded Path A multi-shot technical & continuity verification** (recommend scoped candidate clearance to `MAIN` with explicit non-blocking notes and deferred human-playback/audio/viewer/P0-C boundaries intact).

---

## 1. Raw-Byte (and LF-Normalized) SHA256 Verification & Baselines

| Artifact | Verified Raw-Byte SHA256 | Verification / LF-Normalized SHA256 |
|---|---|---|
| Frozen `V13` MP4 (baseline) | `38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728` | Matches baseline (untouched) |
| Frozen `DIR-03A` `.blend` (baseline) | `bae22faf3210065278abd527d19ab5232e51dca324f1c47b23f6f7815c710f36` | Matches baseline (untouched) |
| Frozen `DIR-03A` MP4 (baseline) | `34a7ea1b3686a71e040afaadf7cd381fe69cd75a9b07b16acfb2684c8989d4da` | Matches baseline (untouched) |
| Hardened `DIR-03A` `.blend` (base) | `fa5322dd3e4848bd9e6b46359849f5fa6b70d47f3c7a4f83953e450c15c4720e` | Matches baseline (unchanged post-Blender inspection) |
| Reused `DIR-03A` `S02` PNGs (`0001..0096.png`) | `0001`: `0867fa79...` / `0096`: `d2c39978...` | **`96/96` match** `source_frames_sha256_manifest.json` (`0` mismatches) |
| [DIR-04A-EDL-PLAN-v4.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-04A/DIR-04A-EDL-PLAN-v4.json) | `16715ec760272e44996e8e61e0809920617ba6f13860ccc3862801d963c9050a` | Matches report (LF identical) |
| `S01` / `S03` `qa_scene` Contracts | `6c057990448b204e579071deda67e51e7f70fa2830fd2188be6cc79e1d20fec5` | Matches report (both identical, LF identical) |
| [pilot_dir04a_shots_v3.py](file:///d:/history-indian-subcontinent/production/scripts/blender/pilot_dir04a_shots_v3.py) | `8aa5a822c2e436fe485c005febe6f0406eedb51c2f972b157e8fd2c8c29ce6db` | Matches report (LF identical) |
| [pilot_dir04a_assemble_v2.py](file:///d:/history-indian-subcontinent/production/scripts/video/pilot_dir04a_assemble_v2.py) | `a2f83e6ba8fee44935358eb070c9242afaf53d1ee9ed297e64d0bab3b3cfc71c` | Matches report (LF identical) |
| `S01` `.blend` (`pilot_dir04a_s01_establishing_v1_20261127.blend`) | `93751450b77739e5683a410ceaf9429a1a66cae3ef44c1992368d7be42a8b35a` | Unchanged pre/post-inspection; `72` PNGs (`0001`: `24b33ae8...`, `0072`: `84f69257...`) |
| `S03_v3` `.blend` (`pilot_dir04a_s03_detail_v3_20261127.blend`) | `815a301fe271a40412e134e58d547c1a71e947f9aeb58530ad6e46315183b6f8` | Unchanged pre/post-inspection; `72` PNGs (`0001`: `c405c606...`, `0072`: `457aa566...`) |
| **Candidate MP4** ([DIR04A_multishot_schematic_v2.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/DIR04A_multishot_schematic_v2.mp4)) | **`328196f8612478fb7f7521bf15ad4feda268fb0b29413f3a69fc6518b40e2d68`** | `1,538,443` bytes, `240` frames @ `24/1` fps, `10.000000s`, `0` audio streams |
| `en_timing.srt` / `hi_timing.srt` | `6fe96222...` / `891271cf...` | LF: `e8d40650...` / `0effd81e...` (match report) |
| `source_frames_sha256_manifest.json` / `continuity_diagnostics.json` | `eed45c8f...` / `8c5718a0...` | LF: `50aa7d8c...` / `7b81c8e4...` (match report) |
| `manifest.json` | `18d69c866cd3a0bcc7932c850aa58db238c1817cd9fe21574691c1e4fd3531bc` | LF: `cfad3584fbf71cb145f4b656e34c27f3fb506083c81b4b25f10e925a4c2fb686` |
| **3-Way `qa_scene.py` `S01`** (`2.202s`, `rc=0`) | **`370ea936c28d19481ea25fe64669f36b6582085a0d6300ae2147b9ed41fe94d1`** | **3-way raw-byte bit-exact** (`run1 == run2 == indep`; LF `806ca480...`; `72f`, `0` static/contacts) |
| **3-Way `qa_scene.py` `S03_v3`** (`2.041s`, `rc=0`) | **`20d966b6e85cd18883ecf123ff966180503bcdb8a3a1f25bcc5133a6c71084e0`** | **3-way raw-byte bit-exact** (`run1 == run2 == indep`; LF `e9d99f1c...`; `72f`, `0` static/contacts) |

---

## 2. Independent Blender Read-Only Inspection & `qa_scene.py` Verification

- **Execution (`1.796s`, `--python-exit-code 2`, read-only on `S01`, `S02` ref `fa5322dd...`, `S03_v3`):**
  - **Template Hygiene (`L008`/`L009`):** All 3 `.blend`s confirm `use_sequencer = False`, `0` VSE strips, `0` images, `0` libraries, `0` `TEX_IMAGE`/`UVMAP` nodes, empty `cover_uv_layers`, `CYCLES`/`GPU`/`1280×720`/`24fps`/`24` samples/`OPENIMAGEDENOISE`/`sRGB`/`Standard`, and identical `pilot_world` / `pilot_sun` (`3.4`) / `pilot_fill` (`55.0`).
  - **Projected Landmarks & Screen Direction:** Across sampled frames (`S01`/`S03_v3` `1,18,36,54,72`; `S02` `1,48,96`), `0.0 < bay_01.x < bay_02.x < bay_03.x < 1.0` and `bays_in_active_y = true` hold on every frame.
  - **Active-Picture Corners & Cut Azimuths:** `S01` (`f1..72`) and `S03_v3` (`f1..72`) hit opaque mesh on **`4/4` active corners** (`0` horizon slivers). Cut azimuth separation is **`35.08° > 30°`** (`S01 f72 -> S02 f1`) and **`56.788° > 30°`** (`S02 f96 -> S03 f1`).
  - **Full 72-Frame Cover State:** `S01` (`72/72` frames) `cover_01..03 == 1.0` (`0` anomalies); `S03_v3` (`72/72` frames) `cover_01..03 == 0.0` (`0` anomalies).

---

## 3. FFprobe, 240-Frame Continuity, Parity, Timing & Visual Audit (`10.318s`)

- **Stream & Decode Integrity:** `ffprobe` confirms `1` stream (`h264` High, `yuv420p`, `1280×720`, `24/1` fps, `240` read frames, `10.000000s`, `0` audio streams); `ffmpeg -v error -f null -` returned `0` with empty stderr.
- **240-Frame Continuity & Boundary Stats:** Cut 1 (`f72->f73`) active MAE = **`0.092301`**, Cut 2 (`f168->f169`) active MAE = **`0.090516`**; intra-shot 1-frame active MAEs (`S01 f7..72`: `0.000123–0.003666`, `S02 f73..168`: `0.000037–0.009200`, `S03 f169..234`: `0.000182–0.003631`) confirm zero duplicate frames; `min_active_luma_f7_to_f234 = 0.50525` (`0` black flashes; Film Director's `0.49262` reflects unweighted RGB mean vs Rec.709). Recomputed cut-boundary stats (`f072`, `f073`, `f168`, `f169`) match `continuity_diagnostics.json` identically.
- **EDL-to-MP4 & Preview-to-Full Parity:** 10-frame EDL-to-MP4 active-crop parity (`f10, 36, 72, 73, 105, 140, 168, 169, 205, 230`) yields `MAE = 0.002132–0.003482` (`< 1/255`). 18-frame preview-to-full parity (`9` `s01_preview` + `9` `s03_preview`) yields `MAE = 0.0` (`max_abs = 0.003922`, `1/255` rounding only).
- **Disclosure Bar & Visual Inspection:** Across all `240` frames, bottom disclosure bar (`y=684..720`) `max_mae_vs_f72 = 0.000854` (`< 1/255`), top letterbox `max_u8 = 8`. Inspected [all_frames_240.png](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/all_frames_240.png), [cut1_boundary_f70_75.png](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/cut1_boundary_f70_75.png), [cut2_boundary_f166_171.png](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/cut2_boundary_f166_171.png), [keyframes_9.png](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/keyframes_9.png), [dir04a_native_f001.png](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/dir04a_native_f001.png), and [dir04a_native_f240.png](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/dir04a_native_f240.png): crisp stable `SCHEMATIC TEST — NOT A HISTORICAL RECONSTRUCTION` bar, smooth `S01`→`S02`→`S03` arcs, clean cut matching, and readable fade boundaries.
- **EN / HI Timing & Caps:** All 3 SRT cues (`0.35–2.65s`, `3.30–6.70s`, `7.25–9.55s`) match `DIR-04A-EDL-PLAN-v4.json` verbatim, fit inside unchanged cut cushions (`EN 1.75/2.55/1.75s`, `HI 2.10/3.05/2.10s`), and keep `estimates_measured: false`. Render wall time `456.64s <= 720.0s` cap (`144` new frames, `2/2` assembly passes).
- **Non-Blocking Minor Observations:** (1) `DIR-04A-EDL-PLAN-v4.json` `shots[1]["source_frames_manifest"]` points to `pilot_dir04a_20261127/source_frames_sha256_manifest.json` (`exists: false`) rather than `assembly_v2/source_frames_sha256_manifest.json`; (2) `fade=t=out:st=9.75:d=0.25` leaves `f240` active luma at `0.0813` (`~1/6` brightness, standard FFmpeg behavior); (3) `S02` inherits top-corner horizon misses (`f1`/`f48` `tl`/`tr`, `f96` `tl`) from frozen `DIR-03A`; (4) `node` confirmed absent on `PATH` (`null`).

---

## 4. Explicit Limitations & Mandatory `DIR-D013` Handoff Summary

- **Explicit Limitations:** `continuous_24fps_human_playback: false`; `audio_validated: false` (Path A intentionally silent `-an` — `ebur128`, `silencedetect`, `qa_audio_periodicity.py`, real EN/HI voice timing, and calibrated human listening are **deferred / NOT_VALIDATED**); `viewer_comprehension: UNKNOWN`; `P0-C: PARTIAL_COVERAGE_INCONCLUSIVE` on `DIR-03A-HARDEN` (not transferred to `DIR-04A`); `P0-D: N/A`; `ide_tokens: null`; `creator_active_minutes: null`. Preserved `V13` (`38aa0dc8...`), `DIR-03A` (`bae22faf...`/`34a7ea1b...`), `DIR-03A-HARDEN` (`fa5322dd...`), `A009`/`A010` holds, and Notion `PB-CINEMATIC-V9`/`C004` untouched.
- **Evidence Folder:** `production/generated/validation/pilot_dir04a_independent_qa_20261127/` (`indep_s01_qa_scene.json`, `indep_s03_qa_scene.json`, `indep_blend_inspect.py`/`.json`, `indep_verify_all.py`/`.json`).
- **Handoff Summary (`DIR-D013`):**
  - **Task ID:** `DIR-04A-QA` (Independent Quality Supervisor review of `DIR-04A-EXEC`)
  - **Owner:** Independent Quality Supervisor
  - **Deliverables:** [DIR-04A-INDEPENDENT-QA-REVIEW-2026-11-27.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-04A/DIR-04A-INDEPENDENT-QA-REVIEW-2026-11-27.md), [DIR-04A-INDEPENDENT-QA-REVIEW-2026-11-27.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-04A/DIR-04A-INDEPENDENT-QA-REVIEW-2026-11-27.json), isolated evidence under `production/generated/validation/pilot_dir04a_independent_qa_20261127/`
  - **Status:** **INDEPENDENT QA COMPLETE — `PASS` (bounded Path A multi-shot technical/continuity scope; not yet formally cleared by QA Head)**
  - **Next Recipient:** **QA Head (`DIR-04A-QA`)** for formal candidate clearance disposition → **MAIN**
  - **Blockers / Open Gates:** Pending **QA Head (`DIR-04A-QA`)** formal clearance & **MAIN** V0.4 disposition; continuous 24fps human playback, real EN/HI audio validation, and viewer comprehension remain deferred per `DIR-D012`.
