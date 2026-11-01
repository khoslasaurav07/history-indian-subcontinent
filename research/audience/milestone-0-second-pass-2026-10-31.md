# Milestone 0 — YouTube API cross-verification

**Research date:** 31 October 2026, America/Chicago. API timestamps extend into 1 November UTC. **Decision:** revise the evidence and middle of the shortlist; keep East India Company as the provisional launch leader and Indus as Prototype B. Public Episode 1 remains unlocked.

## What changes

1. **Withdraw the Abhi and Niyu Indus negative control.** The API returns **2,344,379 views**, not approximately 215,000. Its comparison median is 1,335,527: **1.76×**, across nine nearby uploads with comparable age and runtime. This is positive evidence, not an underperformance example. The earlier count may have been stale or incorrect; these observations cannot establish which.
2. **Promote Ramanujan from fifth to third in the audience-development order.** Mohak Mangal has 4,994,069 views and a 2.80× comparison ratio; fern has 5,766,342 and 1.69×; a smaller mathematical-explanation channel has 139,902 and 5.01×. This is broader English/Hindi evidence than the first pass captured. fern's comments also indicate Veritasium referral exposure, so it is not a clean example of unaided new-channel discovery.
3. **Downgrade the strength of some claimed breakouts.** Dhruv Rathee's Chola video has 8,889,018 views but is **0.77×** its matched comparison median. Fall of Civilizations' Vijayanagara documentary has 5,410,775 views but is **about 1.00×** its comparable video-edition median. Large reach proves an audience exists; it does not demonstrate an exceptional result for those channels.
4. **East India Company remains a defensible first concept, with less certainty about exceptional breakout potential.** This Is History is 1.41×, Nitish Rajput 1.38×, and FINAiUS 1.19× their respective comparison medians. A sleep-history treatment reaches 3.82×, but its three-hour format does not transfer directly to a 15–20-minute launch.
5. **No new topic clears the evidence threshold to replace the finalists.** Compressed India history is the strongest additional format signal. Famine and caste-history videos merit a watchlist, with language, editorial, and replication questions still unresolved.

## Scope and method

The core review contains **86 videos across 25 channels**: 40 topic/anchor records and 46 channel-format controls. This includes explicit exam-preparation and current-affairs controls, not 86 directly comparable documentaries. Six topic searches produced 370 unique discovery videos; a separate 30-day trend scan returned 131 recent results. These broader pools were screened rather than treated as the core sample. An auxiliary collection of **2,834 unique video records** supports channel baselines; it was not a full viewing of those videos.

The installed topic-researcher, trending-scanner, competitor-analyzer, thumbnail-analyzer, thumbnails, comment-miner, and title-tag-optimizer scripts were actually executed. Twenty channels received the competitor script's recent-25-upload profile; five additional channels received direct public API profiles. Up to 150 recent uploads per channel were collected for comparison, plus selected older anchors. Twenty selected thumbnails were visually inspected. The comment miner retrieved **1,539 top-level comments from 16 videos**; prioritized categorized excerpts were manually reviewed. This is not an exhaustive qualitative coding of all 1,539 comments.

The channel-breakdown skill could not run: its separate `channel_research_pipeline.py` is not bundled and no pipeline location is configured. Competitor profiles and direct API baselines supplied the relevant channel analysis instead.

### Relative performance

For each core video, select other videos on the same channel that are at least four minutes long and seven days old, with current age and runtime each between 0.5× and 2× the target. Take the ten closest publication dates, exclude the target, and divide its current views by their median. Require at least five comparators; otherwise report **N/A**, never zero. Obvious livestream-title labels are excluded. API `liveStreamingDetails` alone is not sufficient to distinguish a premiere from a livestream, so it is not used as an automatic exclusion. Fall of Civilizations audio-only editions are separated using description labels, and identical-title copies of the target are excluded.

These are **matched snapshot ratios**, not a causal topic score, historical first-week performance, or a calibrated industry outlier metric. Upload-history truncation leaves some old targets without a usable baseline. Similar age/runtime does not remove topic, promotion, audience growth, series, or production-quality effects. All comparator IDs and medians are preserved in the evidence package. Sparse-channel ratios deserve particular caution.

Views divided by current subscribers is retained only as a **reach ratio**. Public subscriber counts are rounded and are not counts at publication. The skills' `velocity` is **lifetime average views/day**, not current growth. There is no second time-separated snapshot, so this pass cannot measure acceleration, last-seven-day views, CTR, retention, subscriber conversion, or traffic sources.

Search results are ranked, capped, mixed-language samples. Their medians, result counts, channel density, and publication counts cannot establish niche saturation or market growth. The trend script's 76 automatically identified “rising channels” are not 76 validated documentary opportunities. No OAuth or YouTube write tools were used.

## Evidence that drives the decision

| Topic / example | Views | Age, days | Runtime | Matched ratio | Interpretation |
|---|---:|---:|---:|---:|---|
| [EIC — This Is History](https://www.youtube.com/watch?v=irAJcGwMb2I) | 2,065,130 | 1,375 | 15.6 min | 1.41×, n=10 | Relevant English runtime; solid, not extreme |
| [EIC — FINAiUS](https://www.youtube.com/watch?v=JtM_iTPJIJw) | 625,213 | 124 | 58.5 min | 1.19×, n=6 | Recent corporate-story demand; longer than launch |
| [EIC — Nitish Rajput](https://www.youtube.com/watch?v=XmGO4O2vpJw) | 11,068,956 | 1,174 | 34.0 min | 1.38×, n=10 | Strong Hindi reach with presenter advantage |
| [EIC — Bedtime & Historian](https://www.youtube.com/watch?v=3t4EMQ6NGQk) | 405,632 | 51 | 184.0 min | 3.82×, n=10 | Positive but sleep-format adjacent |
| [Indus — Abhi and Niyu](https://www.youtube.com/watch?v=Es_VAOsNrUQ) | 2,344,379 | 27 | 18.3 min | 1.76×, n=9 | Reverses the earlier negative control |
| [Indus 3D — Odd Compass](https://www.youtube.com/watch?v=bBbE4iOm4cs) | 1,590,869 | 462 | 33.1 min | N/A, n=1 | Strong visual-interest evidence; sparse matched baseline |
| [Indus — History with Cy](https://www.youtube.com/watch?v=QNCO9XhrSTU) | 624,090 | 1,255 | 40.6 min | 3.82×, n=10 | English archaeology demand |
| [Indus reconstruction — ancient editions](https://www.youtube.com/watch?v=p_7PyzfrLC4) | 114,719 | 177 | 17.8 min | 27.97×, n=10 | Small-channel visual breakout; low 4,101-view denominator |
| [Chola — Dhruv Rathee](https://www.youtube.com/watch?v=qt6YoGmksCc) | 8,889,018 | 83 | 26.3 min | 0.77×, n=10 | Absolute success, not channel-relative breakout |
| [Chola maritime — Odd Compass](https://www.youtube.com/watch?v=_jqCkk02Aag) | 1,007,557 | 2,591 | 16.0 min | 3.69×, n=10 | Important English support, but old |
| [Chola — Arun Surya Teja](https://www.youtube.com/watch?v=OoGFJf1Fj7Q) | 530,441 | 117 | 17.3 min | 2.27×, n=10 | Regional-language signal; do not count as English replication |
| [Vijayanagara — Fall of Civilizations](https://www.youtube.com/watch?v=nlMpxUYKTcU) | 5,410,775 | 1,653 | 194.0 min | 1.00×, n=10 | Proven sustained reach; not exceptional within its format |
| [Vijayanagara — Odd Compass](https://www.youtube.com/watch?v=NtvepHA4Pfo) | 685,164 | 2,432 | 18.5 min | 2.51×, n=10 | Better runtime match, older evidence |
| [Ramanujan — fern](https://www.youtube.com/watch?v=fHRS_NOs24w) | 5,766,342 | 447 | 32.7 min | 1.69×, n=10 | Strong English crossover; referral confound |
| [Ramanujan — Mohak Mangal](https://www.youtube.com/watch?v=0QF3oGZzhwU) | 4,994,069 | 353 | 32.7 min | 2.80×, n=10 | Strong Hindi-market replication |
| [Ramanujan formula — STEM in Motion](https://www.youtube.com/watch?v=YsXpMPfAOSA) | 139,902 | 62 | 27.1 min | 5.01×, n=10 | Recent smaller-channel signal; specialist math audience |

Odd Compass' whole-channel median is 556,452 views across 31 uploads. Indus 3D is 2.86× that median, but this looser comparison mixes upload ages and lengths; it must not replace the unavailable matched ratio without a label.

### Negative and limiting controls

- Abhi and Niyu's medical-tourism video has 438,857 views and a 0.32× matched ratio, while its Indus video is above baseline. This directly contradicts the prior claim about surrounding uploads.
- Dhruv Rathee's Partition video has 12.12M views but a 0.81× ratio. Large national-history counts do not automatically imply topic-specific outperformance.
- Kings and Generals' recent Buddhism/Brahmanism video has 314,965 views and a 0.72× ratio. The topic is not automatically a new launch winner.
- Cogito's older Indus overview is 1.15× its matched median. A generic topic title can reach viewers, but need not be exceptional.
- ancient editions' London-fire reconstruction has 5,107 views and a 0.19× ratio; its Indus reconstruction is 27.97×. Reconstruction is not uniformly successful. This is observational evidence, not proof that the topic or thumbnail caused the difference.
- Hours-old zero-view uploads were excluded from negative controls because they have had no meaningful observation window. Films, music, travel tours, unrelated “Indian” results and Shorts were excluded from the launch-demand argument. Exam-prep records remain explicitly marked as format controls.

## Recency and newly surfaced opportunities

[History in Minutes' India overview](https://www.youtube.com/watch?v=p9IIGdg91fE) has **595,268 views in 31.3 days**, approximately **19,018 lifetime views/day**, and **10.89×** its matched median. [The World Timeline](https://www.youtube.com/watch?v=pRSakrIOFig) has **457,477 in 20.6 days**, approximately **22,208/day**, but only four uploads and one eligible comparator: its relative breakout remains unmeasurable under this rule. These support a concise introductory **format**, not the claim that any comprehensive India video will win. The two thumbnails also resemble each other: ruler, landmark collage, large INDIA label, and millennia-to-present date range. Independent channel IDs do not guarantee independently developed treatments.

The broad scan flags [an 1876/77 famine documentary](https://www.youtube.com/watch?v=EH8rYPDqUfM), **4,192,067 views**, and [a caste/untouchability history video](https://www.youtube.com/watch?v=qTURzqIduq8), **2,429,264 views**, at about 27.5 and 14.5 days respectively. They were directly re-fetched and their thumbnails inspected, but are **two additional screening records outside the 86-video core**. The famine title is English while its thumbnail is Hindi; neither has been established here as an English/global documentary analogue. We did not collect matched channel baselines or comment samples for them. One large result per topic does not meet a replacement threshold of replicated, relevant-market outperformance with credible editorial positioning.

Watchlist: colonial famine mechanisms; caste history; a carefully scoped India-history overview; Nalanda/Takshashila from explicit audience requests. None earns a new numerical score from this pass. Mughal and Partition retain substantial demand, but the scan supplies no reason to overturn their existing later-episode treatment.

## Packaging: what was observed versus what to test

The 20-image visual review is supplied separately. These are current thumbnails, not necessarily the thumbnails used when most views accrued. No CTR or A/B-test data is available.

- **EIC:** This Is History combines a portrait, map and large name label; FINAiUS uses an India map and colonial imagery; Nitish uses his face. The corporate paradox is supported by titles and comments. A ledger transforming into army/territory remains a **new test concept**, not a proven winning thumbnail from this sample.
- **Indus:** Odd Compass shows a reconstructed street with minimal text; ancient editions shows a monumental bath/city reconstruction. Abhi and Niyu instead use a shocked face and “WHO KILLED THEM?” The latter's success does not justify that implied historical claim. Test a credible city reconstruction against a seal/script focal image; label uncertainty in the film.
- **Chola:** Observed thumbnails emphasize rulers, presenters or cartoon figures. This sample does not establish that the previously proposed sea-route arrow wins. Keep the map as a clear test variant, with a historically bounded claim about attacks and trade networks.
- **Vijayanagara:** Fall of Civilizations uses a landscape and substantial episode text; Odd Compass uses illustrated rulers. “Ruin to living megacity” is a promising differentiated proposal, but **not directly validated** by those thumbnails.
- **Ramanujan:** fern uses an illustrated portrait and equations; STEM in Motion uses a portrait and one large pi symbol; Mohak combines portrait, presenter, deity imagery and “DIED AT 32.” Test portrait + authentic notebook/formula, while keeping the human stakes clear and avoiding supernatural claims as explanation.

The EIC title-tag script retrieved 87 mixed results and 746 distinct tags. Its automatic “question” and title-length statistics include Dutch-company, music, Shorts and classroom results; they are not a recipe for documentary performance. Tag frequency is descriptive, not evidence of a ranking boost. Use relevant identifiers such as East India Company, British India, corporate history and colonial history; do not copy the full tag cloud.

Recommended title tests, still unvalidated: **How a Private Company Conquered India**; **What Did the Indus Cities Actually Look Like?** versus **The Civilization We Still Cannot Read**; **What Made Ramanujan So Different?** Keep the prior Chola and Hampi concepts in development. A title/thumbnail test should evaluate whether viewers understand the promise, not just which option looks dramatic.

## Comments: audience questions and editorial implications

The miner uses simple lexical categories. Its 359 “question” labels include praise, jokes and rhetorical statements; they are not 359 distinct research questions. Relevance-ranked comments overrepresent engaged fans and older popular comments. Sponsor posts and off-topic requests were excluded from the interpretations below. Likes indicate salience within this sample, not historical truth or purchase intent.

| Source | Observed signal | Useful response |
|---|---|---|
| This Is History, EIC | A 1,437-like comment marvels at conquest despite population imbalance; a 15-like correction disputes the Company logo | Explain alliances, finance, taxation and force; verify period-specific flags and symbols |
| FINAiUS, EIC | A 380-like comment praises depth and visual clarity; a 72-like request asks for the British South Africa Company | Preserve the corporate mechanism; corporate-state comparisons are a possible sequel |
| Odd Compass, Indus | A 1,138-like comment describes wanting historical walkthroughs; a 600-like request asks for Nalanda and Takshashila | Reconstruction is an audience benefit; add ancient learning centres to the watchlist |
| Odd Compass, Chola | A 1,769-like comment wants maritime trade and naval technology; a 754-like question asks about “six continents” in an inscription | Make trade routes and source interpretation concrete; do not repeat viewers' historical assumptions as fact |
| Fall of Civilizations / Odd Compass, Vijayanagara | High-liked responses describe underrepresentation in schooling; an 87-like comment asks for names spelled on screen | Strong identity/rediscovery appeal; use names, pronunciation aids and a readable map |
| fern / Mohak, Ramanujan | Recognition and Hardy's support recur; a 6,094-like comment mentions a Veritasium referral | Pair a human story with real mathematical payoff; account for promotional exposure |
| India overview videos | Some commenters dispute maps, omissions and the use of “India” across millennia | Define geographic scope and review borders; comments are issue flags, not adjudication |

Question-led future angles: how corporate revenue financed conquest; what a reconstructed Indus street can actually establish; why the Cholas attacked overseas ports; how Vijayanagara's city systems supported its scale; what made Ramanujan's results unusual and how others proved them. These are editorial syntheses grounded in the above signals, not verbatim audience polls.

## Revised recommendation — keep the two dimensions separate

| Development order | Audience Opportunity judgment | Production & Editorial Difficulty, prior estimate / 5 |
|---|---|---:|
| 1. East India Company | Retain provisional lead for globally legible corporate paradox and repeated relevant examples; confidence in extreme breakout reduced | 3.6 |
| 2. Indus / Harappan | Strengthened by corrected recent evidence and smaller-channel reconstruction signal; close challenger with strongest channel identity | 3.3 |
| 3. Ramanujan | Promote on cross-market audience evidence, independent of production cost | 2.1 |
| 4. Chola maritime expansion | Retain strong surprise/geography promise, but current flagship Hindi example is below its comparison median | 3.8 |
| 5. Vijayanagara / Hampi | Retain cinematic opportunity; English evidence is older and the largest example is channel-typical and much longer | 3.8 |

These are editorial priorities, not statistically distinct ranks. The old 4.7/4.6/4.4 opportunity scores were subjective; this pass does **not** create false decimal precision by translating biased search samples into a new formula. Difficulty values are carried forward as planning estimates, not measured or revalidated by audience data. Ramanujan still needs mathematical review, and archival imagery is not automatically rights-free. Indus' uncertainty and reconstruction burden also remain real.

**Prototype B remains the Indus street/water/drainage/seal micro-story.** Its purpose is to test reconstruction, evidence labeling, maps and bilingual continuity; Ramanujan would test less of that production architecture. Public launch stays open pending source review and concrete packaging/opening tests. Develop EIC and Indus first, with Ramanujan as the third serious audience candidate and low-cost option.

## Reconciliation with the three existing artifacts

- `research/audience/milestone-0-first-pass-2026-10-31.md`: correct the Indus negative control, distinguish reach from matched outperformance, add English Ramanujan evidence and qualify proposed thumbnail patterns.
- `research/topic-shortlists/launch-topic-first-pass-2026-10-31.md`: retain historical scores for provenance but supersede the five-finalist development order with EIC → Indus → Ramanujan → Chola → Vijayanagara. Keep difficulty separate.
- `research/topic-shortlists/packaging-faceoff-2026-10-31.md`: retain EIC launch and Indus Prototype B recommendations; move Ramanujan up and label untested thumbnail proposals explicitly.

The corrected evidence warrants durable updates even though the first two choices do not change. The existing files receive dated correction notices linking to this report rather than silent rewriting of their historical snapshots.

## Audit and collection cost

Estimated successful API quota: **2,740 units**: topic searches 1,824; trend scan 407; competitor profiles 61; title/tag 202; thumbnail search 102; Odd Compass thumbnail download 3; comments 17; supplemental baselines 123; emerging-video verification 1. Image downloads use no YouTube Data API quota. This is the scripts' request-cost estimate, not a Google Cloud billing/quota-console reading. The initial restricted network attempt failed before successful collection.

Companion files: `milestone-0-evidence-2026-10-31.md` contains all core video and channel records; `milestone-0-audit-2026-10-31.json` contains comparator IDs, core statistics and the methodology; two thumbnail review sheets document the visual sample. The local evidence archive preserves the skill JSON outputs and auxiliary API snapshot. Public comments are evidence of audience responses only; no channel or viewer was contacted.

