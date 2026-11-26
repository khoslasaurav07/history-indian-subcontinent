# Prototype B — DIR-02E Independent Quality Supervisor QA Report: V9 vs V11 (2026-11-26)

- **Task:** `DIR-02E` (Compare and validate — V11 QA + QA Head tooling & frames 69–96 investigation)
- **Roles:** Independent Quality Supervisor + Historical Supervisor (`QA Head` owns reusable tooling; this pass executes independent QA only — zero `.blend` edits, zero V12 generation, zero approval/hold changes)
- **Verdict to Film Director:** **`ADJUST`** (Do **not** promote V11 to `GO_CANDIDATE_ONLY`; do **not** open a duplicate `PB-CINEMATIC-V11` review or approve lock/publication)
- **Git SHA (post-sync):** `31d1a524010da4557c6f7a9336d2c4175cf417be` (`origin/main` fast-forwarded cleanly; local `requirements.txt`, `optix7cache.db`, `gemini_video_inspect.py`, `prototypeB_director_v10.py`, and greybox files preserved untouched)
- **Baseline (V9):** `production/generated/validation/prototypeB_director_v9_20261125/PrototypeB_director_sequence_v9_review.mp4` (`22.00s`, 1280×720, 24fps, 528 frames, H.264 High + AAC 48kHz stereo 192 kbps) — SHA256 `1ad1eff08b00ac829b92a78005ddc8345cf56608c6ad64a940bfe453b9e23b8d`
- **Candidate (V11):** `production/generated/validation/prototypeB_director_v11_20261125/PrototypeB_director_sequence_v11_review.mp4` (`20.50s`, 1280×720, 24fps, 492 frames, H.264 High `3073 kbps` + AAC 48kHz stereo `192 kbps`, `0` decode errors) — SHA256 `50456e4e061fd5288a9feb039676658e4ba7245873b5479803af36943ef08862`
- **Preserved sources (3/3 SHA256 verified unchanged):** `S02_flow_omni12_take01_original.mp4` (`1bc20827...`), `S04_flow_omni12_take01_original.mp4` (`2ef742da...`), `Flow_narrated_test_original.mp4` (`9700d7bc...`).
- **Blender v6 source frames (`frames_v2`, 204 PNGs):** `0001.png` SHA256 `1baccfbdab211c9c195492faebc09a23ac90c068fd97d9c90b19c16f0da74557`, `0204.png` SHA256 `bb5673a371627d911fed7651552838224ba9499098c0a621049983ed8c42ea21` (matches V11 `manifest.json`; note `DIRECTOR-V02-DIR02D-V11-BUILD-2026-11-25.md:L16` cites stale/mismatched `4aa16c84...` / `60427f0e...`).
- **Source-frame to V11 timestamp mapping (verified via text-free MAD ~`4.7–5.2`):** 1-based indexing starting at `12.0000s`: `frames_v2/0001.png` → V11 frame `288` (`12.0000s`); `0069.png` → `356` (`14.8333s`); `0070.png` → `357` (`14.8750s`); `0095.png` → `382` (`15.9167s`); `0096.png` → `383` (`15.9583s`); `0204.png` → `491` (`20.4583s`, faded out by `20.1–20.5s`).
- **Live Notion reconciliation:** Director task `424f022467708179adf6c68accdeb1a0` (`In progress`, 0 discussions); `PB-CINEMATIC-V9` (`424f0224677081dfad71c4ac09aa1954`) is `Changes Requested` (`Blocking: Yes`, `Human Comments` blank, 3 unresolved creator inline discussions preserved untouched).
- **Duration & API caveat:** V9 (`22.0s`) and V11 (`20.5s`) have a `1.5s` duration difference (`0` new Gemini API calls made; `$0` spend).

---

## 1. Independent Candidate Comparison — V9 Baseline vs V11 Candidate

| Area / Gate | V9 Baseline (`22.0s`) | V11 Candidate (`20.5s`) | Independent QA Determination |
|---|---|---|---|
| **Narrative comprehension** | Stalled by redundant `12–15s` well crop + `16s` silent pink-noise tail. | Tighter 3-beat progression (`0–6s` street/hook → `6–12s` well/platform → `12–20.5s` cutaway). **However**, `0` post-hook narration (`6–20.5s`) + `QA-07`/`QA-08` visual glitches still weaken comprehension; `viewer_check` unperformed (`null`). | Improved structure, **still unverified** without independent viewer check + post-hook narration. |
| **Composition & caption placement** | Clipped well rim (`12–15s`); unbacked white Arial & `16px` disclaimers over bright slabs; lifted slab collides with text at `18.8s`. | **Major improvement:** removes clipped insert, places `20px` `#EAEAEA` disclosures cleanly inside bottom `36px` letterbox (`y=692`), backs `BENEATH THE SURFACE` (`6.3–14.5s`) and lower-third captions (`y=633`) with `black@0.62` scrims clear of reveal. **Residual defect:** pale cover-plate remnants on rear/outer sump ground (`0152–0204.png`) and schematic CG finish (`3/5`). | **V11 clearly better (`3/5` vs V9 `2/5`)**, though Blender surface remnants persist. |
| **Camera motion** | Shaky/fast lateral drift in `12–15s` (`avg YDIF 8.40`); static Blender cutaway (`15–22s`). | Smooth motivated Cycles pullback (`lens 44→32`, `f1–f188`) eliminates `0–60` / `188–204` static flicker (`0` flips in `0001–0036` and `0169–0204`). Note raw ROI `flips>=4` rises to `1,082.8 avg / 1,163 max@f077` in `f049–f108` (`14.0–16.5s`), driven by cover lifting/fade + camera zoom over brick textures; full 24fps native playback unperformed. | Motion intent improved; full-rate 24fps human/perception check still required. |
| **Scene transitions** | Hard `6.0s` eye-level→overhead jump (`YDIF 39.50`); hard `12.0s` (`YDIF 30.28`) & `15.0s` (`YDIF 37.48`) snap zoom-out. | `0.3s` dip-to-dark bridge (`5.70–6.30s`, `YDIF 15.85–17.92`) softens `6.0s` transition and aligns `BENEATH THE SURFACE` strictly after cut (`6.3s`). At `12.0s`, `lens=44` matches S04's closing scale better (`YDIF 31.72` text-free vs V10 `37.39`, though still a clear Flow→CG texture/light jump). | Noticeable improvement over V9/V10; Flow→CG cut remains noticeable. |
| **Historical consistency & gates** | Cautious wording (`C009` omitted, `C010` clean, `A009/A010` held); `C004` pending re-review; Flow/plate rights `unknown`. | Same cautious claims and holds (`A009/A010` excluded). **Still open:** `C004` creator re-review, Flow/image-gen commercial rights & provenance `unknown`, Hindi timing `unknown`. | No new historical error; clearance gates still block lock/promotion. |
| **Animation continuity & Blender `QA-01`** | EEVEE dithered-transparency drain-side flicker (`16–20s`, `1,026 max` flips) + `cover_00`/chute collision (`0035–0036.png`). | **EEVEE dither flicker & `cover_00`/chute collision fixed**, **BUT two new Blender defects confirmed in `frames_v2`:** (`QA-07`) bricks appear/disappear behind opaque lifting `cover_03`/`cover_04` in `f69–96`, and (`QA-08`) `ground_2_0`/`ground_1_3`/`ground_1_4` retain pale cover-plate texture on rear/outer sump & drain rims after covers lift (`f38–204`). | **FAILS Blender animation/surface acceptance (`QA-07`, `QA-08`).** |
| **Audio clarity & continuity (`QA-03`)** | Creator-confirmed verbatim hook (`01–05s`) drops ~40 dB at `6.0s` into constant synthetic pink noise (`-58 dBFS` RMS, `I=-17.9 LUFS`, `LRA=11.4 LU`). | Hook (`-16.2` to `-19.9 dBFS` RMS) crossfades smoothly (`5.35–6.0s`) into `S04` courtyard ambience (`-38.2` to `-40.9 dBFS` mono RMS, peaks `-24.3` to `-28.5 dBFS`, `I=-17.7 LUFS`, `LRA=20.7 LU`, `TP=-3.3 dBFS`, `0` silence events). **New defect (`QA-09`):** `S04` ambience is 4 copies of `[0.5–5.5s]` crossfaded every `4.2s` — autocorrelation at lag `4.2s` is **`0.9999`**, producing a mechanical repeating bird-chirp loop + `~20 dB` post-hook level drop (`LRA 20.7 LU`). | Eliminates pink hiss and `-∞` silence, **but** mechanical `4.2s` loop & unverified listening (`audio: false`). |
| **Previous `QA-01`–`QA-06` status** | All 6 open on V9/V10. | `QA-01` **partially closed** (dither flicker & `cover_00` collision fixed; replaced by `QA-07`/`QA-08`); `QA-02` **improved**; `QA-03` **partially closed** (new `QA-09`); `QA-04` **closed**; `QA-05` **closed** (`0.27s` settle + `0.4s` fade); `QA-06` **closed in `manifest.json`** (minor typo remains in `DIR-02D` markdown L16). | **Cannot advance until `QA-07` & `QA-08` fixed and AV/rights gates cleared.** |

---

## 2. Confirmed Defect Register (All 13 Required Fields)

### `QA-07` — Bottom/inner drain bricks appearing and disappearing during cover lift (`frames_v2` `0069–0096`)
- **Defect ID:** `QA-07`
- **Severity:** **Major** (directly confirms creator-reported defect)
- **Source frame range:** `frames_v2` `0069–0096` (specifically `0070–0081` on bottom sump brick `sump_side_-1.05_7_0`; `0070–0092` on inner wall bricks `drain_wall_-1.8_-0.95_1_3`, `2_3`, `3_3`, `4_4`).
- **Assembled video timestamp:** `14.833s–15.958s` in V11 (`14.875s–15.375s` for `sump_side_-1.05_7_0` drop at `15.333s` `f81`).
- **Affected objects / image region:** `V7_explanatory_cover_03`, `V7_explanatory_cover_04`, `sump_side_-1.05_7_0` (`x≈466–544, y≈690–720`, bottom frame edge), and `drain_wall_-1.8_-0.95_1_3`/`2_3`/`3_3`/`4_4` (`x≈460–550, y≈500–605`).
- **Expected behavior:** Once a drain/sump brick is revealed by camera pullback or an opening cover, it remains continuously visible rather than popping into view, disappearing back behind a rising opaque slab, and reappearing.
- **Observed behavior:** Two concrete mechanisms occur simultaneously in `0069–0096`:
  1. At the bottom frame edge, `sump_side_-1.05_7_0` enters view via camera pullback (`f71–80`: `2→1→1→3→6→3→5→8→9→12` 2px hits), **then drops abruptly at `f81` (`7→0` hits at `15.333s`)** and recovers (`2→1→3→3...→30` by `f96`).
  2. On the inner drain wall just exposed by `cover_02`, `drain_wall_-1.8_-0.95_3_3` (`f69–74: 0 → f77–78: 7 → f84–96: 0`), `2_3` (`f69: 1 → f78: 13 → f86–96: 0`), `1_3` (`f74: 10 → f82–96: 0`), and `4_4` (`f71: 21 → f81–96: 0`) appear and are **re-occluded** for 10+ frames.
- **Evidence artifact paths:** `frames_v2/0069.png`–`0096.png` (all 28 native PNGs inspected), `production/generated/validation/prototypeB_dir02e_v11_qa_20261126/zoom_69_96_step.png`, `exact_bricks_v2.json`, `prototypeB_clean_cutaway_v6.py:L205-L213`.
- **Root cause (PROVEN):** `prototypeB_clean_cutaway_v6.py:L208-L210` delays opacity fade for `10` frames after each slab begins moving (`key_scalar(a_sock, [(1, 1.0), (start + 10, 1.0), (end, 0.0)])`) while translating `dy=+0.14, dz=+0.38` (`+Y` moves screen-down/left, `+Z` moves screen-up). Thus `cover_03` (`start=66`, **100% opaque `f66–76`**, `vis=0.945` at `f80`) and `cover_04` (`start=80`, **100% opaque `f80–90`**) sweep while still solid across the newly exposed `drain_wall_*` bricks and the bottom `sump_side_-1.05_7_0` edge, re-hiding them mid-sequence.
- **Confidence:** **High (Proven)**.
- **Proposed bounded corrective action:** Begin analytical fade **immediately** at `start` (`(start, 1.0)` → `(end, 0.0)`) or lift vertically along `Z` only (`dy=0`) — or remove slabs via clean in-place fade (matching `cover_00`) — and keep `sump_side_-1.05_7_0` inside frame or cleanly masked until `cover_04` starts fading.
- **Suggested reusable regression test:** Add camera-ray per-frame visibility-monotonicity assertion to `qa_scene.py`: once any static target brick becomes visible (`opaque_hits >= threshold`), flag any subsequent frame where a moving cover re-occludes it (`opaque_hits` drops `>50%` or to `0` while moving object's `vis > 0.5`).
- **Detected by existing QA tooling?** **No.** `qa_scene.py` only checks world-space static transforms and BVH mesh overlaps (`static_changes: 0`, `contact_candidates: 2708` mostly expected resting/start contacts); it has no camera-space occlusion/visibility tracking.

### `QA-08` — Rear and outer-right sump/drain ground surfaces retain cover-slab appearance after covers lift (`frames_v2` `0038–0204`)
- **Defect ID:** `QA-08`
- **Severity:** **Major** (directly confirms creator-reported defect)
- **Source frame range:** `frames_v2` `0038–0204` (persistently visible after `cover_01`–`cover_05` and `ground_2_4` fade out; clearly visible in `0152.png` and `0204.png`).
- **Assembled video timestamp:** `13.542s–20.458s` in V11 (`v11_native_15.8.png`, `v11_native_18.5.png`).
- **Affected objects / image region:** `ground_2_0` (pale white-stone rectangle on top-left/rear sump rim, `x≈260–320, y≈555–605`), `ground_1_3` & `ground_1_4` (pale stone-slab strip & vertical cutaway flap on outer-right sump wall & rear drain rim, `x≈530–698, y≈484–716`), and minor `ground_3_0`/`ground_3_1`/`ground_1_0` boundary hits.
- **Expected behavior:** After covers lift and `ground_2_4` fades out, all exposed ground, brick rim, and cutaway soil faces adjacent to the open drain and sump should show open-drain/earth texture (`detail_open_ai_plate.png`), not remnants of the lifted stone covers.
- **Observed behavior:** Even after all 6 covers and `ground_2_4` have faded to `vis=0.0` (`f152–204`), bright pale stone-cover patches remain visible behind the rear-left sump rim (`x≈275–315, y≈555–595`) and along the outer-right sump wall (`x≈545–575, y≈595–700`).
- **Evidence artifact paths:** `frames_v2/0152.png`, `frames_v2/0204.png`, `production/generated/validation/prototypeB_dir02e_v11_qa_20261126/zoom_sump_69_96_152_204.png`, `v11_native_18.5.png`, `detail_open_ai_plate.png` vs `detail_covered_ai_plate.png`, `exact_bricks_v2.json`, `probe_right_flap.py` stdout, `check_proj_uv.py` stdout.
- **Root cause (PROVEN):** `ground_2_0`, `ground_1_3`, `ground_1_4`, `ground_1_0`, `ground_3_0`, and `ground_3_1` are assigned static material `V4_projection_detail`, which projects **`detail_covered_ai_plate.png`** (the *covered*-drain plate) from `V4_fixed_texture_projector`. Because the stone cover slabs in `detail_covered_ai_plate.png` extend slightly onto `ground_2_0` (`plate_px 292.5, 583.8` at `(285,578)`) and onto `ground_1_3`/`ground_1_4` (`plate_px 552.9, 651.0` at `(550,655)` and `572.7, 590.3` at `(570,595)`), those static ground objects forever render the white stone cover slab edges/cutaway wall even after the 3D cover slabs lift away.
- **Confidence:** **High (Proven)**.
- **Proposed bounded corrective action:** For ground tiles bordering the revealed drain/sump (`ground_2_0`, `ground_1_3`, `ground_1_4`, `ground_1_0`, `ground_3_0`, `ground_3_1`), crossfade or switch their material/image node to `V4_projected_drain_interior` (`detail_open_ai_plate.png`) during the cutaway reveal (or paint/mask the cover overlap out of a versioned open-rim ground plate). Note `covered_continuation_2.25_0` is *intentionally* supposed to remain covered downstream.
- **Suggested reusable regression test:** Add a static material/image-plate policy check to `qa_scene.py` contracts (e.g., `expected_final_images` / `forbidden_images_after_frame`): verify no exposed non-continuation object bordering an opened cutaway uses `detail_covered_ai_plate.png` after the reveal completes (`f152–204`).
- **Detected by existing QA tooling?** **No.** `qa_scene.py` checks `materials` invariance relative to frame 1 (`static_changes: 0`), so a *wrong static material* that never changes across frames passes with zero warnings (explicitly noted in `qa_scene.py` limitations).

### `QA-09` — Mechanical 4.2-second looped bird-chirp courtyard ambience + 20 dB post-hook drop (`V11 05.0–20.5s`)
- **Defect ID:** `QA-09`
- **Severity:** **Minor–Major** (pending calibrated human listening check)
- **Source frame range:** N/A (assembled FFmpeg filtergraph in `prototypeB_director_v11.py:L93-L103`).
- **Assembled video timestamp:** `05.00–20.50s` (`06.00–20.00s` steady `-38.2` to `-40.9 dBFS` mono RMS).
- **Affected objects / image region:** Audio track (`stream 1`, AAC stereo).
- **Expected behavior:** Smooth, natural ambient continuation after the `5.6s` speech hook without distracting periodic repetition or jarring loudness drop (`LRA 20.7 LU`).
- **Observed behavior:** `prototypeB_director_v11.py` slices `[0.5–5.5s]` of `S04_flow_omni12_take01_original.mp4` four times and chains them with `0.8s` `acrossfade` (`5.0 - 0.8 = 4.2s` period). Deterministic autocorrelation of `6.5–19.0s` audio at lag `4.2s` is **`0.9999`** (vs `0.0098` at `2.1s`), repeating the identical bird-chirp pattern 3.5 times, ~20 dB quieter than the `-16.2` to `-19.9 dBFS` voice hook.
- **Evidence artifact paths:** `prototypeB_director_v11.py:L94-L103`, `PrototypeB_director_sequence_v11_review.mp4` (`ebur128`, per-second mono RMS, lag-`4.2s` autocorrelation `0.9999`).
- **Root cause (PROVEN):** Identical `[0.5–5.5s]` clip repeated 4× with fixed `0.8s` crossfade and `+8 dB` gain.
- **Confidence:** **High (Proven deterministically; human-ear annoyance severity unverified)**.
- **Proposed bounded corrective action:** Source a non-repeating CC0 outdoor/room-tone bed (or offset/ping-pong/EQ distinct non-chirp segments) and pair with matched post-V0.2 single-voice narration (`6.0–20.5s`) to eliminate the `20.7 LU` loudness gap.
- **Suggested reusable regression test:** Add lag-autocorrelation check (`max corr > 0.85` for `lag in [1.0s, 8.0s]`) to audio QA diagnostics.
- **Detected by existing QA tooling?** **No** (`ebur128` and `silencedetect` pass with `0` silence events).

### `QA-06b` — Build report hash mismatch (`DIRECTOR-V02-DIR02D-V11-BUILD-2026-11-25.md:L16`)
- **Defect ID:** `QA-06b`
- **Severity:** **Minor** (documentation accuracy)
- **Source frame range / timestamp:** N/A (`frames_v2/0001.png`, `0204.png`).
- **Affected artifact:** `episodes/prototypes/prototype-b-indus/DIRECTOR-V02-DIR02D-V11-BUILD-2026-11-25.md:L16`.
- **Expected vs Observed:** Report cites `0001`=`4aa16c84...` and `0204`=`60427f0e...`; actual files on disk and V11 `manifest.json` are `1baccfbd...` and `bb5673a3...`.
- **Root cause (Suspected):** Stale hashes copied from an earlier preview/cancelled run (`frames`). **Confidence:** High.
- **Corrective action / regression test:** Update build report hash note on next checkpoint or verify report hashes against `manifest.json`. **Detected by existing QA tooling?** No (caught by QA SHA256 check).

---

## 3. QA Head Tooling Validation & Improvement Opportunities

### Tooling Execution Results (Zero modifications made to QA Head files)
1. **Environment:** Stock `Python 3.12.10` (`google-genai` absent); `.venv\Scripts\python.exe` (`Python 3.12.10`, `google-genai==3.6.1`); `Blender 5.2.3 LTS` (`build 2026-10-22`, hash `e13b728c6880`); `node` **not installed on PATH** (`NODE=` empty).
2. **`test_qa_gemini_video.py`:**
   - `python -B production/scripts/director/test_qa_gemini_video.py` → `Ran 2 tests in 0.002s OK` (`EXIT=0`).
   - `.\.venv\Scripts\python.exe -B production/scripts/director/test_qa_gemini_video.py` → `Ran 2 tests in 0.002s OK` (`EXIT=0`).
3. **`test_qa_scene.py`:**
   - `& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --disable-autoexec --python-exit-code 2 --python production/scripts/blender/test_qa_scene.py` → `QA_SCENE_FIXTURE_PASS: static transform, material identity, clean and contact candidates` (`EXIT=0`).
4. **SDK & Adapter Compatibility Audit (`qa_gemini_video.py` vs `google-genai==3.6.1` & `gemini_video_inspect.py`, zero live calls):**
   - Verified `genai.Client(http_options=types.HttpOptions(retry_options=types.HttpRetryOptions(attempts=1)))`, `types.VideoMetadata(fps=4.0)`, `types.Part(inline_data=types.Blob(...), video_metadata=...)`, `types.Content`, `types.GenerateContentConfig(max_output_tokens=2048)`, and `GenerateContentResponseUsageMetadata.model_dump` all match `google-genai==3.6.1`.
   - Differences vs `gemini_video_inspect.py`: `qa_gemini_video.py` safely defers `google.genai` import until `--execute` (so dry-run/tests run on stock Python), enforces a stricter `12 MB` inline cap (vs `18 MB`), blocks `Files API` uploads, enforces single-attempt HTTP retry (`attempts=1`), requires `--authorization-ref`, and caches by SHA256 identity — **good safety design**. However, `qa_gemini_video.py` lacks `--start`/`--end` (`VideoMetadata.start_offset`/`end_offset`, supported by `google-genai==3.6.1`) for targeted interval escalation without slicing extra MP4s.
5. **Gemini Dry-Run on V11:**
   - `.\.venv\Scripts\python.exe -B production/scripts/director/qa_gemini_video.py --video production/generated/validation/prototypeB_director_v11_20261125/PrototypeB_director_sequence_v11_review.mp4 --model gemini-4-hydrogen --fps 4 --mode technical --cache-dir production/generated/validation/prototypeB_dir02e_v11_qa_20261126/gemini_cache` → `EXIT=0`, `status: "dry_run"`, `new_calls: 0`, `media_sha256: 50456e4e...`.
6. **Production `qa_scene.py` Run (204 frames):**
   - Inventory (`scene_inventory.json`): `791` objects, `[1, 204]`, `EXIT=0`.
   - Contract (`qa_contract.json` → `scene_inspection.json`): `55` objects, `39` static, `26` collision pairs across `204` frames → `static_changes: 0`, `contact_candidates: 2708`, `EXIT=0`. Note `qa_scene.py:L40` triggers `DeprecationWarning: 'Material.use_nodes' is expected to be removed in Blender 6.0`.

### Concrete Improvement Opportunities for QA Head
1. **Static material / texture-plate validation (`qa_scene.py`):** `qa_scene.py` only detects *changes* relative to frame 1 (`static_changes: 0`), so it completely missed `QA-08` (`ground_2_0`/`ground_1_3`/`ground_1_4` using `detail_covered_ai_plate.png` statically throughout the cutaway). Add optional contract rules: `expected_materials` / `forbidden_images_after_frame` (and resolve `Material.use_nodes` deprecation for Blender 6.0).
2. **Camera-space occlusion & visibility continuity (`qa_scene.py`):** BVH overlap (`2708` contacts) flags resting overlaps (`cover_00` and `ground_2_4` contacts for all 204 frames) without distinguishing *newly re-occluded* geometry; it missed `QA-07`. Add optional camera-ray per-frame visibility tracking for named target bricks so any drop (`visible → occluded_by_moving_cover → visible`) is flagged automatically.
3. **Audio loop-periodicity check:** Add FFT/autocorrelation loop detection (`lag 1–8s`) to catch mechanical ambience loops like `QA-09` (`0.9999` at `4.2s`).
4. **Tooling gap — `score_review.mjs` runtime:** `node` is not installed on PATH in this environment; consider a Python validator parity helper or documenting the runtime dependency.

---

## 4. Rubric Scoring & Verification (Evidence-Gated)

Verified [DIRECTOR-V02-DIR02E-V11-REVIEW-2026-11-26.json](DIRECTOR-V02-DIR02E-V11-REVIEW-2026-11-26.json) against exact `production/scripts/director/score_review.mjs` rules via Python (`node` absent on PATH):
- `errors: []`, `unmeasured: ["narrative", "motion", "continuity", "history", "pacing", "sound"]`, `open_gates: ["historical", "rights", "composition", "review", "provenance"]`, `weighted_score: null`, `decision: "ADJUST_OR_BLOCKED"`.
- **Composition & visual hierarchy:** **`3/5`** (V11 improves framing, scrims, and letterbox disclosures over V9 `2/5`, but remains limited by `QA-08` cover-material remnants on sump/drain rims, `QA-07` brick re-occlusion, and schematic CG).
- **All other 6 dimensions (`narrative`, `motion`, `continuity`, `history`, `pacing`, `sound`) & overall weighted score:** **`null`** (left uncertified per rubric rules).

---

## 5. Coverage, Unverified Limitations & Telemetry

- **Observed / Verified:** All `28` native Blender PNGs `frames_v2/0069.png`–`0096.png` plus `0001`, `0044`, `0097`, `0152`, `0204`; zoomed diagnostic crops (`zoom_69_96_step.png`, `zoom_sump_69_96_152_204.png`); `detail_open_ai_plate.png` vs `detail_covered_ai_plate.png`; `8` V11 native 720p stills (`3.0`, `5.958`, `6.5`, `11.958`, `12.0`, `13.4`, `15.8`, `18.5`); `all_frames_01..04` tile sheets; V11 MP4 (`1fps` multimodal video + audio); SHA256 hashes; FFprobe/decode; `ebur128`, `silencedetect`, RMS, `4.2s` lag autocorrelation; text-free `YDIF`; raw `frames_v2` sign-flips; `qa_scene.py` inventory + 204-frame contract; Blender camera-ray/UV forensic scripts (`forensic_report.json`, `forensic_closeup.json`, `exact_bricks_v2.json`, `probe_right_flap`, `check_proj_uv`).
- **Unverified / Remaining Gates (`unknown` / `null`):** Continuous 24fps native-resolution human playback (`motion: false`), calibrated human-ear listening (`audio: false`), independent viewer comprehension (`viewer_check: false`), Flow/image-gen commercial rights & provenance (`rights_verified: false`), `C004` creator re-review, post-V0.2 matched narration (`6–20.5s`), and Hindi timing.
- **Telemetry:**
  - **Model / tool:** Gemini 4 Neon (High) via Antigravity IDE + Blender `5.2.3 LTS` + FFmpeg/FFprobe + `.venv` Python `3.12.10` (`google-genai 3.6.1`).
  - **Gemini API calls / spend:** `0` API calls (`0` input/output/thinking tokens to Gemini API), `$0` cash, `0` new generations, `0` production edits.
  - **IDE agent tokens:** `null` (unavailable to runtime); **Agent wall-clock:** ~45 min (`2026-11-26 00:46–01:35` + ~10 min closeout); **Creator time:** `null`.

---

## 6. Recommended Next Actions

1. **To QA Head:** Add static material/image-plate assertions (`expected_materials` / `forbidden_images_after_frame`), camera-ray brick visibility-monotonicity checks, `Material.use_nodes` Blender 6.0 compatibility fix in `qa_scene.py`, audio loop-autocorrelation check, and optional `--start`/`--end` offset flags in `qa_gemini_video.py`.
2. **To Film Director (`ADJUST` — next production repair cycle):** Fix `QA-07` (fade `cover_01`–`05` immediately from lift `start` or fade in place without sweeping opaque slabs across revealed bricks, and keep `sump_side_-1.05_7_0` clear of cover sweep), fix `QA-08` (switch/crossfade `ground_2_0`, `ground_1_3`, `ground_1_4`, `ground_1_0`, `ground_3_0`, `ground_3_1` to `detail_open_ai_plate.png` during cutaway), replace the `4.2s` `S04` bird-chirp loop (`QA-09`), fix the `DIR-02D` hash typo (`QA-06b`), and preserve V9/V11 and `PB-CINEMATIC-V9` untouched until a clean V12 passes `DIR-02E` + 24fps human AV/viewer/rights gates.
