# Project Decision Log

## 2026-12-06 — Close the History of Indian Subcontinent channel plan

The Executive Producer closed the channel plan on 6 December 2026. Channel development, the East India Company opening, pilot production and launch planning end with this decision. The 1756 Fort William map is retained as the one improvement the creator identified in the final cut. Existing films, artwork, source records and reviews remain archived.

### Creator’s closing remarks

The creator concluded that they could not produce the channel efficiently with the AI workflow. The animation fell below the quality they wanted. Maps were the exception. The pictures repeatedly lost the thread of the story. In the last opening, the porter tugged a rope and the next interior shot showed the bale already on the counter. The audience never saw him carry it through the gate or the clerk receive it. Each incremental fix took too long for the improvement it delivered.

The creator had made Blender, Gemini, Google Flow and other Google AI capabilities available. They considered Flow a more reliable way to generate visual references. MAIN failed to make effective use of those options for the opening. It kept revising weak shots, gave its own results too little critical scrutiny and relied on the creator to identify problems and suggest alternatives. MAIN also kept creating agents for individual tasks instead of using the existing agents with persistent learning enabled. The creator expected those agents to carry earlier corrections into the next attempt.

[Final opening](../episodes/east-india-company/OPENING-RIVER-PAINTED-v1.mp4) · [Fort William map](../production/generated/eic-painted-motion-retest-v1/gate/fort-william-river-plan-v1.mp4)

## 2026-12-06 — Give artists freedom to reconstruct everyday life

Approved by the Executive Producer for channel-wide use. Exact historical illustrations and evidence for individual clothing, props or staging had become obstacles to completing appealing scenes. The artist may invent plausible details directly, including ordinary human action in video. Source the historical event, relationship or identifying feature the viewer is being asked to understand. A single scene-level reconstruction description is sufficient for ordinary design. Apply this direction to existing shot briefs and QA criteria. Revisit after the first Bengal animatic if viewers confuse illustrative staging with a documented event. [Channel art direction](STRATEGY.md#channel-art-direction-and-illustrated-reconstruction)

## 2026-12-06 — Stop 3D motion creation and retire Blender laboratory

**Status:** Approved direct instruction by Executive Producer; effective immediately.

**Decision:** Cancel the unexecuted B01–B06 3D/Blender competency laboratory, its early B04 motion/reviewer gate, planned 6–8-second marching scene, fresh-executor variation tied to the lab, and both desktop and cloud lab setup/preflight routes. Do not undertake further moving-3D character, object or environment creation, rigging, deformation, clothing, mocap or motion-competency experiments. Their proposed time/token limits and single future go are moot. No new generation, GPU benchmarking, paid service or purchase for these activities.

**Keep:** Original files, failed examples, reports and lessons as historical evidence; no deletions. History production remains 2D-first: verified archival assets, AI-supported 2D imagery/clips, 2D human motion as appropriate, layered 2.5D, animated 2D maps/diagrams, sound, editing and independent QA. Existing stationary 3D backgrounds or explanatory references may be reused *only when warranted by a concrete shot*, without launching another 3D research programme. The prior proposed moving 3D geological globe is retired; GPlates information may drive 2D animations.

**Business/agent implications:** Preserve media channels, digital products and specialized software as opportunity tracks. Remove Blender *motion* templates from active product prioritization. Keep Film/Creative, independent QA, Product and Market Research, and proposed Technical Director, whose technical scope is redirected to 2D maps/diagrams, compositing, reproducible pipelines, delivery and useful automation. V0.6 persistent learning and V0.7 specialist-coordination evaluation remain future goals, applied to 2D or software/spreadsheet work rather than Blender rigging. Old lab plans are archived and superseded, not executable instructions.

**Next decision:** Select one bounded 2D documentary-production candidate and one separately scoped market-research opportunity based on evidence and cost, retaining the existing creator approval, rights, historical and spend gates. No new production release is inferred from this cancellation. See [remaining studio roadmap](POST-3D-ROADMAP-2026-12-06.md).

---


## 2026-12-01 — Preserve studio business options, proposed roles and evidence of learning

**Status:** Creator-reaffirmed planning direction and continuity requirement. Role charters and learning acceptance are prepared; business launches and laboratory execution are not released by this record.

**Direction:** Preserve exploration of media, digital products/reusable assets and specialized software beyond the history channel. Retain the proposed Technical Director separate from creative direction and a Product/Market Research function. Make knowledge, diagnosis, execution and transferable competency explicit in the laboratory handoff, with executable packages and independent tests.

**Trigger:** The creator supplied screenshots of the earlier proposals and asked whether the business, new agents and persistent learning had been forgotten. Audit found existing lesson/restart mechanisms and V0.6/V0.7 proposals, but no unified business brief or distinct new-role charters. The [business expansion brief](BUSINESS-EXPANSION.md), [role index](../director/roles/README.md) and [capability evidence](../director/CAPABILITY-EVIDENCE.md) now preserve them.

**Scope and authority:** History strategy v2.7 remains unchanged. The Blender lab is separate R&D and remains preparation only, with its complete matching-scene requirement, proposed caps and single future release. Specialist functions need not be permanent agents. No outreach, customer commitments, product launch, purchase, heavy framework, model training or new capability validation occurred.

**Revisit:** Select and validate a bounded product opportunity using actual capability, rights, buyer and delivery-cost evidence. Assign technical functions in the lab readiness report. Change capability/milestone status only when the relevant independent evidence exists.

## 2026-11-30 — Handedness and standing hand posture for staged characters

The Executive Producer directs that all staged characters are right-handed. The giver passes the object with the anatomical right hand and the receiver takes it with the anatomical right hand. At relaxed standing rest both palms face inward toward their own thighs or hips. The Film Director stages these poses and Independent QA verifies them in the picture, including forearm roll and wrist alignment through pickup and return. This is a casting and performance convention. Historical claims about a real person's handedness require their own evidence.

Use this file for consequential decisions that future revisions or AI reviewers should not silently reverse without understanding the original rationale.

## 2026-10-31 — GitHub is the canonical strategy source

**Status:** Approved  
**Category:** Governance

**Decision:** Keep the current approved strategy in `strategy/STRATEGY.md`. Use Git commit history for line-by-line revision history and `CHANGELOG.md` for material version summaries. Notion remains the operational dashboard rather than a second independently edited strategy source.

**Rationale:** Git provides precise history, diffs, rollback, and durable Markdown ownership. Notion is better suited to tasks, research databases, episode status, and time/cost tracking.

**Revisit when:** A future workflow requires another canonical system with demonstrably better version-control guarantees.

---

## 2026-10-31 — Keep production manual-first; defer heavy automation

**v2.3 clarification:** The infrastructure deferral below remains approved. “Manual-first” now means a lightweight, human-directed workflow with agent-first execution, not a requirement for the creator to perform repetitive tool work personally.

**Status:** Approved  
**Category:** Strategy

**Decision:** Do not build FastAPI services, PostgreSQL, Redis queues, Docker-heavy orchestration, multi-agent infrastructure, or a large n8n system before the documentary workflow is proven.

**Rationale:** Solo-creator time and editorial quality are the likely constraints. Infrastructure should solve measured repeated pain, not anticipated pain.

**Revisit when:** Multiple production cycles reveal a stable bottleneck whose automation benefit clearly exceeds maintenance cost.

---

## 2026-10-31 — “Before India Existed” is not committed public Episode 1

**Status:** Approved  
**Category:** Audience / Production

**Decision:** Use the geology story as Prototype A and potentially as a later chronological prologue. Do not make it public Episode 1 solely because it comes first chronologically.

**Rationale:** It is an excellent GPlates/Blender technical test but may have weaker launch potential than historically focused subjects.

**Revisit when:** Milestone 0 audience research shows unusually strong demand/packaging potential for the geology topic.

---

## 2026-10-31 — Public launch order remains undecided until audience research

**Status:** Approved  
**Category:** Audience

**Decision:** Do not lock an episode sequence such as Indus → science/math → Ashoka → Mughal until Milestone 0 is complete.

**Rationale:** Production-fit opinions are useful but are not audience-demand evidence. Launch order should combine audience opportunity with production/editorial difficulty.

**Revisit when:** Milestone 0 produces a defensible shortlist and packaging evidence.

---

## 2026-10-31 — Score audience opportunity separately from production difficulty

**Status:** Approved  
**Category:** Audience / Production

**Decision:** Evaluate launch candidates on two independent score groups rather than a single blended number.

**Rationale:** A high-demand topic such as Partition can otherwise obscure its much larger sensitivity, research, people/action, map, and review burden.

**Revisit when:** Real published-channel data supports a better topic-selection model.

---

## 2026-10-31 — No hard concept-level stop threshold yet

**Status:** Approved for v2.2  
**Category:** Business

**Decision:** Do not define a crude rule such as “stop the channel if the first three videos do not reach X views.”

**Rationale:** Early distribution for a new YouTube channel is noisy. A future business review should use CTR, retention, returning viewers, subscriber conversion, production hours/cost, and performance trend rather than one absolute view threshold.

**Revisit when:** Several public videos provide enough actual channel data to set useful decision thresholds.

---

## 2026-10-31 — Reuse-first production for Prototype B and future work

**Status:** Approved for v2.3  
**Category:** Production

**Decision:** Search existing licensed/open-source assets first; validate actual reuse rights and historical fit; adapt/kitbash second; custom-build only for documented gaps. Maintain a versioned asset ledger containing source, creator, license, acquisition date, attribution, modifications, and historical confidence with supporting evidence. No specific asset is cleared by this decision.

**Rationale:** Reusing suitable work can reduce modeling effort and creator learning time while preserving original storytelling. Licensing, archaeological validation, cleanup, and integration remain real work and costs.

**Trigger/evidence:** Creator-approved refinement following Prototype B planning; savings remain to be measured rather than assumed.

**Revisit when:** Prototype measurements show adaptation costs exceed custom work or rights/historical fit prevent useful reuse.

---

## 2026-10-31 — Agent-first execution with human decision authority

**Status:** Approved for v2.3  
**Category:** Strategy / Production

**Decision:** Maximize existing AI agents and computer-use for repetitive and tool-heavy execution, particularly Prototype B. Humans retain historical/editorial approval, sensitive-depiction decisions, final scripts, publication, and irreversible or consequential decisions. Use bounded tasks, checkpoints, reviewable outputs, and lightweight scripts; do not build heavy orchestration frameworks, a custom backend, large n8n workflows, or multi-agent infrastructure until the workflow is proven.

**Rationale:** Reduce the creator's learning and execution burden without transferring editorial accountability or reintroducing the infrastructure-heavy v1 approach.

**Trigger/evidence:** Creator-approved refinement and availability of computer/disk/desktop access; agent effectiveness and supervision costs must be measured.

**Revisit when:** Measured supervision/rework outweighs time saved, or repeated proven workflow bottlenecks justify narrowly scoped automation.

**Infrastructure clarification:** The creator is open to small n8n workflows and similar targeted infrastructure updates for concrete production needs. Keep pilots narrow, reviewable, and reversible; measure setup, maintenance, and supervision cost against benefit. The deferral of large systems remains in force.

---

## 2026-11-07 — Hybrid 2.5D default, targets before scenes, creative autonomy and batched review

**Status:** Approved for v2.4 by the creator's explicit strategic directive; no new approval gate.

**Category:** Strategy / Production / Governance

**Decision:** Default cinematic environments/atmosphere to hybrid 2.5D; use true 3D for demonstrable spatial/explanatory advantage and aha movement. Mandate VISUAL TARGETS → PICK COMPOSITION → BUILD SCENE: source-grounded and cinematic references kept distinct, 2–3 alternatives, one consolidated target/composition review, then implement only the selected concept. Permit reversible creative rebuilds and technical choices autonomously; enforce source authenticity, rights, evidence/interpretation/atmosphere distinctions and AI provenance.

**Approval change:** Supersede the 2026-11-01 blanket separate-row requirement with risk-based batching. Preserve underlying IDs, creator comments and existing queue statuses; separate items only for material risks requiring independent decisions. Retain historical/editorial final-script review, sensitive foreground interpretation, publication, purchases/subscriptions and irreversible-action approval. Read both comment surfaces before resuming.

**Efficiency rule:** Cheap side-by-side exploration first; at most three attempts per method or the recorded time/cost allowance, whichever comes first, then SWITCH METHOD if failing. No endless ADJUST or relabeled retry reset. Reuse good work and checkpoint meaningful milestones with measured human/agent/render/cash/rework cost.

**Rationale / trigger:** Creator requested 2.5D with selective 3D, visual targets before composition before building, more creative autonomy without hallucination, and fewer interruptions. Prototype B S02 v4–v7 repeatedly passed technical checks without meeting composition quality; S04's drainage cutaway demonstrates a useful true-3D exception. Reports support changing method, not attributing failure to a particular model.

**Operational effect:** S02 next stage is visual-target exploration, likely 2.5D; do not launch another default v8 patch. Preserve S04 reveal and its unresolved seam/caveats. Existing approvals/holds and shot IDs are unchanged. Preserve reuse-first, agent-first, evidence-led rigor, independent Episode 1 selection, Windows/RTX 5060 8 GB, existing budget caps and measured cadence. Reconcile completed Milestone 0 research without locking its provisional leader as Episode 1.

**Revisit when:** Measured shot quality, comprehension and total production cost demonstrate that a different technique better serves a shot; changing the project-wide default again requires explicit creator direction.

---

## 2026-11-07 — Project-wide AI-generated video + Blender mixed-media production

**Status:** Approved for v2.5 by explicit creator direction. This refines/supersedes the v2.4 *2.5D default* and *AI as selective supporting media*, but retains target-first composition, risk-based review, historical constraints and the 2.5D option.

**Category:** Strategy / Production / Creative Workflow

**Decision:** Produce documentary footage shot by shot using whichever mix of (a) AI-generated stills and AI video, (b) Blender-built 3D/animation/data visualizations, (c) 2.5D layered parallax/projection, (d) cleared source imagery, and (e) combined AI + Blender compositing most efficiently achieves high cinematic quality and defensible historical content. **AI video and Blender are both full-fledged sources of finished footage**, not merely accents; either can lead a sequence. Avoid fixed production ratios and make the method decision *after* visual targets and composition selection.

**Rationale:** Creator confirmed project-wide acceptance of AI-composed motion combined with Blender-composed material to accelerate production. Earlier v4–v7 procedural S02 Blender revisions consumed many agent passes for limited visual gain, while illustrated visual targets became substantially stronger quickly. This supports testing generated-moving-footage workflows, not assuming generated motion will automatically succeed. Blender still adds controlled and repeatable value for scientifically bounded geometry, maps, and spatial aha reveals such as Prototype B S04.

**Operating safeguards:** Evidence-led visual specifications; AI images/clips treated as interpretations rather than evidence; inspect motion for hallucinated action, historical features, temporal inconsistency and compositing defects; log provider/model/prompt/input provenance, rights and disclosures. Verify historical claims, source licensing, and platform rules; preserve creator authority over consequential interpretations, final scripts, purchases and publication. Batch visual reviews, give agents reversible creative autonomy, keep local GPU/cash limits, and record discarded generations, rework and total cost rather than only Blender render duration.

**Prototype implication:** S02 can be implemented as generated video, 2.5D animation, a Blender + generated composite, or another winning method after selecting the target. S04 can retain existing genuine 3D explanatory movement, potentially composited into AI-generated backgrounds. Neither shot locks the channel-wide medium. The existing S02-VT-01 decision, source IDs and approvals remain valid and are not automatically approved by this strategy change.

**Revisit when:** Comparable shot tests establish whether AI-native motion, mixed compositing or Blender-built footage meets visual/historical quality at a better *measured total cost per accepted second*. Do not require new strategy permission for ordinary shot-method choice.

---

## 2026-11-29 — Creator-operated Google Flow generation

**Status:** Creator-directed operational refinement under v2.5.

**Decision:** Codex prepares paste-ready Google Flow prompts with reference files, settings, limits and exact save paths. The creator runs generation and hands back the original downloaded clips. Codex reviews the local media, requesting sampled frames only as needed for diagnosis. Use the [Flow handoff guide](../docs/GOOGLE-FLOW-HANDOFF.md).

**Rationale:** Reduce Codex browser observations and repeated status checks while keeping Flow in the shot production workflow. Track creator time and agent effort alongside credits, attempts and rework to measure the tradeoff. Existing shot approvals, budgets, provenance, full-clip inspection and independent QA apply.

## 2026-11-29 — Splat backgrounds for staged scenes and a reusable movement library

**Approved by the Executive Producer for v2.6.** Across episodes, use Gaussian-splat backgrounds whenever staging a scene. Plan holds of roughly 10–60 seconds and intercut real historical stills or footage with verified rights and written credit. Prioritize reusable movements for humans, animals, vehicles and objects. Three appearances per minute across 15 minutes gives a high-side example of 45 appearances. Account separately for unique sets.

The creator identified movement as the expected largest investment. Bengal V3 established native splat staging at one angle. V4 preserved more background detail with a fixed Flow plate. The V6 whole-cut review exposed hand contact and performance problems. The v2.6 scene rule takes precedence over v2.5’s open choice of background method for staged reconstructions. Revisit implementation with measured first-use and reuse costs, supported camera paths and independent viewing. Production releases remain stage-specific. [Evidence and options](../docs/SPLAT-SETS-AND-MOVEMENT-LIBRARY.md)

## 2026-11-30 — 2D image storytelling for the history channel

**Approved by the Executive Producer for v2.7.** Retire animated 3D action scenes and the animated 3D human plan from history production. Use 2D image storytelling with animated maps and diagrams as the baseline. Use 2D human movement and stationary 3D backgrounds selectively. Entire passages may be 2D. Choose the optional treatments shot by shot.

**Approval evidence.** The Executive Producer wrote “retire 3D human plan, we will go with 2D image storytelling with map and diagram approach” in the final trial discussion. Human Comments was blank when MAIN checked both surfaces. The creator’s chat direction explicitly allowed 3D backgrounds and 2D human movement. The last march-and-payment cut remains internal method evidence. It demonstrated limited technical improvements and unresolved visual performance and garment problems. [Producer discussion](https://app.notion.com/p/429f02246770814ab892eca804531882?d=429f0224677080e1beb8001c12e82010) · [Final trial and limits](../research/river-path-sharp-20261130-v1/final-march-coin-20261130-v1/STAGE-CHECKPOINT.md)

**Scope.** This decision governs the history channel only. The Executive Producer separately expressed intent to make Excel workflow, creator-map and business-casefile videos. Their grouping, branding, first pilot and public launch remain undecided. Any new production release or future change to the history visual boundary requires the applicable creator decision.
