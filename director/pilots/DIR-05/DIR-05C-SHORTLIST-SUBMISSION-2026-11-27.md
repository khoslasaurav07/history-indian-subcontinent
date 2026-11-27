# `DIR-05C-SHORTLIST-SUBMISSION` — QA Submission Brief (3 Visual-Direction Still Mockups)

- **Task / Decision Basis:** `DIR-05C-VOICE-SHORTLIST` Part A (`DIR-D017`, `DIR-D013`, canonical `main` @ `31d1dfa9d07bedd97f78f40a0487724e2f35a41d`)
- **Routing (`DIR-D013`):** **Film Director → Independent QA Supervisor → QA Head (`DIR-05C-SHORTLIST-QA`) → MAIN**. Consolidated Creator visual-target review in Notion stays **deferred** until QA Head formal clearance reaches `MAIN`.
- **Spend & Method:** `$0.00` incremental spend; flat-2D FFmpeg `1280×720` stills (`0` AI generation, `0` full 3D procedural geometry, `0` V13/Flow/held assets, `0` Natural Earth borders).
- **Source Ledger & Manifests:** [EIC-ASSET-LEDGER-v1.md](file:///d:/history-indian-subcontinent/episodes/east-india-company/EIC-ASSET-LEDGER-v1.md) | [source_assets_manifest.json](file:///d:/history-indian-subcontinent/production/generated/assets/eic_shortlist_20261127/source_assets_manifest.json) (`450e92f2...`) | [shortlist_manifest_v2.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir05c_shortlist_20261127/v2/shortlist_manifest_v2.json) (`0c628d1f...`)

---

## 1. Self-Preflight Transparency (Pass 1 → Pass 2)

- **Pass 1 (`1.578s`, [pilot_dir05c_shortlist_v1.py](file:///d:/history-indian-subcontinent/production/scripts/video/pilot_dir05c_shortlist_v1.py)):** Generated 3 initial PNGs (`1f00f222...`, `548345a7...`, `803a0979...`). Film Director visual inspection via `read_file` detected Windows `CRLF` multi-line `drawtext` spacing expansion overlapping card text on OptA/OptB/OptC. Per `AGENTS.md` zero-deletion rules, all 3 `v1` files remain preserved untouched in `pilot_dir05c_shortlist_20261127/` as discarded Pass-1 drafts.
- **Pass 2 (`1.781s`, [pilot_dir05c_shortlist_v2.py](file:///d:/history-indian-subcontinent/production/scripts/video/pilot_dir05c_shortlist_v2.py)):** Fixed root cause by splitting every line into an explicit single-line UTF-8 `textfile` with fixed `y` coordinate (`0` embedded newlines). Cumulative Pass 1 + Pass 2 wall time = **`3.359s <= 180.0s`** cap (`2/3` cheap attempts). All 3 `v2` PNGs passed `ffprobe` (`1280×720`, `rgba`, `0` errors) and Film Director visual inspection with zero overlap/clipping. *(No self-certification claimed; awaits Independent QA Supervisor & QA Head clearance.)*

---

## 2. Candidate Stills Comparison (`v2` Candidate Set)

| Option ID | Candidate `v2` PNG & Raw SHA256 | Source Assets & Claims | Design Grammar & Strengths | Limitations, Production Cost & Recommended Role |
|---|---|---|---|---|
| **Option A** *(Archival Desk & Cartography)* | [DIR05C_shortlist_optA_archival_desk_v2.png](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir05c_shortlist_20261127/v2/DIR05C_shortlist_optA_archival_desk_v2.png)<br>`c6cc4e4eb6ae19e0e6ebdaea7513eda2cf7a9185265d9af056ead9bea30aee69` | `EIC-A07` (Benjamin West `c.1818`, PD), `EIC-A04` (Rennell `1776`, PD) \| `C10`, `C15` | Warm vellum desk (`#E6DBC4`) + faint period map ground + brass-framed historical plate + clean crimson/serif editorial card + steady `36px` `NOT EYEWITNESS` disclosure bar. Instant archival authority and warmth. | `1280×720` body cards must stay crisp (`svg`/typographic motion). Lowest Blender/2.5D build burden (`~12–16 min` Eevee/2.5D for full testbed, `$0` extra visual cost). **Recommended base look.** |
| **Option B** *(Dark Slate Map Table)* | [DIR05C_shortlist_optB_map_table_v2.png](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir05c_shortlist_20261127/v2/DIR05C_shortlist_optB_map_table_v2.png)<br>`7564a16bea85a6b741c330ca24c82fdfa35ea4e6552c083ff130bb71d9a3124c` | `EIC-A04` (Rennell `1776`, PD), `EIC-A01` (Fort William `1754`, CC0) \| `C01`, `C02`, `C04`, `C06`, `C09` | Dark-slate map canvas foregrounding the Bengal–Bihar river corridor (`PERIOD MAP REF: RENNELL 1776 — NOT 1756 BORDERS`) paired with monochrome-graded `1754` Fort William inset and structured historical callouts. | High map legibility in `S02–S03B`, but dark grade reduces warmth for `S01` painting if applied uniformly across all shots; `+3–5h` animated map-pin layout work. **Strong `S02–S03B` treatment.** |
| **Option C** *(Graphic Editorial Split)* | [DIR05C_shortlist_optC_editorial_graphic_v2.png](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir05c_shortlist_20261127/v2/DIR05C_shortlist_optC_editorial_graphic_v2.png)<br>`a2373db2ecbd033d80ab3d83eb391843888c803e2385a9091437038fd7089eb7` | `EIC-A02` (Calcutta Plan `1756`, PD), `EIC-A01` (Fort William `1754`, CC0) \| `C03`, `C11`, `C12`, `C13`, `C14`, `C15` | High-contrast split rail: primary visual plans on charcoal left rail + clean 3-node contingent cycle + highlighted **`STRAIN: COMPANY & STATE DEBT`** & **`STRAIN: PRIVATE PROFITEERING`** boxes (excluding inherited officials as strain per `DIR-05C-SCRIPT`). | Too diagrammatic to carry opening hook (`S01`) alone, **but** clearest mechanism visual for `S04`. Can be built cleanly in Blender/Eevee or 2D vector motion with zero VRAM risk (`<= 4.5 GB`). |

---

## 3. Film Director Scope Recommendation for QA Review & Consolidated Target Decision

- **Recommended Sequence Direction (After QA Clearance & Creator Review):** Use **Option A (Warm Archival Desk)** as the primary episode spine (`S01`, `S05`, overall color palette), adopting **Option C's graphic mechanism grammar** cleanly for the `S04` contingent cycle beat (`Military Leverage → Revenue → Armies` + `Debt`/`Private Profiteering` strain bars) and **Option B's dated Rennell cartography overlay framing** where `S02–S03B` map context leads.
- **Note for Supervisor & QA Head:** Please inspect ONLY the `v2/` `3`-frame candidate set (`c6cc4e4e...`, `7564a16b...`, `a2373db2...`) against `DIR-05C-SCRIPT` verbatim claim/label accuracy, resolution, disclosure readability, and visual distinctiveness (`v1/` preserved on disk per `AGENTS.md`).
