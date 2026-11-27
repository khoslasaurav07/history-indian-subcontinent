# Director architecture — agreed design, implementation status separate

The creator requested preserving the original architecture (executive producer → HIS AI Film Director → six specialist functions → production toolset → QA/editorial review → finished documentary). This is the long-term logical architecture, not a claim that separate agents, providers or end-to-end automation exist.

```mermaid
flowchart TD
  EP[Executive Producer / creator] -->|Notion decisions and feedback| M[MAIN Director Architect]
  M --> D[HIS AI Film Director]
  M --> QH[QA Head]
  D -->|Non-content plans and decisions| M
  D --> S[Story Director]
  D --> C[Cinematographer]
  D --> A[Art Director]
  D --> H[Historical Supervisor]
  D --> P[Production Manager]
  D --> E[Film Editor]
  S --> T[Production toolset]
  C --> T
  A --> T
  H --> T
  P --> T
  E --> T
  T --> Q[Independent QA Supervisor]
  Q -->|Independent evidence and verdict| QH
  QH -->|ADJUST or SWITCH METHOD| D
  QH -->|Cleared candidate and limitations| M
  M -->|Applicable human gates| EP
  EP -->|separate publication authorization| F[Finished documentary]
  G[(GitHub: architecture, plans, evidence, lessons)] -.-> D
  N[(Notion: operations, decisions, reviews)] -.-> EP
  D -.-> G
  Q -.-> G
```

## Functional responsibilities
The [role specs](roles/README.md) define Director, six core specialists and independent QA. One agent initially performs the functions as explicit passes; independent reviewer/subagents can be used where available and beneficial, not mandatory services. The director integrates recommendations, resolves routine creative tradeoffs, and routes reserved decisions to creator. History/rights/approval constraints are vetoes, not aesthetic preferences. QA may reject director output. Human publication authority is independent of a technical pass.

## Inputs → contracts → output
Approved scoped narration/claims, evidence/asset ledgers, shot IDs, production constraints, creator feedback, existing footage and references → narrative beats and 2–3 genuinely distinct visual targets → consolidated composition choice where required → shot-specific method and prompt/scene brief → actual preview/encoded media → edited timeline and audio → evidence-based QA, independent critique and creator review → final documentary only after required approvals. Existing approved targets may be reused; do not restart gates. Claims and assets retain IDs; no parallel ledgers. Each role passes artifacts, evidence, unknowns and blockers to the director.

## Toolset (options, not assumed access)
Google Flow, Runway, other approved image/video generators, Blender/Python/GPlates, voice and audio tools, FFmpeg/Resolve, existing licensed source media and graphics. Verify actual access, reference inputs, rights and credits before execution. AI-first when effective, Blender when necessary or cheaper overall; strategy v2.5 allows all shot methods, no quota. Preserve native media, local Windows 11/RTX 5060 8 GB constraint, and no destructive file operations. No subscriptions or generation spend inferred. Maintain English/Hindi shared-picture considerations, not automatic dubbing. Keep heavy infrastructure deferred.

## Control and learning
GitHub main is shared memory. Notion is current operational/review layer. Session protocol prevents repeated or conflicting work. Quality findings loop to the director, not automatically to generation. Persist observed lessons, decisions, accepted output evidence and cost metrics; distinguish hypotheses and unmeasured values. No training or autonomous persistence between sessions is claimed.

## Creator-approved reporting and clearance hierarchy (2026-11-27)

Executive Producer → MAIN Director Architect; Film Director and QA Head report to MAIN. Independent QA Supervisor reports to QA Head. Film Director routes **all produced content** (images, footage, audio, edits and other production candidates) first to Independent QA Supervisor, who independently inspects and returns evidence/verdict to QA Head. QA Head owns QA disposition and clearance; rejected or incomplete content returns to Film Director with bounded corrections. Only QA-cleared content and QA Head's explicit scope/limitations reach MAIN for integration or milestone disposition. Non-content plans, architecture, resource questions and routine discussions go directly Film Director → MAIN via shared handoff, without unnecessary QA routing. No self-certification, bypass of applicable gates, or implication of final creator/publication approval. This operational hierarchy supersedes conflicting routing descriptions in earlier records, without invalidating historical evidence or changing the six specialist functions, rights, human approvals or strategy. Every MAIN checkpoint includes a concise user-facing handoff summary: task ID, owner, deliverables, status (assigned vs executing vs cleared), next recipient and blockers. Persist the same summary in STATE/HANDOFF/Notion. Use GitHub/Notion for MAIN remote review; creator explicitly declined Work-agent use for this continuation. Never infer local Windows synchronization; local executing roles verify it before work.

