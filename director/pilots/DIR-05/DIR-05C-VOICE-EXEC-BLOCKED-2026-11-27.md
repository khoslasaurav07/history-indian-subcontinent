# `DIR-05C-VOICE-EXEC` — Pre-Generation Gate Status: `BLOCKED` (Unverified Paid-Tier Billing)

- **Task / Decision Basis:** `DIR-05C-VOICE-EXEC` (`DIR-D018`, `DIR-D013`, canonical `main` @ `de43829328e6a49915035e107d8c1fe06ab0cc09`)
- **Disposition:** **`BLOCKED` PRIOR TO FIRST GENERATION CALL** (`$0.00` incremental spend, `0` TTS/API calls executed, `0` WAV files generated)
- **Routing (`DIR-D013` / `DIR-D018`):** Non-content blocker report submitted directly **Film Director → MAIN**. `QA Head (DIR-05C-VOICE-QA)` remains **`QUEUED`** (`0` audio candidate produced).
- **Verified Guarded Runner & Dry-Run Proof:**
  - Script: [pilot_dir05c_voice_exec_v1.py](file:///d:/history-indian-subcontinent/production/scripts/video/pilot_dir05c_voice_exec_v1.py) (SHA256 `c38f1ee7b058632c8e831aeb5a6732db74837179f2919b1db95762c852683847`)
  - Dry-run report: [dry_run_preflight_report.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir05c_voice_preflight_20261127/dry_run_preflight_report.json) (SHA256 `6418fad441cb49d82620ce3b933ab070fe9e3e2ae81f588c73e79594897011f9`)

---

## 1. Precondition Audit (`DIR-D018` Gate Checklist)

| Precondition | Live Check Result (`2026-11-27`) | Evidence & Status |
|---|---|---|
| 1. Creator Notion Approvals (`SCRIPT` & `VOICE-SPEND`) | **VERIFIED (`Approved`)** | Both [DIR-05C-SCRIPT](https://app.notion.com/p/425f0224677081b897adfe424ee23b4e) (`22:26:27Z`) and [DIR-05C-VOICE-SPEND](https://app.notion.com/p/425f022467708108aa75e2a34d15f509) (`22:26:37Z`) are `Approved` (`Human Comments` empty, `0` discussions on both). `DIR-05C-VISUAL-TARGET` is also `Approved` (`23:31:01Z`, `Human Comments` empty, `0` discussions). |
| 2. Approved Script v3 & Local Sync | **VERIFIED** | `main` fast-forwarded to `de43829`; verbatim Script v3 (`144` whitespace EN words / `148` split tokens) verified in `DIR-05C-VOICE-PREFLIGHT-v3.json`. |
| 3. Live Read-Only Gemini Model Availability (`$0`) | **VERIFIED on `v1beta`** | Default `v1` returns `404 NOT_FOUND`, **but** `http_options=HttpOptions(api_version='v1beta')` confirms BOTH approved models live: `models/gemini-2.5-pro-preview-tts` (`in=8192`, `out=16384`, `generateContent`) and `models/gemini-2.5-flash-preview-tts` (`in=8192`, `out=16384`, `generateContent`). |
| 4. Pricing, Terms & Enforceable Cap (`<= $2 / 15 calls / 45k out`) | **VERIFIED (`$0.902` worst-case)** | On `ai.google.dev`: Pro TTS Paid Tier `$1/1M` input, `$20/1M` output audio (no Free tier); Flash TTS Paid Tier `$0.50/1M` in, `$10/1M` out (Free tier excluded). `pilot_dir05c_voice_exec_v1.py --dry-run` reserved `15` call slots (`45,000` max output tokens, `2,040` est. input tokens) = **`$0.90204` worst-case < `$2.00` ceiling**; zero ElevenLabs auto-fallback. |
| 5. **Confirmed Paid-Tier Billing on `GEMINI_API_KEY` Project** | **BLOCKED (UNVERIFIED)** | Neither `DIR-05C-VOICE-SPEND` (`Human Comments` & discussions empty), chat history, local repo, nor any `$0` read-only Gemini Developer API endpoint confirms Cloud Billing Paid Tier status (`gcloud` and `GOOGLE_APPLICATION_CREDENTIALS` absent; probing `generate_content` is forbidden under `DIR-D018`). |

---

## 2. Exact Unblock Action Needed (`1` Confirmation — No Second `MAIN` Release Needed)

Per `DIR-D018`, conditional execution is **already released once billing is verified**:
- **Creator Action:** Confirm (in Notion [DIR-05C-VOICE-SPEND](https://app.notion.com/p/425f022467708108aa75e2a34d15f509) `Human Comments`/discussion OR directly in chat) that the Google Cloud / AI Studio project owning the local `GEMINI_API_KEY` has **Paid Tier billing active**.
- **Immediate Next Step Once Confirmed:** Run `pilot_dir05c_voice_exec_v1.py` with `--paid-tier-confirmed-ref "<reference>"` for `2–3` short auditions (`~500–800` words equiv. / `< $0.10`), check proper-noun pronunciation (`Shah Alam II`, `Diwani`, `Orissa`, `Siraj-ud-Daulah`, `Mir Jafar`, `Mir Qasim`, `Buxar`), generate the full 6-shot approved EN narration + bounded pickups, measure `ffprobe`/`ebur128`/`silencedetect`/`qa_audio_periodicity.py`, and route the audio candidate through **Independent QA Supervisor → QA Head (`DIR-05C-VOICE-QA`) → MAIN**.

---

## 3. Housekeeping Completed Under `DIR-D018` (`$0`)

- Uploaded the `3` unchanged QA-cleared `v2` shortlist PNGs (`optA` `c6cc4e4e...`, `optB` `7564a16b...`, `optC` `a2373db2...`) via Notion File Upload API and attached them directly onto [DIR-05C-VISUAL-TARGET](https://app.notion.com/p/425f0224677081e9b2bcd3757248602d) (`0` new image renders, `0` modifications to `Review Status`).
