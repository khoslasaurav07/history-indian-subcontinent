# `DIR-05C-VIDEO-STAGE` Step 1 (`v0` Audio-Locked Animatic) — Film Director Report

- **Task / Decision Basis:** `DIR-05C-VIDEO-STAGE` Step 1 (`DIR-D019`, `DIR-D018`, `DIR-D017`, `DIR-D013`, synced canonical `main` @ `e2e8815ea2afe93cd14c7f332fd2e3c674259ed2`)
- **Direct Routing (`DIR-D019`):** **Film Director → Independent QA Supervisor (`DIR-05C-VIDEO-QA`)** for scoped `v0` inspection & clearance. **Conditional Step 2 (`v1` cinematic baseline) is NOT started** until Independent QA Supervisor clears `v0`. Zero MAIN escalation needed (`0` blockers, `0` unapproved spend).
- **Primary `v0` Deliverable (Click to Watch / Listen):** [DIR05C_v0_animatic_24fps.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir05c_v0_animatic_20261127/v2/DIR05C_v0_animatic_24fps.mp4) (`f3b5d0de83491246ed77c39b644cda59c08df3166fabdf3298614368f6956b0d`, `5,660,413` bytes, `1280×720` `yuv420p` `h264`, `24/1 fps`, **`2,114` frames = `88.083333s` exact**, `48 kHz` mono `aac` `192k`)
- **Versioned EDL & Manifest:** [DIR-05C-V0-EDL-v1.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-V0-EDL-v1.json) (`a9b0022ee5fee70f165cff615584a23b86e4083485506f3a06a27eb61dbc1f17`) | [v0_animatic_manifest.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir05c_v0_animatic_20261127/v2/v0_animatic_manifest.json) (`7367f4981d05425939dff429100589e20873e4c755d4ced011c42f4ea20ac899`)
- **Scripts:** Attempt 1 (preserved aborted) [pilot_dir05c_v0_animatic_v1.py](file:///d:/history-indian-subcontinent/production/scripts/video/pilot_dir05c_v0_animatic_v1.py) | Attempt 2 (completed `v2/` outputs) [pilot_dir05c_v0_animatic_v2.py](file:///d:/history-indian-subcontinent/production/scripts/video/pilot_dir05c_v0_animatic_v2.py)

---

## 1. Cost, Render Budget & Governance Compliance (`DIR-D019`)

| Metric | Value / Status | Limit / Reference |
|---|---|---|
| Incremental Provider Spend | **`$0.00`** (`0` TTS/API calls, `0` AI generations) | `$0.00` authorized for `DIR-05C-VIDEO-STAGE` |
| Attempts Used | **`2 / 3`** *(Attempt 1 aborted at `~148.0s` decoding 54 MP `EIC-A04` per frame; Attempt 2 pre-scaled base plates once and completed in **`11.826s`**)* | `<= 3` cheap attempts per method |
| Cumulative `v0` Render Wall Time | **`159.826s`** (`148.0s` Att. 1 + `11.826s` Att. 2) | **`1,940.174s` (`~32.3 min`) remaining** of `2,100.0s` stage cap |
| Peak VRAM Footprint | Flat 2D FFmpeg + `numpy` (`0` Cycles/Eevee renders in `v0`) | Well below `5.5 GB` hard cap |
| QA-Library & Asset Hygiene | `0` edits to `qa_*.py`; `0` deletions/overwrites; `EIC-A08`, `NAM`, `A009`/`A010`, V13, & Natural Earth (`A001`) absent | Frozen EN WAV `v3` (`6c8d3c7f...`) & `4/4` PD/CC0 plates verified unchanged |
| Creator Labor / IDE Tokens | `ide_tokens: null`, `creator_active_minutes: null` | Real-time `24fps` AV playback (`false`) & Creator calibrated listening (`false`) batched at stage end |

---

## 2. Mandatory Timing Fix & Half-Open EDL Summary (`DIR-05C-V0-EDL-v1.json`)

- **Fractional-Frame Endpoint Correction (`2,113f → 2,114f`):** Frozen EN master [DIR05C_en_narration_leveled_v3.wav](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir05c_voice_exec_20261127/master_v3/DIR05C_en_narration_leveled_v3.wav) (`6c8d3c7f...`) contains `4,226,496` PCM samples at `48,000 Hz` (`88.052000s`). Using `ceil(88.052 * 24) = 2,114` frames (`88.083333s`), [DIR05C_v0_audio_padded_2114f.wav](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir05c_v0_animatic_20261127/v2/audio/DIR05C_v0_audio_padded_2114f.wav) (`1ca2941f...`) appends ONLY `1,504` trailing silent samples (`0.031333s` → `4,228,000` samples total) with zero speech clipping and zero time-stretch.
- **Hindi Shared-Picture Status:** **`NOT_VALIDATED_DEFERRED`** (`hi_estimates_measured: false`, `no_forced_en_padding: true`, `0` Hindi TTS calls).
- **Known Retained Audio Waivers:** `QA-V01` (`S02` Call 8 `"BENG-guls"/"MOH-gul"`) waived by Creator ONLY for internal working `v0`/`v1`/optional `v2` testbed (`86d1307`, `DIR-D019`); `QA-V02` minor notes retained.

| Shot ID | Half-Open Frames | Window (`s`) | EN Spoken Cue (`s`) | `v0` Visual Grammar & Carry-Forward Notes Addressed (`QA-SL-01..06`) | Shot MP4 SHA256 (`v2/shots/`) |
|---|---|---|---|---|---|
| `DIR05C-S01` | `[0, 414)` (`414f`) | `0.0000–17.2500` | `0.400–17.078` | Option A desk + `EIC-A07` (`c. 1818` West, `NOT EYEWITNESS`); separated BL Foster 29 painting vs NAI `12 Aug 1765` grant lines (`QA-SL-01`); hook card reveals at `11.5s`. | `1f2b23bc...` |
| `DIR05C-S02` | `[414, 694)` (`280f`) | `17.2500–28.9167` | `17.428–28.755` | Option B dark slate + contrast-lifted `EIC-A04` Bengal/Hooghly map (`QA-SL-02`) + `EIC-A01` Fort William `1754` CC0 (`hand-colored`, `QA-SL-03`); timed separation of pre-1756 forts/courts vs `1717` trading privileges. | `05fe3c59...` |
| `DIR05C-S03A` | `[694, 1101)` (`407f`) | `28.9167–45.8750` | `29.105–45.705` | Beat 1 (`0–8.8s` local): `1756` Calcutta Plan (`EIC-A02`) & Siraj-ud-Daulah clash; Beat 2 (`8.8s+`): lifted `EIC-A04` Central Bengal & `1757` Plassey coalition installing Mir Jafar. | `97555d0f...` |
| `DIR05C-S03B` | `[1101, 1503)` (`402f`) | `45.8750–62.6250` | `46.055–62.434` | Explicit Bihar–Ganga western corridor crop of `EIC-A04` (`QA-SL-04` separation from 1754–1756 Calcutta); `1763` Mir Qasim inland-trade challenge → `1764` Buxar Indian sepoy force victory (`6.8s+`). | `498dffab...` |
| `DIR05C-S04` | `[1503, 1819)` (`316f`) | `62.6250–75.7917` | `62.784–75.631` | Option C split: left rail framed as `1754–1756` trading-post baseline (`QA-SL-04`); centered progression + `numpy` RGBA vector arrows & dashed return arc (`QA-SL-05`); strains strictly `Debt & War Costs` & `Private Profiteering`. | `2566a13a...` |
| `DIR05C-S05` | `[1819, 2114)` (`295f`) | `75.7917–88.0833` | `75.981–87.602` | Option A archival close + `EIC-A04` overview (`EIC-A08` Treaty dropped); inherited Indian institutions continuity; `0.25s` (`[2108, 2114)`) upper-canvas fade to black over steady `36px` `L010` bar. | `ab513008...` |

---

## 3. Technical & Pixel Self-Preflight Evidence (`PASS` Internal Preflight; Pending Supervisor QA)

- **FFprobe & Decode Integrity:** Video `1280×720`, `yuv420p`, `24/1 fps`, `nb_frames = 2114`, `duration = 88.083333s`; Audio `aac`, `48000 Hz`, mono, `duration = 88.083333s`; `ffmpeg -v error -f null -` returned `0` decode errors.
- **Audio Loudness & Periodicity:** `ebur128` on muxed `DIR05C_v0_animatic_24fps.mp4` measured **`I = -16.9 LUFS`**, **`LRA = 2.4 LU`**, **`TP = -1.9 dBFS <= -1.5 dBFS`**; unmodified `qa_audio_periodicity.py` (`qa_audio_periodicity_v0.json`) returned **`NO_CANDIDATE`** (`best_correlation = 0.012657`).
- **Native Keyframe Pixel Inspection (`15 / 15` Inspected PNGs in `v2/qc_frames/`):** Visual check across `S01` (`f0010`, `f0320`), `S02` (`f0424`, `f0620`), `S03A` (`f0750`, `f0960`), `S03B` (`f1150`, `f1360`), `S04` (`f1520`, `f1760`), and `S05` (`f1840`, `f2020`, `f2107`, `f2110`, `f2113`) verified crisp centered text, zero overlaps/clipping, zero internal review tags, legible lifted Rennell 1776 geography, crisp vector arrows/arc, and clean `0.25s` upper-frame fade over the steady `36px` `L010` disclosure bar (`f2107 → f2113`).
- **Scope Limitations:** Film Director self-preflight uses still keyframes and stream checks rather than continuous real-time `24fps` human playback or calibrated human listening (`both false`), and is NOT independent QA acceptance.

---

## 4. Direct Handoff Summary (`DIR-D019` / `DIR-D013`)

- **Task ID:** `DIR-05C-VIDEO-STAGE` (Step 1 `v0` Audio-Locked Animatic)
- **Owner:** HIS AI Film Director
- **Deliverables:** `DIR05C_v0_animatic_24fps.mp4` (`f3b5d0de...`), `DIR05C_v0_audio_padded_2114f.wav` (`1ca2941f...`), `DIR-05C-V0-EDL-v1.json` (`a9b0022e...`), `v0_animatic_manifest.json` (`7367f498...`), `pilot_dir05c_v0_animatic_v2.py`, `DIR-05C-V0-ANIMATIC-REPORT-2026-11-27.md`
- **Status:** **`V0 ANIMATIC COMPLETE ($0.00 SPENT; 2,114f / 88.0833s; 159.826s OF 2,100s BUDGET) — ROUTED DIRECTLY TO INDEPENDENT QA SUPERVISOR`**
- **Next Recipient:** **Independent Quality Supervisor (`DIR-05C-VIDEO-QA`)** — direct `v0` inspection & scoped clearance (`DIR-D019`), before Film Director starts conditional `v1` baseline (`1,940.174s` remaining render budget).
- **Blockers / Escalations to MAIN:** None (`0` blockers; routine `v0 → Supervisor` loop per `DIR-D019`).
