# `DIR-05C-SLICE` — Film Director Review & Pre-Release Production Plan

- **Task / Decision Basis:** `DIR-05C-SLICE` recovery workflow (`DIR-D020`, `L013`, synced canonical `main` @ `91e96c7db5f4ea52a5eecbd1d2d2ee91e0fbf7a1`)
- **Live Notion Recovery Gate Checked (Untouched):** [DIR-05C — approve the complete AI-led recovery cut (up to $25)](https://app.notion.com/p/426f022467708173812cd69b098dcf6c) (`Review Status: Needs Review`, `Blocking: Yes`, empty `Human Comments`, `0` returned discussion comments as of live fetch on `2026-11-29`).
- **Inputs Reviewed:**
  - **MAIN Recovery Halt & Benchmark:** [DIR-05C-ROOT-CAUSE-AND-RECOVERY-2026-11-27.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-ROOT-CAUSE-AND-RECOVERY-2026-11-27.md)
  - **Story Director Paired Draft (`7dbc508`):** [DIR-05C-SILVER-DISK-EXAMPLE.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-SILVER-DISK-EXAMPLE.md)
  - **Cinematographer Camera Handoff (`ddfe8e6`):** [DIR-05C-SILVER-DISK-CAMERA-HANDOFF-v1.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-SILVER-DISK-CAMERA-HANDOFF-v1.md)
  - **Cinematic Research Recipes (`88de948`):** [DIR-05C-REF-v1/README.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-REF-v1/README.md), [hybrid-recipes.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-REF-v1/hybrid-recipes.md), [clean-map.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-REF-v1/clean-map.md)
  - **Claim & Provenance Ledger:** [eic-episode-1-source-ledger-2026-10-31.md](file:///d:/history-indian-subcontinent/research/sources/eic-episode-1-source-ledger-2026-10-31.md) (`C09`–`C13`, `C15`) & verified Commons assets [EIC-A04](file:///d:/history-indian-subcontinent/production/generated/assets/eic_shortlist_20261127/EIC-A04_rennell_dury_bihar_bengal_1776_pd.jpg) (`3b9a2984...`) and [EIC-A07](file:///d:/history-indian-subcontinent/production/generated/assets/eic_shortlist_20261127/EIC-A07_west_diwani_c1818_pd.jpg) (`46af4137...`).
- **Spend / Actions Executed in This Turn:** **`$0.00` incremental spend**, `0` TTS/API calls, `0` Flow generations, `0` Blender/FFmpeg production renders, `0` QA-library edits, `0` deletions (`v0` negative baseline `f3b5d0de...` and frozen WAV `v3` `6c8d3c7f...` untouched).

---

## 1. Honest Modality Disclosure & Pre-Generation Missing Input

- **Six-Panel Storyboard Image Not Saved Locally:** The Cinematographer handoff links to an authenticated external ChatGPT Library image (`chatgpt.com/library?file_id=libfile_9386b4abe4c08191b4a91a1febdb0d16...`), which is **not** present anywhere inside `D:\history-indian-subcontinent` or `Downloads`.
- **Direct Review Scope:** Film Director reviewed 100% of the Story Director's verbatim 62-word script, claim mapping, and the Cinematographer's complete panel-by-panel written camera, action, transition, continuity, and sound breakdown (`ddfe8e6`), cross-checked against `hybrid-recipes.md`, `clean-map.md`, `DIR-D020`, and `L013`.
- **Pre-Generation Action Required from Executive Producer / Cinematographer:** Export or save a local copy of the six-panel storyboard PNG into `director/pilots/DIR-05/` (or `Downloads`) before AI visual generation begins so Flow/image prompts match the exact panel compositions (`camera angles`, `palm orientation`, `coin size`, `doorway framing`).

---

## 2. Film Director Editorial & Cinematic Review

### A. Story Director 62-Word Draft — **ACCEPTED VERBATIM (`0` Wording Changes)**
> *"How does a trading company pay for an army? In Bengal, part of the answer lay in a farmer’s tax bill. The East India Company’s victories gave it a stronger hand with the Mughal emperor. He granted the traders the right to collect taxes through Indian officials. Now part of what that farmer paid could keep a Company soldier in the field."*

- **Story & Historical Audit (`PASS`):** Concrete question → grounded rural tax link → political leverage → Diwani grant via **Indian officials** (`C09–C13`, `C15`) → soldier payoff returning cleanly to the opening coin gap. No single-coin tracking fallacy, no conquest determinism, and no slide-deck prose.
- **Duration & Pacing Math (`L013` Compliant):** `62` words at **`150–160 WPM`** yields **`23.25–24.80s`** of speech. Adding clean `0.25–0.4s` lead-in, an intentional `~0.6–0.8s` breath after `"army?"` (Panel 1 scrape cut), and `~0.8–1.2s` visual settle after `"in the field"` yields a **`~25.5–27.0s`** sequence — squarely inside the `20–30s` slice target and safely above `L013`'s `125 WPM` hard floor (`0` reuse of `v0`'s sluggish `98.1 WPM` `master_v3` audio).

### B. Five Directorial & Technical Refinements (`0` Script Edits, Within `$25` Cap)

1. **R1 — Panel 5 L-Cut Timing Slip (`+1.2–1.5s` Locator Readability):**
   - Cinematographer provisionally assigned `17–20s` (`~3s`) to Panel 5 (`"...to collect taxes through Indian officials."`), which is only `~2.3s` of speech (`6` words @ `155 WPM`). Under `clean-map.md`, a clean locator needs orientation (`Bengal`, `Bihar`, `Orissa`) + `"Diwani grant · 12 August 1765"` + `"Locator map · 1776"` to remain legible at `360px` phone width.
   - **Director Decision:** Slip Panel 5 picture entry earlier onto `"He granted the traders the right"` (`~1.2–1.5s` L-cut before `"through Indian officials"`), giving the overhead `1776` map **`~4.0–4.5s`** total screen hold: `[0, ~1.8s]` settle & reveal regional names (`Bengal`, `Bihar`, `Orissa` in spoken/logical visual beat), `[~1.8s, ~4.0s]` 3D ledger leaf turns right-to-left on `"through Indian officials."`
2. **R2 — Panels 1 + 6 Unified Continuous-Take Split (Eliminating AI Finger-Roto Risk):**
   - Generating Panel 1 (pushing coin toward waiting open palm) and Panel 6 (same locked tabletop palm closing around coin → rack focus to marching column) as two separate AI clips invites lighting/hand/袖 cuff identity drift AND requires hand-rotoscoping curling AI fingers over a 3D coin.
   - **Director Decision:** Attempt **one continuous Flow clip** capturing the full palm-coin action (thumb push → brief waiting pause → fingers close → focus pull / crane-widen to gate exit) and split it at the editorial edit point (`head = Panel 1`, cut one beat before contact on coin scrape; `tail = Panel 6`, resume at exact palm/coin position). Only if Flow morphs the silver disk across `<= 3` cheap attempts will we switch to `hybrid-recipes.md` Recipe A (locked AI hand/palm plate + Blender Cycles Shadow-Catcher coin with manual finger occlusion matte).
3. **R3 — Panel 2 Match-Cut Velocity Registration:**
   - Extract the exact normalized `(x, y)` coordinates, disk pixel radius, and screen-right velocity vector from the final cut frame of Panel 1 before generating Panel 2 so the farmer's coins occupy the matched lower-third lane entering from left to right.
4. **R4 — Panels 4 & 5 Locked to Deterministic `$0.00` Local Blender 5.2 (`RTX 5060 8 GB`):**
   - Keeping historical evidence plates inside local Blender reserves **100% of Flow credits and `<= $15` AI visual budget** strictly for living scenes (Panels 1/6, 2, 3), while guaranteeing zero AI hallucination on archival painting/map text:
     - **Panel 4 (`EIC-A07`, `46af4137...`):** Build per `hybrid-recipes.md` Section A — locked desk perspective camera matching plate key-light, `EIC-A07` on a flat unwarped plane, hinged beveled archival paper mount lifting across the emperor with moving cast shadow, compact `"Later painting, c. 1818"` margin tag ONLY (`0` permanent footer bar per `L013`).
     - **Panel 5 (`EIC-A04`, `3b9a2984...`):** Build per `clean-map.md` — clean high-contrast cropped Rennell `1776` overhead locator (`48px` safe margins, `32–38px` `Bengal`/`Bihar`/`Orissa` labels, separate `"Diwani grant · 12 August 1765"` vs `"Locator map · 1776"` dates, tested at `360px` wide & grayscale so zero invented borders or conquest-wipe illusions appear) beneath a curved 3D Blender parchment ledger leaf turning right-to-left (`0` fingertip roto needed unless Flow hand element proves clean).
5. **R5 — Connected Single-Pass Narration First + Motivated Foley & Bed (`L013`):**
   - **Order Lock:** Author/measure connected narration FIRST; picture cuts slip to the real waveform BEFORE picture lock (`no time-stretch`).
   - Use verified existing `gemini-2.5-pro-preview-tts` (`v1beta`, `voice="Orus"` or brisk `Puck/Orus` audition, Paid Tier already confirmed, `<= $2` cap) with an energetic documentary pacing instruction targeting **`150–160 WPM`**, **ALL `62` words in one connected pass** (eliminating `DIR-05C-VOICE-EXEC` inter-clip `0.35s` gaps and `QA-V02` timbre shifts; fixing `"Bengal"` pronunciation cleanly). Hard reject any candidate `< 125 WPM`.
   - Mix dry narration (`~ -16 LUFS`) over a verified **`CC0` / YT Audio Library** subtle tense underscore (`-25` to `-28 LUFS`, cleanly ducked) + 6 motivated Foley sounds matching the Cinematographer's cut points: *(1)* silver scrape on wood, *(2)* light coin settle beside ledger, *(3)* riverbank reeds/footsteps bridging `3→4`, *(4)* stiff archival mount lift, *(5)* crisp ledger page turn, *(6)* palm-close + returning column footsteps fading with sunlit gate exit.

---

## 3. Post-Approval Shot Matrix & Execution Plan (Locked Until Creator `DIR-05C-SLICE` Approval)

| Panel | Target Spoken Anchor (`62w` Connected Read) | Method & Lead Tool | Max Cheap Attempts | Primary Visual Risks & Controls | Sound Motivation |
|---|---|---|---:|---|---|
| **P1** *(~0–4s)* | `"How does a trading company pay for an army?"` | Flow I2V/T2V (Head of Unified P1/P6 Split; fallback Blender disk + locked plate) | `3` | Coin morphing / premature touch; cut 1 beat before palm contact on scrape | Silver disk scrape on wood; brief breath hold after `"army?"` |
| **P2** *(~4–9s)* | `"In Bengal, part of the answer lay in a farmer’s tax bill."` | Flow video (farmer beside ledger, sunlit fields through doorway) | `3` | Morphing coins/hands, modern clothing; match coin lane/scale to P1 exit | Coins settling on ledger paper + subtle rural ambience |
| **P3** *(~9–13s)* | `"The East India Company’s victories gave it a stronger hand"` | Flow video (lateral tracking beside column behind riverbank reeds) | `3` | Gait/uniform drift (`85%` sepoy mix silhouette, avoid face heroics); full clip review | Rhythmic riverbank footsteps bridging across cut into P4 |
| **P4** *(~13–16.5s)* | `"with the Mughal emperor. He granted the traders the right"` | **Local Blender 5.2** (`$0`) — `EIC-A07` flat plate + hinged beveled mount & moving shadow | `3` | Shadow/hinge drift or plate warping; `"Later painting, c. 1818"` margin tag only (`L013`) | Quiet archival paper lift cue as shadow clears emperor |
| **P5** *(~16.5–21s)* | `"...granted the traders the right to collect taxes through Indian officials."` | **Local Blender 5.2** (`$0`) — clean `EIC-A04` `1776` locator + 3D turning ledger leaf | `3` | Fake 1765 border reading (`clean-map.md` `360px`/gray test); distinct 1765 grant vs 1776 map | Crisp parchment ledger leaf turn synced on `"through Indian officials"` |
| **P6** *(~21–26.5s)* | `"Now part of what that farmer paid could keep a Company soldier in the field."` | Flow I2V/T2V (Tail of Unified P1/P6 Split; focus pull to departing column) | `3` | Focus rack timing (`"soldier"` closes palm; exit room after line); preserve full temporal stability | Palm close thud + column footsteps rising gently into tail |

### Execution Sequence After Creator Approves `DIR-05C-SLICE`
1. **Preflight Gate (`$0`):** Confirm Creator Notion `Approved` (`Human Comments` + discussions), verify local storyboard PNG copy saved, and check Google Flow credit balance, per-call pricing/commercial terms, and client Gemini TTS cap (`<= $2`) BEFORE making any external generation call.
2. **Stage A — Audio Track (`<= $2` Gemini TTS + `$0` CC0 Mix Prep):** Audition/record connected 62-word read (`<= 3` calls), measure exact word/clause timestamps (`>= 145 WPM`, hard stop `< 125 WPM`), and freeze measured WAV cue timings.
3. **Stage B — Picture Generation & Local Blender (`<= $15` Flow/AI + `$0` Blender `<= 5.5 GB` VRAM):** Generate Flow clips (P1/P6 unified, P2, P3) checking full-motion temporal stability (`0` morph/drift), render local Blender P4 hinged mount & P5 clean `1776` locator (`<= 2` pre-pass checks before final 24fps strips).
4. **Stage C — Editorial Assembly (`$0` FFmpeg Compositing/Mix Only):** Slip picture cuts to measured audio cues (`L013` prohibits FFmpeg `drawbox/drawtext` slide layouts; Blender/composited titles only), mix `-16 LUFS` voice + `-26 LUFS` underscore + Foley (`TP <= -1.5 dBFS`, `24fps` CFR `1280×720` `yuv420p`), extract diagnostics (`ffprobe`, `ebur128`, `qa_audio_periodicity.py`), and inspect **full-speed MP4 with sound** via `read_file` before QA routing.
5. **Stage D — Direct Independent QA & Bounded Max-1 Revision (`<= $8` Reserve):** Route directly to **Independent QA Supervisor** for **sound-on full-clip playback audit** enforcing all `L013` / RCA hard gates (no hold `> 2.5s`, `< 125 WPM` reject, zero sidebars/footer bars, pronunciation, historical map implication, temporal AI artifact scan), apply at most `1` justified revision, then package final playable MP4, exact raw SHA256s, credit/spend ledger, VRAM/time telemetry, and QA verdict back to **MAIN** for batched Creator review.

---

## 4. Budget Envelope Summary (Proposed `DIR-05C-SLICE` — Zero Spent Now)

| Line Item | Proposed Limit | Actual Spent So Far | Notes |
|---|---:|---:|---|
| Narration (`Gemini Pro TTS v1beta`) | `<= $2.00` | `$0.00` | Connected 62w read; Paid Tier already verified; target `150–160 WPM` |
| AI Video/Visuals (Flow credits first + bounded top-up) | `<= $15.00` *(incl. Flow credits logged)* | `$0.00` | Covers P1/P6 split, P2, P3; P4 & P5 rendered locally in Blender (`$0`) |
| Bounded Post-QA Revision Reserve | `<= $8.00` | `$0.00` | Unlocked ONLY if Independent QA identifies a material defect (`max 1` pass) |
| Blender `5.2.3 LTS` / CC0 Music+SFX / FFmpeg | `$0.00` | `$0.00` | Local RTX 5060 `8 GB` (`<= 5.5 GB` cap); zero subscription purchases |
| **Total Incremental Slice Cap** | **`<= $25.00`** | **`$0.00`** | **Strictly gated on Notion `DIR-05C-SLICE` approval** |
