# QA Head Increment 2.1 — Targeted V11 Regression Revalidation

**Date:** 2026-11-26 (local)  
**Role:** Independent Quality Supervisor (`DIR-02E`)  
**QA Head Checkpoint Verified:** `d40cf871ca831524ad764c17f53214531c15d491` (`remaining-unblocked-v2`)  
**Benchmark Verdict:** **`KNOWN_BAD_DETECTED`** (`verify_v11_qa_benchmark.py` exit `0`; **`11/11` checks `true`**)  
**Spend / Edits:** **`$0.00`** / **`0` live API calls** / **`0` edits to QA libraries, thresholds, `.blend`, media, approvals, `STATE.md`/`HANDOFF.md`, or concurrent Film Director files**

---

## 1. Sources & New Versioned Artifacts

- **Unchanged contract:** [V11-QA-REGRESSION.json](file:///d:/history-indian-subcontinent/director/benchmarks/V11-QA-REGRESSION.json) (`SHA256: fc68ffc97f5c63577bbf8efba0b3fe297cf1c89636e0577d248c06ca0b0a6f1a`).
- **Preserved V11 `.blend`:** [prototypeB_clean_cutaway_v6_detail_v2_20261125.blend](file:///d:/history-indian-subcontinent/production/generated/blender/prototypeB_clean_cutaway_v6_detail_v2_20261125.blend) (`SHA256: 6e421445303173317405a7b53fecb4296732329ba10fad8bea0005d53393e9b7`).
- **Reused V11 audio report (no re-decode):** [v11_qa_audio_periodicity.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_qa_inc2_benchmark_20261126/v11_qa_audio_periodicity.json) (`JSON SHA256: fa53d429a90131502a3861b7d392f211e42b8bb23963b4cff9b0cd15f93fd61c`, `source_sha256: 50456e4e061fd5288a9feb039676658e4ba7245873b5479803af36943ef08862`, `lag_s: 4.2`, `r = 0.999861`).
- **Prior Increment 2.0 baseline:** [QA-INCREMENT-2-V11-BENCHMARK-2026-11-26.md](file:///d:/history-indian-subcontinent/episodes/prototypes/prototype-b-indus/QA-INCREMENT-2-V11-BENCHMARK-2026-11-26.md) (`8ff0ffb`) | [v11_qa_reveal.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_qa_inc2_benchmark_20261126/v11_qa_reveal.json).
- **New Increment 2.1 outputs:** [prototypeB_qa_inc2_1_benchmark_20261126/](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_qa_inc2_1_benchmark_20261126/) → [v11_qa_reveal_inc2_1.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_qa_inc2_1_benchmark_20261126/v11_qa_reveal_inc2_1.json) & [v11_qa_benchmark_verify_inc2_1.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_qa_inc2_1_benchmark_20261126/v11_qa_benchmark_verify_inc2_1.json).

---

## 2. Execution Results & Timing (`31.388s` total)

| Step | Command Summary | Exit | Time (s) | Observed Result |
| :--- | :--- | :---: | :---: | :--- |
| Fixture | `& '...\blender.exe' --background --factory-startup --disable-autoexec --python-exit-code 2 --python production/scripts/blender/test_qa_reveal.py` | `0` | `2.007` | `QA_REVEAL_FIXTURE_PASS: material dependency, visible-hidden-visible, camera-size control, saturation and negative controls` |
| Reveal replay | `& '...\blender.exe' --background --disable-autoexec $blend --python-exit-code 2 --python production/scripts/blender/qa_reveal.py -- --contract $contract --output $newScene` | `0` | `29.304` | `material_findings: 318`, `visibility_candidates: 19`, `visibility_decision_version: "remaining-unblocked-v2"` |
| Benchmark gate | `python -B production/scripts/director/verify_v11_qa_benchmark.py --scene $newScene --audio $reusedAudio --output $newBench` | `0` | `0.077` | **`KNOWN_BAD_DETECTED`** (`11/11` checks `true`) |

### Updated `verify_v11_qa_benchmark.py` Checks (`11/11` `true`)
`source_video_sha`: `true` | `source_blend_path`: `true` | `source_blend_sha`: `true` | `visibility_decision_version`: `true` (`remaining-unblocked-v2`) | `scene_contract_sha`: `true` | `visibility_targets_covered`: `true` | `QA-07`: `true` | **`QA-07_bottom_near_81`: `true`** | `QA-08`: `true` (`318/318` forbidden `detail_covered_ai_plate.png` hits across `6` ground objects `f152–204`) | `QA-09_window`: `true` | `QA-09`: `true`.

---

## 3. Visibility Comparison (`Inc 2.0` vs `Inc 2.1`) & Bottom Brick Detections

| Object (`f60–108`) | Sampling Coverage | Inc 2.0 (`13` total) | Inc 2.1 (`19` total) | Delta (`+6`) | Outside `f69–96` |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **`sump_side_-1.05_7_0`** | `49/49` measurable, `elig 44..536`, `vis 0..513`, `unres 0` | `0` (`[]`) | **`6`** (`[77, 78, 81, 82, 83, 84]`) | **`+6`** | **`0`** (`[]`) |
| `drain_wall_-1.8_-0.95_1_3` | `49/49` measurable, `elig 307..382`, `vis 0..95`, `unres 0` | `4` (`[87–90]`) | `4` (`[87, 88, 89, 90]`) | `0` | **`0`** (`[]`) |
| `drain_wall_-1.8_-0.95_2_3` | `49/49` measurable, `elig 309..387`, `vis 0..102`, `unres 0` | `1` (`[90]`) | `1` (`[90]`) | `0` | **`0`** (`[]`) |
| `drain_wall_-1.8_-0.95_3_3` | `49/49` measurable, `elig 312..389`, `vis 0..105`, `unres 0` | `0` (`[]`) | `0` (`[]`) | `0` | **`0`** (`[]`) |
| `drain_wall_-1.8_-0.95_4_4` | `49/49` measurable, `elig 334..416`, `vis 0..337`, `unres 0` | `8` (`[83–90]`) | `8` (`[83, 84, 85, 86, 87, 88, 89, 90]`) | `0` | **`0`** (`[]`) |

### Bottom Sump Brick (`sump_side_-1.05_7_0`) Detected Frames
All 6 newly detected frames sit strictly inside `f69–96` (`prior_frame = f76`, `prior_visible_fraction = 0.0505` [`10/198`], `prior_blocked_fraction = 0.9495` [`188/198`], blocker `V7_explanatory_cover_04`, `required_blocker_gain_fraction = 0.15`):

- `f77` (`t = 15.167s`): `vis 5/208 = 0.0240`, `blocked 203/208 = 0.9760`, `gain_of_remaining = 0.5240`
- `f78` (`t = 15.208s`): `vis 5/224 = 0.0223`, `blocked 219/224 = 0.9777`, `gain_of_remaining = 0.5580`
- **`f81` (`t = 15.333s`)**: `vis 3/260 = 0.0115`, `blocked 257/260 = 0.9885`, **`gain_of_remaining = 0.7715`** *(peak severity)*
- `f82` (`t = 15.375s`): `vis 4/272 = 0.0147`, `blocked 268/272 = 0.9853`, `gain_of_remaining = 0.7088`
- `f83` (`t = 15.417s`): `vis 5/281 = 0.0178`, `blocked 276/281 = 0.9822`, `gain_of_remaining = 0.6477`
- `f84` (`t = 15.458s`): `vis 7/298 = 0.0235`, `blocked 291/298 = 0.9765`, `gain_of_remaining = 0.5349`

### Suspected False Positives & Boundaries
- **Additional suspected false positives:** **`0`**. No candidate changed on any `drain_wall_*` brick, **`0` candidates** fired outside `f69–96` (`f60–68` or `f97–108`), and all `6` added `sump_side_-1.05_7_0` frames reflect the real `V7_explanatory_cover_04` upward occlusion sweep (`gain_of_remaining = 0.524–0.772 >= 0.15`).
- **Boundaries retained:** This confirms V11 known-bad detection on the 5 named `QA-07` bricks, 6 `QA-08` tiles, and 1 `QA-09` window; it does **not** establish general clean-control immunity on the repaired `v7`/`V12` scene or replace manual bottom-edge review, rendered-pixel inspection, `QA-01`–`QA-06`, or human AV/rights/Hindi gates. Shared `director/STATE.md`, `director/HANDOFF.md`, and concurrent Film Director files were left untouched.
