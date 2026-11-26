# HIS AI Film Director — permanent workspace

Creator authorized this continuity/governance implementation on 2026-11-25. Canonical branch: main. This workspace is a lightweight Markdown index and control layer, not a new production application. Existing production templates, tooling, episode ledgers and Notion approval records remain canonical for their domains.

## Start here
1. Check local status and remote main; preserve dirty or divergent work. Read root [AGENTS.md](../AGENTS.md), [strategy](../strategy/STRATEGY.md), [decisions](../strategy/DECISIONS.md), [changelog](../strategy/CHANGELOG.md), and [human review workflow](../docs/HUMAN-REVIEW-WORKFLOW.md).
2. Read [architecture](ARCHITECTURE.md), [roadmap](ROADMAP.md), [state](STATE.md), [director decisions](DECISIONS.md), [changelog](CHANGELOG.md), [lessons](LESSONS-LEARNED.md), [handoff](HANDOFF.md), [session protocol](SESSION-PROTOCOL.md), and [roles](roles/README.md). Read role specs relevant to your assignment; the director owns integration.
3. Reload the [Notion director workstream](https://app.notion.com/p/424f022467708179adf6c68accdeb1a0) and [Human Review Queue](https://app.notion.com/p/5091cb731ceb462bb6fd3e97f362126a). Read relevant Human Comments and page discussions, current task and ledgers. Do not treat a blank surface as approval.
4. Use [universal resume prompt](RESUME-PROMPT.md) and select a scope from [chat responsibilities](CHAT-RESPONSIBILITIES.md). Current assignment: [V0.2 practical execution](assignments/V02-PRACTICAL-EXECUTION.md). Check whether it has already been executed before beginning.
5. Read [core director instructions](../production/templates/AI-FILM-DIRECTOR.md) and [visual intelligence](../production/templates/AI-FILM-DIRECTOR-V02-VISUAL-INTELLIGENCE.md) for implementation specifics. [Benchmark protocol](benchmarks/README.md) links test artifacts and criteria.

## Sources of truth
- Project strategy/approved decisions: strategy/; root governance: AGENTS.md and docs/HUMAN-REVIEW-WORKFLOW.md.
- Director design, roadmap, decision history and reusable lessons: director/. STATE and HANDOFF are dated snapshots, not independent approval authority.
- Implementable instructions/scripts: production/templates/ and production/scripts/; episode evidence, shot/asset/claim IDs and QA: episodes/.
- Notion: current tasks, status, creator decisions/comments, approvals, time/cost tracking. Do not duplicate an approval or erase creator input. Durable decision conclusions link the source record.
- Chat: transient working interface. Neither chat memory nor a stale STATE file overrides newer verified records. When sources conflict, preserve both, reconcile, and block only dependent gates.
