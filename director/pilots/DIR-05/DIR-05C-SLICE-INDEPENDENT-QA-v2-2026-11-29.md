# DIR-05C-SLICE v2 independent sound-on QA

**29 November 2026 · ADJUST for internal recovery validation.** Independent QA is complete. The locator holds a static map at **0:13.79–0:17.08** for 3.2917 seconds, crossing the L013 limit. The Film Director’s latest frame check independently adds a table/clerk crossing at **0:19.5–0:20.1**. The one bounded revision is used. Picture lock and publication are blocked. [Machine-readable evidence](DIR-05C-SLICE-INDEPENDENT-QA-v2-2026-11-29.json) · [L013](../../LESSONS-LEARNED.md) · [DIR-D020 recovery RCA](DIR-05C-ROOT-CAUSE-AND-RECOVERY-2026-11-27.md).

## Candidate and coverage

Open `D:\history-indian-subcontinent\production\generated\validation\pilot_dir05c_slice_20261129\DIR05C_Bengal_silver_disk_review_v2.mp4` for continuous 24 fps playback with sound. The review file is 9,960,328 bytes, 1280×720, 24 fps, 553 frames, 23.041667 s, H.264 with 48 kHz stereo AAC and zero decode errors.

The preceding independent agent inspection covered the full MP4 with sound and confirmed the 62 approved words verbatim, including clear “Bengal” and “Mughal.” This continuation reused the full-file evidence, decoded only P5 for the remaining pixel check, and read the voice ledger and QA prose directly. Creator 24 fps playback and listening are pending. Viewer comprehension, including one-pass phone reading of the two map dates, is **UNKNOWN**. IDE tokens and creator active minutes are **null**. The Director’s sound-on listening was unverified in the director report.

Git main had advanced from the supplied `e50e141` to `185a43c` through `fb4fd51` and `185a43c`. The newer handoff keeps v2 in Independent QA and keeps the farmer beat at its current pace. The Director’s proposed P6 repair is a cut from before 0:19.25 to the clean same-take portion around 0:20.25, bridged by footsteps. The proposal awaits stage disposition and fresh authority. [Current director review](DIR-05C-SLICE-V2-DIRECTOR-REVIEW-2026-11-29.md) · [V2 production record](DIR-05C-SLICE-REVIEW-HANDOFF-v2.md).

## Timecoded shot review

Frame ranges use inclusive starts and exclusive ends. Times are rounded from the 24 fps timeline.

| Shot | Time | Frames | Finding |
| --- | --- | --- | --- |
| P1 | 0:00–0:03.25 | 0–77 | Recognizable Company sepoy, clerk and uniformed comrades at the pay table. Creator’s framing change is visible. The Film Director measured narrow black mattes. |
| P2 | 0:03.25–0:07.29 | 78–174 | Farmer pays coins to a clerk. The ledger and fields establish the context. Preserve this beat at its current pace per creator follow-up. |
| P3 | 0:07.29–0:10.25 | 175–245 | Riverbank march supplies subject movement and reed parallax. It illustrates Company military presence. |
| P4 | 0:10.25–0:13.79 | 246–330 | Hinged mount reveals EIC-A07. The small later-painting attribution is legible in the 360 px color and grayscale still. Normal-speed phone comprehension is unknown. |
| P5 | 0:13.79–0:17.08 | 331–409 | EIC-A04 locator clearly separates the 1765 grant and the 1776 reference. Bengal, Bihar and Orissa fade in over fixed geography. The river crosses the Bengal label. The static geography fails L013. |
| P6 | 0:17.08–0:23.04 | 410–552 | The same sepoy tucks the pay and rejoins the file in one take. The director confirmed a table/clerk crossing at 0:19.5–0:20.1. A different sepoy’s musket disappears near 0:21.4–0:22.4. The director measured narrow black mattes. |

The three creator-directed v1 changes are present. P1 establishes who is paid, P6 carries the same sepoy into the departing file, and P5 separates the grant date from the locator source date and introduces the three region names in sequence. The latest crossing evidence qualifies the P6 continuity improvement. The payments are illustrative under C09–C13 and C15. [Narration and claim grounding](DIR-05C-SILVER-DISK-EXAMPLE.md).

## L013 scorecard

| Criterion | Disposition | Evidence |
| --- | --- | --- |
| Continuous camera, subject or graphic motion and no static hold over 2.5 s | FAIL | P5’s static geography holds for 3.2917 s. Its short staggered text fades are real transitions and serve reading, but do not provide continuous graphic motion. |
| Connected narration and hard floor of 125 WPM | PASS | All 62 approved words were audible verbatim in the earlier full-file sound-on inspection. Bengal and Mughal were clear. |
| Explanatory spoken pace target of 145–165 WPM | OUTSIDE TARGET | 172.6 spoken WPM across 21.556 s versus 161.4 WPM across the whole edit. |
| Underscore, motivated Foley and audible bed | PASS (internal) | Connected read with original synthesized underscore and Foley. Integrated −15.9 LUFS, range 1.7 LU and true peak −4.1 dBTP. The exact perception of the partially obscured 0:17.84 clink is open for creator playback. |
| Verbatim VO sidebars, permanent legal footer and FFmpeg text-slide layouts | PASS | The six-beat cut uses mixed footage, a physical archival mount and a drawn locator. P1/P6 black mattes are separate framing defects. |
| Full MP4 multimodal review | PASS (Independent QA evidence) | Earlier agent inspection covered the complete MP4 with sound. This continuation reused that evidence and decoded only P5 for the unresolved measurement. The Film Director reviewed the picture and aligned cue markers. Direct director listening was unverified. Creator normal-speed listening and viewer comprehension remain open. |
| Temporal and spatial continuity | ADJUST | P6’s same-take identity survives. The director-confirmed crossing and the independently documented tail musket loss remain visible. |
| Historical framing and provenance | PASS (internal scope) | EIC-A07 is a later painting. EIC-A04 is a later locator without drawn jurisdiction or modern borders. The payments illustrate C09–C13 and C15 and do not trace an individual coin. Creator editorial review and rights clearance still govern release. |

### P5 static-hold decision

`build_clean_locator_v4.ps1` draws the river, coast and dates into a single `base.png` and draws each name as a separate transparent overlay. In the final MP4 all 78 adjacent transitions inside f331–409 have normalized mean absolute error below 0.001. The targeted check uses the largest absolute RGB channel delta per pixel and counts changed pixels across all 78 transitions. Each overlay mask is its nonzero alpha bounding box plus four pixels of padding.

| Fade | Incoming frames | First–last measured change | Peak pixels with delta >8 | Peak max RGB delta |
| --- | --- | --- | ---: | ---: |
| Bengal | 338–345 | 0:14.083–0:14.375 | 2,002 (0.2172%) | 37 |
| Bihar | 352–359 | 0:14.667–0:14.958 | 1,634 (0.1773%) | 40 |
| Orissa | 365–372 | 0:15.208–0:15.500 | 1,645 (0.1785%) | 37 |

All 24 transitions with a pixel delta above 16 are confined to the matching label boxes. Outside the boxes the largest delta is 11. Four early transitions affect at most four exterior pixels above delta 8 each (15 pixel changes in total). Those small differences are consistent with encoding variation. Counting the fades as motion would leave a longest otherwise visually unchanged run of 38 frames (1.5833 s) at the >16 threshold. This explains the production handoff’s freeze-detector result. L013 and the recovery RCA require continuous camera, subject or graphic progression. Three localized opacity fades aid reading while the underlying graphic holds for the full 79 frames. **QA-SLICE-06 is ADJUST.** The JSON records every compared transition.

## Findings register

| ID | Classification | Time | Finding |
| --- | --- | --- | --- |
| QA-SLICE-01 | Minor | 0:13.79–0:17.08 | The river crosses the B and e of Bengal in the 360 px color and grayscale frame f395. |
| QA-SLICE-02 | Minor | ~0:21.4–0:22.4 | The rightmost sepoy’s slung musket dissolves between f514 and f538. Bodies, uniforms and gait stay coherent through this tail defect. |
| QA-SLICE-03 | Internal review scope | P1–P3 and P6 | Flow sources 76096e25, a6083156 and 73a71f0e are 640×360 scaled to 1280×720. Acceptable resolution for internal review only. |
| QA-SLICE-04 | PASS (still legibility and motion) | 0:10.25–0:13.79 | “Later painting, c. 1818 (Benjamin West)” is legible in 360 px color and grayscale at f310, despite the small type noted by the Film Director. P4’s maximum low-change run at MAE <0.001 is three frames (0.125 s). |
| QA-SLICE-05 | Brief deviation and release hold | P5 and overall | Creator-directed simplification removed the brief’s ledger turn and its Foley. Spoken pace of 172.6 WPM is above the 145–165 WPM target. The overall cut rate of 161.4 WPM includes pauses. Flow rights and credits are pending public-release clearance. |
| QA-SLICE-06 | ADJUST (L013) | 0:13.79–0:17.08 | The geography and both date lines hold for 79 frames (3.2917 s). The only meaningful pixel changes are three localized text fades. They deliver reading cues without the sustained graphic progression required by the recovery gate. |

The table/clerk crossing and the matte bands come from the current Film Director evidence, with the crossing confirmed from 24 fps frames after creator feedback. The musket loss is a separate Independent QA observation. The later-painting label passed the independent phone still check. The Director’s type-size concern remains relevant to one-pass playback.

## Audio, cost and read-only corrections

- MP4 measured **−15.9 LUFS**, **1.7 LU LRA**, **−4.1 dBTP** and zero silence events at −40 dB for at least 0.25 s. The stereo 48 kHz PCM mix measured **−13.9 LUFS**, **1.7 LU LRA**, **−2.1 dBTP** and zero clipping samples at absolute amplitude ≥32,767 on either channel. Peaks were 24,998 and 24,975.
- The unmodified periodicity tool returned `NO_CANDIDATE` for v2 MP4 (best `r=0.04845894` at 4.864125 s, exit 0, 0.304 s). The v1 narration WAV rerun matched the existing JSON byte for byte (`NO_CANDIDATE`, best `r=0.03606854` at 7.371 s, exit 0, 0.278 s). A mixed-program waveform can mask a localized audible loop. The original independent evidence run exited 0 in 22.576 s.
- The prior script used incorrect ledger key names and printed nulls. The direct read of all three `voice/voice_usage_ledger.jsonl` rows found identical 62-word `spoken_text_verbatim` values and `actual_estimated_cost_usd` of $0.010966, $0.011673 and $0.011124, totaling **$0.033763** ($0.034 reported). The single `AIza` match in the prior voice QA record is prose documenting a zero-leak check. The targeted check found zero key-like matches there.
- Recorded stage usage is **49 included Flow credits**, **1,001 remaining** and **$0.034 TTS cash**. This QA continuation used **$0.00**, zero new provider generation/API, Flow or TTS calls, and zero Blender renders. Release rights remain pending.

| TTS take | SHA-256 | Recorded estimated USD |
| --- | --- | ---: |
| 1 `brisk155` | `5931640f82826b545b7457945c7e8caf599a87c73dbe6c8b00a4f81de33ba69e` | 0.010966 |
| 2 `target155` | `1c0af1ee2f0924960c2f07d12a642cb5bd862b3780515c79d929f58acc08ef79` | 0.011673 |
| 3 `clear152` | `e8396cd06cefbabb24c277fb15fa589127fd33ce52b027e1b886874d963da61d` | 0.011124 |

## SHA-256 and evidence

| Asset | Bytes | SHA-256 | Verification |
| --- | ---: | --- | --- |
| Candidate MP4 | 9,960,328 | `aab22e840ffa6ab79d4537417391445eaf903ebdfe2790888ffa9f7f249f21cf` | Match |
| Prototype B v13 | 8,238,203 | `38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728` | Baseline match |
| DIR-03A | 646,083 | `34a7ea1b3686a71e040afaadf7cd381fe69cd75a9b07b16acfb2684c8989d4da` | Baseline match |
| DIR-04A | 1,538,443 | `328196f8612478fb7f7521bf15ad4feda268fb0b29413f3a69fc6518b40e2d68` | Baseline match |
| DIR-05C v0 negative control | 5,660,413 | `f3b5d0de83491246ed77c39b644cda59c08df3166fabdf3298614368f6956b0d` | Matches v0 report |
| DIR-05C WAV v3 | 8,453,070 | `6c8d3c7f2551631f893b12a52624789bcd30dd0ccd4a7cfd3cce38e86543ee64` | Baseline match |
| Slice v1 | 12,850,747 | `492d3ba82488229baffce1fa8ff4ff78e3615b4dba1135727e33612e5dbcf5c3` | Baseline match |
| Flow `76096e25` | 2,646,313 | `13b74cc26e9833c73ba2ea6fcd8f9d42805e559d6174372f7ebd824e9a25ee47` | Source match |
| Flow `a6083156` | 1,750,205 | `a9de9ad66a48e320d3a4c15097e1405735e0db656c202f887db6b8b7e24e6763` | Inventory |
| Flow `73a71f0e` | 2,040,243 | `357da7f028fb6d73938cab4f3a965dc44e66ea490e62c329c3629b94f3dd6c12` | Inventory |
| P4 mount | 1,100,244 | `dfd41ab3dd6cdc407334df9f9300f29d643885f418a3619c88d106f0d56ad463` | Inventory |
| P5 locator v4 | 47,176 | `e3444ae4df32b660042614589f262cefa61cfb97be15e493a5d15858382a92a0` | Inventory |
| V2 mix WAV | 4,424,044 | `a1eed8fb8b260f7b5909112718e9365242b8df64b1d022538db273dfdb720f93` | Inventory and direct hash |
| V2 underscore | 4,424,044 | `ade62cc3bae8500c968c9118954d56b331e226d28742b03775ee3fad637170ae` | Inventory |
| V2 Foley | 4,424,044 | `6550a33b8a0b22fd78ad140d0a120167c79c35e56f976129eb5ae8e7bab94df7` | Inventory |
| Slice narration master (raw) | 2,208,654 | `009354a74d1a995b6eef03d145d9370605bc28507dad53c23fb3beb8a761e001` | Inventory |
| Slice narration master (leveled) | 2,208,654 | `0daff462655a9a6a56520cf5bb979b3b9635e9ee948b6d829f14b79cbb1e3880` | Inventory |
| TTS usage ledger | 7,694 | `81a129ddf9ad6bdd74d77806485c4ec19343aa4c3e07fda228ea50209351b517` | Inventory |

The local evidence directory is `production/generated/validation/pilot_dir05c_slice_independent_qa_20261129/`. The companion JSON records SHA-256s for the original QA script and report, periodicity outputs, phone comparisons and the P6 tail strip, plus paths for the assets above. The existing QA inventory also retains the intermediate media and render-frame hashes.

## Stage-end handoff

- **Task and owner** · DIR-05C-SLICE v2 · Independent QA Supervisor.
- **Deliverables and status** · Timecoded QA report, evidence JSON, repository checkpoints and Notion operational update. **Audit complete · ADJUST · internal recovery validation withheld.**
- **Next recipients** · MAIN for stage disposition and any new revision authority. Executive Producer for one continuous 24 fps sound-on playback of the linked candidate and creator editorial disposition. QA Head is on standby for genuine QA tooling issues or review escalation. DIR-D019 governs routing and supersedes DIR-D013’s serial review.
- **Blockers** · P5 static-hold failure, P6 spatial continuity and exhausted revision allowance. Creator playback and one-pass comprehension, public-use rights and picture lock are open. DIR-D020 still holds the earlier 88-second path and V0.5 remains in validation.

The operational task is **In progress**. The Human Review Queue row is **Approved** for the bounded internal recovery stage. Its Human Comments field was empty and the connector returned no discussion entries. The row is read-only for this audit. [Operational task](https://app.notion.com/p/424f022467708179adf6c68accdeb1a0) · [Approved recovery-stage row](https://app.notion.com/p/426f022467708173812cd69b098dcf6c).
