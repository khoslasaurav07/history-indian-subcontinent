# AGENTS.md

## Purpose

This repository is the canonical project source for the **History of Indian Subcontinent** AI-assisted documentary channel.

Any AI assistant working on this repository should orient itself from the repository before making project-level recommendations or changes.

## Start-of-session protocol

1. Read `strategy/STRATEGY.md` first.
2. Read `strategy/DECISIONS.md` before proposing changes that could reverse or contradict prior decisions.
3. Read `strategy/CHANGELOG.md` when version history matters.
4. Inspect the relevant workstream folder before creating new files.
5. Check the connected Notion project workspace for current execution state, tasks, episode pipeline, audience-research records, and time/cost logs when those are relevant.
6. Treat GitHub as the canonical source for durable strategy, research documents, scripts, reusable production tooling, and revision history.
7. Treat Notion as the operational project-management layer, not as an independently edited second copy of the strategy.

## Project governance

- Do not silently reverse an approved decision.
- If new evidence conflicts with an approved decision, surface the conflict, explain the evidence, and propose a decision update.
- Ask before making a **major strategic change** such as changing the channel concept, language strategy, episode-length target, public launch philosophy, core visual approach, budget philosophy, or production architecture.
- Small operational refinements, documentation fixes, and clearly reversible implementation improvements may be made without a new strategy version when they do not change project direction.
- Record consequential approved decisions in `strategy/DECISIONS.md`.
- Record material strategy-version changes in `strategy/CHANGELOG.md`.
- Keep `strategy/STRATEGY.md` as the current approved strategy rather than creating a new canonical file for every minor edit.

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
