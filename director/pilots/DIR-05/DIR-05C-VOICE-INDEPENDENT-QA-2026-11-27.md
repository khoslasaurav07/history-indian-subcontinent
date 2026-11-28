# `DIR-05C-VOICE-QA` — Independent Quality Supervisor Audio Audit (`ADJUST`) (2026-11-27)

- **Role & Routing (`DIR-D013` / `DIR-D018`):** Independent Quality Supervisor read-only audit of `DIR-05C-VOICE-EXEC` (`1c5458e3ffaa77340456534859096fc270d9617d`), routed to **QA Head (`DIR-05C-VOICE-QA`)** for formal disposition → **MAIN** (+ Creator calibrated human listening required before narration lock).
- **Audit Scope & Spend:** `$0.00` incremental spend, `0` new API/TTS calls, `0` audio/script/QA-library edits, `0` deletions/overwrites (`ide_tokens: null`, `creator_active_minutes: null`).
- **Verdict to QA Head (`DIR-05C-VOICE-QA`):** **`ADJUST`** — **Technical, Hash, Cap, Loudness, Periodicity & Verbatim Script Checks `PASS`**, with **1 actionable pronunciation regression (`QA-V01`)** in locked `S02` pickup `08` (`"BENG-guls"` for `"Bengal's"` and `"MOH-gul"` for `"Mughal"` at `~25.5–26.2s` in `master_v3`, contradicting `S01`'s `"MOO-gul"` / `"ben-GAWL"` and `DIR-05C-SCRIPT-v3` Section 2 pronunciation guidance; missed by Film Director).

---

## 1. Hashes, Baselines, Ledger & Hard-Cap Verification

- **Frozen Baselines Untouched (`7/7` Match):** `V13` MP4 (`38aa0dc8...`), frozen `DIR-03A` `.blend` (`bae22faf...`) & MP4 (`34a7ea1b...`), frozen `DIR-04A` MP4 (`328196f8...`), and `v2` shortlist PNGs (`optA` `c6cc4e4e...`, `optB` `7564a16b...`, `optC` `a2373db2...`). Preserved `master/` & `master_v2/` leveling drafts and all `8` raw `takes/*.wav` untouched.
- **Deliverables & Periodicity Replay (`12/12` Match):**

| Artifact | Verified Raw-Byte SHA256 | Notes / LF-Normalized SHA256 |
|---|---|---|
| [DIR-05C-SCRIPT-v3-2026-11-27.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-SCRIPT-v3-2026-11-27.md) | `25f798e40efb9b64d9afb18726bdc10512bfada313711968e65414c8aa227786` | `144` whitespace words / `148` split tokens (LF identical) |
| [DIR-05C-VOICE-PREFLIGHT-v3.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-VOICE-PREFLIGHT-v3.json) | `4f78c2e626b5d7d145a96932b3f2391fcc8f303e81101ce5d1214f6c1bf15a4d` | Matches report (LF identical) |
| [DIR-05C-MEASURED-TIMING-PLAN-v1.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-MEASURED-TIMING-PLAN-v1.json) | `83ae792975d935ebd493b8a47c1079fd2545d05cff699f97e9899f88d31d2539` | Contiguous `2,113f`, `hi_estimates_measured: false` |
| [DIR-05C-VOICE-EXEC-REPORT-2026-11-27.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-VOICE-EXEC-REPORT-2026-11-27.md) | `3fb7bb6122797c376e62b7ca6f05124281799e75984b767fabe091f84db17bfd` | Matches report (LF identical) |
| `pilot_dir05c_voice_exec_v2.py` / `assemble_v3.py` | `33c15dde...` / `6eaa656e...` | Match report (LF identical) |
| `usage_ledger.jsonl` / `voice_exec_manifest_v3.json` | `d1c8c8df...` / `966cee6f...` | LF: `36ab203d...` / `67ce9351...` (match report) |
| `audio_diagnostics_v3.json` | `e51e5d3828a79994670774bcf0177284af6b903d131bf9944f279b2eb7c3a1aa` | LF: `f4931b87...` (matches independent `ebur128`/`silencedetect`) |
| **Unmodified `qa_audio_periodicity.py` Replay** (`0.378s`) | **`2441a5654cc9c7dd8ee6bdede676bf76f98c022c866d50cc431e81e49579acb5`** | **Bit-exact raw-byte match** (`LF: b79c8f81...`, `NO_CANDIDATE`, `r=0.012657`) |
| `DIR05C_en_narration_raw_master_v3.wav` | `758de61b7a9fc1bfb3759df2266b9c6a9b4e8512c1bb16be6e7109db673c0fa6` | `8,453,070` bytes, `88.052s`, `-22.3 LUFS`, `TP = -3.7 dBFS` |
| **`DIR05C_en_narration_leveled_v3.wav`** | **`6c8d3c7f2551631f893b12a52624789bcd30dd0ccd4a7cfd3cce38e86543ee64`** | `8,453,070` bytes, `88.052s`, **`-16.9 LUFS`**, **`TP = -1.8 dBFS <= -1.5`**, `LRA = 2.4 LU` |

- **Ledger & Cap Arithmetic (`usage_ledger.jsonl`):** `8 / 15` calls (`FinishReason.STOP`), `16,400 / 45,000` reserved max output tokens (`2,883` actual audio output tokens, `410` input tokens), `$0.328899` reserved worst-case (`$0.058070` actual estimated cost `< $2.00` cap), all `8/8` takes match `raw_sha256`/`bytes`/verbatim script/`gemini-2.5-pro-preview-tts`/`$1/$20` pricing, `0` leaked API keys (`AIza` scan clean).

---

## 2. Independent Audio Diagnostics & Waveform Audit (`1.584s`)

- **`ffprobe` & Zero-Error Decode:** `0` FFmpeg decode errors across all `8` `takes/*.wav`, `raw_master_v3.wav`, and `leveled_master_v3.wav` (`48000 Hz`, mono, `pcm_s16le`, `88.052s` = `4,226,496` samples, `0` time-stretch).
- **Loudness, Peak & Clipping (`leveled_master_v3.wav`):** Recomputed `ebur128` + `silencedetect` matches `audio_diagnostics_v3.json` identically (`I = -16.9 LUFS`, `LRA = 2.4 LU`, `TP = -1.8 dBFS <= -1.5 dBFS`). NumPy PCM audit confirms `0` NaN/Inf, `dc_offset = -1.4e-05`, `sample_peak = -3.001 dBFS` (`23,196 / 32,768`), **`0` clipped samples** (`>= 32,767`), tightly balanced per-beat RMS (`-16.704` to `-17.809 dBFS`, `1.105 dB` spread), and `0` interior amplitude across all `7` silence spans (`lead_in`, `5` inter-beat `0.35s` gaps, `tail_out`; edge fade max `<= 43 / 32,768`, zero stitch clicks).
- **Timing Plan Check:** `DIR-05C-MEASURED-TIMING-PLAN-v1.json` sums cleanly to `2,113` contiguous frames (`88.0417s` vs `88.052s`), all cues fit inside shot bounds, and provisional `+20%` HI estimates keep `hi_estimates_measured: false`.

---

## 3. Direct Multimodal Listening Findings & Actionable Recommendations

Direct inspection of `DIR05C_en_narration_leveled_v3.wav`, `01_audition_DIR05C-S01_Charon.wav`, `02_audition_DIR05C-S01_Orus.wav`, `04_beat_DIR05C-S02_Orus.wav`, and `08_pickup_DIR05C-S02_Orus_p1_and_courts.wav` verified:
- **Audition & Verbatim Text (`PASS`):** `Charon` (`01`) omitted `"the"` in `"Shah Alam II"` and read `"August twelfth"`; `Orus` (`02`) rendered `"Shah Alam the Second"` cleanly. All `6` locked beats (`S01`, `S02`, `S03A`, `S03B`, `S04`, `S05`) follow approved `DIR-05C-SCRIPT-v3` word-for-word, and Call 8 (`08_pickup`) fixed `04_beat`'s `"forts in courts"` slur to crisp `"forts and courts"`.
- **`QA-V01` (Moderate / Actionable — `S02` Pickup `08` Pronunciation Regression at `~25.5–26.2s`):** While fixing `"forts and courts"`, Call 8 (`08_pickup`) mispronounced **`"Bengal's"`** as **`"BENG-guls"`** (first-syllable stress rhyming with `"bangles"`/`"Bengals"`, contradicting `S01`'s `"ben-GAWL"` ~4s earlier and `DIR-05C-SCRIPT-v3` Section 2 guidance `ben-GAWL`) and shifted **`"Mughal"`** toward **`"MOH-gul"`** (vs `S01`'s `"MOO-gul"`). Discarded `04_beat` pronounced both `"Mughal"` (`MOO-gul`) and `"Bengal's"` (`ben-GAWLZ`) accurately, proving `Orus` can pronounce both cleanly.
- **`QA-V02` (Minor–Moderate — Inter-Beat Timbre/Prosody & Secondary Notes):** Separate per-beat calls cause subtle vocal proximity/timbre shifts at cuts (`S02` drier/tighter, `S03A` softer/breathier with an audible breath intake before `"At Plassey"` at `~38.5s`, `S03B` deeper/fuller at `46.1s`). Minor secondary pronunciation notes: `S01` `"August twelve"` (already noted by FD); `S03A` anglicized `"MEER JAF-fer"` (clear); `Siraj-ud-Daulah`, `Mir Qasim`, `Buxar`, `Diwani`, `Orissa`, `sepoys`, and `Company servants'` are clear and intelligible.

### Disposition Options for QA Head (`DIR-05C-VOICE-QA`)
1. **Option 1 (Recommended — Bounded `1`-Call `S02` Pickup):** Return `DIR-05C-VOICE-EXEC` for **`1` bounded `S02` pickup** (slot `09 / 15`, `~$0.006` est. spend inside `DIR-D018`'s remaining `7` calls and `$1.94` actual / `$1.67` reserved budget) targeting `"forts AND courts"`, `"MOO-gul"`, and `"ben-GAWLZ"`, followed by `$0` `master_v4` assembly + delta QA.
2. **Option 2 (Conditional Waiver for `v0` Timing Only):** QA Head / Creator explicitly accepts `master_v3` for internal `v0` animatic timing ONLY after Creator calibrated listening, logging `QA-V01` as a mandatory fix before `v1` lock.

---

## 4. Explicit Limitations & Mandatory `DIR-D013` Handoff Summary

- **Explicit Limitations:** `agent_multimodal_audio_listening: true`; `creator_calibrated_human_listening: false` (still required before narration lock); `hi_estimates_measured: false`; `v0_animatic: GATED`; `ide_tokens: null`; `creator_active_minutes: null`. Isolated evidence stored in `production/generated/validation/pilot_dir05c_voice_qa_20261127/`.
- **Handoff Summary (`DIR-D013` / `DIR-D018`):**
  - **Task ID:** `DIR-05C-VOICE-QA`
  - **Owner:** Independent Quality Supervisor
  - **Deliverables:** [DIR-05C-VOICE-INDEPENDENT-QA-2026-11-27.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-VOICE-INDEPENDENT-QA-2026-11-27.md), [DIR-05C-VOICE-INDEPENDENT-QA-2026-11-27.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-VOICE-INDEPENDENT-QA-2026-11-27.json), `production/generated/validation/pilot_dir05c_voice_qa_20261127/` (`indep_voice_qa.py`/`.json`, `indep_qa_audio_periodicity_v3.json`)
  - **Status:** **`INDEPENDENT QA COMPLETE — ADJUST` (`QA-V01` `S02` pronunciation regression in Call 8; technical/hash/cap/loudness/periodicity checks `PASS`; awaiting QA Head disposition)**
  - **Next Recipient:** **QA Head (`DIR-05C-VOICE-QA`)** → **MAIN** (or bounded `S02` pickup to Film Director if QA Head directs Option 1)
  - **Blockers / Open Gates:** `QA-V01` (`"BENG-guls"` / `"MOH-gul"` in `S02` pickup `08`); pending QA Head formal disposition and Creator calibrated human listening before narration lock.
