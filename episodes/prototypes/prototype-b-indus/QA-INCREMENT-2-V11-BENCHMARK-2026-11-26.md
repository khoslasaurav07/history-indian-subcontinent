# QA Head Increment 2 — Runtime Validation and Preserved V11 Benchmark

**Date:** 2026-11-26 (local)  
**Role:** Independent Quality Supervisor (`DIR-02E`)  
**QA Head Checkpoint Verified:** `bafead4941852c31428fa1efc2534a355a8a2305`  
**Benchmark Verdict:** **`DETECTOR_MISS_OR_COVERAGE_GAP`** (`verify_v11_qa_benchmark.py` exit `2`; `8/9` checks `true`, **`QA-07_bottom_near_81`: `false`**)  
**Spend / Live API Calls:** **`$0.00`** / **`0` live Gemini calls** / **`0` edits to QA Head libraries, `.blend`, media, approvals, or holds**

---

## 1. Environment & Preserved V11 Sources

- **Toolchain verified:** Windows 11, Stock `Python 3.12.10`, `.venv` `Python 3.12.10` (`google-genai 3.6.1`, `numpy 2.5.4`), `FFmpeg 9.0.2-full_build-www.gyan.dev`, `Blender 5.2.3 LTS` (`build 2026-10-22`, hash `e13b728c6880`). `Node.js` absent on PATH (deferred per `QA-INCREMENT-2.md`).
- **Contract:** [V11-QA-REGRESSION.json](file:///d:/history-indian-subcontinent/director/benchmarks/V11-QA-REGRESSION.json) (`SHA256: fc68ffc97f5c63577bbf8efba0b3fe297cf1c89636e0577d248c06ca0b0a6f1a`).
- **Preserved V11 `.blend`:** [prototypeB_clean_cutaway_v6_detail_v2_20261125.blend](file:///d:/history-indian-subcontinent/production/generated/blender/prototypeB_clean_cutaway_v6_detail_v2_20261125.blend) (`SHA256: 6e421445303173317405a7b53fecb4296732329ba10fad8bea0005d53393e9b7`).
- **Preserved V11 MP4:** [PrototypeB_director_sequence_v11_review.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v11_20261125/PrototypeB_director_sequence_v11_review.mp4) (`SHA256: 50456e4e061fd5288a9feb039676658e4ba7245873b5479803af36943ef08862`).
- **Output artifacts (new versioned directory):** [prototypeB_qa_inc2_benchmark_20261126/](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_qa_inc2_benchmark_20261126/).

---

## 2. Task 1 — Smoke Tests, Gemini Dry-Run & SDK Audit

All 4 offline smoke tests and both Gemini dry-runs passed with zero edits to QA Head tooling (prior `Material.use_nodes` `DeprecationWarning` in `qa_scene.py` is resolved via `mat.node_tree is not None`):

| Check | Exact Command Summary | Exit | Time (s) | Observed Result |
| :--- | :--- | :---: | :---: | :--- |
| `test_qa_scene.py` | `& '...\blender.exe' --background --factory-startup --disable-autoexec --python-exit-code 2 --python production/scripts/blender/test_qa_scene.py` | `0` | `1.891` | `QA_SCENE_FIXTURE_PASS` (no `DeprecationWarning`) |
| `test_qa_reveal.py` | `& '...\blender.exe' --background --factory-startup --disable-autoexec --python-exit-code 2 --python production/scripts/blender/test_qa_reveal.py` | `0` | `1.777` | `QA_REVEAL_FIXTURE_PASS` |
| `test_qa_audio_periodicity.py` | `.\.venv\Scripts\python.exe -B production/scripts/director/test_qa_audio_periodicity.py` | `0` | `0.393` | `Ran 3 tests in 0.158s`, `OK` |
| `test_qa_gemini_video.py` (stock) | `python -B production/scripts/director/test_qa_gemini_video.py` | `0` | `0.115` | `Ran 3 tests in 0.002s`, `OK` |
| `test_qa_gemini_video.py` (venv) | `.\.venv\Scripts\python.exe -B production/scripts/director/test_qa_gemini_video.py` | `0` | `0.125` | `Ran 3 tests in 0.002s`, `OK` |
| Gemini whole-clip dry-run | `.\.venv\Scripts\python.exe -B production/scripts/director/qa_gemini_video.py --video <v11> --model gemini-4-hydrogen --fps 4 --mode technical --cache-dir <bench>/gemini_dryrun_cache` | `0` | `0.088` | `dry_run`, `new_calls: 0`, `prompt_version: qa-av-1`, key `e1642685...` |
| Gemini `--start/--end` dry-run | `... --start 14.5 --end 16.5 ...` | `0` | `0.099` | `dry_run`, `new_calls: 0`, `prompt_version: qa-av-2-offsets`, `range: {start_s: 14.5, end_s: 16.5}`, key `59961a72...` |
| Offline `google-genai 3.6.1` audit | Offline `types.VideoMetadata` + `types.Part` + `types.HttpOptions` serialization check in `.venv` | `0` | — | `VideoMetadata` fields `['end_offset', 'fps', 'start_offset', 'content_layers']`; `"14.5s"`/`"16.5s"`, `"14s"`/`"16s"`, `"14.56789s"`/`"16.12345s"` serialize cleanly. Live `--execute --experimental-offsets` behavior unverified (`0` calls made). |

Note: Stock `python` lacks `numpy` (`qa_audio_periodicity.py` / `test_qa_audio_periodicity.py` must run under `.\.venv\Scripts\python.exe` with `numpy 2.5.4`); `verify_v11_qa_benchmark.py` and `test_qa_gemini_video.py` run under stock `python`.

---

## 3. Task 2 — Preserved V11 Regression Benchmark

### Benchmark Commands & Reports
1. `qa_reveal.py`: `26.288s`, exit `0` → [v11_qa_reveal.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_qa_inc2_benchmark_20261126/v11_qa_reveal.json)
2. `qa_audio_periodicity.py` (`6.5–19.0s`): `0.300s`, exit `0` → [v11_qa_audio_periodicity.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_qa_inc2_benchmark_20261126/v11_qa_audio_periodicity.json)
3. `qa_audio_periodicity.py` (`0.0–6.0s` clean control): `0.286s`, exit `0` → [v11_qa_audio_clean_control_0_6s.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_qa_inc2_benchmark_20261126/v11_qa_audio_clean_control_0_6s.json)
4. `verify_v11_qa_benchmark.py`: `0.103s`, **exit `2`** (`DETECTOR_MISS_OR_COVERAGE_GAP`) → [v11_qa_benchmark_verify.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_qa_inc2_benchmark_20261126/v11_qa_benchmark_verify.json)

### Expected vs Actual Detections

| Benchmark Check | Expected on Preserved V11 | Actual Observed Result | Status |
| :--- | :--- | :--- | :---: |
| `source_video_sha` | Match `50456e4e...` | Matched | `PASS` |
| `source_blend_path` | Match `.../prototypeB_clean_cutaway_v6_detail_v2_20261125.blend` | Matched (`Blender 5.2.3 LTS`) | `PASS` |
| `scene_contract_sha` | Match `fc68ffc9...` | Matched | `PASS` |
| `visibility_targets_covered` | All `5` targets measurable in `f60–108` | `49/49` measurable frames per target, `unresolved = 0` | `PASS` |
| `QA-07` (`f69–96` re-occlusion) | >= 1 named target candidate in `f69–96` (`cover_03`/`04`) | **`13` hits** across `3/5` targets (`f83–90`, blocker `V7_explanatory_cover_03`): `drain_wall_1_3` (`4`: `f87–90`), `drain_wall_2_3` (`1`: `f90`), `drain_wall_4_4` (`8`: `f83–90`). `drain_wall_3_3`: `0` hits (`36.85%` drop from `f77` `0.2917` to `f90` `0.1842` < `relative_drop=0.50`). | `PASS` |
| **`QA-07_bottom_near_81`** | Bottom brick `sump_side_-1.05_7_0` flagged near `f81` (`±3` frames) | **`0` candidates (`NO_CANDIDATES_IN_SAMPLES`)** | **MISS** |
| `QA-08` (`f152–204` forbidden plate) | All `6` ground objects retain `detail_covered_ai_plate.png` (`318` hits) | **`318/318` hits** (`53` frames × `6` objects: `ground_2_0`, `ground_1_3`, `ground_1_4`, `ground_1_0`, `ground_3_0`, `ground_3_1`) | `PASS` |
| `QA-09_window` & `QA-09` | Window `[6.5, 19.0]`, decoded `>= 12.4s`, peak near `4.2s` (`>= 0.85`) | Window `[6.5, 19.0]`, decoded `12.5s`, `rms_dbfs: -39.15`, **`1` peak at `lag_s: 4.2` (`33600` samples, `r = 0.999861`, `overlap_s = 8.3`)** | `PASS` |
| Audio negative control (`0.0–6.0s`) | Non-looped opening hook cleanly ignored | `NO_CANDIDATE` (`rms_dbfs: -19.72`, `best r = 0.0798` at `2.036s`, `peaks: []`) | `CLEAN` |

### Sampling Coverage (`f60–108`, `pixel_step=2`)
- `sump_side_-1.05_7_0`: `49/49` measurable, `eligible` `44..536`, `visible` `0..513`, `unresolved = 0`.
- `drain_wall_-1.8_-0.95_1_3`: `49/49` measurable, `elig` `307..382`, `vis` `0..95`, `unresolved = 0`.
- `drain_wall_-1.8_-0.95_2_3`: `49/49` measurable, `elig` `309..387`, `vis` `0..102`, `unresolved = 0`.
- `drain_wall_-1.8_-0.95_3_3`: `49/49` measurable, `elig` `312..389`, `vis` `0..105`, `unresolved = 0`.
- `drain_wall_-1.8_-0.95_4_4`: `49/49` measurable, `elig` `334..416`, `vis` `0..337`, `unresolved = 0`.

---

## 4. Tooling Failure Diagnosis & False-Positive Analysis

### Tooling Failure (`QA-07_bottom_near_81` Miss — Evidence for QA Head)
`qa_reveal.py` **does** sample the `f81` visibility loss on `sump_side_-1.05_7_0` (`V7_explanatory_cover_04`):
- `f76` (`t = 15.125s`, local peak): `elig=198`, `vis=10` (`visible_fraction = 0.0505`), `blocked=188` (`blocked_fraction = 0.9495`).
- `f77` (`t = 15.167s`): `elig=208`, `vis=5` (`0.0240`, `-52.5%`), `blocked=203` (`0.9760`, `+0.0265`).
- `f80` (`t = 15.292s`, sub-peak): `elig=246`, `vis=12` (`0.0488`), `blocked=234` (`0.9512`).
- **`f81` (`t = 15.333s`):** `elig=260`, `vis=3` (`0.0115`, **`-77.2%` vs `f76`**, `-76.4%` vs `f80`), `blocked=257` (`0.9885`, **`+0.0390` vs `f76`**).

**Exact root cause (`qa_reveal.py:L218`):** `reocclusion_candidates()` requires an **unscaled additive** blocker increase `blocked >= peak["blocked_fraction"] + blocker_gain` (`blocker_gain = 0.15` in `V11-QA-REGRESSION.json`). Because `V7_explanatory_cover_04` already occluded `94.95%` of `sump_side_-1.05_7_0` at its `f76` peak, `0.9495 + 0.15 = 1.0995 > 1.0000` is **mathematically unreachable** even under total occlusion (max possible blocker gain is `1 - 0.9495 = +0.0505`). Suggested QA Head fix: normalize required blocker gain by the remaining unblocked fraction at peak (e.g., `blocked >= peak["blocked_fraction"] + blocker_gain * max(0.0, 1.0 - peak["blocked_fraction"])` or proportional to `peak["visible_fraction"]`) rather than requiring a flat `+15%` of already-occluded area.

*(Note: On the `qa_reveal.py` global `pixel_step=2` grid, `sump_side` hits drop `12 -> 3` at `f81` rather than `7 -> 0` from the earlier target-local `2px` probe; `12 -> 3` still satisfies `relative_drop=0.50` cleanly and is suppressed strictly by `blocker_gain=0.15`.)*

### False-Positive Candidates & Limitations
- **Observed false positives in V11 run:** **`0`**. Zero visibility hits fired outside `f69–96` (`f60–68`, `f97–108`); `qa_audio_periodicity.py` produced zero secondary harmonic peaks in `6.5–19.0s` and `NO_CANDIDATE` in `0.0–6.0s`.
- **Policy caveat for repaired scenes:** `source_images()` conservatively inspects inactive shader branches inside linked node groups; any mixed/crossfaded repair keeping `detail_covered_ai_plate.png` wired inside an inactive shader branch will still trip `forbidden_images`, requiring slot removal/switching or explicit rendered verification.

---

## 5. Execution Time Summary

- **Task 1 (Smoke tests & dry-runs):** `4.488s` measured across subprocesses (`test_qa_scene.py` `1.891s`, `test_qa_reveal.py` `1.777s`, `test_qa_audio_periodicity.py` `0.393s`, `test_qa_gemini_video.py` `0.115s` + `0.125s`, Gemini dry-runs `0.088s` + `0.099s`).
- **Task 2 (Preserved V11 benchmark):** `26.977s` measured (`qa_reveal.py` `26.288s`, `qa_audio_periodicity.py` `0.300s` + `0.286s`, `verify_v11_qa_benchmark.py` `0.103s`).
- **Total measured tool runtime:** **`31.465s`** (`$0.00` API/render spend).

---

## 6. Recommendations for Repaired Candidate (`v7` / `V12`) & Governance

1. **QA Head (`qa_reveal.py`):** Fix the `reocclusion_candidates()` `blocked_gain` ceiling for heavily occluded targets (`peak["blocked_fraction"] > 1 - blocker_gain`), add a unit test in `test_qa_reveal.py` with `peak blocked ~95% -> 99%`, and re-run `verify_v11_qa_benchmark.py` to achieve `KNOWN_BAD_DETECTED` before certifying `QA-07_bottom_near_81` as automated.
2. **Film Director (`v7` / `V12` preflight):** Run `qa_reveal.py` on the saved repaired `.blend` *before* any full-quality Cycles render, and inspect `sump_side_-1.05_7_0` raw sample counts manually (`f70–95`) alongside `drain_wall_*` until `qa_reveal.py` fixes the high-occlusion gain bug. If frame ranges or object/cover names change in `v7`, copy `V11-QA-REGRESSION.json` into a new versioned contract and document every delta rather than altering the preserved V11 contract.
3. **Audio & downstream QA gates:** Run `qa_audio_periodicity.py` (`.\.venv\Scripts\python.exe -B`) on actual ambience-only windows/stems (plus a speech-section negative control). `QA-01`–`QA-06`, rendered native PNG checks, `24fps` continuous human playback, calibrated listening, independent viewer comprehension, `C004` re-review, rights provenance, and Hindi timing remain mandatory.
4. **Parallel-session governance:** Per `QA-INCREMENT-2.md`, shared `director/STATE.md` and `director/HANDOFF.md` and concurrent local Film Director files (`prototypeB_clean_cutaway_v7.py`, `prototypeB_director_v12.py`, `prototypeB_clean_cutaway_v7_20261126/`) were left completely untouched to avoid write conflicts.
