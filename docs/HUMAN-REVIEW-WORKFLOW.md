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

## Required review-item fields

Each queue item should contain:

- a short review item title;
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
2. read the creator's comments exactly as written;
3. interpret only explicit decisions or requested changes;
4. update Review Status where the comment clearly resolves the item;
5. apply requested revisions to the relevant artifacts;
6. continue only past gates that are actually resolved;
7. leave unresolved or ambiguous items blocked rather than inventing approval.

If comments request changes rather than approval, the agent should make those changes where authorized, update the review item, and return it to **Needs Review** or **Changes Requested** as appropriate.

## Execution behavior while reviews are pending

A blocking review item pauses only the work that depends on it. Agents should continue unrelated, reversible, non-gated work when practical.

Do not repeatedly ask for the same approval in chat while a queue item is pending. A concise chat note such as “review items are ready in Notion” is sufficient.

## Prototype B application

Prototype B uses this workflow for Checkpoint 01 and all later checkpoints. Current review items cover the micro-story/shot structure, evidence-to-reconstruction grammar, human-presence method, authentic seal/script boundary, bounded custom geometry decision, and historical/budget guardrails.

Future Prototype B checkpoints should add new queue items for evidence/geometry lock, rough-cut editorial review, and prototype closeout rather than handling those approvals item-by-item in chat.
