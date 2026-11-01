# Prototype B — Bounded Agent-First Execution Plan

**Version:** 0.1  
**Status:** Proposed at pre-production checkpoint; routine reversible execution may proceed after the human checkpoint.  
**Objective:** Minimize creator execution/learning time while retaining human authority over historical/editorial choices and consequential actions.

## Operating principle

Use agents/scripts/computer-use for repetitive, bounded execution. Each task must leave inspectable outputs and a short recovery note. Do not create a new orchestration platform.

## Work packages

| WP | Agent-owned work | Inspectable output | Human gate | Stop/recovery condition |
|---|---|---|---|---|
| WP1 — Claims & evidence | Build claim ledger for bricks, wells, drains, weights/beads, trade wording and undeciphered script; preserve source links and uncertainty | `CLAIM-LEDGER.md` + retained references | Approve consequential historical claims before final script | Stop when evidence conflicts materially or a foreground feature lacks defensible support |
| WP2 — Asset acquisition | Download only cleared free assets; archive license evidence; organize under project/Downloads boundary; record hashes/metadata where practical | asset folders outside Git + updated `ASSET-LEDGER.md` | Approval only for purchase/subscription or ambiguous rights | Do not acquire paid/unclear-license assets without approval |
| WP3 — Geometry pilot | Script/build one modular street bay, brick module, well/drain module and simple prop primitives; keep each scene small | Blender build script(s) + `.blend` working files outside Git as appropriate + test renders | Historical review of foreground geometry before expansion | If geometry validation becomes more expensive than a simpler stylized method, stop and propose adjustment |
| WP4 — Human-presence pilot | Use one generic rig/motion source; obscure/distance the figure; no face performance | one short render test | Approve depiction strategy | Stop if clothing/body silhouette reads as a specific unsupported historical reconstruction |
| WP5 — Lookdev/render | Apply CC0 materials, lighting, camera, Eevee settings; test 1080p render and VRAM | render frames + render log + settings script | No gate for reversible technical tuning | If VRAM approaches instability or render time becomes disproportionate, simplify scene/materials |
| WP6 — Audio pilot | Assemble temporary English narration, CC0 Foley, rough ambience, placeholder/cleared music if needed | rough audio stem and timeline | Final narration/script and consequential depiction approval | No voice/content represented as authentic Harappan speech |
| WP7 — Assembly/QA | FFmpeg/editor rough cut; subtitle/timing draft; check evidence/reconstruction boundaries, missing attributions, frame/audio defects | review MP4 + QA checklist | Human reviews historical claims, final script, sensitive visuals and final prototype | Publication is a separate gate and is never implied by prototype acceptance |
| WP8 — Measurement | Record creator review time, agent/tool effort, cash cost, acquisition/cleanup/adaptation, render time/VRAM, rework/failures | Notion Time & Cost Log + closeout summary | Human confirms any uncertain creator-time entries | Do not infer creator hours that were not observed/reported |

## Checkpoint sequence

### Checkpoint 01 — now
Approve the micro-story, provisional shots, reuse/adapt/custom-build decisions, historical risk boundaries, and zero-dollar initial acquisition plan.

### Checkpoint 02 — evidence/geometry lock
After WP1 and a minimal geometry test, review:
- claim ledger;
- street/well/drain evidence references;
- one neutral greybox render;
- the human silhouette method;
- any remaining rights questions.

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

Creator activity should be concentrated in four gates: checkpoint approval, historical/evidence review, rough-cut editorial review, and closeout. Routine file preparation, Blender setup, render tests and assembly should remain agent/tool work whenever capabilities allow.
