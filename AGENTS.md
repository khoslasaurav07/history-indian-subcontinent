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
- Route human approval/decision gates through the Notion **Human Review Queue** according to `docs/HUMAN-REVIEW-WORKFLOW.md`. Preserve granular source IDs, read both the `Human Comments` property and page discussion comments, and do not ask the creator to repeat item-by-item approvals in chat.

## Current strategic constraints

- Reuse-first production and agent-first execution under strategy v2.3. Search and validate existing licensed/open-source assets, adapt/kitbash, then custom-build only for gaps; maintain the asset ledger.
- Human-directed, lightweight workflow; maximize existing agents/computer-use for repetitive execution, but do not build heavy orchestration, custom backend, large n8n, or multi-agent infrastructure before the workflow is proven.
- Public upload order does not need to follow historical chronology.
- `Before India Existed` is the geological technical prototype / possible later prologue, not committed public Episode 1.
- Public Episode 1 remains undecided until Milestone 0 audience research is complete.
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
