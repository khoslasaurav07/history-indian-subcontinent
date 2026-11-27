# `DIR-05C-VOICE-EXEC` — Bounded Gemini Pro TTS Narration Execution & Measured Timing Report

- **Task / Decision Basis:** `DIR-05C-VOICE-EXEC` (`DIR-D018`, `DIR-D017`, `DIR-D013`, canonical `main` @ `6b5d47d4993c1dec2ea3cd1f21daa88cff8ef2d8`)
- **Paid-Tier Unblock Evidence:** Creator explicit chat confirmation (`2026-11-27T17:39:09-06:00`): `"yes Paid Tier billing is enabled"`.
- **Routing (`DIR-D013` / `DIR-D018`):**
  - **Produced EN Narration Candidate (WAVs + manifests + this report):** Routed **Film Director → Independent QA Supervisor → QA Head (`DIR-05C-VOICE-QA`) → MAIN** (+ Creator calibrated human listening required before narration lock).
  - **Non-Content Measured-Timing Edit Plan:** [DIR-05C-MEASURED-TIMING-PLAN-v1.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-MEASURED-TIMING-PLAN-v1.json) → **MAIN** (`v0` animatic remains gated on QA clearance, Creator listening, and MAIN bounded `v0` release).
- **Master Audio Deliverable (Click to Play / Inspect):** [DIR05C_en_narration_leveled_v3.wav](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir05c_voice_exec_20261127/master_v3/DIR05C_en_narration_leveled_v3.wav) (`6c8d3c7f...`, `48 kHz` mono PCM, `88.052s` / `2,113f` @ `24fps`, `-16.9 LUFS`, `TP = -1.8 dBFS`, zero time-stretch)

---

## 1. Execution Telemetry, Hard-Cap Compliance & Exact Provenance

- **Provider / Model / API Version:** Google Gemini Developer API (`v1beta`) via [pilot_dir05c_voice_exec_v2.py](file:///d:/history-indian-subcontinent/production/scripts/video/pilot_dir05c_voice_exec_v2.py), model **`gemini-2.5-pro-preview-tts`** (`$1.00/1M` input tokens, `$20.00/1M` audio output tokens; Paid Tier ONLY; data excluded from model training; zero fallback purchases/subscriptions).
- **Prompt & Voice Configuration:** `voice_name="Orus"` selected after A/B audition (`Charon` vs `Orus`); `response_modalities=["AUDIO"]`; `style_direction="Say the following in a calm, authoritative, measured documentary narrator tone: "`.
- **Cap Compliance (`usage_ledger.jsonl` `d1c8c8df...`):**
  - **API Calls:** **`8 / 15`** (`7` calls unused)
  - **Reserved Max Audio Output Tokens / Actual Output Audio Tokens:** `16,400` reserved (`45,000` cap) / **`2,883`** actual (`410` input tokens)
  - **Reserved Worst-Case USD / Actual Estimated API Spend:** `$0.328899` reserved (`$2.00` cap) / **`$0.058070`** actual estimated (`ide_tokens: null`, `creator_active_minutes: null`)

### Full 8-Call Ledger (`24 kHz` Mono `audio/L16` Raw Takes — All Preserved Untouched)

| Slot | Mode / Shot | Voice | Dur (`s`) | Tokens (`in`, `out`) | Actual Est. USD | Outcome / Listening Finding & Raw-Byte SHA256 |
|---|---|---|---:|---:|---:|---|
| `01` | `audition` `S01` | `Charon` | `17.251` | `57, 431` | `$0.008677` | Gravitas good, omitted `"the"` in `"Shah Alam II"`. Preserved unused (`927006390e6960c4ee737a1719f498464cb402dbbdb47c8066428ed73de01cd7`). |
| `02` | `audition` `S01` | **`Orus`** | **`16.851`** | `57, 421` | `$0.008477` | **LOCKED `S01`:** Crisp `"Shah Alam the Second"`, `"Diwani"`, `"Bengal, Bihar, and Orissa"`. (`ffc6ca931cc6ad4e15bdea64b7a3bb14fa47a260ccbebedbb5bb5f47e7f5dca8`) |
| `03` | `audition` `S03A` | **`Orus`** | **`16.971`** | `59, 424` | `$0.008539` | **LOCKED `S03A`:** Verbatim; crisp `"Nawab Siraj-ud-Daulah"`, `"Plassey"`, `"Mir Jafar"`. (`7878aa671e24c827d945381acfc749c1cdd767af4a38807fc1f9ef281eae048f`) |
| `04` | `beat` `S02` | `Orus` | `11.051` | `43, 276` | `$0.005563` | **DISCARDED ON LISTENING:** Slurred `"forts and courts"` as `"forts in courts"`. Preserved untouched (`c44df807a8b19b83896639ccbcd4596a79ca78ce43b02eaddcccfad81ac0fc7f`). |
| `05` | `beat` `S03B` | **`Orus`** | **`16.811`** | `57, 420` | `$0.008457` | **LOCKED `S03B`:** Verbatim; crisp `"Mir Qasim"`, `"Company servants'"`, `"Buxar"`, `"Indian sepoys"`. (`b83a5b59bc032e8114259d7b3f875450b1cfae14e97ee54e0b03faa7411e8dd4`) |
| `06` | `beat` `S04` | **`Orus`** | **`13.171`** | `43, 329` | `$0.006623` | **LOCKED `S04`:** Verbatim contingent cycle cadence (`"Debt"`, `"profiteering"`, `"no master plan"`). (`6531d7c726444c673384f9b0b6856f65b25ff70726c6a04c267bdb6221f76243`) |
| `07` | `beat` `S05` | **`Orus`** | **`11.691`** | `42, 292` | `$0.005882` | **LOCKED `S05`:** Verbatim authoritative close on existing Indian institutions & corporate reach. (`c630689491243a1f7cc844d6aac684f5b4fcf7e8ed472d98de615e22aab9d213`) |
| `08` | `pickup` `S02` | **`Orus`** | **`11.611`** | `52, 290` | `$0.005852` | **LOCKED `S02` (Pickup):** Cleanly fixed `"forts AND courts"` and `"1717"` privileges. (`4f183ce8468c082637b0f67c9e0993e641e9557c23a24648b4c6455f3a3bd0b3`) |

---

## 2. Master Assembly, Diagnostics & Listening Notes (`$0.00` Local FFmpeg)

- **Local Leveling Attempt Transparency (Preserved `v1`/`v2` Untouched):**
  - `v1` (`pilot_dir05c_voice_assemble_v1.py`, `master/`) failed true-peak check (`+0.6 dBFS` on linear `+5.8 dB` gain); `v2` (`master_v2/`) failed true-peak check (`-1.1 dBFS` intersample overshoot on `limit=0.8128`).
  - `v3` ([pilot_dir05c_voice_assemble_v3.py](file:///d:/history-indian-subcontinent/production/scripts/video/pilot_dir05c_voice_assemble_v3.py)) trimmed only dead edge silence (`> 0.12–0.14s`, **zero time-stretching**), stitched the 6 locked beats with `0.40s` lead-in, `0.35s` inter-beat gaps (~`0.54s` total pauses), and `0.45s` tail-out, and applied `volume=5.8dB,alimiter=level_in=1:level_out=1:limit=0.7079:attack=5:release=50:level=disabled`.
- **Master `v3` Artifacts & Diagnostics (`48,000 Hz`, Mono `pcm_s16le`):**
  - **Raw Uncompressed Master (`DIR05C_en_narration_raw_master_v3.wav`):** `88.052s`, SHA256 `758de61b7a9fc1bfb3759df2266b9c6a9b4e8512c1bb16be6e7109db673c0fa6`, `I = -22.3 LUFS`, `LRA = 2.6 LU`, `TP = -3.7 dBFS`.
  - **Leveled Delivery Master (`DIR05C_en_narration_leveled_v3.wav`):** `88.052s` (`2,113f` @ `24fps`), SHA256 `6c8d3c7f2551631f893b12a52624789bcd30dd0ccd4a7cfd3cce38e86543ee64`, **`I = -16.9 LUFS`** *(dry narration target `~-16.5 LUFS`, preserving headroom for future `-14` to `-16 LUFS` mixed program)*, **`LRA = 2.4 LU`**, **`TP = -1.8 dBFS <= -1.5 dBFS`**, `silencedetect` shows only natural `0.38–0.55s` breath/lead/tail rests (`0` dead gaps), and unmodified `qa_audio_periodicity.py` (`qa_audio_periodicity_v3.json` `2441a565...`) reports **`NO_CANDIDATE`** (`best_correlation = 0.012657`).
- **Film Director Listening Observations & Modality Limits:**
  - Directly inspected all `8` raw takes and the full `88.052s` leveled master `v3` via `read_file`. Verbatim fidelity matches approved `DIR-05C-SCRIPT` word-for-word, proper nouns (`Shah Alam II`, `Diwani`, `Siraj-ud-Daulah`, `Mir Jafar`, `Mir Qasim`, `Buxar`) are clear, inter-beat breath pacing is natural (`~100–130 wpm` documentary cadence, zero robotic rushing), and no clicks or limiter pumping are audible. *(Note: `S01` reads `"August twelve"` rather than `"August twelfth"`, which sounds idiomatic.)*
  - **Limitation:** Film Director inspection is NOT equivalent to **Creator calibrated real-time playback/listening** or **Independent QA Supervisor review (`DIR-05C-VOICE-QA`)**. Both remain required before narration lock.

---

## 3. Measured-Timing Edit Plan (`88.052s` / `2,113f` @ `24fps` — Non-Content `→ MAIN`)

| Shot | Measured Spoken Dur (`s`) | Master Cue (`s`) | 24fps Shot Window (`s` / Frames) | Provisional HI Est. (`Unmeasured`, `+20%`) | Carry-Forward Visual Target (`QA-SL-01..06` for Future Gated `v0`) |
|---|---|---|---|---|---|
| `DIR05C-S01` | `16.678s` | `0.400–17.078s` | `0.0000–17.2500s` (`f0–414`, `414f`) | `20.01s` *(unmeasured)* | Option A desk + `EIC-A07` (`NOT EYEWITNESS`); separate BL painting vs NAI grant (`QA-SL-01`). |
| `DIR05C-S02` | `11.327s` | `17.428–28.755s` | `17.2500–28.9167s` (`f414–694`, `280f`) | `13.59s` *(unmeasured)* | Option B `1776` Rennell (`EIC-A04`) + `1754` Fort William (`EIC-A01`); lift map contrast (`QA-SL-02/03`). |
| `DIR05C-S03A` | `16.600s` | `29.105–45.705s` | `28.9167–45.8750s` (`f694–1101`, `407f`) | `19.92s` *(unmeasured)* | `1756` Calcutta Plan (`EIC-A02`) + dated Plassey coalition map pins (`QA-SL-01/02`). |
| `DIR05C-S03B` | `16.379s` | `46.055–62.434s` | `45.8750–62.6250s` (`f1101–1503`, `402f`) | `19.65s` *(unmeasured)* | Visual focus on `1763` Mir Qasim trade dispute & `1764` Buxar Indian sepoys (`QA-SL-04`). |
| `DIR05C-S04` | `12.847s` | `62.784–75.631s` | `62.6250–75.7917s` (`f1503–1819`, `316f`) | `15.42s` *(unmeasured)* | Option C graphic cycle (`Leverage → Revenue → Armies`); clean typography + `Debt`/`Profiteering` strains (`QA-SL-05`). |
| `DIR05C-S05` | `11.621s` | `75.981–87.602s` | `75.7917–88.0417s` (`f1819–2113`, `294f`) | `13.95s` *(unmeasured)* | Option A-led institutional close (`EIC-A08` dropped); `0.25s` picture fade before `L010` bar (`QA-SL-06`). |
