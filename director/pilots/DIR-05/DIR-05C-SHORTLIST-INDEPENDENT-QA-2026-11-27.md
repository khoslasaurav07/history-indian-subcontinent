# `DIR-05C-SHORTLIST-QA` — Independent Quality Supervisor Inspection Report (3 Visual-Direction Mockups `v2`)

- **Task ID / Decision Basis:** `DIR-05C-SHORTLIST-QA` (reviewing `DIR-05C-VOICE-SHORTLIST` Part A under `DIR-D017` & `DIR-D013`)
- **Role & Reporting Line:** Independent Quality Supervisor → **QA Head (`DIR-05C-SHORTLIST-QA`)** *(awaiting QA Head formal clearance before MAIN / consolidated Notion visual-target review)*
- **Audited Git Checkpoint (`main` & `origin/main`):** `83c7a65a6dfb9c4502e93e7543b63a8a3532cd4b` (`83c7a65`)
- **Authorized Local Root:** `D:\history-indian-subcontinent`
- **Verdict (Bounded Visual-Shortlist Scope):** **`PASS` (with 6 Non-Blocking Production/Polish Notes)** — All `3` `v2` candidate stills are hash-verified, decode-clean (`1280×720` RGBA PNG), visually distinct, free of text overlap/clipping, within `$0.00` / `<= 3`-frame / `<= 180s` caps (`3.359s` cumulative), grounded in verified Wikimedia Commons PD/CC0 plates with zero excluded/held/V13 assets, and compliant with `DIR-05C-SCRIPT` (`DIR-D017`) historical guardrails. Recommend **QA Head clearance** for consolidated Creator visual-target selection without requiring a Pass-3 shortlist rerender.

---

## 1. Inspection Scope, Capabilities & Honest Limitations

- **Direct Inspection Performed:**
  - Visual inspection of all `3/3` candidate `v2` PNGs directly at native `1280×720` resolution via `read_file`.
  - Independent SHA256 recomputation and `ffprobe` verification across all `4` downloaded source plates, `source_assets_manifest.json`, all `3` `v2` candidate PNGs, `shortlist_manifest_v2.json`, all `3` preserved Pass-1 `v1` PNGs, submission/script/ledger docs, generator/downloader scripts, and `3/3` frozen baselines (`V13`, `DIR-04A`, `DIR-03A`).
  - `git diff --stat 31d1dfa..83c7a65` audit confirming zero QA-library, benchmark, or frozen-baseline edits (`9` files added/updated strictly inside `director/`, `episodes/east-india-company/`, and `production/scripts/video/`).
  - Live read-only Notion check of `DIR-05C-SCRIPT` (`425f0224677081b897adfe424ee23b4e`, `include_discussions=true`) verifying exact creator-approved MAIN editorial amendments against on-pixel still copy.
- **Explicit Scope Exclusions & Limitations:**
  - Covers **Part A (`3` static `1280×720` visual-direction mockups)** ONLY. Motion, animation, audio/TTS, timing, `v0` animatic, full Blender rendering, continuous 24fps playback, and external viewer comprehension (`UNKNOWN`) are **not** evaluated or certified here.
  - Wikimedia Commons rights checks verify `extmetadata.LicenseShortName` (`CC0` / `Public domain`) as captured by `download_eic_shortlist_assets_v1.py`, suitable for internal testbed validation; independent commercial/institutional legal clearance (notably `EIC-A07` British Library Foster 29 `PD-Art` scan terms) remains a separate future publication gate (`QA-SL-06`).
- **Measured QA Spend & Effort:** `$0.00` cash, `0` renders/encodes, `0` paid API calls, `0` QA-library edits, `~3 min` active inspection wall-clock (`17:20`–`17:23` local); IDE/model tokens and human review time: `UNKNOWN` (not zero).

---

## 2. Independent Hash, Integrity & Cap Verification

### 2.1 Candidate `v2` Stills (`3/3` Pass — `<= 3` Frame Cap, `2/3` Attempts, `3.359s <= 180.0s`)

| Option | File (`v2/`) | Verified `ffprobe` | Verified Bytes | Verified Raw SHA256 (Exact Match to `shortlist_manifest_v2.json`) | Assets & Visual Check |
|---|---|---|---|---|---|
| **Option A** *(Archival Desk)* | `DIR05C_shortlist_optA_archival_desk_v2.png` | `png`, `1280×720`, `rgba` | `925,839` | `c6cc4e4eb6ae19e0e6ebdaea7513eda2cf7a9185265d9af056ead9bea30aee69` | `EIC-A07`, `EIC-A04` \| Crisp, zero overlap/clipping |
| **Option B** *(Dark Slate Map Table)* | `DIR05C_shortlist_optB_map_table_v2.png` | `png`, `1280×720`, `rgba` | `1,193,933` | `7564a16bea85a6b741c330ca24c82fdfa35ea4e6552c083ff130bb71d9a3124c` | `EIC-A04`, `EIC-A01` \| Crisp text, zero overlap; dim map labels (`QA-SL-02`) |
| **Option C** *(Graphic Editorial Split)* | `DIR05C_shortlist_optC_editorial_graphic_v2.png` | `png`, `1280×720`, `rgba` | `390,490` | `a2373db2ecbd033d80ab3d83eb391843888c803e2385a9091437038fd7089eb7` | `EIC-A02`, `EIC-A01` \| Crisp, zero overlap; minor box centering (`QA-SL-05`) |

- **`shortlist_manifest_v2.json` SHA256:** `0c628d1f918aa5f3bbc31f1ded72485d30aa9cb8882be0241f1e4567feb5df19` (exact match).
- **Preserved Pass-1 `v1/` Drafts (Zero Deletion Verified):** `optA_v1` (`1f00f222...`), `optB_v1` (`548345a7...`), `optC_v1` (`803a0979...`), and `shortlist_manifest.json` (`c89c4dbe...`) remain untouched on disk.

### 2.2 Verified Source Assets (`4/4` Exact Match) & Exclusions

| Asset ID | Local File | Verified `ffprobe` | Verified Bytes | Verified Raw SHA256 | Commons License (`imageinfo`) |
|---|---|---|---|---|---|
| `EIC-A01` | `EIC-A01_fort_william_1754_rijksmuseum_cc0.jpg` | `mjpeg`, `7912×4990`, `yuvj420p` | `5,731,935` | `1e1ce156b43733170fc299a6651d62ada6022ef727c439df8bc8775603839da3` | `CC0` (`1754`) |
| `EIC-A02` | `EIC-A02_calcutta_plan_1756_pd.png` | `png`, `3392×1770`, `rgba` | `9,758,850` | `66ec1ad1d002fc13f4f972bfc22529cf57ff792bdac2a3000cf9a482391dae8f` | `Public domain` (`1756`) |
| `EIC-A04` | `EIC-A04_rennell_dury_bihar_bengal_1776_pd.jpg` | `mjpeg`, `9106×6000`, `yuvj420p` | `17,676,975` | `3b9a298429ad93c029d1ae75580c08f9d9e26c483e511352f84eb06c4266112d` | `Public domain` (`1776`) |
| `EIC-A07` | `EIC-A07_west_diwani_c1818_pd.jpg` | `mjpeg`, `1999×1412`, `yuvj420p` | `436,322` | `46af41378f201f6fca62d3f3cfb9542a02da19fd2769020ce2e00b376288ecbb` | `Public domain` (`1818`) |

- **`source_assets_manifest.json`:** `450e92f29f0e7b53025e5ec2372691f8bc9646597163645f1c5b5ef78ea7ed26` (exact match).
- **`EIC-ASSET-LEDGER-v1.md`:** `5b1436dfecda2b86a13f2c5890389fead3047bdf5d63c34b04fc62aae1022f4e` (exact match).
- **Exclusions Confirmed Absent:** `EIC-A08` (Treaty of Allahabad dropped per `DIR-05C-SCRIPT`), `NAM 1964-11-65-1`, held `A009`/`A010`, V13 Flow/Codex assets, and Natural Earth (`A001`) modern political borders do not appear in the asset folder, manifests, or render scripts.
- **Frozen Baselines Verified Untouched:** `V13` MP4 (`38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728`), `DIR-04A` MP4 (`328196f8612478fb7f7521bf15ad4feda268fb0b29413f3a69fc6518b40e2d68`), `DIR-03A` MP4 (`34a7ea1b3686a71e040afaadf7cd381fe69cd75a9b07b16acfb2684c8989d4da`).

---

## 3. Historical Guardrails, Editorial Compliance & Visual Distinctiveness Audit

| Requirement (`DIR-D017` / `DIR-05C-SCRIPT`) | Verified Result on `v2` Pixels | Status |
|---|---|---|
| 2–3 genuinely distinct visual-direction concepts | 3 clearly distinct grammars: (A) warm vellum archival desk + framed painting, (B) dark-slate cartographic map table + brass dividers, (C) dark left archival rail + light graphic editorial split. | **PASS** |
| Name East India Company explicitly; `12 Aug 1765` Diwani separated from `16 Aug` Treaty (`EIC-A08` dropped) | Option A states `12 AUGUST 1765 \| DIWANI GRANT`, names `East India Company`, and omits `EIC-A08` across all 3 stills. | **PASS** |
| Later painting (`c. 1818` West) explicitly labeled `NOT EYEWITNESS` | Option A bottom bar: `LATER PAINTING (c. 1818, BENJAMIN WEST, PD) - NOT EYEWITNESS \| DIWANI FARMAN: 12 AUG 1765 \| MAP REF: RENNELL (1776, PD)`. | **PASS** |
| Later map (`1776` Rennell) not presented as exact `1756` borders or modern boundaries | Option B bottom bar: `PERIOD MAP REF: RENNELL (1776, PD) - NOT 1756 BORDERS`; map card states `No modern borders`. | **PASS** |
| Separate `1717` privileges from existing forts/courts; preserve Plassey coalition & Buxar Indian sepoys | Option B card cleanly separates `- 1717 Decree: trading privileges inside Bengal's existing political order` from `- Active forts & Company courts already operating before 1756 clash` and names `1757 Plassey coalition; 1764 Buxar Company armies (mostly Indian sepoys)`. | **PASS** |
| Contingent cycle; do NOT treat inherited Indian officials as a source of strain | Option C titles `A CONTINGENT FISCAL-MILITARY CYCLE` (`No master plan`, `NOT A CLOSED LOOP`), restricts the crimson strain panel strictly to `STRAIN: COMPANY & STATE DEBT` and `STRAIN: PRIVATE PROFITEERING`, and places `Post-1765 administration relied on existing Indian institutions & officials (C13)` in a separate neutral continuity box. | **PASS** |
| Zero text collision, overlap, or clipping (Pass-2 fix verified) | Visual inspection confirms Pass-2 single-line UTF-8 `drawtext` eliminated Pass-1 `CRLF` overlaps across all 3 `v2` PNGs. | **PASS** |

---

## 4. Non-Blocking QA Notes (Carry Forward to `v0`/`v1` Production — No Pass-3 Shortlist Rerender Needed)

| Note ID | Severity | Still(s) | Observable Evidence & Action for Future `v0`/`v1` |
|---|---|---|---|
| **`QA-SL-01`** | Low (Editorial Polish) | Opt A, B, C | Internal metadata (`OPTION A/B/C`, `Claims: C10, C15`, `(C13)`, `(C11-C14)`) is useful for review mockups but **must be stripped** from viewer-facing `v0`/`v1` frames. Also on Opt A, `Provenance: BL Foster 29 / NAI` merges the painting repository (`BL Foster 29`) and the Diwani archive citation (`NAI`) onto one line—keep distinct if shown on-screen. |
| **`QA-SL-02`** | Medium (Legibility in Motion) | Opt B | The dark grade + `vignette=PI/4` dims Rennell `1776` map typography; key story sites (`Calcutta`, `Plassey`, `Buxar`) are hard to read at `1280×720`. If Option B's map grammar is adopted for `S02–S03B`, lift map midtones and add clean vector site pins/highlights. |
| **`QA-SL-03`** | Low (Doc Accuracy) | Opt B / Submission Brief | `DIR-05C-SHORTLIST-SUBMISSION-2026-11-27.md` describes Opt B's `EIC-A01` inset as `"monochrome-graded"`, whereas rendered pixels remain warm hand-colored (blue sky, red flags, green trees via `rr=0.86:gg=0.79:bb=0.66`). Visually fine; minor prose discrepancy only. |
| **`QA-SL-04`** | Low–Medium (Story Alignment) | Opt B, Opt C | (1) Opt B cites `C06` in metadata while its 3 card bullets jump from 1757 Plassey to 1764 Buxar without mentioning 1763 Mir Qasim / Company servants' private inland trade; ensure `S03B` visualizes the 1763 trade dispute in `v0`/`v1`. (2) Opt C pairs `ARCHIVAL EVIDENCE \| 1754 - 1756` plates directly beside a `Post-1765` revenue-cycle diagram (`SHOT S04 - S05`); frame explicitly as an earlier trading-post baseline vs post-1765 fiscal scale if reused in `S04–S05`. |
| **`QA-SL-05`** | Low (Graphic Polish) | Opt C | `1 -> 2 -> 3` uses plain ASCII `->` without a cycle return cue despite the `"CYCLE"` heading, and fixed-`x` `drawtext` leaves `STRAIN: PRIVATE PROFITEERING` and `3. LARGER ARMIES` slightly off-center horizontally inside their boxes. Upgrade to centered vector arrows + return arc in `v0`/`v1`. |
| **`QA-SL-06`** | Governance (Rights Scope) | Source Assets (`EIC-A01..A07`) | Wikimedia Commons API `LicenseShortName` (`CC0`/`Public domain`) suffices for internal `DIR-05C` testbed validation, not automatic commercial publication clearance (notably `EIC-A07` BL Foster 29 `PD-Art` scan terms). Preserve publication rights gate for any future public release. |

---

## 5. Handoff Summary to QA Head (`DIR-D013`)

- **Task ID:** `DIR-05C-SHORTLIST-QA`
- **Owner:** Independent Quality Supervisor
- **Deliverable:** `director/pilots/DIR-05/DIR-05C-SHORTLIST-INDEPENDENT-QA-2026-11-27.md`
- **Status:** **INDEPENDENT QA COMPLETE (`PASS` bounded `$0` visual-shortlist scope, 6 non-blocking production notes; awaiting QA Head formal clearance)**
- **Next Recipient:** **QA Head (`DIR-05C-SHORTLIST-QA`)** → **MAIN** (for formal QA clearance and subsequent consolidated Creator visual-target Notion review).
- **Blockers / Preserved Gates:** Pending QA Head formal clearance; Part B audio execution remains gated on MAIN reload of `DIR-05C-SCRIPT`/`DIR-05C-VOICE-SPEND` and Creator Paid-Tier billing confirmation; no Notion statuses, holds (`A009`/`A010`), or frozen baselines (`V13`, `DIR-04A`, `DIR-03A`) modified.
