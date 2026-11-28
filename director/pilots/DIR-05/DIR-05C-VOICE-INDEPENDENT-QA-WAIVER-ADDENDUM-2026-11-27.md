# `DIR-05C-VOICE-QA` — Append-Only Creator Waiver Addendum for `QA-V01` (`S02` Audio) (2026-11-27)

- **Addendum Basis & Immutable Audit Anchor:** Superseded neither [DIR-05C-VOICE-INDEPENDENT-QA-2026-11-27.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-VOICE-INDEPENDENT-QA-2026-11-27.md) nor [DIR-05C-VOICE-INDEPENDENT-QA-2026-11-27.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-VOICE-INDEPENDENT-QA-2026-11-27.json) at commit `ce6f69c32a9a8f7ca646272d7d5684467ffab5c6` (`$0.00` spend, `0` new TTS calls, `0` edits to audio/scripts/QA libraries, `0` deletions; `ide_tokens: null`, `creator_active_minutes: null`).
- **Creator Chat Direction (`2026-11-27T19:06:42-06:00`):** `"lets waive the s02 audio"` — Executive Producer / Creator elects **Option 2** (waiving `QA-V01` without executing a Call 9 `S02` pickup).

---

## 1. Scoped Waiver Record & Preserved Technical Status

- **Waived Finding (`QA-V01`):** `S02` Call 8 pickup ([08_pickup_DIR05C-S02_Orus_p1_and_courts.wav](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir05c_voice_exec_20261127/takes/08_pickup_DIR05C-S02_Orus_p1_and_courts.wav), `4f183ce8...`, `~25.5–26.2s` in `master_v3`) mispronounces `"Bengal's"` as `"BENG-guls"` and shifts `"Mughal"` to `"MOH-gul"`. This defect remains logged and **waived for internal `v0` animatic timing / testbed evaluation**; if `DIR-05C` advances to `v1` lock or any public release, `QA-V01` remains subject to re-check or pickup.
- **Preserved `PASS` Checks (`ce6f69c`):** All `7/7` baselines, `12/12` deliverables, `8/8` raw takes, `8/15` calls (`$0.05807 < $2.00`), `leveled_master_v3.wav` (`6c8d3c7f2551631f893b12a52624789bcd30dd0ccd4a7cfd3cce38e86543ee64`, `88.052s` / `2,113f` @ `24fps`, `I = -16.9 LUFS`, `LRA = 2.4 LU`, `TP = -1.8 dBFS <= -1.5`, `0` clips, `0` gap clicks), bit-exact `qa_audio_periodicity.py` (`2441a565...`, `NO_CANDIDATE`), verbatim script fidelity, and contiguous `2,113f` timing plan ([DIR-05C-MEASURED-TIMING-PLAN-v1.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-MEASURED-TIMING-PLAN-v1.json)) remain **`PASS`**.
- **Explicit Honesty & Modality Limits:**
  - `creator_calibrated_human_listening: false` (unattested — waiving `QA-V01` in chat does **not** constitute calibrated human playback/listening signoff; Creator listening remains required before final narration lock).
  - `QA-V02` minor inter-beat timbre/breath notes remain documented.
  - `hi_estimates_measured: false`; `v0_animatic` remains gated pending **QA Head (`DIR-05C-VOICE-QA`)** formal scoped clearance and **MAIN** bounded `v0` release (`DIR-D013` / `DIR-D018`).

---

## 2. Updated `DIR-D013` Handoff Summary

- **Task ID:** `DIR-05C-VOICE-QA`
- **Owner:** Independent Quality Supervisor
- **Deliverables:** [DIR-05C-VOICE-INDEPENDENT-QA-WAIVER-ADDENDUM-2026-11-27.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-VOICE-INDEPENDENT-QA-WAIVER-ADDENDUM-2026-11-27.md), [DIR-05C-VOICE-INDEPENDENT-QA-2026-11-27.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-VOICE-INDEPENDENT-QA-2026-11-27.md), [DIR-05C-VOICE-INDEPENDENT-QA-2026-11-27.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-VOICE-INDEPENDENT-QA-2026-11-27.json)
- **Status:** **`QA-V01` WAIVED BY CREATOR FOR `v0` TIMING — READY FOR QA HEAD SCOPED CLEARANCE → MAIN**
- **Next Recipient:** **QA Head (`DIR-05C-VOICE-QA`)** (formal scoped clearance of `master_v3`) → **MAIN** (bounded `v0` animatic release)
- **Blockers / Open Gates:** Pending **QA Head (`DIR-05C-VOICE-QA`)** formal scoped clearance and **MAIN** `v0` release; `creator_calibrated_human_listening: false` (still required before final narration lock); `QA-V01` carried as known waived defect (`v1`/public-release re-check).
