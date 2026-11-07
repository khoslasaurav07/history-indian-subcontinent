# Human Review Workflow

**Status:** Standing project governance rule  
**Effective:** 2026-11-01

**Updated:** 2026-11-07 — approved strategy v2.4 risk-based batching

## Purpose

Human approvals and decisions should be batched and handled in Notion rather than interrupted one-by-one in chat.

## System of record

Use the Notion **Human Review Queue** under Project HQ for every human approval or decision gate. GitHub remains canonical for durable strategy, research, scripts, evidence, and project governance; Notion is the operational review layer.

## What creates a review item

Create a Human Review Queue item when work reaches any of these gates:

- historical or editorial approval;
- sensitive depiction or interpretation;
- purchase or subscription;
- final script lock;
- major creative or strategic change;
- publication decision;
- irreversible or consequential action;
- any other decision explicitly reserved for the creator by project governance.

Do **not** create review items for routine reversible technical work unless that work crosses one of the gates above.

## Batching and source-ID rule — v2.4

Use **one concise consolidated visual-direction batch/shortlist** for a meaningful target/composition choice. Include 2–3 distinct previews or cheap animatics, a recommended winner, quality/effort comparison, source and uncertainty notes, and Human Comments. This is the target approval before procedural geometry; routine internal exploration does not require separate approval.

- Preserve exact source IDs in ledgers and batch references. A batch may use a clear workflow/checkpoint Source ID and list its constituent IDs in the decision/artifact fields.
- Create a separate claim/asset/shot/geometry row only when a concrete material risk needs an independent decision (for example disputed foreground interpretation, ambiguous rights, a purchase or a consequential claim). Explain that risk; an ID alone is not a gate.
- Do not create review rows for every ledger entry, ordinary reversible rendering, camera, lighting, kitbashing, non-factual composition change or technical preview.
- Keep final historical/editorial script review, sensitive foreground interpretation, publication, purchases/subscriptions and irreversible-action approval. Batch related choices where possible without obscuring material risks.
- Already approved strategy changes are recorded and implemented, not resubmitted for approval.
- Preserve all existing review rows, statuses, comments and IDs. This policy does not retroactively approve, resolve, merge or delete them.

## Required review-item fields

Each queue item should contain:

- a short review item title;
- **Source ID** matching the ledger/plan/decision identifier when one exists;
- **Source Type**;
- review type: Approval or Decision;
- workstream;
- the exact decision / approval needed;
- the agent's recommendation and rationale;
- **Human Comments** for the creator's response;
- whether the item blocks downstream work;
- priority;
- related GitHub/Notion artifact links;
- review status.

## Creator interaction model

The creator may provide review input in either of two Notion surfaces:

1. the row's **Human Comments** property; or
2. a **page discussion/comment** on that review item.

Changing **Review Status** manually is optional unless the creator wants to make the disposition explicit themselves.

When the creator says they have completed review and asks an agent to reload Notion/GitHub, the agent must:

1. reload the Human Review Queue and relevant canonical GitHub artifacts;
2. for each relevant row, read both **Human Comments** and any unresolved page discussions/comments;
3. read the creator's comments exactly as written, item by item;
4. interpret only explicit decisions or requested changes;
5. update Review Status where the creator's input clearly resolves the item;
6. apply requested revisions to the relevant artifacts;
7. continue only past gates that are actually resolved;
8. leave unresolved or ambiguous items blocked rather than inventing approval.

If comments request research or changes rather than approval, the agent should do that work where authorized, update the durable artifact, reply in the existing discussion when useful, and return the item to **Needs Review** or **Changes Requested** as appropriate. Do not resolve a creator discussion merely because the agent has replied; discussion resolution remains a separate creator/editorial action unless explicitly requested.

## Read-before-write / comment-capture safety

Human review rows must be treated as creator-authored state. Before an agent changes **any** review-row property after the creator says review is complete, it must first capture the current creator-visible state.

1. Read the row using a faithful page/row fetch, not only a compact SQL projection.
2. Fetch/include **page discussions** as part of that read. A blank **Human Comments** property is not evidence that the creator gave no feedback.
3. Capture **Review Status**, **Human Comments**, and the relevant creator discussion text before performing any write to that row.
4. If the creator supplied screenshots or other visible evidence of a comment but the Notion API returns the property blank, first check the page discussion layer. Treat any remaining mismatch as a synchronization/read inconsistency. **Do not overwrite or reinterpret the creator's decision from an empty API field.**
5. Where screenshot text is clearly readable and no connector representation is available, the agent may use it as creator-supplied review input and should persist an accurate transcript before further edits. If the wording is not clearly readable, leave the item unresolved rather than guessing.
6. When possible, check page/version history if a review value appears to have disappeared between reads.
7. Agent-generated rewrites of **Decision / Approval Needed**, **Recommendation**, links, or status must never clear or replace **Human Comments** or creator discussion content.
8. After applying a creator comment, durable GitHub artifacts should record the resulting decision/boundary so the project does not depend on one Notion surface forever.

This rule was strengthened on 2026-11-01 after Prototype B review comments appeared in the Notion page-discussion layer while the `Human Comments` property was empty. Review reloads must therefore read both surfaces.

## Review-status semantics

- **Needs Review** — creator has not yet resolved the item, or requested research/change work has been completed and returned for a fresh decision.
- **Approved** — proceed/use as proposed, including stated caveats.
- **Changes Requested** — creator wants the item revised/researched; dependent work stays blocked until the request is addressed and returned for review.
- **Hold / Do Not Use** — creator confirms the item should not be used in the current production; it remains documented and may be reconsidered later.
- **Resolved** — the question became irrelevant, was superseded, or no longer requires a decision.

## Execution behavior while reviews are pending

A blocking review item pauses only the work that depends on it. Agents should continue unrelated, reversible, non-gated work when practical.

Do not repeatedly ask for the same approval in chat while a queue item is pending. A concise chat note such as “review items are ready in Notion” is sufficient.

## Prototype B application — historical record and current transition

Prototype B uses this workflow for Checkpoint 01 and all later checkpoints.

Checkpoint 01 is represented both by genuine checkpoint-level decisions and by granular source rows. Every currently reviewable `A###` asset, `C###` claim, and `S##` shot has its own queue row. Assets that are only reference/search locations and do not currently require a creator decision remain outside the review queue until their use becomes decision-bearing.

Checkpoint 02 adds granular `G###` geometry rows. Specification approval and visual validation must remain distinct: approving a geometry specification authorizes the intended form/proxy boundary, but does not claim that an unrendered or uninspected Blender result is visually correct.

The existing granular CP01/CP02 rows above remain historical review records with unchanged status. Future checkpoints follow v2.4 batching: one visual-direction shortlist, with separate risk-specific items only where needed. Preserve all source IDs and both comment surfaces. S02 next stage is target/composition exploration, not a new v8 build; S04 useful reveal work is retained. The approved strategy itself requires no new queue item.
