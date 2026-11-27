# V0.5.3 `DIR-05C-TESTBED-PLAN` — ~64s Historical AV Mini-Documentary Testbed Plan (Planning Only)

- **Task / Decision:** `DIR-05C-TESTBED-PLAN` (`DIR-D015`, canonical `main` @ `4d77412c5ab92945f5037b59ee0fc5b2d073b21d`)
- **Status:** **PLANNING ONLY — EXECUTION & SPEND GATED** (`$0.00` spent; `0` renders, encodes, API calls, or asset downloads in this step).
- **Routing (`DIR-D013`):** Non-content plan submitted **Film Director → MAIN**. Any future produced content (Baseline `v1` and Revision `v2`) MUST follow `DIR-D013` (**Film Director → Independent QA Supervisor → QA Head → MAIN**).
- **Machine-Readable Outline:** [DIR-05C-TESTBED-OUTLINE-v1.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-TESTBED-OUTLINE-v1.json)

---

## 1. Topic Selection & Reuse Tradeoff (`45–90s` Target, `~64s` Chosen)

| Option | Subject & Duration | Existing Verified Inputs | Filmmaking, Rights & V0.6/V0.7 Reusability Tradeoff | Verdict |
|---|---|---|---|---|
| **Option A (Recommended)** | **East India Company (1756–1765): *"How a Private Company Got Bengal's Taxes"*** (`64.0s`, `1,536f` @ `24fps`) | [EIC Source & Claim Ledger](file:///d:/history-indian-subcontinent/research/sources/eic-episode-1-source-ledger-2026-10-31.md) (`C01–C15`), [EIC Pre-Production Pass](file:///d:/history-indian-subcontinent/episodes/east-india-company/preproduction-first-pass-2026-10-31.md) (Hook A & fiscal-military ratchet), `A001` Natural Earth CC0 vectors, 5 public-domain/CC0 archival engravings & paintings already cataloged. | Advances Milestone 0 provisional Episode 1 leader; naturally pairs 2.5D archival parallax + Blender 3D maps/diagrams + optional AI atmosphere; **fresh narrative material** eliminates Indus V9–V13 reviewer fatigue and enables genuine V0.6 fresh-agent lesson transfer & V0.7 specialist testing. | **RECOMMENDED** |
| **Option B (Fallback)** | **Indus Water Engineering & Undeciphered Script** (`~60s`) | Creator-approved `C001–C008`, CC0 `A001–A007` (incl. CMA Seal `1973.160`, Poly Haven plaster/sand, Freesound water Foley). | Avoids new historical ledger research, **but** still requires replacing all uncleared V13 Flow/Codex plates and re-tests over-familiar V9–V13 geometry. | Fallback only if `MAIN` prefers Indus |

---

## 2. Option A Narrative Arc, Script (~147 EN Words) & Mixed-Media Shot Outline

Applies all 5 lessons from `DIR-05B-CRITIQUE` (no silent gaps, `>30°` / scale-distinct cuts, visual hierarchy, narrative *Resolve* beat) and `L010` (picture fades before steady `16px` letterbox disclosures):

| Shot ID | Time (`Dur`) | Beat Role | Spoken EN Script (Draft — Pending Human Review) | Visual Method & Assets | On-Screen Disclosure / Caveat |
|---|---|---|---|---|---|
| `DIR05C-S01` | `0.0–10.0s` (`10.0s`) | **Hook** *(1765 Paradox)* | *"In August 1765, a Mughal emperor granted a private trading company the right to tax Bengal. The East India Company was not a country—it had shareholders. How did merchants end up collecting a state's taxes?"* (`~40w`, `~8.8s`) | **2.5D Archival + Blender Macro:** Slow push into PD *Treaty of Allahabad* (`16 Aug 1765`) seal/text → crisp Blender date/title overlay (`Aug 1765`). | `TREATY OF ALLAHABAD (16 AUG 1765) — PUBLIC DOMAIN`; distinguish `12 Aug` Diwani vs `16 Aug` Allahabad (`C10`). |
| `DIR05C-S02` | `10.0–22.0s` (`12.0s`) | **Historical Context** *(Pre-1757 Jurisdiction)* | *"It did not start from nothing. Under a 1717 imperial farman, the Company already held trading privileges, fortified Calcutta, and ran its own courts inside an active Mughal Bengal."* (`~29w`, `~9.6s`) | **2.5D Engraving → Blender Relief Map:** Parallax on 1754 Rijksmuseum CC0 *Fort William* engraving (`0–5s`) → wide cut (`>35°`) to Blender 3D Natural Earth (`A001`) Bengal river/settlement map (`1756`, no modern borders). | `FORT WILLIAM (1754 ENGRAVING, CC0)` / `DATED HISTORICAL MAP (1756)`; no vacuum framing (`C01`, `C02`, `C03`). |
| `DIR05C-S03` | `22.0–38.0s` (`16.0s`) | **Turning Points** *(Plassey → Buxar)* | *"When clashes over fortifications and private inland trade erupted in 1756, the Company joined a Bengal coalition at Plassey—and became a kingmaker. Seven years later, after Nawab Mir Qasim tried to curb those privileges, Company armies—built mostly of Indian sepoys—defeated a wider coalition at Buxar."* (`~48w`, `~13.0s`) | **Mixed 2.5D + Animated Map (+ Optional Gated Flow Atmosphere):** Annotated 1756 Calcutta plan (`PD`) → Blender Plassey/Buxar threshold markers (`1757` → `1763` → `1764`) + archival plates. *(Optional 4s Flow river/sepoy-camp atmosphere if rights & credits cleared.)* | `CALCUTTA PLAN (1756, PD)` / `THRESHOLD MAP (1757–1764)`; highlight Indian sepoys (`C06`) & coalition (`C04`, `C08`, `C09`). |
| `DIR05C-S04` | `38.0–54.0s` (`16.0s`) | **Explanatory Sequence** *(Fiscal-Military Ratchet)* | *"That victory turned leverage into a loop: political control secured tax revenue, revenue paid for a larger army, and armed force protected more revenue—yet still strained under private corruption, debt, and inherited Indian officials."* (`~36w`, `~12.6s`) | **Blender 3D Kinetic Mechanism Diagram:** Crisp 3-node loop (**Leverage → Army → Revenue**) building in 3D space over parchment/map bed, then **visually fractured** by 3 caveat callouts (*Debt*, *Private Trade*, *Indian Officials*). | `CONCEPTUAL MODEL — NOT A MASTER PLAN`; visually breaks closed loop (`C11`, `C12`, `C13`, `C14`). |
| `DIR05C-S05` | `54.0–64.0s` (`10.0s`) | **Narrative Payoff** *(Corporate Paradox)* | *"By 1765, a trading firm held Bengal's treasury—forcing Britain itself to ask: when a company can tax and make war, is it still a company?"* (`~24w`, `~8.0s`) | **2.5D Painting → Wide Map Resolve:** Slow pull-out from PD Benjamin West *c.1818* Diwani painting → full Bengal-Bihar-Orissa extent glow + final closing question card (`C15`). | `LATER PAINTING (c. 1818) — NOT EYEWITNESS`; clean `0.25s` picture fade-out to `0.0` black before steady `36px` bar (`L010`). |

*Note: Draft totals `177` words across `64.0s` (`~166 wpm` upper pace); tighten to **`~145–155` words (`~140 wpm`)** during human script review so every beat retains comfortable pauses and Hindi `+20%` headroom.*

---

## 3. Audio Architecture & Hindi Shared-Timeline Plan

- **Mandatory Real EN Narration (No Silent Testbed, No Zira TTS):**
  - *Audio Option 1 (`$0.00` Cash — Default Recommended):* Creator records clean dry local microphone EN voice track (~145–155 words) using an explicit pronunciation sheet (`Farrukhsiyar`, `Siraj-ud-Daulah`, `Mir Jafar`, `Mir Qasim`, `Shuja-ud-Daula`, `Shah Alam II`, `Diwani`, `Murshidabad`, `Buxar`).
  - *Audio Option 2 (Gated `$5–$20`):* Cleared commercial AI/VO narration only after explicit creator spend + commercial-rights approval.
- **Purposeful Sound & Music (`$0.00`):** CC0 / YouTube Audio Library clean assets only (light paper/quill Foley on `S01`/`S04`, faint wind/river ambience on `S02`/`S03`, restrained low documentary underscore ducked `-18` to `-22 dB` under VO). Mix targets: **`-14` to `-16 LUFS`**, **`TP <= -1.5 dBFS`**, **`LRA <= 10 LU`**, `0` unintended silences, verified via `ebur128`, `silencedetect`, and `qa_audio_periodicity.py` + mandatory calibrated human listening.
- **Hindi Shared-Timeline Plan:** Every shot allocates `>= 0.35s` lead/trail cut cushions and `+20%` duration headroom relative to EN estimates, exported as UTF-8 `hi_timing.srt` timing spec (`estimates_measured: false` until actual HI VO is recorded; second produced HI audio mix deferred beyond first test).

---

## 4. Claims, Rights Provenance & Excluded Pitfalls

- **Claims Used (`eic-episode-1-source-ledger-2026-10-31.md`):** `C01–C04`, `C06`, `C08–C15` (plus bounded `C05` omission/mention caution). Explicitly **excluded**: unverified Black Hole casualty claims (`C03`), 1769–70 famine causality, `"British army"` instead of `"Company army"` + Indian sepoys, and `"master plan"` teleology (`C14`).
- **Asset & Rights Hygiene:** Before importing any Commons/museum asset, archive exact source URL, license statement (e.g., Rijksmuseum CC0, Library of Congress / British Library PD mark, Natural Earth PD), resolution, and raw-byte SHA256 into the existing `episodes/east-india-company/` asset record (no parallel ledger). Exclude `NAM 1964-11-65-1` (museum copyright), unknown-provenance portraits (`Siraj_ud-Daulah.jpg`, `Mir_Ja'afar.jpg` unless verified), `A009`/`A010`, and V13 Flow/Codex assets.

---

## 5. Itemized Resource Budget, VRAM, Storage & Caps (Proposed — NOT Authorized)

| Resource | Lean Path (`$0.00` Cash — Recommended) | Hybrid Path (`$15–$35` Gated) | Hard Cap / Stop Rule |
|---|---|---|---|
| **Cash / Credits** | **`$0.00`** (CC0/PD + Blender + creator dry VO) | **`$15–$35`** (optional 2 Flow atmospheric clips +/or commercial EN VO) | `$0` unless explicitly authorized by Creator/MAIN |
| **GPU / VRAM** | RTX 5060 `8 GB` (`<= 5.5 GB` peak, textures `<= 2K/4K`, Cycles OptiX `24` samples / Eevee 2.5D) | Same local RTX 5060 + cloud Flow | Stop if VRAM spills or render exceeds cap |
| **Local Render Time** | `~12–18 min` (`1,536f` across 2.5D/Blender cards/maps; ~`0.5–1.0s/f` Eevee/light Cycles) | Same | **`<= 25 min` (`1,500s`)** hard total render wall cap |
| **Attempts & Storage** | `<= 3` cheap preview attempts per shot before `SWITCH METHOD`; `~1.5–2.5 GB` isolated under `pilot_dir05c_YYYYMMDD/` | Same | Never overwrite; `exist_ok=False` / `ffmpeg -n` |
| **Creator Active Time** | `~2.0–3.0 hours` (script/claim signoff, dry VO read, 24fps AV review `v1` & `v2`) | `~1.5–2.5 hours` | Logged honestly (or `null` if unmeasured) |

---

## 6. Baseline + Max-1-Revision Protocol, AV Inspection, Viewer Test & V0.6/V0.7 Reuse

1. **Baseline `v1` → Sealed Independent Critique (`DIR-D013`):** Film Director builds Baseline `v1` and routes **only** media + technical manifest (`no` Film Director self-critique attached) to **Independent QA Supervisor**. Supervisor performs read-only technical + filmmaking critique, explicitly flagging prior familiarity vs novel findings, and **seals observations** with **QA Head** *before* Film Director's critique is opened.
2. **At Most ONE Material Revision (`v2`):** Based on QA Head-cleared baseline findings, Film Director executes **at most 1 material evidence-backed revision (`v2`)** targeting the highest-impact filmmaking defect (not cosmetic patches), measuring exact time, cash, rework, and delta, then routes `v2` through `DIR-D013` for matched before/after comparison.
3. **Full-Rate 24fps AV Playback & Viewer Comprehension Method:**
   - **Creator** watches and listens continuously at 24fps to `v1` and `v2` (agents always record `continuous_24fps_human_playback: false` unless creator-attested).
   - **Lightweight Viewer Comprehension Check (`2–3` unprompted viewers on `v2`):** 3 neutral prompts recorded verbatim: *(1) In one sentence, how did the Company gain Bengal's taxes? (mechanism recall), (2) Which 5-second moment felt confusing or rushed? (exact timecode), (3) Did anything feel overstated or unclearly labeled? (credibility).* Zero audience claims until real responses exist.
4. **V0.6 & V0.7 Reusability (Deferred — Zero Premature Execution):**
   - **V0.6 (Persistent Learning):** A fresh agent receives the `DIR-05C v1 → v2` lesson record (without prior chat) to direct a new 20–30s historical segment and measures rework/quality gain.
   - **V0.7 (Specialist Coordination):** Matched task test comparing single-agent role passes vs separated specialist handoffs using `DIR-05C`'s verified EIC assets and metrics.

---

## 7. Required Creator Review Gates (Existing Notion Human Review Queue Only)

Execution remains **BLOCKED** until `MAIN` authorizes `DIR-05C-EXEC` and the Creator clears these gates in the existing Notion Human Review Queue (when actual decisions arise—no parallel ledger created now):
1. **Topic, Script & Claim Approval:** Select **Option A (EIC `1756–1765`)** vs Option B (Indus) and approve draft script + EIC claims `C01–C15` caveats.
2. **Consolidated Visual-Target Shortlist:** Approve 1 visual style direction from `2–3` cheap `DIR-05C` style frames (`0` full renders beforehand).
3. **Budget & Audio Path Clearance:** Select **Lean `$0.00` (Creator dry VO)** vs **Hybrid `$15–$35` (Commercial VO / Flow inserts)** and verify archival image provenance.
4. **Full-Rate 24fps AV Signoff & Viewer Check:** Human playback/listening on Baseline `v1` and Revision `v2`.
