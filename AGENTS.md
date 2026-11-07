# AGENTS.md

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

1. Read `strategy/STRATEGY.md` first.
2. Read `strategy/DECISIONS.md` before proposing changes that could reverse or contradict prior decisions.
3. Read `strategy/CHANGELOG.md` when version history matters.
4. Inspect the relevant workstream folder before creating new files.
5. Check the connected Notion project workspace for current execution state, tasks, episode pipeline, audience-research records, and time/cost logs when those are relevant.
6. When the workstream contains human approvals/decisions or the creator asks to reload reviews, read `docs/HUMAN-REVIEW-WORKFLOW.md` and follow it before writing to review rows.
7. Treat GitHub as the canonical source for durable strategy, research documents, scripts, reusable production tooling, and revision history.
8. Treat Notion as the operational project-management layer, not as an independently edited second copy of the strategy.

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

- Reuse-first production and agent-first execution under strategy v2.4. Search and validate existing licensed/open-source assets, adapt/kitbash, then custom-build only for gaps; maintain the asset ledger.
- Human-directed, lightweight workflow; maximize existing agents/computer-use for repetitive execution, but do not build heavy orchestration, custom backend, large n8n, or multi-agent infrastructure before the workflow is proven.
- Public upload order does not need to follow historical chronology.
- `Before India Existed` is the geological technical prototype / possible later prologue, not committed public Episode 1.
- Milestone 0 audience research is complete; East India Company remains the provisional launch leader, not a locked public Episode 1. Production validation and final development review still govern the launch decision.
- Separate **Audience Opportunity** from **Production & Editorial Difficulty** when evaluating launch topics.
- Use the local Windows 11 workstation and RTX 5060 8 GB VRAM as a hard production constraint.
- Prefer GPlates/pyGPlates for geological reconstruction, Blender for 3D/maps, and selective cloud AI media rather than assuming local large generative video.
- English is primary; Hindi is an adaptation/audio workflow where platform eligibility and production economics make it practical.
- Human approval remains required for historical/editorial judgments, sensitive depictions, final scripts, publication, and irreversible or consequential decisions.

## Evidence and editorial rules

- Do not trust generated citations without checking the source.
- Preserve source provenance for consequential historical/scientific claims.
- Distinguish fact, scholarly interpretation, uncertainty, and reconstruction.
- Do not invent quotations or imply synthetic historical voices are authentic recordings.
- Treat disputed borders, religiously/politically sensitive material, and living-memory events with additional review.
- Re-check current YouTube policy and feature availability when publication decisions depend on them.

## Approved v2.4 visual workflow and agent autonomy

- Default to hybrid 2.5D environments/atmosphere (layered imagery, depth, projection, parallax, cutouts and matte painting). Select true 3D for spatial interaction, engineering, changing perspective or explanatory aha movement/cutaways. Do not assume a complete Blender city for a street shot.
- Mandatory order: **VISUAL TARGETS → PICK COMPOSITION → BUILD SCENE**. Prepare source-grounded references separately from cinematic references, 2–3 genuinely different concepts, a quality bar and uncertainty notes. Compare cheap frames/animatics; secure one consolidated target/composition choice before procedural geometry. Build only the selected concept, batch previews, then polish.
- Freedom in composition, strictness in claims: agents may rebuild/rearrange reversible compositions and change methods without fresh permission. No unsupported period buildings, ornaments, costumes, inscriptions or political/religious claims. Verify sources/licenses; distinguish evidence, interpretation and atmosphere; label AI reconstruction as interpretation and retain provenance.
- No approvals for every render, camera/light change, kitbash or ledger row. Retain final historical/editorial script review, sensitive foreground interpretation, publication, purchase/subscription and irreversible-action gates. Read Human Comments AND page discussions before resuming. Already approved strategic changes require implementation, not reapproval.
- Explore cheaply side by side. Maximum three cheap attempts per method or the recorded time/cost allowance, whichever comes first; if unsuccessful, SWITCH METHOD rather than another ADJUST patch or reset count. Preserve all files, freeze useful results, checkpoint Git/Notion only at real milestones, and measure human time, agent effort, render cost and rework (unknown is not zero).
- Prototype B: S02 v4–v7 is evidence to switch from procedural patching toward 2.5D target exploration; retain S04 true-3D drainage reveal value and documented caveats. No automatic v8 scene build. Preserve all approved shot/claim/specification IDs and holds. See strategy section 9 and the execution-plan transition.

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

- Read before writing.
- Reuse existing files and structures where practical.
- Prefer small, reviewable changes.
- Keep important project knowledge out of ephemeral chat-only context.
- When a workstream finishes, update the relevant durable artifact(s) so the next chat can re-ground from GitHub/Notion without needing the old conversation.
