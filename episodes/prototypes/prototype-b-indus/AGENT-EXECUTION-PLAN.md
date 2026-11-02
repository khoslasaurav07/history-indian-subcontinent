# Prototype B — Bounded Agent-First Execution Plan

**Version:** 0.3  
**Status:** Checkpoint 01 complete. CP02 geometry specifications G001–G006 are creator-approved; C004/C009 deep-dive research is complete and returned for creator decision. WP3 local Blender execution is the next technical gate.  
**Objective:** Minimize creator execution/learning time while retaining human authority over historical/editorial choices and consequential actions.

## Operating principle

Use agents/scripts/computer-use for repetitive, bounded execution. Each task must leave inspectable outputs and a short recovery note. Do not create a new orchestration platform.

## Work packages

| WP | Agent-owned work | Inspectable output | Human gate | Current state | Stop/recovery condition |
|---|---|---|---|---|---|
| WP1 — Claims & evidence | Build/refine claim ledger for bricks, wells, drains, weights/beads, trade wording, political interpretation and undeciphered script; preserve source links and uncertainty | `CLAIM-LEDGER.md`, `C004-C009-DEEP-DIVE.md`, geometry evidence sheet | Approve consequential historical claims before final script | **RESEARCH COMPLETE FOR CURRENT GREYBOX** — C004/C009 returned for decision | Stop when evidence conflicts materially or a foreground feature lacks defensible support |
| WP2 — Asset acquisition | Acquire only cleared free assets; archive license evidence; organize under project/Downloads boundary; record hashes/metadata where practical | asset folders outside Git + updated `ASSET-LEDGER.md` | Approval only for purchase/subscription or ambiguous rights | **AUTHORIZED** — A001–A008 approved; A009/A010 held | Do not acquire paid/unclear-license assets without approval |
| WP3 — Geometry pilot | Script/build one modular street bay, brick module, well/drain module and simple prop primitives; keep each scene small | Blender build script + `.blend` working file + validation JSON + four preview renders | Geometry-spec review before execution; visual validation before expansion | **SPEC APPROVED; LOCAL BLENDER RUN PENDING** — G001–G006 approved | If geometry validation becomes more expensive than a simpler stylized method, stop and propose adjustment |
| WP4 — Human-presence pilot | Use one generic rig/motion source; obscure/distance the figure; no face performance; evidence-backed period styling may be evaluated separately | one short render test | Approve any period-specific visible styling before use | **METHOD APPROVED; EXECUTION PENDING** | Stop if clothing/body silhouette reads as a specific unsupported historical reconstruction |
| WP5 — Lookdev/render | Apply approved CC0 materials, lighting, camera, Eevee settings; test 1080p render and VRAM | render frames + render log + settings script | No gate for reversible technical tuning | **PENDING SUCCESSFUL GREYBOX RUN** | If VRAM approaches instability or render time becomes disproportionate, simplify scene/materials |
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

### Checkpoint 02 — ACTIVE / partially cleared

**Cleared:**

- G001–G006 geometry specifications are creator-approved in Notion.
- The procedural greybox implementation direction is authorized.
- Greybox execution may proceed without C004/C009 being resolved because it is still explicitly proxy/evidence-testing work.

**Research returned for creator decision:**

- C004: deeper evidence package now distinguishes wells, bathing/washing drains, upper-storey/roof chutes, mostly covered street drains, settling features and the limits of the “sewer” analogy. Recommendation: keep the 20–30 second S04 infrastructure reveal.
- C009: deeper evidence package confirms no securely identified Indus king; the “Priest-King” label is not an identification; scholarly models range from state-level to heterarchical/collective and other elite/corporate arrangements. Recommendation: use a restrained one-sentence mystery rather than a government subplot.

See `C004-C009-DEEP-DIVE.md`.

**Still pending:**

- local Blender execution of `build_prototypeB_indus_greybox.py`;
- `.blend`, validation JSON and four S02–S05 preview PNGs;
- visual inspection against `GEOMETRY-EVIDENCE.md` acceptance criteria;
- creator decision on revised C004/C009 before factual foreground polish/final narration.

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

## Immediate next execution step

Run the existing deterministic greybox builder on the approved workstation and inspect its outputs. The repository already contains the exact background command and recovery instructions in `production/scripts/blender/PROTOTYPE_B.md`.

The greybox run is a technical execution step, not a new historical approval gate.

## Expected creator involvement

Creator activity remains concentrated at inspectable gates. Routine evidence collection, file preparation, Blender setup, render tests and assembly should remain agent/tool work whenever capabilities allow.
## Operational update — CP02.5 v5, 2026-11-01

Creator explicitly confirms C004/C009 Approved; G001–G006 specifications and S01–S07 remain Approved. v4 structural execution passed; full CP02 visual acceptance was incomplete. S02/S04 v5 now has inspected 1080p outputs and classification **ADJUST**. See `CP025-VISUAL-BLOCKOUT-V5-2026-11-01.md` for exact findings, paths, costs and bounded next work. This supersedes earlier execution-pending and C004/C009-pending descriptions without changing approved review statuses. WP3/WP5 remain in progress; no final lookdev, animation or publication approval is implied.
