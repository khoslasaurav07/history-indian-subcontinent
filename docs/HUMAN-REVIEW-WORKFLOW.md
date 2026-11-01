# Human Review Workflow

**Status:** Standing project governance rule  
**Effective:** 2026-11-01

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

## Granularity and source-ID rule

Human review must map back to the exact underlying project item.

- If an asset ledger, claim ledger, shot ledger, source ledger, scene ledger, script ledger, decision table, execution plan, or other project artifact gives an item an ID and that item requires human review, approval, or a creator decision, create a **separate Human Review Queue row for that exact ID**.
- Preserve the source ID verbatim in the queue's **Source ID** field and identify its class in **Source Type**.
- Do not collapse multiple reviewable ledger rows into one bundle approval merely because they belong to the same checkpoint. Checkpoint-level decisions may exist in addition to the granular rows when they are genuine higher-level choices.
- A reference-only item that does not require a decision does not need a review row. If it later becomes proposed for production use, disputed, paid, sensitive, or otherwise decision-bearing, create its review row before dependent work proceeds.
- If a source artifact is revised and adds a new reviewable ID, the agent maintaining that artifact must add the corresponding queue row in the same work cycle.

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

The creator's primary input is **Human Comments**. Changing the Review Status manually is optional.

When the creator says they have completed review and asks an agent to reload Notion/GitHub, the agent must:

1. reload the Human Review Queue and relevant canonical GitHub artifacts;
2. read the creator's comments exactly as written, item by item;
3. interpret only explicit decisions or requested changes;
4. update Review Status where the comment clearly resolves the item;
5. apply requested revisions to the relevant artifacts;
6. continue only past gates that are actually resolved;
7. leave unresolved or ambiguous items blocked rather than inventing approval.

If comments request changes rather than approval, the agent should make those changes where authorized, update the review item, and return it to **Needs Review** or **Changes Requested** as appropriate.

## Read-before-write / comment-capture safety

Human review rows must be treated as creator-authored state. Before an agent changes **any** review-row property after the creator says review is complete, it must first capture the current creator-visible state.

1. Read the row using a faithful page/row fetch, not only a compact SQL projection.
2. Capture **Review Status** and **Human Comments** before performing any write to that row.
3. If the creator supplied screenshots or other visible evidence of a comment but the Notion API returns the field blank, treat this as a synchronization/read inconsistency. **Do not overwrite or reinterpret the creator's decision from an empty API field.** Preserve the existing creator-selected status and continue only work that does not depend on the missing text.
4. Where the screenshot text is clearly readable, the agent may use it as creator-supplied review input and should persist an accurate transcript back into the row before further edits. If the wording is not clearly readable, leave the item unresolved rather than guessing.
5. When possible, check page/version history if a review value appears to have disappeared between reads.
6. Agent-generated rewrites of **Decision / Approval Needed**, **Recommendation**, links, or status must never clear or replace **Human Comments**.
7. After applying a creator comment, durable GitHub artifacts should record the resulting decision/boundary so the project does not depend on one Notion cell forever.

This rule exists because the 2026-11-01 Prototype B review exposed a case where the Notion UI visibly showed creator comments while the API returned the `Human Comments` property as empty. The creator must not be asked to repeat work solely because of that connector inconsistency when the decision can be recovered reliably.

## Review-status semantics

- **Needs Review** — creator has not yet resolved the item.
- **Approved** — proceed/use as proposed, including stated caveats.
- **Changes Requested** — creator wants the item revised; dependent work stays blocked until the requested change is resolved.
- **Hold / Do Not Use** — creator confirms the item should not be used in the current production; it remains documented and may be reconsidered later.
- **Resolved** — the question became irrelevant, was superseded, or no longer requires a decision.

## Execution behavior while reviews are pending

A blocking review item pauses only the work that depends on it. Agents should continue unrelated, reversible, non-gated work when practical.

Do not repeatedly ask for the same approval in chat while a queue item is pending. A concise chat note such as “review items are ready in Notion” is sufficient.

## Prototype B application

Prototype B uses this workflow for Checkpoint 01 and all later checkpoints.

Checkpoint 01 is represented both by genuine checkpoint-level decisions and by granular source rows. Every currently reviewable `A###` asset, `C###` claim, and `S##` shot has its own queue row. Assets that are only reference/search locations and do not currently require a creator decision remain outside the review queue until their use becomes decision-bearing.

Future Prototype B checkpoints should add separate queue rows for every newly reviewable evidence item, geometry/scene decision, human-depiction decision, narration/script decision, rough-cut issue, purchase, and closeout decision. Preserve any existing source IDs; create a clear checkpoint/workflow ID for review decisions that do not already have one.
