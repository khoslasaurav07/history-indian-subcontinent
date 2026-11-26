# Prototype B — DIR-02D Full 204-Frame V13 Candidate Build Report (2026-11-26)

- **Task:** `DIR-02D` — Full 204-frame / 20.5-second **V13 review candidate** built from the independently QA-verified `v8_r2` scene (`f1af148`).
- **Role & Strict Boundaries:** Film Director (`$0.00` spend, `0` Gemini API calls, `0` new AI generations, `0` purchases, `0` audio edits, `0` creative redesigns, `0` deletions/overwrites, `0` QA-library edits). Stops after V13 delivery for independent Quality Supervisor (`DIR-02E`) inspection; does **not** self-certify final cinematic acceptance or advance V0.3.
- **Preserved Governance Gates:** [PB-CINEMATIC-V9](https://app.notion.com/p/424f0224677081dfad71c4ac09aa1954) (`Changes Requested`, `Blocking: Yes`, 3 creator discussions) and `A009`/`A010` holds remain untouched. V9, V10, V11, V12, `v5`–`v8`/`v8_r2` scenes/previews, `requirements.txt`, and `optix7cache.db` remain untouched.

---

## 1. Delivered V13 Scripts & Versioned Artifacts

| Artifact | Path | Verified SHA256 / Details |
|---|---|---|
| Blender Full Render Script | [prototypeB_clean_cutaway_v13.py](file:///d:/history-indian-subcontinent/production/scripts/blender/prototypeB_clean_cutaway_v13.py) | Opens verified `v8_r2` `.blend` read-only; verifies `detail_open_ground_clean_v8_r8.png` & single-surface shaders |
| V13 Assembly & Validation Script | [prototypeB_director_v13.py](file:///d:/history-indian-subcontinent/production/scripts/video/prototypeB_director_v13.py) | `20.5s` sequence, `-c:a copy` frozen V12 audio, removed captions/scrim, `16px` disclosures |
| V13 Review MP4 | [PrototypeB_director_sequence_v13_review.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/PrototypeB_director_sequence_v13_review.mp4) | `38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728` (`20.500000s`, `492` frames @ `24fps`, `1280×720`, `8,238,203` bytes) |
| V13 Manifest | [manifest.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/manifest.json) | `QA-06c` clean + explicit `r6` -> `r8` documentation fix |
| Full 204 Blender Frames (`0001–0204`) | [frames/](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_clean_cutaway_v13_20261126/frames/) | `0001.png`: `1218d0dc23ac9f4a6d22ef9aeb4d07754eed156b3ebe0f5baf58285491c20640`<br>`0204.png`: `f9ec241819f73bdafd4ea9b7d8333bd7e0612385149339de457119ec75a01a43` |
| Blender Render Metrics | [render_metrics.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_clean_cutaway_v13_20261126/render_metrics.json) | `204/204` PNGs, Cycles OptiX (`NVIDIA GeForce RTX 5060`), `24` samples, `OPENIMAGEDENOISE`, fixed seed `251126` |

### Preserved Upstream & Baseline Integrity

| Preserved File | Verified SHA256 | Status |
|---|---|---|
| [prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend](file:///d:/history-indian-subcontinent/production/generated/blender/prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend) | `3c5c533b915d0740c30f85ae8d96525f7ad2d3cc525b647738ea7c5340be528a` | Unchanged (read-only) |
| [detail_open_ground_clean_v8_r8.png](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/detail_open_ground_clean_v8_r8.png) | `3d95e1c9ed4d265e8d195ef1a4251f73d96bdaec34d02cc6968af267c5b83ef4` | Unchanged (packed in `.blend`) |
| [PrototypeB_director_sequence_v12_review.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v12_20261126/PrototypeB_director_sequence_v12_review.mp4) | `77396ddf04017ede2904358c54cea15546f1a36908efe4985f32569e049850b2` | Unchanged (frozen audio source) |
| [S02_flow_omni12_take01_original.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_flow_v7_20261107/S02_flow_omni12_take01_original.mp4) | `1bc20827d11ab85c5f0c611552cd183921202f3cb883caf3a89d623d8c00df5e` | Unchanged |
| [S04_flow_omni12_take01_original.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_flow_v7_20261107/S04_flow_omni12_take01_original.mp4) | `2ef742da4befba596d9d1ae6b36713c453eaf79beb0b885b187b9a95e7d65431` | Unchanged |
| [Flow_narrated_test_original.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_flow_edit_v8_20261125/Flow_narrated_test_original.mp4) | `9700d7bc9afaf82c9f6cd85d9038a5bed6a73f3e04eb95416c4587903a8e054a` | Unchanged |

---

## 2. Preserved Repairs, Presentation, Frozen Audio & Documentation Fix

1. **Verified `v8_r2` Visual Repairs Preserved (`QA-07b`, `QA-08b`):**
   - Rendered all `204` frames directly from `prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend` (`3c5c533b...`), preserving single-surface backface culling (`V5_visibility * (1 - Backfacing)`), `LINEAR` cover/sump fades, expanded `cover_04/05` Y clearance, closed `2 mm` interior X-seams, and `detail_open_ground_clean_v8_r8.png` across all `20/20` `ground_*` meshes.
2. **Frozen V12 Audio Verified Bit-Exact:**
   - Stream-copied (`-c:a copy`) AAC LC `48000` Hz stereo directly from `PrototypeB_director_sequence_v12_review.mp4` (`77396ddf...`), producing `1,968,000` stereo `f32le` PCM samples (`20.500000s`) with **`max_abs_diff = 0.0`** and **`diff_rms = 0.0`**.
   - `ebur128`: `I = -17.7 LUFS`, `LRA = 21.1 LU`, `True peak = -3.3 dBFS`. `silencedetect=n=-55dB:d=0.5`: `0` silence intervals.
3. **Creator Presentation Constraints Preserved:**
   - Removed `BENEATH THE SURFACE` box/text, all 4 large explanatory captions (`6.4–19.8s`), and the lower-third scrim (`y=616..676`).
   - Retained small, unobtrusive disclosures inside the `36 px` bottom black letterbox bar (`16px` Arial `#D8D8D8` @ `x=48, y=694`): `ILLUSTRATIVE RECONSTRUCTION` (`0.0–11.99s`) and `REPRESENTATIVE CUTAWAY / NOT ONE EXCAVATED SYSTEM` (`12.0–20.5s`).
4. **Documentation Correction (`r6` -> `r8` & `QA-06c`):**
   - Corrected the minor `"r6"` vs `"r8"` text discrepancy from the audited `v8_r2` preview docstring/manifest: [prototypeB_clean_cutaway_v13.py](file:///d:/history-indian-subcontinent/production/scripts/blender/prototypeB_clean_cutaway_v13.py), [prototypeB_director_v13.py](file:///d:/history-indian-subcontinent/production/scripts/video/prototypeB_director_v13.py), and V13 [manifest.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/manifest.json) accurately record `detail_open_ground_clean_v8_r8.png` (`3d95e1c9...`) and `"pure in-place single-surface linear cover fades"`.

---

## 3. Increment 2.2 Regression Checks, Technical Validation & Frame Inspection

All unmodified QA Head Increment 2.2 checks exited `0` (`PYTHONDONTWRITEBYTECODE=1`) against the verified scene / V13 MP4:

| Check | Target / Contract | Measured Time | Result | Evidence Output |
|---|---|---:|---|---|
| FFmpeg sequence decode (`204` PNGs) | `frames/%04d.png` | — | `rc=0`, `0` errors | Checked pre-assembly |
| FFprobe / FFmpeg full MP4 decode | `PrototypeB_director_sequence_v13_review.mp4` | `1.271s` / `0.320s` | `rc=0`, `492` frames, `20.500000s`, `0` errors | [probe.log](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/probe.log) / [decode.log](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/decode.log) |
| `qa_reveal.py` (`remaining-unblocked-v2`) | [V11-QA-REGRESSION.json](file:///d:/history-indian-subcontinent/director/benchmarks/V11-QA-REGRESSION.json) | `13.192s` | `rc=0`, `coverage_complete: true`, `49/49` × 5 targets, `0` unres/cands/mat | [v13_qa_reveal_v11_contract.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/v13_qa_reveal_v11_contract.json) |
| `qa_reveal.py` (`remaining-unblocked-v2`) | [V12-QA-COVERAGE.json](file:///d:/history-indian-subcontinent/director/benchmarks/V12-QA-COVERAGE.json) | `14.066s` | `rc=0`, `coverage_complete: true`, `61/61` (`sump_side_-1.05_7_0`), `0` unres/cands/mat | [v13_qa_reveal_v12_coverage.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/v13_qa_reveal_v12_coverage.json) |
| `qa_scene.py --inventory` | `v8_r2` `.blend` (`1..204`) | `2.176s` | `rc=0` | [v13_qa_scene_inventory.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/v13_qa_scene_inventory.json) |
| `qa_scene.py --contract` | [v8_r2_scene_contract_v2.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/v8_r2_scene_contract_v2.json) | `5.540s` | `rc=0`, `204` frames, `static_changes: []`, `surface_contact_candidates: []` | [v13_qa_scene_inspection.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/v13_qa_scene_inspection.json) |
| `qa_audio_periodicity.py` (`6.5–19.0s`) | V13 MP4 ambience | `0.284s` | `rc=0`, `NO_CANDIDATE` (`best r = 0.041465` @ `2.188s`) | [v13_qa_audio_periodicity_ambience.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/v13_qa_audio_periodicity_ambience.json) |
| `qa_audio_periodicity.py` (`0.0–6.0s`) | V13 MP4 hook control | `0.259s` | `rc=0`, `NO_CANDIDATE` (`best r = 0.079141` @ `2.036s`) | [v13_qa_audio_periodicity_hook.json](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/v13_qa_audio_periodicity_hook.json) |

- **Visual Frame Inspection:** Inspected V13 MP4 native stills (`3.0, 6.5, 12.0, 14.833, 15.333, 18.5, 19.2`), `keyframes.png` (24 1-second tiles), and newly rendered Blender frames (`0001, 0044, 0074, 0096, 0152, 0204`): confirmed clean `16px` bottom-letterbox disclosures across both `0–11.99s` and `12–20.5s`, zero obstructive captions/scrim, smooth single-surface fades, and zero residual pale cover projections on post-reveal ground/rims.

---

## 4. Measured Runtimes, Costs & Handoff to Independent QA

- **Measured Runtimes:** `204`-frame Blender Cycles OptiX render **`709.86s`** (`3.476s`/frame); V13 FFmpeg encode + validation checks **`7.46s`** total (`2.609s` encode); Increment 2.2 QA replay **`35.517s`** total (`13.192 + 14.066 + 2.176 + 5.540 + 0.284 + 0.259`).
- **Spend & Telemetry:** Cash spend **`$0.00`**, Gemini API calls **`0`**, new AI generations **`0`**. IDE/provider tokens: `null`; creator active time: `null`.
- **Handoff & Open Gates (Not Self-Certified):** Handed off to the **Independent Quality Supervisor (`DIR-02E`)** and **QA Head** (`origin/qa/increment-2-3-pixel-validation`) for independent full 204-frame / 20.5s V13 verification. Continuous 24fps human AV playback & calibrated listening, `C004` re-review, Flow/plate rights & provenance clearance, post-V0.2 matched single-voice narration (`6.0–20.5s`), and Hindi timing remain open before closing `PB-CINEMATIC-V9` / V0.2.
