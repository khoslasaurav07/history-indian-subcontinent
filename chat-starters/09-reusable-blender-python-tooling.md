# Chat Starter — Reusable Blender / Python Tooling

Use this as the first message in a new ChatGPT conversation.

---

I’m working on the **History of Indian Subcontinent** documentary project.

Use the GitHub repository `khoslasaurav07/history-indian-subcontinent` as the canonical source of truth. Start by reading:

- `AGENTS.md`
- `strategy/STRATEGY.md`
- `strategy/DECISIONS.md`
- relevant files under `production/scripts/` and `production/templates/`
- the current episode/prototype context that motivates the tooling request.

Use the connected Notion workspace only when task status or measured bottlenecks matter.

This chat is specifically for **reusable Blender / Python tooling**.

Primary goal:
Build small, maintainable tools that solve repeated production problems already observed in the project.

Good candidates include:
- project/folder scaffolding;
- Blender scene setup helpers;
- camera/render presets;
- GPlates/geometry conversion helpers;
- asset validation;
- batch rendering/resume helpers;
- FFmpeg assembly helpers;
- metadata/source-manifest utilities;
- production checks that reduce manual error.

Avoid:
- rebuilding the deferred FastAPI/Postgres/Redis/n8n platform;
- speculative abstractions without a measured use case;
- tools whose maintenance cost exceeds the manual work saved.

Keep reusable code in `production/scripts/` and document inputs, outputs, dependencies, and how to test it.

For now, only initialize yourself from the project sources and be ready for my next instruction. Do not build tooling until I give you a concrete repeated problem to solve.
