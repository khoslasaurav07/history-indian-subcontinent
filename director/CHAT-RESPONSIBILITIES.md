# Chat responsibilities and routing

These are logical conversation scopes, not newly opened chat instances. Use separate chats only when a distinct workstream or context size warrants it. All start from the same README and canonical main, and checkpoint through STATE/HANDOFF and Notion. No independent chat owns a second architecture.

| Chat title | Owns | Does not own / handoff |
|---|---|---|
| AI Film Director — MAIN | Architecture, roadmap, role contracts, governance, integration and major decision proposals | Avoid unrelated episode execution; delegates validation |
| Director — Visual Intelligence | V0.2 reference observation, style bible, footage critique and calibrated scoring | Does not authorize spend/lock; handoff to MAIN with evidence |
| Director — Production Execution | V0.3 tool capability, asset reuse, shot execution, provenance and cost | Does not change architecture; respect approved targets |
| Director — Film Editing | V0.4 take selection, timelines, narration, continuity, sound, encoded candidates | No invented footage or final editorial authority |
| Director — Quality & Learning | V0.5/0.6 independent critique, bounded improvements, lessons, calibration | No self-certification; V0.7+ experiments coordinated with MAIN |
| Prototype B | Existing Indus practical test, evidence/asset/shot ledgers and media | Feeds director lessons, does not replace director master roadmap |
| Episode 1 | Actual documentary production once approved; topic still provisional | Follow episode research/script/production/metrics chat starters; no silent launch lock |

Universal initialization: [RESUME-PROMPT.md](RESUME-PROMPT.md). In a fresh chat specify the intended scope; use STATE's next task if not specified. Existing Prototype B and Episode 1 chat starters remain intact. Do not create all chats just to have them; open when work starts. For concurrent agents, coordinate distinct outputs and avoid overlapping edits.
