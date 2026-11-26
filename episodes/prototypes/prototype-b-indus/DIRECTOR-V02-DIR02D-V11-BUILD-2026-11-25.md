# Prototype B — DIR-02D V11 Candidate Build Report (2026-11-25)

- **Task:** `DIR-02D` (Execute Concept B / `V11`) | **Status:** `READY FOR INDEPENDENT DIR-02E QA` (no cinematic GO, no flicker-free certification, no final lock or publication)
- **Active roles:** Film Editor + Production Manager
- **Parent Git SHA:** `a61bbec` (post-`DIR-02C` + independent `DIR-02E` V9-vs-V10 QA)
- **Spend / generations:** `$0` cash, `0` provider credits, `0` new AI generations, `0` deletions/overwrites
- **Reconciled Notion review:** `PB-CINEMATIC-V9` (`424f0224677081dfad71c4ac09aa1954`) is `Changes Requested` (`Blocking: Yes`, `Human Comments` blank, 3 unresolved creator inline discussions preserved untouched); `A009`/`A010` holds and `C001`/`C004`/`C007`/`C008`/`C009` claim boundaries preserved.

## 1. Outputs & Verified Provenance

- **Candidate MP4:** `production/generated/validation/prototypeB_director_v11_20261125/PrototypeB_director_sequence_v11_review.mp4`
  - **Spec:** `20.500s` (`492` frames), `1280×720`, `24fps`, H.264 High (`crf 17`), AAC LC `192 kbps`, `48 kHz` stereo, `+faststart`
  - **SHA256:** `50456e4e061fd5288a9feb039676658e4ba7245873b5479803af36943ef08862`
- **Assembly script & manifest:** `production/scripts/video/prototypeB_director_v11.py` | `production/generated/validation/prototypeB_director_v11_20261125/manifest.json`
- **Blender v6 script & blend:** `production/scripts/blender/prototypeB_clean_cutaway_v6.py` | `production/generated/blender/prototypeB_clean_cutaway_v6_detail_v2_20261125.blend`
- **Blender v6 full frames (`204` PNGs):** `production/generated/validation/prototypeB_clean_cutaway_v6_20261125/frames_v2/0001..0204.png` (`0001` SHA256 `4aa16c84...`, `0204` SHA256 `60427f0e...`)
- **Preserved originals (hashes verified unchanged before & after encode):**
  - `S02_flow_omni12_take01_original.mp4` (`1bc20827d11ab85c5f0c611552cd183921202f3cb883caf3a89d623d8c00df5e`)
  - `S04_flow_omni12_take01_original.mp4` (`2ef742da4befba596d9d1ae6b36713c453eaf79beb0b885b187b9a95e7d65431`)
  - `Flow_narrated_test_original.mp4` (`9700d7bc9afaf82c9f6cd85d9038a5bed6a73f3e04eb95416c4587903a8e054a`, audio hook only)
  - V9, V10, `v5` `.blend`/PNGs, and partial `frames/` (`v1` preview-cancelled run) preserved untouched.

## 2. Iterative Consecutive-Frame Validation & QA Fixes Implemented

1. **Blender preview iteration (consecutive frames, not isolated stills):**
   - `preview` (39 frames, `130.5s`): caught bottom-edge UV smear (`0132`/`0196`) from over-tilted camera shift (`shift_y=-0.045`) and recessed step on `cover_00`.
   - `preview_v2` (39 frames, `129.87s`): eliminated bottom-edge UV smear by keeping pullback inside `V4_fixed_texture_projector` frustum (`cam_end loc=(3.33,1.65,4.80), rot=(0.840,0,2.332), lens=32.0, shift=(0,0)`); user spotted jagged "broken" notch on `cover_00` at frame `0001` caused by local vertex tucking (`Z<=0.044`).
   - `preview_v3` (14 frames `0001` + `0024–0036`, `46.4s`): removed vertex tucking so `V7_explanatory_cover_00` remains intact/unwarped at frame 1 and fades smoothly in place (`frames 18–44`, `dy=0, dz=0`) without moving through the brick chute (`small_curb_*_6/7`). Visual check confirmed unbroken slab and clean fade clearance.
   - `frames_v2` full render (204 frames @ 24fps, Cycles OptiX fixed seed `251125`, `32` samples, `OPENIMAGEDENOISE`, `visible_shadow=False` on fading overlays): `1748.63s` (`8.568 s/frame` avg) on local RTX 5060.
2. **All six independent QA findings (`QA-01`–`QA-06`) addressed:**
   - **QA-01 (Blender drain-side flicker & slab/chute collision):** Replaced EEVEE `DITHERED` transparency with Cycles OptiX analytical transparency (`surface_render_method='BLENDED'`, `visible_shadow=False`) and in-place `cover_00` fade (`cover_01` `-X` verts nudged `>=-0.885` for chute clearance).
   - **QA-02 (Transitions & framing):** Added `0.3s` analytical dip-to-dark bridge (`5.70–6.30s`), aligned `"BENEATH THE SURFACE"` strictly after the cut (`6.3–14.5s`), and matched Blender frame 1 (`lens=44.0`) to S04's closing scale (`11.958s`) with smooth pullback across `12.0–19.83s`.
   - **QA-03 (Audio dropout / pink noise):** Replaced harsh synthetic pink noise (V9) and `13.09s` `-inf dBFS` silence (V10) with smooth voice-tail crossfade (`5.35–6.0s`) into crossfade-looped native Google Flow `S04` outdoor courtyard ambience (`5.0–20.5s`, `80–3200 Hz` shaped).
   - **QA-04 (Typography & scrims):** Placed `BENEATH THE SURFACE` and all explanatory captions on `black@0.62` dark scrims clear of the reveal zone, and moved `20px` disclosures (`#EAEAEA`) into the bottom `36px` black letterbox bar (`y=692`).
   - **QA-05 (Static tail):** Replaced ~2.7s dead static tail with smooth pullback through `19.83s`, `0.27s` settle, and `0.4s` fade out (`20.1–20.5s`).
   - **QA-06 (Manifest accuracy):** `manifest.json` accurately records `20.5s`, 3-beat `edit` array, verified SHA256 hashes, `PB-CINEMATIC-V9` (`Changes Requested`), and creator-confirmed verbatim hook.

## 3. Measured Technical Results (V11 vs V9/V10 Baselines)

| Metric | V9 / V10 Baseline | V11 Measured Result |
|---|---|---|
| Raw Blender drain ROI `flips>=4` (`thr=4`, `x=320..820, y=260..620`) | `v5` `0065–0068`: `770.5 avg / 930 max` (`1,026 max` in MP4) | `frames_v2` `0024–0036`: **`0`**; `0126–0136` (sump fade): **`3`**; `0188–0204`: **`0`**; `0060–0072` (active camera pullback across bricks): `2,817` (`mad_avg 3.155`, parallax motion) |
| Cut-boundary `YDIF` (`12.0s` well → cutaway) | V10: `37.39` (snap zoom-out); V9 `15.0s`: `37.48` | V11 `12.0s`: **`29.428`** (matched scale; `6.0s` dip: `15.587`–`16.057`) |
| `silencedetect` (`n=-55dB, d>=0.5s`) | V10: `13.09s` `-inf dBFS` silence | **`0` silence events** (`[]`) |
| Loudness & per-sec mono RMS | V9: `-17.9 LUFS` (`-58 dBFS` pink noise); V10: `-17.7 LUFS` (`-inf` after `6s`) | `I = -17.7 LUFS`, `LRA = 20.7 LU`, `TP = -3.3 dBFS`; hook `01–05s` `-19.2` to `-22.8 dBFS`, courtyard ambience `06–19s` steady **`-41.0` to `-43.8 dBFS`** (fade `-53.28 dBFS` at `20s`) |
| Decode & frame integrity | `528` (V9) / `456` (V10) | `492` frames decoded cleanly (`0` errors, `encode 10.67s`, `decode 0.34s`) |

## 4. Inspection Coverage, Limitations & Handoff to `DIR-02E`

- **Observed:** SHA256 hashes of V11, 3 Flow sources, and `frames_v2` bounds; `ffprobe`/`decode`/`ebur128`/`silencedetect`/per-second RMS/`signalstats YDIF`/pixel sign-flips; 8 native 720p V11 frames (`3.0`, `5.958`, `6.5`, `11.958`, `12.0`, `13.4`, `15.8`, `18.5`) + preview bursts; multimodal inspection of `PrototypeB_director_sequence_v11_review.mp4` (1fps video + embedded audio).
- **Cannot certify in `DIR-02D` (remains for independent `DIR-02E` QA & creator gates):**
  1. Continuous 24fps native-resolution human/QA playback (especially evaluating `0060–0072` camera zoom over brick textures and full `12–20.5s` playback to confirm whether creator-perceived flicker is resolved).
  2. Calibrated human listening check on the crossfade-looped `S04` courtyard ambience + hook transition.
  3. Independent viewer comprehension check, Flow asset commercial rights/provenance, `C004` creator re-review, post-V0.2 matched single-voice narration for `6–20.5s`, and Hindi timing.
- **Next task:** **`DIR-02E`** (Independent Quality Supervisor comparison of baseline V9 vs V11 candidate; preserve V9/V10/V11 and `PB-CINEMATIC-V9` untouched).

## 5. G02 Telemetry

- **Model / tool:** Gemini 4 Neon (High) via Antigravity IDE (`Blender 5.2.3 LTS`, `FFmpeg`/`FFprobe`, Python stdlib, Notion MCP `notion-fetch`/`notion-update-page`)
- **Documents loaded:** `director/STATE.md`, `HANDOFF.md`, `assignments/DIR-02D.md`, `DIRECTOR-V02-DIR02E-QA-REPORT-2026-11-25.md`, live Notion `PB-CINEMATIC-V9` & Director task, 12 preview/probe PNGs + 8 V11 native PNGs + V11 MP4.
- **Subagents / attempts / spend:** `0` subagents | `3` Blender previews (`preview`, `preview_v2`, `preview_v3`), `1` cancelled full render (`frames`), `1` completed full render (`frames_v2`), `1` V11 FFmpeg build | `$0` cash / `0` provider credits.
- **Tokens / time:** Provider tokens `null` (unavailable to runtime); Blender compute ~`34.2 min` (`130.5 + 129.9 + 46.4 + 1748.6s` excluding cancelled partial run); agent active coordination ~`15 min`; creator time `null`.
