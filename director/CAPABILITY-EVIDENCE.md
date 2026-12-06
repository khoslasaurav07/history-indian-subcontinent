# Capability evidence register

## Effective 2026-12-06 — B01–B06 and 3D-motion tests retired

The Executive Producer cancelled the entire Blender competency laboratory and final moving 3D scene. All LAB-B01–LAB-B06, LAB-QA-MOTION and LAB-FINAL-SCENE rows below are **historical cancelled proposals**, not pending assignments. They must not be advanced or retested. Keep their former status/technical research for provenance only, not as evidence of success. The existing four evidence levels stay valid for different work: source-grounded 2D maps, diagrams, editing, compositing, reusable non-3D production automation and digital products. Future test packages should use fresh executors and independent review on those non-3D tasks. Prior record-recovery scope remains unchanged. [Decision](../strategy/DECISIONS.md#2026-12-06--stop-3d-motion-creation-and-retire-blender-laboratory).


Date initialized: 2026-12-01  
Purpose: index what the team can reproduce and transfer, with evidence and explicit limits.  
Owner: MAIN maintains the index; the proposed Technical Director maintains technical packages; Independent QA owns scoped acceptance.

Read with the [lesson index](LESSONS-LEARNED.md), [studio roadmap](../strategy/BUSINESS-EXPANSION.md) and the relevant assignment. This complements existing tool-availability registries: a callable tool is not a demonstrated production capability.

## Evidence levels

| Level | Required evidence |
| --- | --- |
| 1 — Knowledge | Checked source/reference, testable method, scope and known failure conditions |
| 2 — Diagnosis | Reproduced defect, localized supported cause, and demonstration of why the previous check missed it |
| 3 — Execution | Correct editable output, successful reopen/reproduction and independent visual/technical acceptance for the exact candidate |
| 4 — Transferable competency | Fresh executor uses the saved package without the originating conversation and succeeds on an unfamiliar meaningful variation inside stated limits |

These levels are evidence labels, not assertions about model training or a permanent increase in model weights. Preserve partial strengths and unresolved limitations separately. A demonstration can establish execution for one case while broader transfer remains unknown.

## Current lab records

None of the new laboratory modules has been run under BLENDER-LAB-2026-12-01. The entries below start as planned tests, not validated capabilities. Earlier project results retain their original scope and are not erased or automatically upgraded.

| ID | Capability and declared boundary | Current evidence/status | Proof required for the next claim |
| --- | --- | --- | --- |
| LAB-B01 | Lighting/material behavior within selected Blender/version and asset family | Reuse research available; lab execution pending | Controlled look/material scene, known failure examples, reproduction and independent review |
| LAB-B02 | One mechanism with timing/contact constraints | Reuse research available; lab execution pending | Reproducible motion plus evidence of timing/contact and a scoped variation |
| LAB-B03 | One coherent environment matching the selected cast | Planning includes complete scene and required background animation; execution pending | Native set, stable environmental motion, actual integrated look and independent review |
| LAB-B04 | Marching on a selected compatible rig/action family | Prior failures and source candidates documented; new pass pending | Full cycles, both arm chains, evaluated clothing/mesh, feet/support and independent motion review |
| LAB-B05 | Subject/environment compositing in the selected treatment | Lab execution pending | Reproducible integration with coherent edges, light, scale, contact and temporal behavior |
| LAB-B06 | Integration/reuse of validated components | Lab execution pending | Reproducible integrated result and one predeclared meaningful variation performed by a fresh executor |
| LAB-QA-MOTION | Reviewer detection of selected critical elbow/phase/rotation failures | Calibration planned; no new calibrated pass claimed | Blinded clean/seeded cases, localized findings, coverage, false findings and held-out variation |
| LAB-FINAL-SCENE | Two-person 6–8-second 1080p24 scene, with required matching environment | Preparation only | Exact final MP4 reviewed throughout, editable scene, permitted dependencies and scoped independent report |
| RECORD-RECOVERY-20261130 | Recover current artifacts, dispositions, exhausted attempts and next owner/action from canonical records | Historical scoped PASS for records recovery; see source below | Does not establish new-scene performance or full V0.6 completion |

Sources: [lab plan](assignments/BLENDER-COMPETENCY-LAB-2026-12-01.md), [reuse research](../research/blender-lab-reuse-20261201/REUSE-RESEARCH.md), [character/scene scope](../research/blender-lab-reuse-20261201/CHARACTER-AND-SCENE-OPTIONS.md), and [actual continuity test](../research/river-path-sharp-20261130-v1/main-review-20261130-v1/CONTINUITY.md).

## Required evidence card

Create/update the card in the existing module or workstream handoff, then link it here. Do not duplicate all media or logs into this index.

| Field | Required content |
| --- | --- |
| Capability and scope | The exact task, supported inputs, intended output and explicit exclusions |
| Status / level | Planned, in validation, independently passed within scope, failed/blocked or superseded; highest level actually evidenced |
| Provenance | Source commit; Blender/add-on, rig/action, tool and relevant model versions; immutable candidate/output identifiers |
| Rights and dependencies | Exact files and retrieval manifest; internal use, commercial-render and source-redistribution status recorded separately |
| Executable example | Editable scene/script, reproducible commands, parameters, working directory and expected results/tolerances |
| Failure knowledge | Applicable lesson IDs, known-bad example, supported diagnosis, detector/review that catches it |
| Independent review | Reviewer, exact candidate, evidence, timestamps/frames where relevant, coverage gaps and unresolved defects |
| Reproduction | Fresh opening/run result; missing dependencies and any manual intervention |
| Transfer | Unfamiliar scoped task, fresh executor input package, observed result and allowed effort/attempt budget |
| Resource evidence | Active agent effort, creator minutes, input/cached/output tokens when exposed, cash, renders/waits and attempts; unknown stays unknown |
| Reuse boundary | What can safely be reused from the evidence; conditions triggering a retest |
| Next action | Owner, outstanding issue and specific successor test |

Record concise decisions and evidence. Hidden reasoning transcripts are not a required artifact.

## Applying the evidence

Before work, the executor retrieves applicable lesson IDs and capability cards and records the version/scope match. Reproduce a known-good starting point when required by the assignment or changed dependencies. Use the known-bad examples to test that the relevant check still detects the documented failure.

During work, preserve candidates and supported findings. QA findings must be applied and retested on the successor candidate; a previous pass belongs to its original artifact and scope.

At handoff, update the evidence card and relevant lesson once. A fresh executor should be able to recover the files, permitted next action, attempts and supported method from durable records. Test actual production transfer separately from record recovery.

For a Level 4 claim, vary something that exercises the capability. A cadence/body-proportion change within a compatible rig proves narrow transfer. A different rig must be tested before claiming transfer across rigs. A material software/add-on/input change triggers a scoped retest; do not broadly re-run unrelated tests.

For V0.6, also compare against a relevant prior baseline to establish measurable benefit. If a comparable baseline is unavailable, record transfer evidence and leave the benefit and milestone status open. For V0.7, separately compare specialist coordination against the relevant simpler workflow.

The first B04 gate and all learning/review work count inside the released programme limits. Do not start extra experiments or expand a cap merely to raise an evidence level.
