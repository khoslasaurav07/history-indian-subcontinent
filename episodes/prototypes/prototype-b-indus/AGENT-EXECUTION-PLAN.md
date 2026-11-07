# Prototype B — Bounded Agent-First Execution Plan

**Version:** 0.4

**Status:** In progress. CP02.5 v7 technical execution passes; S02 composition remains unresolved. Next stage is v2.4 visual targets → composition choice, not another geometry patch. See the current transition below; older checkpoint descriptions are retained as history.

**Objective:** Minimize creator execution/learning time while retaining human authority over historical/editorial choices and consequential actions.

## Latest operational state — CP03 rough cut, 2026-11-07

This update supersedes older pending-execution/current-transition wording below without changing historical approvals. The creator authorized the complete story rough cut after reviewing the gap between the 11-second test and Prototype B's full goal. A 124.75-second seven-section 720p/24fps English rough cut now exists, with temporary narration, original placeholder sound bed, explanatory graphics, reused AI/Blender S02/S04 footage and the acquired CC0 authentic seal. See `CP03-STORY-V6-2026-11-07.md`, script, manifest and Hindi timing draft.

WP6/WP7 have executed an initial English audio/timeline pilot; neither is accepted or complete for final delivery. WP4 human remains a mannequin proxy. Hindi audio, final sound, cinematic S03/S05 coverage, 1080p final render, perception/audience testing and complete labor/cost measurements remain open. Current classification **ADJUST**. Next gate is one CP03 rough-cut/editorial script review, not more isolated S02 procedural patching. Do not infer final script, visual acceptance or publication permission from technical completion. Existing claims/shot/specification/asset approvals and holds remain unchanged.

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

## Historical next execution step — superseded by v2.4 transition

Run the existing deterministic greybox builder on the approved workstation and inspect its outputs. The repository already contains the exact background command and recovery instructions in `production/scripts/blender/PROTOTYPE_B.md`.

The greybox run is a technical execution step, not a new historical approval gate.

## Expected creator involvement

Creator activity remains concentrated at inspectable gates. Routine evidence collection, file preparation, Blender setup, render tests and assembly should remain agent/tool work whenever capabilities allow.
## Operational update — CP02.5 v5, 2026-11-01

Creator explicitly confirms C004/C009 Approved; G001–G006 specifications and S01–S07 remain Approved. v4 structural execution passed; full CP02 visual acceptance was incomplete. S02/S04 v5 now has inspected 1080p outputs and classification **ADJUST**. See `CP025-VISUAL-BLOCKOUT-V5-2026-11-01.md` for exact findings, paths, costs and bounded next work. This supersedes earlier execution-pending and C004/C009-pending descriptions without changing approved review statuses. WP3/WP5 remain in progress; no final lookdev, animation or publication approval is implied.

## Current transition — approved strategy v2.4, 2026-11-07

This transition supersedes older pending-execution/review and incremental-patch instructions above; it does not renumber shots, change approvals or claim visual acceptance.

- **Next stage:** prepare 2–3 genuinely different source-grounded S02 target frames/cheap animatics, likely using 2.5D layers, matte painting/projection or hybrid approaches. Keep cinematic inspiration separate from archaeological evidence. State quality bar, uncertainty, provenance, camera path and effort; compare side by side in one concise visual-direction batch. Obtain the target/composition choice before building the selected scene.
- **Stop the old loop:** v4–v7 procedural patching left S02 composition unresolved. No automatic v8 build. Allow creative reversible recomposition/rebuilding, not only tiny camera/return adjustments. Follow strategy section 9: three cheap attempts per method or the recorded allowance, then SWITCH METHOD on failure; do not reset retries by renaming a patch.
- **Freeze/reuse:** preserve all previous files and useful S02 components. Retain S04's valuable true-3D covered-opening/drainage cutaway; v7's sump-edge seam remains for later technical closure. The reveal is an explanatory device, not historical moving covers or demonstrated hydraulics; audience comprehension and final pacing remain untested.
- **Authority unchanged:** C004/C009, G001–G006 specifications, S01–S07 and A001–A008 remain approved within caveats; A009/A010 remain Hold / Do Not Use. C009 creator discussion explicitly says omit rulers/government and only say standardized systems indicate coordination. Do not reintroduce a government subplot from older prose.
- **Workflow:** WP3/WP5 remain in progress with target selection as the next milestone; historical execution-pending wording is superseded. No review-row status changes or new approval request for this already approved strategic decision. Read Human Comments and page discussions before resuming gated work. Preserve final script/editorial, sensitive interpretation and publication gates.
- **Checkpoint:** save a target shortlist, selected-composition rationale, then accepted scene preview and rough cut at real milestones. Log human time, agent effort, render/encoding time, cash and rework separately; unknown values remain unknown. Routine internal previews need no individual commit or Notion update.
- **Evidence:** CP025-VISUAL-BLOCKOUT-V5-2026-11-01.md, CP025-V6-REPORT-2026-11-07.md and CP025-V7-REPORT-2026-11-07.md. The strategy update performs documentation synchronization only; it starts no scene build.
