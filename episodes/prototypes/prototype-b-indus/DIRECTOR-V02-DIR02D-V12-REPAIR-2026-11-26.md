# Prototype B — DIR-02D V12 Bounded Repair Report (2026-11-26)

- **Task:** `DIR-02D` (Concept B Repair Pass — Attempt 2 of 3) | **Status:** `READY FOR INDEPENDENT DIR-02E QA` (no flicker-free certification, no cinematic GO, no final lock or publication)
- **Active roles:** Film Editor + Production Manager
- **Parent Git SHA:** `8c354a9` (reconciled QA Head Increment 2.1 benchmark validation)
- **Spend / generations:** `$0` cash, `0` provider credits, `0` Gemini API calls, `0` new AI generations, `0` deletions/overwrites
- **Reconciled Notion review:** `PB-CINEMATIC-V9` (`424f0224677081dfad71c4ac09aa1954`) remains `Changes Requested` (`Blocking: Yes`, `Human Comments` blank, 3 unresolved creator inline discussions preserved untouched); `A009`/`A010` holds and `C001`/`C004`/`C007`/`C008`/`C009` claim boundaries preserved.

## 1. Outputs & Authoritative SHA256 Provenance

- **Candidate MP4:** `production/generated/validation/prototypeB_director_v12_20261126/PrototypeB_director_sequence_v12_review.mp4`
  - **Spec:** `20.500000s` (`492` frames), `1280×720`, `24fps`, H.264 High (`3237.5 kbps` total mux, `crf 17`), AAC LC `192 kbps`, `48 kHz` stereo, `+faststart`
  - **SHA256:** `77396ddf04017ede2904358c54cea15546f1a36908efe4985f32569e049850b2`
- **Assembly script & manifest:** `production/scripts/video/prototypeB_director_v12.py` | `production/generated/validation/prototypeB_director_v12_20261126/manifest.json` *(note: `manifest.json` `edit[2].shot` text mentions vertical lift from an earlier draft, whereas actual rendered `v7` frames use pure in-place analytical fades `dy=0, dz=0`)*
- **Blender v7 script & final `.blend`:** `production/scripts/blender/prototypeB_clean_cutaway_v7.py` | `production/generated/blender/prototypeB_clean_cutaway_v7_detail_v5_20261126.blend`
- **Blender v7 full frames (`204` PNGs):** `production/generated/validation/prototypeB_clean_cutaway_v7_20261126/frames/0001..0204.png`
  - `0001.png` SHA256: `505998e2cb4a2cf5516d9ff514bb6aa16a4dfd0d05a5694c6475971f81f10216`
  - `0204.png` SHA256: `94a0e26fc2fb747387f12e8552e0588198437560cb390ec9dd4967ae3e29654c`
- **Preserved originals (3/3 SHA256 verified unchanged):**
  - `S02_flow_omni12_take01_original.mp4`: `1bc20827d11ab85c5f0c611552cd183921202f3cb883caf3a89d623d8c00df5e`
  - `S04_flow_omni12_take01_original.mp4`: `2ef742da4befba596d9d1ae6b36713c453eaf79beb0b885b187b9a95e7d65431`
  - `Flow_narrated_test_original.mp4`: `9700d7bc9afaf82c9f6cd85d9038a5bed6a73f3e04eb95416c4587903a8e054a` (audio hook only)
  - V9, V10, V11, `v5`/`v6` `.blend` & PNGs, QA Head tooling/benchmark outputs, `requirements.txt`, and `optix7cache.db` preserved untouched.

## 2. Targeted Defect Closures (`QA-07`, `QA-08`, `QA-09`, `QA-06b`)

1. **`QA-07` (Brick re-occlusion in `f69–96`, `sump_side_-1.05_7_0` & `drain_wall_*`):**
   - **Fix:** Switched `V7_explanatory_cover_01..05` in `prototypeB_clean_cutaway_v7.py` to pure in-place analytical cutaway fades (`dy=0.0, dz=0.0`, `start = 22 + idx * 10` → `end = start + 22`: `32..54`, `42..64`, `52..74`, `62..84`, `72..94`) alongside `cover_00` (`18..44`), Cycles OptiX (`24` samples, `OPENIMAGEDENOISE`, fixed seed `251126`, `max_bounces=1`, `visible_shadow=False`).
   - **Pre-render official `qa_reveal.py` gate (`v7_qa_reveal_pre_render_v5.json` vs `V11-QA-REGRESSION.json`):** **`visibility_candidates: 0`** (down from V11's `19` across `v6` and `2` in initial `v7_detail_v3` lift test).
   - **Rendered pixel stability (`frames/` ROI `x=320..820, y=260..620`, `flips>=4`, `thr=4`):** `0024–0036`: **`0`**; **`0069–0096`: `98`** (`max_flips: 5`, `mad_avg: 2.269`, down from V11's `2,817` in `0060–0072` / `1,163 max` in `0049–0108`); `0126–0136`: **`3`**; `0188–0204`: **`0`**.
2. **`QA-08` (Static cover-slab remnants on rear/outer sump rims `f38–204`):**
   - **Fix:** Reassigned the 6 static bordering ground objects (`ground_2_0`, `ground_1_3`, `ground_1_4`, `ground_1_0`, `ground_3_0`, `ground_3_1`) to `V4_projected_drain_interior` (`detail_open_ai_plate.png`), keeping `covered_continuation_*` and walls on `V4_projection_detail` (`detail_covered_ai_plate.png`).
   - **Pre-render official `qa_reveal.py` gate (`v7_qa_reveal_pre_render_v5.json`):** **`material_findings: 0`** (down from V11's `318`). Visual inspection of `frames/0152.png`, `frames/0204.png`, `v12_native_12.0.png`, `v12_native_15.8.png`, and `v12_native_18.5.png` confirms zero white stone-cover patches on rear/outer sump rims and clean seam alignment at `12.0s`.
3. **`QA-09` (4.2s looped `S04` bird-chirp ambience):**
   - **Fix (`prototypeB_director_v12.py`):** Replaced 4× looped `S04` `[0.5–5.5s]` with a non-repeating 3-segment crossfaded ambient bed (`S04 [0–6s]` single pass `85–2200 Hz` `+11 dB` → `S02 [0–6s]` warmed `85–1200 Hz` `+7 dB` → reversed `atempo=0.90` `S02 [0.2–6s]` warmed `85–1100 Hz` `+6 dB`, `1.2s` triangular crossfades across `5.0–20.5s`).
   - **Official `qa_audio_periodicity.py` gate (`v12_qa_audio_periodicity.json`, `6.5–19.0s`, `threshold=0.85`):** **`status: "NO_CANDIDATE"`**, best correlation **`0.041465`** at `lag = 2.188s` (eliminating V11's `0.999861` at `4.2s`).
   - **FFmpeg audio metrics:** `I = -17.7 LUFS`, `LRA = 21.1 LU`, `TP = -3.3 dBFS`, **`0` `silencedetect` events** (`-55 dB / 0.5s`), per-second mono RMS `-19.21` to `-22.82 dBFS` (`01–04s` speech) and `-38.87` to `-44.89 dBFS` (`06–19s` ambience, fading `-55.56 dBFS` at `20s`).
4. **`QA-06b` (Erratum for `DIRECTOR-V02-DIR02D-V11-BUILD-2026-11-25.md:L16`):**
   - Confirmed per `DIRECTOR-V02-DIR02E-V11-QA-REPORT-2026-11-26.md:L10` and `v11/manifest.json` that V11 `frames_v2` authoritative hashes are `0001.png` = `1baccfbdab211c9c195492faebc09a23ac90c068fd97d9c90b19c16f0da74557` and `0204.png` = `bb5673a371627d911fed7651552838224ba9499098c0a621049983ed8c42ea21` (line 16 of the earlier V11 build report cited stale `4aa16c84...` / `60427f0e...` values).

## 3. Inspection Coverage, Remaining Gates & Telemetry

- **Observed:** Pre-render `--verify-only` + official `qa_reveal.py` (`0` material findings, `0` visibility candidates); 18-frame `preview_v1` inspection; full 204-frame `frames/` render (`1127.94s`, `5.526 s/frame` avg); V12 FFprobe/decode (`0` errors, `encode 2.96s`); official `qa_audio_periodicity.py` (`NO_CANDIDATE`, `r=0.0415`); `ebur128`, `silencedetect`, per-second RMS, cut-boundary `YDIF` (`6.0s` dip `15.587–16.057`, `12.0s` cut `29.289`), raw `v7/frames` sign-flips; 4 V12 native 720p stills (`12.0`, `15.333`, `15.8`, `18.5`) + `frames/0152.png`, `frames/0204.png`; multimodal `PrototypeB_director_sequence_v12_review.mp4` (`1fps` + audio).
- **Unverified / Remaining Open Gates:** Independent `DIR-02E` V9-vs-V12 QA replay, continuous 24fps human AV playback, calibrated human-ear listening signoff, independent viewer check, `C004` creator re-review, Flow/image-gen commercial rights & provenance, post-V0.2 matched single-voice narration (`6–20.5s`), and Hindi timing.
- **G02 Telemetry:** Gemini 4 Neon (High) via Antigravity IDE (`Blender 5.2.3 LTS`, `FFmpeg`/`FFprobe`, `.venv` Python `3.12.10`) | `0` subagents | `0` Gemini API calls | `$0` cash / `0` credits | GPU render `~19.9 min` (`65.45s` preview + `1127.94s` full), agent coordination `~20 min`, IDE tokens & creator time `null`.
