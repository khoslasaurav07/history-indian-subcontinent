# AGENTS.md

## Current Executive Producer directive — no 3D animation or 3D motion lab (2026-12-06)

The creator explicitly cancels 3D-motion creation and the separate B01–B06 Blender competency lab, marching-scene project and their desktop/cloud preflights. **Do not start or resume** 3D character/object/environment motion, rigging/cloth/gait experiments, full 3D scene animation, the laboratory's transfer tests, or GPU/cloud benchmarking specifically for these tasks. Historical plans and proposed caps are archived, not runnable assignments. Preserve all prior evidence/files without deletion. This overrides older lab prompts and next-owner instructions in STATE/HANDOFF.

Continue the approved **2D-first history workflow**: source-grounded stills, 2D/2.5D motion, AI-generated illustrative clips where permitted, animated 2D maps and diagrams, editing, sound and independent QA. Existing stationary 3D backgrounds or spatial reference views remain *optional* only when an actual shot needs them; they do not justify a new 3D development/testing programme. GPlates source geometry may inform **2D** scientific map animation; the previously proposed moving 3D globe is not an active prototype deliverable. Preserve the separate media, digital-product, software, proposed Technical/Product functions and V0.6/V0.7 persistent-learning/coordination goals, now tested on non-3D tasks. [Current decision](strategy/DECISIONS.md#2026-12-06--stop-3d-motion-creation-and-retire-blender-laboratory) · [Remaining studio work](strategy/POST-3D-ROADMAP-2026-12-06.md).


## Current operating policy — delegated production loop (DIR-D019, 2026-11-27)

Creator directs MAIN involvement only for executive decisions or stage-end clearance, not every Film Director/QA handoff. Reporting hierarchy remains Executive Producer → MAIN → Film Director and QA Head; Independent QA Supervisor retains independent oversight and reports QA engineering/escalations to QA Head. **Routine candidate loop is Film Director ↔ Independent QA Supervisor directly**: Supervisor independently inspects content and issues scoped PASS/ADJUST/STOP; Film Director may correct and proceed to the next preauthorized step on scoped clearance or explicit creator waiver, within cumulative stage limits. Record all findings, waivers, evidence and handoffs in shared records; no self-certification. QA Head owns QA standards/tooling and handles genuine detector/tool issues, disputed or material QA risks and stage-level review when necessary, not mandatory serial signoff on each asset. MAIN receives a consolidated completed stage package or a material executive escalation (scope/budget/rights/historical/approval conflict, exhausted cap, unresolved material risk, genuine blocker). Ordinary plans, previews, fixes, audio/shot/assembly intermediate checkpoints do not require MAIN approval or creator chat relay when inside an authorized stage. Creator-reserved approvals still apply through existing Notion queue; verify both Human Comments and discussions, batch reviews, do not invent approvals. Do not bypass mandatory evidence, rights, historical accuracy, spend, final lock/publication or file-safety gates. Stage authority may authorize sequential dependent tasks and one bounded revision without additional MAIN releases; agents stop at stage boundary or executive escalation. No agent-launch capability inferred; local executing roles verify sync and permissions. This current policy supersedes conflicting DIR-D013 serial routing wording; preserve historical records and earlier evidence. MAIN checkpoint summaries remain concise with task/owner/status/next recipient/blockers.


## Delegation and model defaults

- Handle simple checks directly in the current chat, including Git status and sync checks, Notion lookups, and routine handoff updates. Batch related checks and reuse verified results.
- Delegate substantial production jobs and keep candidate review with an independent QA reviewer. Give each delegate a distinct assignment and only the context it needs.
- When delegating routine work, explicitly select a lighter model and low reasoning effort where available. Reserve a more capable model or higher reasoning effort for assignments whose complexity or consequences warrant it.
- On the production workstation, use [the local text runner](production/scripts/director/invoke-local-text-v1.ps1) first for routine code drafts and small refactors. Write short prompts, handoffs and status updates directly when the wording or verified facts are already in context. Use local drafting for writing when a brief instruction delegates substantial work, such as distilling lengthy notes or applying the same edit across many items. Consider briefing and review time when deciding. Review the result, run the relevant checks and use a hosted model for unresolved or consequential work. Send the hosted reviewer the relevant diff or evidence excerpt and test result. Keep historical claims tied to sources and retain independent QA and creator approvals. Other agents should check that their own environment can reach the local runner before relying on it.
- Use **Qwen3-8B** for that drafting role. For code, supply an example and a failure case, inspect the diff, and test normal and edge inputs before adoption. Give complex debugging, new workflow wiring and failed drafts that need substantial rework to the lead coding agent. For ComfyUI, Qwen may fill fields in [a validated settings template](research/qwen-comfy-reliability-v1/run_checked_patch.py). Send an already precise image brief directly to the existing graph.
- Use **ComfyUI with Juggernaut XL** selectively for internal look studies, background candidates and composition exploration after checking reusable assets. Use drawn or layered 2D for shots whose meaning depends on finger contact, an exact object count or a precisely timed transfer. Keep source-grounded maps, labels and historical details under direct editorial control. Defer Qwen-Image adoption until there is a specific image-generation gap worth testing. [Workstation pilot results](research/qwen-comfy-reliability-v1/RESULTS.md)
- At a handoff, the owner checks Git and the applicable Notion evidence first. Qwen may draft the short update from those verified facts. The owner checks IDs, owners, holds, attempts and QA wording before writing to GitHub or Notion. Start ComfyUI only for an authorized visual task. Link the candidate and its independent disposition in the same handoff. [Local handoff procedure](production/scripts/director/LOCAL-TEXT-V1.md#drafting-a-handoff)

## Purpose

This repository is the canonical project source for the **History of Indian Subcontinent** AI-assisted documentary channel.

Any AI assistant working on this repository should orient itself from the repository before making project-level recommendations or changes.

## Mandatory filesystem and deletion boundaries — all agent workflows

- The only authorized local project working root is `D:\history-indian-subcontinent`. These rules apply to every agent, delegated agent, script, computer-use action, and automation flow, including n8n.
- Do not access unrelated files or create, modify, move, rename, or otherwise operate on files/folders outside this repository. Keep project outputs, scratch work, extraction, caches, and tool environments inside the repository. If an operation requires another location or system-wide changes, stop and obtain the creator's explicit permission first.
- The sole standing exception is the user's Downloads folder: agents may download files required for this project there and read/copy those specific downloads into the repository. Verify the actual Downloads location; do not assume an arbitrary external folder is allowed. This exception does not permit changing unrelated downloads, installing software outside the repository, or deleting downloaded files.
- **Never remove or delete any file without the creator's explicit permission**, including files inside the repository or Downloads, generated outputs, temporary files, caches, backups, and files created by the agent itself. Permission must cover the specific files or clearly defined set being removed; general task approval is not deletion approval.
- Deletion includes recycle-bin operations, cleanup commands, destructive Git operations, mirror/sync jobs that remove files, and tools/scripts that delete files as a side effect. Do not use overwrite, truncation, or replacement as a workaround to discard existing files without permission. Preserve originals and use new versioned filenames when replacement would destroy existing work.
- Resolve and check absolute paths before file operations, including junction/symlink targets. Do not escape the allowed root through relative paths, links, subprocesses, or delegated tools. Configure workflows to avoid automatic cleanup; if a tool cannot honor these boundaries, stop and ask before using it.
- These are behavioral instructions, not an OS-level security boundary. Existing platform permissions still apply; do not bypass them.

## Start-of-session protocol

- For AI Film Director work, use G02 progressive retrieval: read this file (reuse unchanged loaded version), `director/CONTEXT.md`, `director/STATE.md` and only the active assignment. Check live Git/Notion, current relevant approvals and both comment surfaces; use `director/SESSION-PROTOCOL.md` and `director/TOKEN-POLICY.md` for details. Read HANDOFF if necessary; retrieve additional strategy, role, source, ledger or history sections only when task-relevant or when state changes/conflicts. For strategy-level changes read full current strategy and relevant decisions before acting. No blanket read-all instruction applies to director work.
- For other workstreams, read strategy/STRATEGY.md first, strategy/DECISIONS.md before potentially contradictory changes and CHANGELOG.md when history matters. Inspect relevant workstream before creating files; check relevant Notion project tasks, episode pipeline, research and time/cost logs.
- For human approvals/decisions and review writes, read docs/HUMAN-REVIEW-WORKFLOW.md, capture both Human Comments and page discussions; missing data is not approval.
- GitHub main is canonical for durable project knowledge; Notion is operational. Check current source version and overlapping work. Preserve local changes and source IDs.

## Project governance

- Do not silently reverse an approved decision.
- If new evidence conflicts with an approved decision, surface the conflict, explain the evidence, and propose a decision update.
- Ask before making a **major strategic change** such as changing the channel concept, language strategy, episode-length target, public launch philosophy, core visual approach, budget philosophy, or production architecture.
- Small operational refinements, documentation fixes, and clearly reversible implementation improvements may be made without a new strategy version when they do not change project direction.
- Record consequential approved decisions in `strategy/DECISIONS.md`.
- Record material strategy-version changes in `strategy/CHANGELOG.md`.
- Keep `strategy/STRATEGY.md` as the current approved strategy rather than creating a new canonical file for every minor edit.
- Route human approval/decision gates through the Notion **Human Review Queue** according to `docs/HUMAN-REVIEW-WORKFLOW.md`. Batch visual direction into one concise shortlist; separate ID-level rows only for concrete material risks requiring independent decisions. Preserve source IDs and existing review statuses, read both the `Human Comments` property and page discussion comments, and do not ask the creator to repeat item-by-item approvals in chat.

## Current strategic constraints

- Reuse-first production and agent-first execution under the current strategy. Apply the approved history visual baseline below. Reuse suitable cleared material when helpful. Artists can create original illustrations directly. Maintain the asset ledger.
- Human-directed, lightweight workflow; maximize existing agents/computer-use for repetitive execution, but do not build heavy orchestration, custom backend, large n8n, or multi-agent infrastructure before the workflow is proven.
- Public upload order does not need to follow historical chronology.
- `Before India Existed` is the geological technical prototype / possible later prologue, not committed public Episode 1.
- Milestone 0 audience research is complete; East India Company remains the provisional launch leader, not a locked public Episode 1. Production validation and final development review still govern the launch decision.
- Separate **Audience Opportunity** from **Production & Editorial Difficulty** when evaluating launch topics.
- Use the local Windows 11 workstation and RTX 5060 8 GB VRAM as a hard production constraint.
- Prefer GPlates/pyGPlates for scientific plate-motion evidence. Select history shot tools within the v2.7 scope based on the visual target, historical accuracy, quality, total time and cash. Use scientific prototype records as reference evidence when developing 2D explanatory graphics.
- English is primary; Hindi is an adaptation/audio workflow where platform eligibility and production economics make it practical.
- Human approval remains required for historical/editorial judgments, sensitive depictions, final scripts, publication, and irreversible or consequential decisions.

## Evidence and editorial rules

- Do not trust generated citations without checking the source.
- Preserve source provenance for consequential historical/scientific claims.
- Distinguish fact, scholarly interpretation, uncertainty, and reconstruction.
- Do not invent quotations or imply synthetic historical voices are authentic recordings.
- Treat disputed borders, religiously/politically sensitive material, and living-memory events with additional review.
- Re-check current YouTube policy and feature availability when publication decisions depend on them.

## Illustrated reconstruction and visual targets (v2.8)

- The shot designer can draw, generate and animate plausible everyday life directly from the scene brief. Ordinary clothing, unnamed faces, gestures, boats, stalls, architecture, props and light are creative decisions. Exact historical illustrations, item-by-item evidence and proof of a failed asset search are unnecessary for this work. Use available context for the place and period. Check details that substantively communicate a historical claim. QA can request a correction for a specific misleading implication. This directive governs older role briefs, prompts and templates.

- **History channel baseline.** Use 2D image storytelling, animated maps and diagrams. Whole passages may be entirely 2D. Use 2D human movement selectively and stationary 3D backgrounds where helpful. Exclude animated 3D action scenes from history production. Preserve existing 3D experiments and their evidence. [Strategy](strategy/STRATEGY.md#9-visual-system)

- Apply the Gaussian-splat rule when choosing a stationary background for a staged 3D reconstruction. Plan roughly 10–60 seconds in a setting and count appearances and unique sets separately. Real historical stills and footage may carry passages with verified rights and written credit.
- Choose 2D imagery, parallax, cleared media, eligible AI material and compositing after selecting the target. Blender can supply stationary backgrounds and spatial references for maps and diagrams. Generated movement remains subject to full-motion historical and visual QA.
- Mandatory order: **VISUAL TARGETS → PICK COMPOSITION → BUILD SCENE/SHOT**. Identify the historical premise and gather references for factual features separately from cinematic references. Prepare 2–3 genuinely different concepts, a quality bar and uncertainty notes. Compare cheap frames/animatics; secure one consolidated target/composition choice before procedural geometry. Build only the selected concept, batch previews, then polish.
- Freedom in composition, strictness in claims: agents may rebuild/rearrange reversible compositions, switch between generative video/Blender/2.5D and combine methods without fresh permission. Artists may invent ordinary period details. Verify recognizable landmarks when their appearance matters to the explanation, and marks of identity or authority when the audience is asked to read them as such. Verify sources/licenses; distinguish evidence, interpretation and atmosphere; label AI reconstruction as interpretation. **Review entire AI video clips**, not just first/last frames, for hallucinated objects/actions, temporal identity drift, invented mechanisms, morphing, and visual discontinuity. Keep source, licensing, AI model/provider, prompt/specification, input rights, generation IDs when available, edits and disclosure provenance.
- No approvals for every render, camera/light change, kitbash or ledger row. Retain final historical/editorial script review, sensitive foreground interpretation, publication, purchase/subscription and irreversible-action gates. Read Human Comments AND page discussions before resuming. Already approved strategic changes require implementation, not reapproval.
- Explore cheap keyframes and motion tests side by side. Maximum three cheap attempts per method or the recorded time/cost allowance, whichever comes first; if unsuccessful, SWITCH METHOD rather than another ADJUST patch or reset count. Preserve all files, freeze useful results, checkpoint Git/Notion only at real milestones, and measure human time, agent effort, media-generation spend, failed generations, render/encoding cost and rework (unknown is not zero).
- Prototype B: S02 v4–v7 supports 2D or layered target exploration under v2.7. Retain the S04 true-3D drainage test as evidence, including documented caveats. Preserve all prior outputs, approved shot/claim/specification IDs and holds. New history production follows v2.7 and requires its own scoped release. See strategy section 9 and the execution-plan transition.

## Production rules

- Measure creator hours, cash cost, render time, storage, rework, and audience performance.
- Use scene-by-scene production and respect the 8 GB VRAM limit.
- Prefer Eevee for many shots and selective Cycles/OptiX where the visual gain justifies cost.
- Avoid overbuilding Class B historical environments or Class C character animation before methods are proven.
- Automate repeated, measured bottlenecks; small n8n or similar pilots may address concrete production needs when benefits justify setup/maintenance. Keep them narrow and reviewable; the large-system deferral remains.

## File placement

- Strategy and governance: `strategy/`
- Audience/topic research: `research/audience/` and `research/topic-shortlists/`
- Historical/scientific source notes: `research/sources/`
- Prototype and episode work: `episodes/`
- Reusable Blender/Python production tools: `production/scripts/`
- Reusable production templates: `production/templates/`
- General documentation: `docs/`
- Chat initialization prompts: `chat-starters/`

## Working style for AI assistants

- At assignment, restart or context recovery, every role retrieves the lessons matching its work from [the shared lesson index](director/LESSONS-LEARNED.md) and the active handoff. MAIN gives delegates the relevant lesson IDs and outstanding retests. Read the linked evidence only as needed.
- The agent that discovers a failure, producer correction or reusable finding records the exact artifact and observation, the change to make next time, the owner and the retest in its workstream handoff. MAIN adds new reusable lessons to the index or updates the existing entry. At a pause or context handoff, leave the current candidate, attempts used and open retests recoverable on disk.
- On the next applicable candidate, the owner records the lesson ID, exact candidate and result. Independent QA verifies the retest for produced content. Keep an unresolved or unviewed result open. A prior pass belongs to its original asset and scope.

- Read before writing.
- Reuse existing files and structures where practical.
- Prefer small, reviewable changes.
- Keep important project knowledge out of ephemeral chat-only context.
- When a workstream finishes, update the relevant durable artifact(s) so the next chat can re-ground from GitHub/Notion without needing the old conversation.

## Director continuity and shared-session governance — G01

For all AI Film Director work, begin at [director/README.md](director/README.md) and follow [director/SESSION-PROTOCOL.md](director/SESSION-PROTOCOL.md). The creator authorized the durable workspace and mandatory checkpoint protocol on 2026-11-25. G02 replaces the exhaustive G01 reading list: use CONTEXT, STATE and one active assignment, then targeted retrieval as required; consult architecture/roadmap/decisions/lessons/roles and handoff when relevant or changed. Live Notion gates remain mandatory where applicable. Main is canonical. Check for overlapping/concurrent work and safely synchronize; never force push or discard local work. Preserve existing approvals, source IDs and strategy. At meaningful checkpoints and before session end, update director/STATE.md and director/HANDOFF.md, applicable lessons/decisions/roadmap, versioned evidence and Notion operational state; verify Git/Notion writes and report partial failures. Do not depend on prior chats or mark a milestone validated from instructions alone. Use scope routing and universal resume prompt in director/. These rules supplement, not replace, existing governance, no-deletion and human review constraints.

## Historical DIR-D013 reporting policy (superseded operationally by DIR-D019)

Executive Producer → MAIN Director Architect; Film Director and QA Head report to MAIN. Independent QA Supervisor reports to QA Head. Film Director routes **all produced content** (images, footage, audio, edits and other production candidates) first to Independent QA Supervisor, who independently inspects and returns evidence/verdict to QA Head. QA Head owns QA disposition and clearance; rejected or incomplete content returns to Film Director with bounded corrections. Only QA-cleared content and QA Head's explicit scope/limitations reach MAIN for integration or milestone disposition. Non-content plans, architecture, resource questions and routine discussions go directly Film Director → MAIN via shared handoff, without unnecessary QA routing. No self-certification, bypass of applicable gates, or implication of final creator/publication approval. This operational hierarchy supersedes conflicting routing descriptions in earlier records, without invalidating historical evidence or changing the six specialist functions, rights, human approvals or strategy. Every MAIN checkpoint includes a concise user-facing handoff summary: task ID, owner, deliverables, status (assigned vs executing vs cleared), next recipient and blockers. Persist the same summary in STATE/HANDOFF/Notion. Use GitHub/Notion for MAIN remote review; creator explicitly declined Work-agent use for this continuation. Never infer local Windows synchronization; local executing roles verify it before work.

