# Prototype B — DIR-02C editorial choice & DIR-02D plan (2026-11-25)

- **Task:** `DIR-02C` (Editorial direction) | **Status:** `SELECTED — READY FOR DIR-02D` (autonomous reversible edit/technical plan; no new provider spend, no generation, no final lock/publication)
- **Active roles:** Film Director + Story Director / Film Editor (+ Historical Supervisor boundary check)
- **Source SHA:** `8bd802a` (post-DIR-02A reconciled checkpoint)
- **Central question:** *"What made this street work?"* | **Target runtime:** 20–30s (`20.5s` selected) | **Budget:** `$0` new provider spend / `0` credits
- **Creator workflow preference recorded:** Google Flow (from creator's account when authorized/needed) for cinematic, motion, and audio reference development; Blender/Python for controlled final production; FFmpeg/FFprobe for assembly and technical testing; retain existing cleared footage where appropriate under Strategy v2.5. *(Note: `DIR-02D` stays `$0` / `0` Flow credits; future Flow runs still require credit authorization, UI-reference verification, provenance logging, and a connected browser/Flow session.)*

## 1. Reconciliation of existing local V10 edit (`prototypeB_director_v10_20261125`)

Verified `PrototypeB_director_sequence_v10_review.mp4` (`19.0s`, SHA256 `282b2f364e6e380f3b4ec755d229166579b696b734bf338c3460d2565cc9d4cb`, `I -17.7 LUFS`, `LRA 9.4 LU`, `TP -3.3 dBFS`), `prototypeB_director_v10.py`, and native boundary frames (`5.958s`, `11.958s`, `12.0s`, `15.8s`, `18.5s`):

- **What V10 improved vs V9:** Removed the redundant `12–15s` cropped well insert (D1), removed harsh synthetic pink noise after `6.0s`, raised disclaimer size from `16px` to `20px`, and introduced `"BENEATH THE SURFACE"` at `11.0s`.
- **Why V10 is NOT sufficient to adopt as final V0.2 candidate:**
  1. **Creator-flagged Blender drain-side flicker (`16s` in V9 → `13s` in V10) is 100% unfixed:** V10 reuses untouched `prototypeB_lived_in_v5_20261107/detail/frames/%04d.png`. Root cause verified in `production/scripts/blender/prototypeB_lived_in_v5.py:L15-L38,L64`: `V7_explanatory_cover_00..05` (frames `20–114`) and `ground_2_4` + 15 `sump_side_*` meshes (frames `112–138`) fade via `ShaderNodeBsdfTransparent` under **EEVEE default dithered transparency** (`taa_render_samples=96`), causing temporal sidewall/shadow flicker from frame 20 (`0.83s` into cutaway = `15.83s` in V9).
  2. **Scene transitions still jump:** `v10_native_11.958.png` (tight Flow well push-in, clipping well top) still hard-cuts *backward/outward* to wide static Blender framing at `v10_native_12.png`; `5.958s → 6.0s` remains an unbridged eye-level → overhead jump.
  3. **Volume drop persists:** Cuts abruptly at `5.65–6.0s` from narrated natural street ambience to `-inf dBFS` digital silence for 13 seconds (68% of runtime).
  4. **Typography contrast persists:** Unbacked white Arial captions/disclaimers still collide with bright stone slabs and fading covers (`v10_native_12.png`, `v10_native_15.8.png`).
  5. **Duration & manifest mismatch:** `19.0s` sits below the 20–30s target, and `v10/manifest.json` retains a stale copy-pasted 22s 4-shot `edit` array.

**Disposition:** Preserve V10 untouched as an earlier local test artifact; do **not** overwrite or delete it. Build the selected `DIR-02D` candidate cleanly as a new versioned build (`v11`).

## 2. Local `$0` inventory & technical feasibility verified

- **Retained Flow video/audio:** `S02_flow_omni12_take01_original.mp4` (`6.037s`), `S04_flow_omni12_take01_original.mp4` (`6.037s`), `Flow_narrated_test_original.mp4` (`6.037s` — audio hook only; video remains rejected as street/insert).
- **Local Blender 5.2 + RTX 5060 verified:** `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe` exists; source `production/generated/blender/prototypeB_lived_in_v5_detail_motion_20261107.blend` exists (prior 168-frame detail render took `147.34s` / `0.874 s/frame` at `$0`).
- **Local narration check:** `prototypeB_story_v6_20261107/S04_voice.wav` (`28.55s`) is `Microsoft Zira Desktop` temporary Windows TTS. Mixing robotic female TTS directly after the creator's 5/5 male Flow narrator would degrade cinematic quality and is **rejected**.

## 3. Comparison of two distinct `$0` editorial directions

| Criterion | Concept A — FFmpeg-Only Polish on Existing Footage (`V10+`, ~19.0s) | Concept B — Flow-Retained + Flicker-Free Local Blender Cutaway (`V11`, `20.5s`) — **SELECTED** |
|---|---|---|
| **Core idea** | Reuse untouched `v5` Blender PNGs; use FFmpeg for dip-to-black bridge, scrim-backed captions, temporal denoise (`hqdn3d`), tail trim, and warm room-tone handoff. | Retain Flow S02 (`0–6s`) and S04 (`6–12s`), add an explicit analytical bridge, and render a **new flicker-free local Blender 5.2 cutaway (`8.5s`, 204 frames)** matched to S04's closing framing with smooth motivated pullback + clean scrim typography + smooth room-tone handoff. |
| **Fixes D1 & transitions** | Removes `12–15s` insert, but `12.0s` STILL jumps outward from tight Flow well to wide static Blender (unless cropping/upscaling 720p). | **Yes:** removes `12–15s` insert, adds deliberate `0.4s` dip-to-dark analytical cue at `6.0s`, and starts Blender cutaway matched to `11.958s` scale before pulling back smoothly. |
| **Fixes Blender `16s` flicker (creator critical)** | **No:** EEVEE alpha-dither flicker is baked into `v5` PNGs; FFmpeg denoise blurs edges without eliminating sidewall flicker. | **Yes (root-cause fix):** replaces EEVEE dithered transparency with **Cycles OptiX + OpenImageDenoise** (or verified flicker-free opaque-lift/blended pass) on local RTX 5060 at `$0`. |
| **Fixes D2 (audio drop / white noise)** | Removes harsh pink noise & softens `5.8s` cliff via warm low-level room tone; `6–19s` stays un-narrated at `$0`. | Same `$0` audio limit: eliminates harsh white noise & sudden volume cliff via smooth crossfade into warm low-level room tone; logs matched single-voice narration (`6–20.5s`) as explicit post-V0.2 Flow/creator voice upgrade. |
| **Fixes D4 & D5 tail** | Fixes typography scrim/size and trims dead tail, but drops runtime to ~18.5–19.0s (<20s target). | Fixes typography scrim/size (`20px` disclosures + dark gradient band clear of reveal) AND lands at **`20.5s`** (inside 20–30s target) with controlled `1.5s` settle. |
| **Workflow fit & total effort** | Fast (~15 min), but fails the creator's #1 visual blocker (Blender flicker + zoom-out pop). | Directly validates the creator's preferred **Flow + Blender/Python + FFmpeg** workflow at `$0` (~20–30 min local effort, ~2–4 min GPU render). |

## 4. Selected beat, timing & source plan for `DIR-02D` (`Concept B / V11`, `20.5s`, `1280×720`, `24fps`)

| Timecode | Beat | Source clip / asset ID | Camera / transition | On-screen labels & captions (scrim-backed) | Audio plan (`$0`) |
|---|---|---|---|---|---|
| `0.0–6.0s` | **1. Enter & Hook** | `S02_flow_omni12_take01_original.mp4` (`1bc20827...`, native 24fps, 6.0s) | Eye-level forward drift down street; `0.3s` fade-to-dark analytical pause ending `6.0s`. | Bottom-left dark scrim: `ILLUSTRATIVE RECONSTRUCTION` (`20px`, `0.0–11.8s`). | Retained Flow hook from `Flow_narrated_test_original.mp4` (`9700d7bc...`, creator-confirmed verbatim + 5/5 clarity), high-pass 70Hz, loudnorm `-18 LUFS`, smooth crossfade (`4.8–6.0s`) into warm low-level room tone (no harsh pink hiss). |
| `6.0–12.0s` | **2. Discover** | `S04_flow_omni12_take01_original.mp4` (`2ef742da...`, native 24fps, 6.0s) | `0.3s` fade-from-dark into overhead well/platform/channel push-in; **explicit analytical cut** (no false spatial-continuity claim). `12–15s` insert removed. | Top-left analytical cue: `BENEATH THE SURFACE` (`24px`, `6.2–14.5s`). Bottom scrim captions: `Wells supplied water.` (`6.4–8.8s`); `Bathing platforms could drain towards street channels.` (`9.0–11.8s`). | Continuous subtle warm low-passed room tone (low level, no artificial water/stone foley or music; explicitly marked provisional un-narrated study pending matched single-voice narration pass). |
| `12.0–20.5s` | **3. Understand & Resolve** | **New local Blender 5.2 render** (`v6_clean_reveal`, 204 frames @ 24fps from preserved `prototypeB_lived_in_v5_detail_motion_20261107.blend`) | **Matched tighter start framing** at `12.0s` matching `11.958s` well/platform scale → smooth motivated pullback (`12.0–18.5s`) while cover slabs lift/reveal cleanly without dithered flicker → `2.0s` calm settle + `0.4s` fade out (`20.1–20.5s`). | Bottom scrim captions clear of reveal zone: `Many street channels were normally covered.` (`12.3–15.4s`); `Covers lifted here only to explain the arrangement.` (`15.6–19.8s`). Persistent `REPRESENTATIVE CUTAWAY / NOT ONE EXCAVATED SYSTEM` (`20px`, `12.0–20.5s`). | Gentle warm room tone holds steady through reveal and fades out cleanly `19.3–20.5s`. |

## 5. Historical boundaries, risks & `DIR-02D` execution guardrails

- **Claims & holds preserved:** Strictly within `C001`/`C004`/`C007`/`C008`/`C009` (no rulers/government, no water flow, no modern-sewer or intact-excavated-system claim, no invented costumes/script). `A009`/`A010` excluded. `S02-VT-A` preserved.
- **No material approval gate triggered:** Concept B implements routine reversible editorial/technical fixes directly responding to the creator's `PB-CINEMATIC-V9` inline comments without changing visual targets, historical claims, or budget. Proceed directly to **`DIR-02D`**.
- **`DIR-02D` hard caps:**
  1. `$0` cash, `0` provider credits, `0` new AI generations, `0` file deletions/overwrites.
  2. New versioned outputs only: Blender script `production/scripts/blender/prototypeB_clean_cutaway_v6.py`, Blender frames in `production/generated/validation/prototypeB_clean_cutaway_v6_20261125/`, FFmpeg assembly script `production/scripts/video/prototypeB_director_v11.py`, and movie `production/generated/validation/prototypeB_director_v11_20261125/PrototypeB_director_sequence_v11_review.mp4`.
  3. **Blender verification first (attempt cap):** Run a fast **3-frame check** (start match frame 1 + mid-reveal frame 60 + sump-reveal frame 132) using Cycles OptiX (or clean non-dithered method within 8 GB VRAM) and visually inspect for zero sidewall flicker and matched framing **before** launching the full 204-frame render. Maximum 2 cheap Blender shader/camera attempts before stopping or falling back to Concept A.
  4. **Explicit open items for `DIR-02E` / post-V0.2:** 24fps continuous playback QA, creator listening/visual check, matched single-voice narration for `6–20.5s` (via creator voice or authorized Google Flow pass), Flow asset rights/provenance clearance, and Hindi timing.

## 6. G02 telemetry

- **Model / tool:** Gemini 4 Neon (High) via Antigravity IDE (`read_file`, `run_command`, `write_file`, `edit_file`, `notion-update-page`)
- **New files loaded (progressive retrieval — zero re-reads of unchanged startup/DIR-02A docs):** `director/assignments/DIR-02C.md`, `production/scripts/blender/prototypeB_lived_in_v5.py` (70 lines), `prototypeB_lived_in_v5_20261107/manifest.json` (lines 1–120), 5 native V10 frames (`5.958s`, `11.958s`, `12.0s`, `15.8s`, `18.5s`), plus 2 deterministic Python metadata/ffprobe checks.
- **Subagents:** `0` | **Attempts:** `1` planning pass (`0` edits, `0` renders, `0` generations)
- **Tokens (provider):** `input: null`, `output: null`, `reasoning: null`, `cached: null` (unavailable to runtime)
- **Time / spend:** ~4 min agent wall-clock (`2026-11-25 22:20–22:24` local); creator time `null`; spend `$0` / `0` credits.
