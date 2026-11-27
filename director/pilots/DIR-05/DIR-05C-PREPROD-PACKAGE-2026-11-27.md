# `DIR-05C-PREPROD` — East India Company (1756–1765) Reversible Preproduction Package (v2)

- **Task ID / Decision Basis:** `DIR-05C-PREPROD` (`DIR-D016`, `DIR-D015`, `DIR-D013`), canonical `main` @ `52ae385312c02aedc334ef007466d290ac7f2d60`
- **Status:** **REVERSIBLE PREPRODUCTION ONLY — `$0.00` INCREMENTAL SPEND** (`0` renders, `0` encodes, `0` paid API calls, `0` AI generations, `0` final asset imports, `0` production geometry, `0` QA-library edits)
- **Routing (`DIR-D013`):** Non-content preproduction package submitted **Film Director → MAIN**. Any future produced AV content (Baseline `v1`, Audio-Locked Animatic `v0` if routed, and max-1 Revision `v2`) MUST follow **Film Director → Independent QA Supervisor → QA Head → MAIN**.
- **Superseded Rough Draft (Preserved Untouched):** [DIR-05C-TESTBED-PLAN-2026-11-27.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-TESTBED-PLAN-2026-11-27.md) & [DIR-05C-TESTBED-OUTLINE-v1.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-TESTBED-OUTLINE-v1.json)
- **Machine-Readable Contract (v2):** [DIR-05C-PREPROD-CONTRACT-v2.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-05/DIR-05C-PREPROD-CONTRACT-v2.json)
- **Core Project Source Ledger:** [eic-episode-1-source-ledger-2026-10-31.md](file:///d:/history-indian-subcontinent/research/sources/eic-episode-1-source-ledger-2026-10-31.md) & [preproduction-first-pass-2026-10-31.md](file:///d:/history-indian-subcontinent/episodes/east-india-company/preproduction-first-pass-2026-10-31.md)

---

## 1. Captured Live Notion Creator Decisions & Preserved Gates

Both creator queue items created under `DIR-D016` were verified live (both page properties and discussion comments read per [HUMAN-REVIEW-WORKFLOW.md](file:///d:/history-indian-subcontinent/docs/HUMAN-REVIEW-WORKFLOW.md)) and remain untouched:

| Notion Source ID | Page URL | Review Status (`Last Edited`) | Creator Comment (`Discussions`) | Binding Planning Consequence |
|---|---|---|---|---|
| `DIR-05C-TOPIC` | [DIR-05C — historical testbed topic and scope](https://app.notion.com/p/425f022467708111ae01e8e267c9d54d) | **Approved** (`2026-11-27T21:54:55Z`) | `"Lets go with EIC"` (`21:53:53Z`) | Locks EIC (`1756–1765`) as the `DIR-05C` internal V0.5–V0.7 testbed topic; **does NOT lock public Episode 1 or approve Script v2**. |
| `DIR-05C-BUDGET` | [DIR-05C — narration and provisional budget path](https://app.notion.com/p/425f02246770817aae46e26303046bce) | **Approved** (`2026-11-27T21:54:48Z`) | `"Lets go with AI narration"` (`21:54:43Z`) | Selects **voice-first AI narration** inside the `$15–$35` provisional planning envelope (**no creator recording assumed**); **does NOT authorize any subscription or API spend** until exact provider, model, call cap, rights, and cost are cleared. |

---

## 2. Historical, Pacing & Math Corrections vs Outline v1 (`DIR-D016`)

Every defect `MAIN` identified in `DIR-D016` is resolved cleanly below:
1. **Separated `12 Aug 1765` Diwani Farman vs `16 Aug 1765` Treaty of Allahabad (`C10`):** `DIR05C-S01` (`12 Aug 1765` Diwani hook) uses Benjamin West's labeled later painting (`EIC-A07`, explicitly tagged `LATER PAINTING (c. 1818) — NOT EYEWITNESS`) plus period-dated typography grounded in NAI / BL `Mss Eur G37/93/3`. The `16 Aug 1765` Treaty of Allahabad engraving (`EIC-A08`) is **strictly restricted to `DIR05C-S05`** and explicitly labeled as the separate `16 AUG 1765` treaty with Shuja-ud-Daula.
2. **Separated `1756` Fortification/Privilege Crisis vs `1763` Private Inland-Trade Dispute (`C03`/`C08`):** Split old `S03` into two distinct dated shots: `DIR05C-S03A` (`1756–1757`, Fort William crisis + Plassey regime-change coalition) and `DIR05C-S03B` (`1763–1764`, Mir Qasim private inland-trade dispute + Buxar Company sepoy force).
3. **Removed `"held Bengal's treasury"` / Modern Sovereignty Implication (`C10`/`C13`):** Replaced with `"a corporation administered Mughal revenue through Indian institutions"`, preserving layered Mughal office-holding rather than modern nation-state sovereignty.
4. **Contingent Fiscal-Military Cycle With Strain & Indian Agency (`C06`/`C11`/`C12`/`C14`):** `DIR05C-S04` frames `"no master plan, but a contingent cycle"` and visually fractures the 3-node loop (`Leverage → Revenue → Armed Force`) with 3 strain caveats: **Debt**, **Private Profiteering**, and **Inherited Local Officials**, while `S03A`/`S03B`/`S05` foreground Indian coalitions, Mir Qasim, Indian sepoys, and inherited officials.
5. **Dated Period Geography Rule (No Natural Earth Modern Borders):** Historical locations rely on `1776 Rennell–Dury` / `1781 Rennell Bengal Atlas` (`EIC-A04`) and `1756 Calcutta Plan` (`EIC-A02`). Modern Natural Earth vectors (`A001`) are **explicitly prohibited** for historical political borders (allowable only as raw physical coastline/river-basin elevation base if explicitly dated/caveated, or omitted cleanly in Concept A).
6. **Consistent Word Count, Comfortable Natural Pace & Strict Hindi Headroom (`89.0s`, `2,136f` @ `24fps`):** Expanded timeline cleanly from `64.0s` to **`89.0s`** (within `45–90s`) so **`145` whitespace EN words** (`152` counting hyphenated/em-dashed tokens such as `Siraj-ud-Daulah` and `Diwani—revenue` individually — zero ambiguity vs `147/177` in v1) read naturally at **`~135 wpm` (`2.25 wps`)** with `>= 0.40s` cut cushions and `+20%` Hindi headroom on **every shot** (`estimates_measured: false` until actual EN AI WAV is measured).

---

## 3. Corrected EN Script v2, Draft HI Cues & Exact Claim/Source/Caveat Mapping (`89.0s`, `2,136f` @ `24fps`)

| Shot ID | Timeline (`Dur` / `Frames`) | Beat Role | Corrected Spoken EN Script (`145w` / `152` subwords total; `~135 wpm`) & Timing Est. (`Unmeasured`) | Draft HI Cue Adaptation (`Unmeasured`, `+20%` bound) | Claims & Cited Primary / Scholarly Support | Required On-Screen Disclosure & Editorial Guardrails |
|---|---|---|---|---|---|---|
| `DIR05C-S01` | `0.0–15.5s` (`15.5s` / `372f`) | **Hook** *(12 Aug 1765 Diwani Paradox)* | `"On August 12, 1765, Mughal Emperor Shah Alam II granted a trading company the Diwani—revenue rights over Bengal, Bihar, and Orissa. How did merchants get here?"` (`26w` / `27` subwords \| Win `0.40–15.10s` = `14.70s` \| EN `12.00s` \| HI `14.40s`) | `"12 अगस्त 1765 को मुगल सम्राट शाह आलम द्वितीय ने एक व्यापारिक कंपनी को दीवानी—बंगाल, बिहार और उड़ीसा के राजस्व अधिकार—सौंपे। व्यापारी यहाँ तक कैसे पहुँचे?"` | `C10`, `C15` \| NAI Home Pub. Cons. 9 Sept 1765 No. 2; BL `Mss Eur G37/93/3`; Travers (2007); Marshall (2007) | `LATER PAINTING (c. 1818) — NOT EYEWITNESS \| DIWANI FARMAN: 12 AUG 1765` *(Do NOT show Treaty of Allahabad `EIC-A08` here)* |
| `DIR05C-S02` | `15.5–29.5s` (`14.0s` / `336f`) | **Historical Context** *(Pre-1757 Corporate Jurisdiction)* | `"It did not start from nothing. Under a 1717 Mughal farman, the Company already fortified Calcutta and ran courts inside active Bengal politics."` (`23w` \| Win `15.90–29.10s` = `13.20s` \| EN `10.22s` \| HI `12.27s`) | `"यह शून्य से शुरू नहीं हुआ। 1717 के मुगल फरमान के तहत कंपनी ने कलकत्ता की किलेबंदी कर ली थी और बंगाल की सक्रिय राजनीति में अदालतें चलाती थी।"` | `C01`, `C02` \| Stern (2011); BL `IOR/H/630`, `IOR/H/628`, `Orme India VII`; Kaicker (2024); Eacott (2024) | `FORT WILLIAM (1754 ENGRAVING, CC0) \| MAP REF: RENNELL (1776, PD)` *(No "Mughal vacuum"; distinguish 1717 corporate customs rights vs later inland trade)* |
| `DIR05C-S03A` | `29.5–44.5s` (`15.0s` / `360f`) | **Turning Point A** *(`1756–1757` Fortification Crisis & Plassey)* | `"In 1756, Nawab Siraj-ud-Daulah clashed with the Company over Calcutta's fortifications and privileges. At Plassey, a Bengal coalition and Company force backed Mir Jafar."` (`24w` / `26` subwords \| Win `29.90–44.10s` = `14.20s` \| EN `11.56s` \| HI `13.87s`) | `"1756 में नवाब सिराजुद्दौला का कलकत्ता की किलेबंदी और विशेषाधिकारों पर कंपनी से टकराव हुआ। प्लासी में बंगाल के एक गठबंधन और कंपनी बल ने मीर जाफर का साथ दिया।"` | `C03`, `C04`, `C05` (bounded), `C07` \| Bowen (1991); Vaughn (2019); Roy (2024); *JAS* Bengal ruling group; Chaudhury | `CALCUTTA PLAN (1756, PD) \| PLASSEY (1757): COALITION REGIME CHANGE` *(Exclude unverified Black Hole counts; avoid "traitor" caricature or monocausal banker thesis)* |
| `DIR05C-S03B` | `44.5–59.5s` (`15.0s` / `360f`) | **Turning Point B** *(`1763–1764` Private Trade & Buxar Sepoys)* | `"In 1763, Nawab Mir Qasim challenged servants' private inland trade. A year later at Buxar, Company armies—mostly Indian sepoys—defeated a wider regional coalition."` (`23w` / `25` subwords \| Win `44.90–58.60s` = `13.70s` \| EN `11.11s` \| HI `13.33s`) | `"1763 में नवाब मीर कासिम ने कंपनी कर्मचारियों के निजी आंतरिक व्यापार को चुनौती दी। अगले वर्ष बक्सर में मुख्यतः भारतीय सिपाहियों वाली कंपनी सेना ने व्यापक गठबंधन को हराया।"` | `C06`, `C08`, `C09` \| Kuiters (*Itinerario*); BL `Mss Eur C463` (1763 consultations); Johnson; Welsch (2022); Travers (2007); BL `IOR/H/198` | `1763 PRIVATE INLAND-TRADE DISPUTE \| BUXAR (1764): COMPANY SEPOY FORCE` *(Say "Company armies", never "British army"; show Mir Qasim, Shuja-ud-Daula & Shah Alam II agency)* |
| `DIR05C-S04` | `59.5–74.0s` (`14.5s` / `348f`) | **Explanatory Model** *(Contingent Ratchet & Strain)* | `"This was no master plan, but a contingent cycle: leverage unlocked revenue, revenue funded armies—yet debt, private profiteering, and inherited local officials strained control."` (`24w` / `25` subwords \| Win `59.90–73.60s` = `13.70s` \| EN `11.11s` \| HI `13.33s`) | `"यह कोई पूर्वनिर्धारित योजना नहीं, एक आकस्मिक चक्र था: राजनीतिक प्रभाव से राजस्व, राजस्व से बड़ी सेना—पर कर्ज, निजी मुनाफाखोरी और स्थानीय अधिकारियों ने नियंत्रण को सीमित रखा।"` | `C11`, `C12`, `C13`, `C14` \| Marshall (2007); Bowen (1991); Bayly; Stern (2011) | `CONTINGENT CAUSAL MODEL — NOT A MASTER PLAN OR CLOSED LOOP` *(Visually break loop arrows with Debt, Private Profiteering, and Inherited Officials callouts)* |
| `DIR05C-S05` | `74.0–89.0s` (`15.0s` / `360f`) | **Narrative Payoff** *(Revenue Rights & Corporate Paradox)* | `"After the August 12 Diwani and August 16 Allahabad treaty, a corporation administered Mughal revenue through Indian institutions—leaving Britain asking: was it still a company?"` (`25w` / `26` subwords \| Win `74.40–88.60s` = `14.20s` \| EN `11.56s` \| HI `13.87s`) | `"12 अगस्त की दीवानी और 16 अगस्त की इलाहाबाद संधि के बाद, एक कंपनी ने भारतीय संस्थाओं से मुगल राजस्व चलाया—जिससे ब्रिटेन पूछने लगा: क्या यह अब भी सिर्फ कंपनी थी?"` | `C10`, `C13`, `C15` \| NAI (12 Aug); BL `Mss Eur G49` (16 Aug 1765 Treaty); Marshall (2007); Bowen (1991) | `TREATY OF ALLAHABAD (16 AUG 1765, PD) — DISTINCT FROM 12 AUG DIWANI FARMAN` *(0.25s picture fade to 0.0 black before steady 36px bar per `L010`)* |

### Targeted Primary-Source Verification & No-Unsupported-Assertion Boundary
- **Confirmed Citation Anchors (Not Claimed as Direct Transcript Quotes Unless Verified):** `BL IOR/H/630`, `IOR/H/628`, `Orme India VII` (`1717` farman / customs exemptions); `BL Mss Eur C463` (`15 Feb–29 Sept 1763` private inland trade dispute); `BL IOR/H/198` (`23 Oct 1764` Buxar journal/plan); `NAI Home Public Consultations 9 Sept 1765 No. 2` (`12 Aug 1765` Diwani farman); `BL Mss Eur G49` (`16 Aug 1765` Treaty of Allahabad); `BL Mss Eur G37/93/3` (Select Committee proceedings).
- **Pre-Execution Guardrail:** Because primary manuscript pages have not yet been directly read verbatim beyond catalog metadata and scholarly synthesis, Script v2 deliberately **omits** unverified rupee/pound revenue totals, exact troop numbers, and invented dialogue/quotations.

---

## 4. Three Distinct Visual-Direction Concepts (Text/Layout/Reference Briefs — Zero Renders)

*Consolidated visual approval stays gated until `MAIN` authorizes cheap single-frame style tests (`2–3` cheap frames → ONE consolidated shortlist entry in Notion Human Review Queue).*

| Concept | Composition & Visual Grammar | Source-Grounded References (Verified Only) | Cinematic / Editorial Reference *(Strictly Separate)* | Quality Bar & Uncertainty Notes |
|---|---|---|---|---|
| **Concept A (Recommended Default): *"Archival Desk & Period Cartography"*** | Warm archival vellum desk in Blender Eevee (`AgX`, `1280×720`) holding 2.5D depth-layered PD plates (`EIC-A01`, `A02`, `A04`, `A07`, `A08`) on brass/linen planes, cutting to a crisp dark-ink, ochre & vermilion 3D kinetic diagram in `S04` that physically fractures its closed ring when caveat nodes enter. | `EIC-A01` (1754 Fort William CC0), `EIC-A02` (1756 Calcutta Plan PD), `EIC-A04` (1776 Rennell–Dury PD), `EIC-A07` (c.1818 West PD), `EIC-A08` (16 Aug 1765 Treaty PD). | Tactile broadsheet documentary aesthetic: shallow macro depth-of-field (`50–85mm`) over printed paper grain, deliberate scale jumps (`S01` painting → `S02` engraving/map → `S03A/B` annotated tactical plates → `S04` 3D mechanism). | **Quality bar:** Zero blurred text, zero illegible 18th-c. typography (`svg`/vector callout pins highlight key names/dates clearly). **Uncertainty:** Needs scan resolution check before `2.5D` crop depth is locked; `$0` incremental AI video cost. |
| **Concept B: *"Tactical Tabletop Relief & Monochrome Etchings"*** | Dark slate/charcoal Blender 3D relief map table calibrated strictly to Rennell's (`1776/1781`) Hooghly–Ganges river corridor (no modern Natural Earth political borders), using minimal brass/ivory geometric tokens for coalition shifts and monochrome archival engravings framed as inset cards. | `EIC-A04` (`1776/1781` Rennell river geometry), `EIC-A02` (`1756` Calcutta layout), `EIC-A01`/`A07`/`A08` inset plates. | Analytical museum war-room / Vox-style dark-ground diagrammatic clarity (`35mm–50mm` oblique pushes, high-contrast directional rim lighting, crisp brass/vermilion callout vectors). | **Quality bar:** Geographic coordinates must be visually dated (`1776 REF`); ivory/brass tokens must not look like abstract board-game conquest. **Uncertainty:** `+3.5–5.0h` Blender layout/trace labor and higher VRAM/render samples. |
| **Concept C (Gated Hybrid): *"Archival Spine + Selective Atmospheric Inserts"*** | Concept A carries `~88%` of frames (`S01`, `S02`, `S03A`, `S04`, `S05`), while `S03B` (`4s`) and/or `S01` (`3s`) test short, explicitly labeled mood plates (e.g., misty Hooghly riverboats or candlelit ledger ink) generated via Google Flow **only if separately justified & cleared post-baseline**. | Same verified archival spine (`EIC-A01..A08`); atmospheric clips strictly avoid invented Mughal courts, named human faces, specific uniforms, or fort masonry. | Atmospheric documentary B-roll bridging archival prints to human scale (slow camera drift, warm lantern amber vs monsoon grey river contrast). | **Quality bar:** **Full-clip temporal/historical inspection required** (not just first/last frames) + `RECONSTRUCTED ATMOSPHERE` label. **Uncertainty:** Higher hallucination risk, extra `$10–$20` Flow credit spend; NOT default for Baseline `v1`. |

---

## 5. Verified Archival & Audio Asset Candidates (`0` Downloads Performed Now)

| Asset ID | Title & Creator / Date | Exact Source URL(s) & Repository | Rights / License Status | Provenance Caveat & Shot Mapping |
|---|---|---|---|---|
| `EIC-A01` | *Fort William in Calcutta* (Jan van Ryne, `1754`) | [Rijksmuseum RP-P-1932-440](https://www.rijksmuseum.nl/en/collection/RP-P-1932-440) \| [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Gezicht_op_Fort_William_te_Calcutta_Fort_William_in_the_kingdom_of_Bengal._Belonging_to_the_East_India_Company_of_England_(titel_op_object)_Nederzettingen_van_de_VOC_(serietitel),_RP-P-1932-440.jpg) | **CC0 / Public Domain** | Contemporary pre-1756 copperplate engraving. Mapped → `DIR05C-S02`. |
| `EIC-A02` | *Plan for ... Calcutta, 1756* (John Call & J. Cheevers, `1756`) | [Wikimedia Commons: Calcutta, 1756.png](https://commons.wikimedia.org/wiki/File:Calcutta,_1756.png) | **Public Domain** | Verify labels/orientation (`1756` operations plan) before cropping. Mapped → `DIR05C-S03A`. |
| `EIC-A03` | *Old Fort William / Calcutta in 1756* (Orme MSS / C.R. Wilson, `1906`) | [Wikimedia Commons: Old_Fort_William_plate9.jpg](https://commons.wikimedia.org/wiki/File:Old_Fort_William_plate9.jpg) | **Public Domain (`PD-1923`)** | Verified pre-1931 published Orme plate. Backup/detail → `DIR05C-S02` / `S03A`. |
| `EIC-A04` | *1776 Rennell–Dury Wall Map of Bihar & Bengal* (`1776`) & *Bengal Atlas* (`1781`) | [Commons: BaharBengal-dury-1776.jpg](https://commons.wikimedia.org/wiki/File:1776_Rennell_-_Dury_Wall_Map_of_Bihar_and_Bengal,_India_-_Geographicus_-_BaharBengal-dury-1776.jpg) \| [LoC map37000045](https://lccn.loc.gov/map37000045) \| [IA 1781](https://archive.org/details/bub_gb_kTIsbNyNx_0C) | **Public Domain** | Mapped `11–16` years post-1765; label as `PERIOD MAP REF: RENNELL (1776, PD)`. Modern Natural Earth (`A001`) boundaries **excluded**. Mapped → `S02`, `S03A`, `S03B`, `S05`. |
| `EIC-A05` | *Mir Jafar and Miran Delivering the Treaty of 1757 to William Watts* (Henry Dixon platinotype, c. `1890`) | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Mir_Jafar_and_his_son_Miran_delivering_the_Treaty_of_1757_to_William_Watts.jpg) | **Public Domain (`PD-Art`)** | Secondary painting reproduction; check original painting date before inset use. Optional → `DIR05C-S03A`. |
| `EIC-A06` | *Battle of Buxar, 1764* (F.W. Stubbs, `1877`) | [Wikimedia Commons: Battle_of_Buxar,_1764.jpg](https://commons.wikimedia.org/wiki/File:Battle_of_Buxar,_1764.jpg) | **PD-India** *(confirm US PD-1923 tag before import)* | Later `1877` book diagram/plate, NOT eyewitness. Optional annotated plate → `DIR05C-S03B`. |
| `EIC-A07` | *Shah 'Alam Conveying the Grant of the Diwani to Lord Clive* (Benjamin West, `c. 1818`, BL Foster 29) | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Shah_%27Alam_conveying_the_grant_of_the_Diwani_to_Lord_Clive.jpg) | **Public Domain (`PD-Art` / PD Mark)** | Painted ~53 years after event; **MUST display `LATER PAINTING (c. 1818) — NOT EYEWITNESS`**. Mapped → `DIR05C-S01`. |
| `EIC-A08` | *The Treaty of Allahabad, August 16, 1765* (W. Griggs, `1909` / LoC) | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:The_Treaty_of_Allahabad,_August_16,_1765.jpg) | **Public Domain (`PD-1923`)** | **STRICTLY `DIR05C-S05` ONLY** — explicitly labeled `16 AUG 1765 — TREATY OF ALLAHABAD (SHUJA-UD-DAULA)`, NEVER `12 Aug` Diwani grant. |
| `EIC-A09` | *12 August 1765 Diwani Farman Archival Records* (Citation Anchors Only) | [NAI Our Heritage PDF](https://nationalarchives.nic.in/sites/default/files/2026-01/34.%20Our%20Heritage.pdf) \| [BL Mss Eur G37/93/3](https://searcharchives.bl.uk/catalog/041-000809836) | **Provenance Citation Only** | Do not scrape/embed copyrighted portal UI; anchors `S01` typography date (`12 Aug 1765`). |
| `EIC-A10` | Clean Paper/Quill Foley, River Ambience & Optional Low Underscore | [Freesound CC0](https://freesound.org/) / YouTube Audio Library (`No Attribution Required`) | **CC0 / Royalty-Free Pre-Import Gated** | Music optional per `L011` (not mandatory); exact track URL + SHA256 logged before import. |

**Explicitly Excluded Assets:** `NAM 1964-11-65-1` (museum copyright), unverified Commons portraits (`Siraj_ud-Daulah.jpg`, `Mir_Ja'afar.jpg`), `A009`/`A010` holds, V13 Flow/Codex frames, Windows `Microsoft Zira/David Desktop` SAPI voices, and modern Natural Earth (`A001`) political boundaries.

---

## 6. Local Entitlement Verification & Voice-First AI Narration Provider Plan (`$0` Spent / Unpurchased)

### Verified Local Workstation State (`2026-11-27`)
- **Python `.venv` (`3.12.10`):** `google-genai==3.6.1`, `google-auth==2.63.1`, `numpy==2.5.4`, `pygplates==1.0.0`, `requests==2.34.2` present (`Pillow`, `edge-tts`, `piper`, `espeak`, `espeak-ng`, `gcloud`, `gh`, `node` absent).
- **Environment Variable Presence (Safe Boolean Audit — No Secrets Read/Printed):** `GEMINI_API_KEY=True` *(billing tier — Free vs Paid — **NOT verified locally** without creator Google AI Studio billing check or API probe)*; `GOOGLE_API_KEY=False`; `OPENAI_API_KEY=False`; `ELEVENLABS_API_KEY=False`; `ELEVEN_API_KEY=False`; `AZURE_SPEECH_KEY=False`; `GOOGLE_APPLICATION_CREDENTIALS=False`.
- **Render / Audio Tools:** `Blender 5.2.3 LTS`, `ffmpeg 9.0.2`, `ffprobe 9.0.2`, RTX 5060 `8 GB VRAM`. OS voices (`Microsoft David Desktop`, `Microsoft Zira Desktop`) **excluded**.

### Proposed AI Narration Provider Options & Hard Spend Caps (Zero Creator Recording Assumed)

| Option | Provider & Model | Commercial Rights Requirement | Proposed Call / Credit Cap | Estimated Itemized Max Cost | Pros & Risks |
|---|---|---|---|---|---|
| **V1 (Recommended Quality Primary)** | **ElevenLabs** (`eleven_multilingual_v2` via Starter monthly tier) | **Starter plan or higher includes commercial license** (Free tier **strictly non-commercial / prohibited**) | **`<= 12` API/UI calls**, **`<= 12,000` credits** out of `30,000`/mo (`~145` words / `~152` subwords × audition + name pickups + `v1` + `<= 1` revision) | **`$6.00`** (1-month Starter billing; cancel/pause after testbed) | Highest documentary vocal realism and pronunciation tuning for `Shah Alam II`, `Siraj-ud-Daulah`, `Mir Qasim`, `Farrukhsiyar`, `Diwani`, `Buxar`. Requires creator account + `$6` authorization (`ELEVENLABS_API_KEY` absent). |
| **V2 (Lowest-Cash Existing-SDK Option)** | **Gemini API Paid Tier** (`gemini-2.5-pro-preview-tts` / fallback `gemini-2.5-flash-preview-tts` via `google-genai==3.6.1`) | **Requires Google AI Studio Paid Tier** (billing enabled; outputs commercial-usable & excluded from Google training; **Free tier excluded**) | **`<= 15` generation calls** (`~3,500` input tokens, `~15 × 2,700` audio tokens = `~40.5k` output tokens @ `$20/1M`) | **`<= $2.00`** hard spend ceiling (`~$0.055/take` Pro TTS; `$0.00` SDK setup) | Already wired to `.venv` (`google-genai 3.6.1` + `GEMINI_API_KEY=True`); creator must confirm **Paid Tier** billing first. Risk: `-preview-tts` stability & South Asian proper-noun cadence need 2–3 audition takes first. |
| **V3 (Backup)** | **OpenAI Speech** (`gpt-4o-mini-tts` / `tts-1-hd`) | OpenAI Terms grant output ownership for commercial use | **`<= 15` calls** (`<= 15,000` chars) | **`<= $1.00`** | No local key/billing present; OpenAI scheduled retirement of standalone TTS models in early Jan 2027. |

- **Recommended Spend Path Inside Approved `$15–$35` Envelope:**
  1. Creator verifies whether existing `GEMINI_API_KEY` is on **Paid Tier** (`$0`, 2-minute Google AI Studio check).
  2. Authorize **`<= $2.00` Gemini Pro TTS test** (`4` short pronunciation/tone calls across `S01` + `S03B`) **OR** skip straight to **`$6.00` ElevenLabs Starter** (combined AI voice ceiling **`<= $8.00`**).
  3. Keep AI video at **`$0.00` by default** (Concept A archival/2.5D/diagram pipeline); reserve any `$10–$20` Google Flow atmospheric test only if `v1` exposes an actual visual gap requiring separate `MAIN` + creator authorization.

---

## 7. Execution Sequence: Audio-First Measurement, Render Feasibility & Active Labor Plan

### Stage 1 — Audio-First Measurement Before Expensive Visuals
1. Lock Script v2 + Claims + exact Voice spend cap → generate full `48 kHz` mono/stereo EN AI narration WAV using explicit phonetic pronunciation guide (`Far-rukh-si-yar`, `Si-raj-ud-Dau-lah`, `Mir Ja-far`, `Mir Qa-sim`, `Shu-ja-ud-Dau-la`, `Shah A-lam II`, `Di-wa-ni`, `Bux-ar`).
2. Measure exact beat timestamps & silence gaps (`ffprobe`, `ffmpeg silencedetect`), loudness (`ebur128`: target **`-14` to `-16 LUFS`**, **`TP <= -1.5 dBFS`**, **`LRA <= 10 LU`**), `qa_audio_periodicity.py`, plus **creator listening pass** for pronunciation and natural delivery.
3. Adjust shot boundaries (`45–90s` band) cleanly around **measured audio durations + `>= 0.40s` cut cushions + `+20%` Hindi headroom** (`hi_timing.srt` updated; HI audio render remains deferred for V0.5), rather than artificially speeding up speech.
4. Build and check an **ultra-cheap audio-locked animatic (`v0`, flat archival cards + measured EN narration + optional subtle room/paper Foley)** before committing full Blender 3D geometry/renders.

### Stage 2 — Hardware, VRAM, Storage & Render Wall Cap Feasibility (`RTX 5060 8 GB`)
- Concept A (`89.0s` = `2,136f` @ `24fps`, `1280×720`):
  - `S01`, `S02`, `S03A`, `S03B`, `S05` (`1,788f` Eevee / `2.5D` archival plates & typography): est. `~0.40–0.55s/f` ≈ **`715–983s` (`~12–16 min`)**.
  - `S04` (`348f` Cycles OptiX `24` samples kinetic 3D diagram + fracture callouts): est. `~1.0–1.8s/f` ≈ **`348–626s` (`~6–10.5 min`)**.
  - Cheap preview frames (`<= 3` cheap preview attempts/shot, `~120f` total across shots before `SWITCH METHOD`): est. **`~65–100s`**.
  - **Total est. GPU render time:** `~1,128–1,709s` (`~19–28.5 min`). Therefore, raise proposed hard render wall cap from `1,500s` (`OUTLINE-v1`) to **`2,100s` (`35 min`)** so `S04` never aborts prematurely.
- **Peak VRAM Cap:** `<= 5.5 GB` (`8 GB` card margin; archival textures capped `<= 2048–4096 px`). **Storage Budget:** `~2.5–4.0 GB` in isolated `production/generated/validation/pilot_dir05c_YYYYMMDD/`.

### Stage 3 — Realistic Full Active Labor Time Budget (Not Only GPU Minutes)
| Phase | Film Director / Operator Active Time | QA (`DIR-D013`) Active Time | Creator Active Time | Notes |
|---|---|---|---|---|
| **Gated Rights & SHA256 Asset Archiving + Pron. Sheet** | `~1.5–2.0h` | `—` | `~0.25h` | Download/hash `EIC-A01..A08` + `A10`, verify `PD/CC0` pages, log provenance |
| **Audio-First Narration Generation, Audition & Mix (`v0`)** | `~1.5–2.0h` | `—` | `~0.50h` | AI TTS takes, pronunciation pickups, `ebur128`, audio-locked animatic `v0` |
| **Visual Shortlist (`2–3` style frames) + Blender Build/Render/Assembly (`v1`)** | `~4.5–6.5h` | `—` | `~0.25h` | Style-frame gate, `S01–S05` procedural Blender/2.5D builds, previews (`<=3`/shot), FFmpeg assembly |
| **`DIR-D013` Independent QA + Creator 24fps AV Playback + Neutral Viewer Test (`v1`)** | `~0.5–1.0h` | `~2.0–3.0h` | `~1.25–2.0h` | Sealed Supervisor AV critique (`0` FD bias), QA Head clearance, creator 24fps AV review, `2–3` viewer check |
| **Total Baseline `v1` Effort** | **`~8.0–11.5h`** | **`~2.0–3.0h`** | **`~2.25–3.0h`** | Combined active labor **`~12.25–17.5h`** (logged honestly; `null` if unmeasured) |
| **Conditional `v2` (Only If Separately Authorized)** | `+2.0–3.0h` | `+1.0–1.5h` | `+0.75–1.0h` | **Max 1 revision** targeting highest-impact editorial/AV defect; or **reasoned `STOP`** if `v1` passes |

### Stage 4 — Baseline + Max-1 Revision, Reasoned `STOP`, & Matched Neutral Viewer Protocol
1. **`DIR-D013` Sealed Baseline Flow:** Film Director submits **only** `v1` media + technical/provenance manifest (`no` FD critique attached) → **Independent QA Supervisor** performs read-only technical + filmmaking critique (explicitly separating prior familiarity vs novel findings) and **seals observations with QA Head** before any FD self-critique is opened → **QA Head** issues disposition → **MAIN**.
2. **Reasoned `STOP` Option:** If `v1` achieves QA clearance, passes creator continuous 24fps AV playback/listening, and satisfies neutral viewer comprehension without material confusion, execute **reasoned `STOP`** (no forced revision).
3. **Max-1 Material Revision (`v2`):** Authorized separately by `MAIN` only for a documented material filmmaking defect (never minor cosmetic tweaking), tracking exact rework hours, cash, and delta.
4. **Matched Neutral Viewer Comprehension Check (`2–3` Viewers If Feasible):** Run identically structured comprehension prompts on `v1` and (if built) `v2`, using either counterbalanced viewing order (`v1→v2` vs `v2→v1`) or separate naive viewers per cut, and **explicitly log viewing order, familiarity/learning bias, and small-sample limitation** (no statistical retention claims). Three neutral verbatim questions:
   - *Q1 (Mechanism Recall):* `"In one sentence, how did the East India Company end up administering Bengal's tax revenues?"`
   - *Q2 (Clarity / Pacing):* `"Which 5-second moment felt rushed, visually unclear, or hard to follow?"` *(log exact timecode)*
   - *Q3 (Credibility / Labels):* `"Did any historical claim, map, or archival image feel overstated or unclearly labeled?"`

---

## 8. Next Step Readiness — Batched Gate Proposal for `MAIN` & Creator

When `MAIN` accepts `DIR-05C-PREPROD`, only **ONE consolidated Notion approval step** (plus existing `GEMINI_API_KEY` Paid Tier console verification if Option V2 is used) is needed before launching `DIR-05C-VOICE-SHORTLIST` (`v0` measured EN audio + `2–3` cheap single-frame style previews):
1. **Batch Item 1 (Editorial/Script):** Approve Corrected Script v2 (`145w` / `152` subwords, `89.0s`, `6` shots) and Claims `C01–C15` caveats/date separations (`12 Aug` vs `16 Aug`; `1756` vs `1763`).
2. **Batch Item 2 (Exact Voice Spend Cap):** Authorize **`<= $2.00` Gemini Pro TTS Paid Tier** *(after confirming `GEMINI_API_KEY` Paid Tier billing)* **OR `$6.00` ElevenLabs Starter (1 month)**, keeping AI video at **`$0.00`** by default.
3. **Batch Item 3 (Visual Shortlist Authorization):** Authorize downloading/SHA256-archiving `EIC-A01..A08` + `A10` and rendering **`3` cheap single style frames** (Concepts A, B, and archival/diagram blend) so the Creator picks 1 final visual target in Notion before full `v1` scene construction.
