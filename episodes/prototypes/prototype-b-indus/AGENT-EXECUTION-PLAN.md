# Prototype B — Bounded Agent-First Execution Plan

**Version:** 0.2  
**Status:** Checkpoint 01 approved on 2026-11-01. WP1 evidence refinement and WP3 greybox execution are active. C004 and C009 were reopened for revision and must be re-reviewed before factual foreground polish / final narration.  
**Objective:** Minimize creator execution/learning time while retaining human authority over historical/editorial choices and consequential actions.

## Operating principle

Use agents/scripts/computer-use for repetitive, bounded execution. Each task must leave inspectable outputs and a short recovery note. Do not create a new orchestration platform.

## Work packages

| WP | Agent-owned work | Inspectable output | Human gate | Current state | Stop/recovery condition |
|---|---|---|---|---|---|
| WP1 — Claims & evidence | Build/refine claim ledger for bricks, wells, drains, weights/beads, trade wording and undeciphered script; preserve source links and uncertainty | `CLAIM-LEDGER.md` + geometry evidence sheet | Approve consequential historical claims before final script | **IN PROGRESS** — C004/C009 revised after Changes Requested | Stop when evidence conflicts materially or a foreground feature lacks defensible support |
| WP2 — Asset acquisition | Acquire only cleared free assets; archive license evidence; organize under project/Downloads boundary; record hashes/metadata where practical | asset folders outside Git + updated `ASSET-LEDGER.md` | Approval only for purchase/subscription or ambiguous rights | **AUTHORIZED** — A001–A007 approved; A008 conditional; A009/A010 held | Do not acquire paid/unclear-license assets without approval |
| WP3 — Geometry pilot | Script/build one modular street bay, brick module, well/drain module and simple prop primitives; keep each scene small | Blender build script(s) + `.blend` working files outside Git as appropriate + test renders | Historical review of foreground geometry before expansion | **AUTHORIZED FOR GREYBOX** | If geometry validation becomes more expensive than a simpler stylized method, stop and propose adjustment |
| WP4 — Human-presence pilot | Use one generic rig/motion source; obscure/distance the figure; no face performance | one short render test | Approve depiction strategy | **METHOD APPROVED; EXECUTION PENDING** | Stop if clothing/body silhouette reads as a specific unsupported historical reconstruction |
| WP5 — Lookdev/render | Apply CC0 materials, lighting, camera, Eevee settings; test 1080p render and VRAM | render frames + render log + settings script | No gate for reversible technical tuning | **PENDING GREYBOX** | If VRAM approaches instability or render time becomes disproportionate, simplify scene/materials |
| WP6 — Audio pilot | Assemble temporary English narration, CC0 Foley, rough ambience, placeholder/cleared music if needed | rough audio stem and timeline | Final narration/script and consequential depiction approval | **PENDING** | No voice/content represented as authentic Harappan speech |
| WP7 — Assembly/QA | FFmpeg/editor rough cut; subtitle/timing draft; check evidence/reconstruction boundaries, missing attributions, frame/audio defects | review MP4 + QA checklist | Human reviews historical claims, final script, sensitive visuals and final prototype | **PENDING** | Publication is a separate gate and is never implied by prototype acceptance |
| WP8 — Measurement | Record creator review time, agent/tool effort, cash cost, acquisition/cleanup/adaptation, render time/VRAM, rework/failures | Notion Time & Cost Log + closeout summary | Human confirms any uncertain creator-time entries | **ONGOING** | Do not infer creator hours that were not observed/reported |

## Checkpoint sequence

### Checkpoint 01 — COMPLETE / approved 2026-11-01
Creator approved:

- micro-story and seven-shot structure;
- evidence → reconstruction visual grammar;
- minimal human-presence method;
- authentic museum seal + undeciphered-script boundary;
- bounded custom geometry instead of full-city marketplace models;
- historical/budget guardrails and $0 initial acquisition plan;
- shot rows S01–S07;
- most initial claim rows and asset rows.

Explicit holds: A009 and A010 are **Hold / Do Not Use**.

C004 and C009 were marked **Changes Requested** without a textual comment. Rather than invent creator intent, the agent has made conservative evidence-strengthening revisions and returned those two claims to review.

### Checkpoint 02 — evidence/geometry lock
After WP1 refinement and a minimal geometry test, review the individually identified items in the Notion Human Review Queue:

- revised water/drainage claim C004;
- revised coordination/political-model claim C009;
- street/well/drain evidence references;
- neutral greybox geometry;
- human silhouette/scale method;
- any remaining rights questions.

Greybox work may continue while these are pending. Factual foreground polish may not.

### Checkpoint 03 — rough-cut editorial review
Review narration, evidence-vs-reconstruction language, artifact use, sensitive implications and the 90-sec–3-min rough cut before polish.

### Checkpoint 04 — prototype closeout
Review final prototype and measured results; choose **GO / ADJUST / STOP-REPLACE METHOD**. This does not authorize public upload.

## Small-script boundary

Encouraged if a concrete need appears:

- Blender scene/build helpers;
- material import/normalization;
- batch render scripts;
- asset metadata/ledger helpers;
- FFmpeg assembly;
- render-validation scripts.

Not authorized by this plan:

- custom web/backend services;
- PostgreSQL/Redis;
- large Docker stack;
- broad n8n automation;
- custom multi-agent orchestration.

A tiny n8n pilot should be considered only if repeated manual handoff appears during the prototype and the time saved can be measured.

## Expected creator involvement

Creator activity remains concentrated at inspectable gates. Routine evidence collection, file preparation, Blender setup, render tests and assembly should remain agent/tool work whenever capabilities allow.
