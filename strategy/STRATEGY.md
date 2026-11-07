# History of Indian Subcontinent — Project Strategy

**Current approved version:** 2.4

**Prepared:** 31 October 2026  
**Updated / approved strategic change:** 7 November 2026

**Status:** Lean, creator-first production plan. Public launch order remains intentionally unlocked after completed Milestone 0 audience research, pending production validation and final development review. No concept-level cancellation threshold is locked without creator approval.

> This file is the canonical working strategy. Git commit history preserves revisions; `CHANGELOG.md` summarizes approved version changes and `DECISIONS.md` preserves consequential decisions and their rationale.

## 1. Executive direction

The project will build a high-quality, AI-assisted historical documentary channel about the Indian subcontinent, with English as the primary language and Hindi adaptation/audio where practical.

The governing strategy is:

1. Do not build a SaaS-like production platform before publishing.
2. Build and validate a repeatable, human-directed documentary-production workflow with agent-first execution and reuse-first assets.
3. Use a short geological technical test and a separate representative historical mini-documentary to de-risk different production problems.
4. Measure active creator hours, render time, VRAM, storage, rework, and cash cost.
5. Treat two ~20-minute videos per month as a later aspiration, not a launch promise.
6. Automate only repeated, measured bottlenecks.
7. Treat audience positioning, packaging, and distribution as part of production from the start.
8. Do not force public upload order to follow historical chronology.

## 2. Channel scope and format

**Working channel name:** History of Indian Subcontinent

Long-term coverage can include geology and geography, Indus/Harappan civilization, ancient states and empires, Buddhism and Jainism, science and mathematics, regional kingdoms, Delhi Sultanate, Mughal period, Maratha and other powers, Indian Ocean trade, European companies and colonial rule, independence and Partition, and modern political/economic/scientific/cultural history.

The channel must not imply a single uninterrupted political or cultural identity across the subcontinent. Regional diversity, migrations, exchange, conflict, changing identities, and uncertainty should be explicit where relevant.

### Initial production format

- English primary narration.
- Hindi adaptation/audio as a second-language track when feature access and workflow make it practical.
- Initial documentary target: roughly 15–20 minutes, flexible by story.
- 1080p, 24 fps initially.
- Cinematic, modern animated-documentary style.
- AI narration may be used, subject to pronunciation and editorial review.
- Music, ambience, sound design, and final mix are part of the finished product.

The first three full documentaries are production experiments. Cadence is measured rather than promised in advance.

## 3. What the project is not

- Not an automated stream of generic AI images and narration.
- Not a compilation/repackaging channel.
- Not a channel that publishes claims merely because an LLM generated them.
- Not a software platform at launch.
- Not a rigidly chronological upload schedule.

## 4. Milestone 0 — audience and platform research

**Current state:** Audience research is complete; see [Milestone 0 closeout](../research/audience/MILESTONE-0-COMPLETE.md). East India Company is the provisional launch leader; Indus remains Prototype B. Audience-development priority is East India Company → Indus → Ramanujan → Chola → Vijayanagara, not a committed upload order. Reopen broad research only for a specific decision. The research specification below remains the baseline; remaining platform eligibility checks are separate.

The immediate business question is:

> What kind of history video gives a new channel the best chance of getting clicked, watched, and remembered while still matching the long-term channel identity?

### 4.1 Audience hypotheses

Working audiences include globally curious English-speaking viewers interested in history/geography/archaeology, South Asian and diaspora viewers seeking well-researched cinematic history, Hindi-speaking viewers, and students/general learners.

English episodes should be understandable to a global history audience, not only viewers already familiar with South Asian history.

### 4.2 Competitor and breakout scan

Review approximately 15–25 English/Hindi history or documentary channels and roughly 50–100 relevant videos. Capture:

- channel and title;
- topic/period;
- length and upload date;
- visible views and, where useful, views relative to channel size;
- title/curiosity structure;
- thumbnail pattern;
- first-minute hook;
- visual method;
- recurring audience questions/comments;
- breakout status relative to the creator's normal baseline.

Use YouTube search suggestions, Google Trends, Reddit/community discussion, and public analytics as supporting signals. Treat third-party estimates as approximate.

### 4.3 Candidate launch topics

At minimum compare:

- Indus/Harappan Civilization;
- Ashoka/Mauryan Empire;
- Aryabhata / early Indian mathematics and astronomy;
- Mughal period or a focused Mughal story;
- Partition of 1947;
- 1–2 additional candidates revealed by research;
- “Before India Existed” for comparison, but not as the assumed launch winner.

Test story angles, not only broad subjects.

### 4.4 Packaging test

For serious candidates draft:

- 3–5 titles;
- 2–3 thumbnail concepts;
- one-sentence viewer promise;
- first 30–60 second opening concept.

### 4.5 Separate score groups

Do not hide execution risk inside a single blended score.

**Audience Opportunity (1–5):**
- discoverability/interest;
- title/thumbnail potential;
- narrative strength;
- distinctiveness;
- breakout evidence;
- channel-identity fit.

**Production & Editorial Difficulty (1–5):**
- source strength/accessibility;
- Class A/B/C visual burden;
- asset availability;
- expected creator hours/cloud cost;
- sensitivity/reviewer burden;
- maps/borders/named-person risk.

### 4.6 Time-box

Target about 12 active creator hours for the first Milestone 0 pass, with one extension to roughly 18 hours only if additional research is still changing the conclusion materially.

The deliverable is a shortlist of 2–3 topics worth serious development, not a long locked production calendar.

## 5. Launch-topic decision currently open

“Before India Existed” is the default geological technical prototype and may later become a chronological prologue. It is **not committed as public Episode 1**.

The public launch topic and ordering remain unlocked despite completed Milestone 0 research; production validation and final development review remain necessary.

Production-fit hypotheses currently worth testing include:

- Indus as a strong Class B environment story with less dependence on named characters;
- Aryabhata/science as a potentially cheaper Class A-heavy explainer;
- Ashoka only after a viable people/action method is proven;
- focused Mughal stories rather than an overly broad empire overview;
- Partition later unless audience evidence strongly justifies the extra editorial/review burden.

These are hypotheses, not a locked sequence.

## 6. Creator labor and capacity model

Track active human time separately from passive render time.

At minimum log:

- audience/topic research;
- learning/tutorials/tool setup;
- historical/scientific research;
- source/claim verification;
- English scripting;
- Hindi adaptation/pronunciation review;
- storyboard/shot planning;
- asset search/licensing/kitbashing;
- maps/3D/historical assets;
- AI image/video generation;
- failed experiments/discarded generations;
- narration/audio correction;
- editing/sound design;
- title/thumbnail/metadata;
- upload/admin;
- QA/external review/rework.

The creator's realistic weekly available project hours remain **TBD**. Do not convert measured production hours into a public cadence until that weekly budget is known.

Do not promise two 20-minute episodes/month until at least 2–3 full production cycles have been measured.

Prototype decisions end in one of three states:

- **GO** — reuse the method;
- **ADJUST** — simplify/change tool/change ambition;
- **STOP/REPLACE METHOD** — cost or time is not justified by value.

## 7. Confirmed local hardware constraint

Current workstation:

- Windows 11 Home 64-bit;
- Intel Core i5-14400F;
- NVIDIA GeForce RTX 5060, ~8 GB VRAM;
- 32 GB system RAM;
- approximately 800 GB free disk at the time of planning.

Operational consequences:

- Stay on Windows initially.
- Blender runs natively.
- 8 GB VRAM is a hard scene-design constraint.
- Prefer Eevee for many shots and selective Cycles/OptiX for hero shots where value justifies cost.
- Render scene-by-scene rather than relying on huge monolithic scenes.
- Do not assume large local generative-video models are practical.
- Use cloud AI video selectively as an accent, not the foundation of every scene.

## 8. Production architecture — agent-first execution, lightweight workflow

Maximize use of existing AI agents and computer-use capabilities for repetitive and tool-heavy work, especially Prototype B. Use available desktop/disk access and small scripts to execute bounded tasks such as asset discovery and ledger preparation, file organization, imports, Blender scene setup, material adaptation, camera/render setup, exports, assembly, and technical checks. Keep inspectable outputs, checkpoints, and concise handoff notes so work can be reviewed and resumed.

The human remains responsible for historical/editorial approval, sensitive depictions, final scripts, publication, and any irreversible or consequential decisions, including purchases or commitments. Agents prepare evidence and reviewable outputs; they do not assume those approvals.

The earlier “manual-first” principle means proving a lightweight workflow before building infrastructure; it does not require the creator to perform repetitive desktop work personally. Agent-first execution does not authorize building multi-agent infrastructure.

Defer at launch:

- custom FastAPI orchestration;
- PostgreSQL;
- Redis queues;
- Docker-heavy production orchestration;
- large n8n workflow graphs;
- multi-agent frameworks.

Allowed early automation:

- folder/project scaffolding;
- repetitive Blender scene setup;
- render helpers;
- validation scripts;
- FFmpeg assembly helpers;
- small utilities that save proven repeated effort;
- small, targeted n8n workflows or similar infrastructure updates when they address a concrete production need, have a clear benefit over their setup/maintenance cost, and remain easy to inspect, stop, and recover. Pilot narrowly and measure the result; this openness is not approval for large orchestration systems.

Build infrastructure only when a stable workflow has created a measurable bottleneck.

## 9. Visual system

### Reuse-first production — Prototype B and future work

Follow this order: **search existing licensed/open-source assets → validate licensing and historical fit → adapt/kitbash → custom-build only for documented gaps**. Apply it to environments, objects, materials, maps/data, imagery, audio, and reusable production tools where relevant. Do not start a reconstruction from an empty scene before checking suitable existing work.

Downloadability is not proof of reuse rights, and a detailed model is not archaeological authority. Check the actual license and permitted uses, attribution/modification obligations, and the asset's period, geography, evidence, and speculative elements. Record unresolved rights or historical-fit questions before production use; do not treat unverified candidates as cleared assets. No particular internet asset is approved by this strategy.

Maintain a versioned asset ledger alongside prototype/episode work, with at least: asset identifier, source URL, creator, license (including version/terms and retained evidence), acquisition date, required attribution, modifications, and historical confidence with supporting references and reconstruction caveats. Track intended shot/use and clearance/review status so credits and human review can be checked against the final edit. Keep large source assets outside Git; commit the ledger and references.

Judge reuse by total acquisition, validation, cleanup, adaptation, rendering, and review cost. Measure actual human hours, agent/tool cost, rework, and cash spending; expected savings are a hypothesis, not a guaranteed percentage. Existing cash caps remain unchanged.

### Default technique and creative authority — approved v2.4

Use **hybrid 2.5D by default for cinematic environments and atmosphere**: layered imagery, depth maps, projection, parallax, cutouts, matte painting, photographic or illustrated reconstruction, and controlled camera moves. Reuse licensed archaeology photographs, maps, museum assets and sourced reference imagery. Use true 3D selectively when spatial interaction, demonstrable engineering, a changing perspective, an explanatory cutaway or an 'aha' movement provides a clear viewer advantage. Choose per shot by story value, verified sources, licensing, total effort and render cost within the 8 GB constraint, not by tool ideology. Blender and geometry remain available where justified.

Allow 2D/2.5D image/video generation and art direction where appropriate, within existing authorized tools and budgets. Record AI provenance, source references, license/terms and modifications. Mark generated/AI reconstructions as **interpretations, never archaeological evidence**; cinematic reference is not historical proof.

**Freedom in composition, strictness in claims.** Agents may rearrange or rebuild reversible compositions, try different methods and make ordinary aesthetic/technical choices without fresh permission. Preserve prior files and use new output versions. Propose 2–3 genuinely distinct alternatives and choose on image quality and explanatory value, rather than incrementally patching a weak scene. Never invent unsupported period-specific buildings, ornaments, costumes, inscriptions, or religious/political claims. Verify source authenticity and rights; distinguish evidence, interpretation and atmosphere. Put consequential uncertainties in the Human Review Queue.

### Mandatory production order — visual targets → pick composition → build scene

1. **VISUAL TARGETS:** Gather credible source-grounded references separately from cinematic art references. Prepare 2–3 distinct visual concepts/compositions using cheap images, contact sheets or storyboards. State the quality bar, focal story beat, historical uncertainty and rights/provenance notes. No procedural geometry build before the target image is approved.
2. **PICK COMPOSITION:** Compare single frames or cheap animatics side by side. Assess story focal point, depth, lighting, camera path, archaeological accuracy and effort. Recommend one winner in a single concise visual-direction review batch, with preview, alternatives, rationale and room for human comments. Obtain the creator's target/composition choice before scene construction; this is one meaningful visual gate, not approval for every experiment or ledger row.
3. **BUILD SCENE:** Choose 2.5D, true 3D or hybrid to implement only the selected concept. Reuse validated assets; build only necessary gaps. Batch previews, inspect actual images/encoded motion against the target, and progress to polish only when composition works. Render completion or geometry checks never establish visual acceptance.

### Efficient iteration and review

Use short autonomous internal loops; do not commit or update Notion for each tiny preview. Before a loop, record the target, acceptance criteria and time/cost allowance. Default maximum is **three cheap composition attempts per method, or the stated time/cost allowance, whichever comes first**. If the target still fails, **SWITCH METHOD** (for example procedural street → layered matte/projection), document the failure and compare genuinely different alternatives. Do not reset the retry count by renaming a patch or continue perpetual ADJUST. A revised target requiring a creator choice returns as one consolidated batch; low-risk method exploration within existing boundaries is autonomous.

Freeze/reuse successful components. Checkpoint at real milestones: selected target, accepted scene preview, rough cut and closeout. Record active human time separately from agent effort, build/render/encoding time, cash cost and rework; mark unmeasured values unknown, not zero.

Batch important human choices infrequently through [Human Review Workflow](../docs/HUMAN-REVIEW-WORKFLOW.md). Use individual claim/asset IDs as separate queue rows only for a concrete material risk requiring its own decision; retain all IDs and evidence in ledgers and batch references. No fresh permission for routine reversible rendering, camera, lighting, kitbashing or non-factual composition changes. Read both Human Comments and page discussions before resuming. Final historical/editorial script review, sensitive foreground interpretations, publication, purchases/subscriptions and irreversible actions retain explicit human authority. This approved strategy itself needs no new approval gate.

### Prototype B evidence and transition

S02 v4–v7 shows that repeated procedural patching underperformed the intended visual quality despite technical passes; see the [v5 comparison](../episodes/prototypes/prototype-b-indus/CP025-VISUAL-BLOCKOUT-V5-2026-11-01.md), [v6 report](../episodes/prototypes/prototype-b-indus/CP025-V6-REPORT-2026-11-07.md) and [v7 report](../episodes/prototypes/prototype-b-indus/CP025-V7-REPORT-2026-11-07.md). This supports a workflow/method change, not an unsupported conclusion about model capability. S02 street is a strong 2.5D candidate: prepare targets and alternatives, not another default v8 geometry patch.

S04 drainage reveal demonstrates value-added true 3D: retain its useful cutaway and covered opening, with the documented sump-edge seam still unresolved. It does not validate hydraulic performance, historical cover movement, unbriefed comprehension or final pacing. Freeze/reuse good work and preserve prior outputs. Existing claim/shot/specification approvals and holds remain unchanged; strategy approval is not final visual acceptance.

### Class A — maps, geology, explanatory graphics

Preferred tools:
- GPlates/pyGPlates for geological reconstruction;
- Blender for globes/maps/3D visualizations;
- motion graphics and simple diagrams where clearer than full 3D.

AI must not invent plate geometry, historical borders, map labels, or dates.

### Class B — historical environments

Default to hybrid 2.5D under the mandatory workflow above. Selective geometry is a tool, not the starting assumption. Within the chosen composition:

- verify asset availability before assuming suitable South Asian packs exist;
- adapt validated reusable assets into modular low-detail reconstruction; custom-build only missing or unsuitable elements;
- kitbashing where historically appropriate;
- simple geometry;
- strong atmosphere, fog, lighting, depth, and controlled camera angles;
- matte/illustrative backgrounds where useful;
- selective hero assets rather than complete photoreal cities.

If suitable packs do not exist, explore licensed imagery, illustrated reconstruction, matte painting and layered projection before custom geometry. Street and establishing shots do not inherently require a complete Blender city.

### Class C — humans and action

Avoid defaulting to complex character animation in early episodes.

Use, where appropriate:

- silhouettes;
- distant crowds;
- partial/obscured figures;
- paintings/miniatures/illustrations with careful camera motion;
- licensed archival imagery;
- selective short AI cinematic inserts;
- occasional hero sequences only where the story justifies them.

## 10. Prototype plan

### Prototype A — technical smoke test

20–30 seconds: GPlates → Blender globe → plate animation → local GPU render.

Validate:

- geological data path;
- coordinate conversion;
- scene reproducibility;
- acceptable 1080p output;
- VRAM stability (rough working target: stay below the point where the 8 GB card becomes unstable, approximately <7.5 GB where practical);
- unattended rendering;
- recovery from interruption.

Working cash cap: about $25–50.

If it fails, simplify geometry/materials or use more Eevee before considering hardware upgrades.

### Prototype B — representative production test

Approximately 90 seconds to 3 minutes of an Indus / Harappan micro-story, consistent with the current Prototype B recommendation. Start with source/asset licensing and historical-fit checks, then follow VISUAL TARGETS → PICK COMPOSITION → BUILD SCENE; do not begin geometry before target approval. Use agent-first execution under section 8, with human editorial checkpoints.

Must test a meaningful combination of:

- map/explanatory graphics;
- historical environment;
- at least one viable people/human visual method;
- narration;
- music/sound;
- English and Hindi timing considerations;
- selective AI media if useful;
- editorial/research workflow.

Working cash cap: about $100–150.

Deliver a populated asset ledger, a reuse/adapt/custom-build rationale for the chosen shots, reviewable scene/render outputs, and a measured time/cost/rework comparison. Record human approvals for historical claims, sensitive visuals, and the final script; publication remains a separate human decision.

GO only if the result is plausibly publishable, repeatable, historically defensible, and within a sustainable time/cost method.

## 11. Research and evidence standards

AI is a research assistant, not an authority.

For every consequential historical/scientific claim:

- preserve a source ledger;
- distinguish primary evidence, high-quality scholarship, reputable secondary references, and weaker popular summaries;
- inspect original/credible sources rather than trusting generated citations;
- mark uncertainty and competing interpretations explicitly;
- use specialist review for unusually sensitive or complex claims when practical.

Do not fabricate certainty around disputed questions.

## 12. Named historical figures and quotations

For identifiable historical figures:

- never invent quotations;
- distinguish source-backed quotations from paraphrase;
- do not clone or synthesize a voice in a way that implies authentic archival speech when it is not;
- label/disclose realistic reconstruction where current platform rules require it;
- apply extra editorial review to religiously/politically sensitive depictions and living-memory events.

## 13. Maps and disputed borders

Maps must be dated and contextualized.

- Distinguish historical political boundaries from modern state boundaries.
- Do not present uncertain/disputed lines as uncontested facts.
- State the mapping convention when the choice could materially mislead viewers.
- For episodes involving modern disputed boundaries, perform a current platform/legal/editorial check immediately before publication rather than relying on old assumptions.

## 14. English/Hindi workflow

Write/adapt both languages before picture lock when possible.

Because alternate-language tracks share one visual timeline:

- design the edit around the longer natural spoken version where practical;
- adjust holds, B-roll, and timing manually rather than trying to build a fully automatic sync engine;
- maintain a pronunciation/glossary sheet;
- use fluent Hindi review before publishing Hindi audio.

Check YouTube Advanced Features and multi-language audio eligibility during Milestone 0. If unavailable:

1. publish English first;
2. retain Hindi script, glossary, and timing notes;
3. avoid sinking expensive final Hindi dubbing indefinitely;
4. recheck eligibility after initial publication and again during the first-three-episode review before deciding on a separate Hindi-channel strategy.

## 15. YouTube originality / AI policy guardrails

Before publishing, re-check current official YouTube rules because policy and feature details can change.

Working principles:

- AI assistance itself is not the goal or the differentiator.
- Avoid generic, repetitive, easily mass-produced template output.
- Reuse production systems and assets, but not interchangeable substance.
- Each documentary needs its own evidence, narrative promise, editorial reasoning, and meaningful visual purpose.
- Review realistic altered/synthetic content for disclosure requirements.
- Be aware YouTube may apply AI-related labels independently, including from metadata or detection systems.

Official references recorded in v2.2 for re-check before launch:

- https://support.google.com/youtube/answer/1311392
- https://support.google.com/youtube/answer/13338784
- https://support.google.com/youtube/answer/14328491
- https://support.google.com/youtube/thread/424874071/updates-to-ai-content-disclosure-and-labels

## 16. Budget and business measurement

Working monthly cash budget: approximately **$300–500**.

Do not build a speculative detailed revenue forecast before the channel has real performance data.

Track after publication:

- active creator hours per finished minute;
- cash cost per finished minute;
- total episode cost;
- render/storage load;
- views at 7/30/90 days;
- CTR;
- average view duration / percentage viewed;
- watch time;
- subscriber gain;
- returning viewers where available;
- English vs Hindi consumption if available.

Build a more serious revenue/runway model after several published videos (roughly 5–10) provide real data.

## 17. Current risk priorities

Highest practical risks:

1. Solo-creator time overload.
2. Class B/C visuals becoming too expensive or labor intensive.
3. Weak audience positioning despite strong production.
4. 8 GB VRAM constraints.
5. Generic/template-like output harming viewer trust or monetization.
6. Historical misinformation or disputed interpretation.
7. Named-person reconstruction and misleading synthetic media.
8. Map/border sensitivity.
9. Hindi adaptation/timing drift.
10. Copyright/licensing problems.
11. Storage/data-loss problems.
12. Provider/software changes.

Mitigation is primarily measurement, selective scope, evidence discipline, modular production, and human approval—not more software infrastructure.

## 18. Strategy governance

### Canonical source

This Git repository is the canonical strategy source. `strategy/STRATEGY.md` is the current approved plan.

Use ordinary Git commits for small refinements. Use named strategy versions only when the strategic direction materially changes.

### Decision log

Record consequential decisions in `strategy/DECISIONS.md` with:

- date;
- status;
- decision;
- rationale;
- trigger/evidence;
- revisit condition.

### Change log

`strategy/CHANGELOG.md` summarizes material differences between approved versions.

### Notion mirror

Notion is the project-management layer for tasks, topic pipeline, audience research, decisions, and time/cost tracking. It is not an independently edited second strategy source.

## 19. Immediate sequence

1. Use completed Milestone 0 audience research; close remaining platform eligibility checks and reopen research only for specific decisions.
2. Run Prototype A: 20–30 second GPlates/Blender “Before India Existed” smoke test.
3. Produce Prototype B: 90-second to 3-minute historical mini-documentary based on one of the stronger launch candidates.
4. Measure actual time, cost, visual difficulty, and rework.
5. Choose and produce the first full public documentary.
6. Review the first 2–3 complete production cycles before committing to cadence.
7. Automate only the bottlenecks proven by those cycles.

## 20. Final operating principles

1. Publish documentaries, not infrastructure.
2. Research before scripting; verify sources, do not trust generated citations.
3. Let scientific and historical evidence constrain the visuals.
4. Use the local GPU for predictable rendering; cloud AI selectively.
5. Prove one lightweight workflow with agent-first execution before building orchestration infrastructure.
6. Measure human hours, cash cost, render time, quality, and audience response.
7. Design English/Hindi timing before picture lock.
8. Maintain unique stories and meaningful educational value across episodes.
9. Keep human approval for historical/editorial judgments, final scripts, sensitive visuals, publication, and irreversible or consequential decisions.
10. Scale cadence only when measured capacity and audience response justify it.
