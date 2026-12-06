# Blender laboratory — Google Cloud execution addendum

## CANCELLED — 2026-12-06 · CLOUD PROPOSAL ARCHIVED

The Executive Producer has cancelled the B01–B06 Blender/marching/3D-motion programme. This optional cloud-controller, GPU, Drive and VM proposal has **no active preflight or provisioning authority** and must not be used to restart the lab. Preserve this file as prior research only; no upload, VM, GPU rental or new expenditure. Generic cloud tools remain separately assessable for unrelated proven non-3D needs. [Decision](../../strategy/DECISIONS.md#2026-12-06--stop-3d-motion-creation-and-retire-blender-laboratory).


## Superseded default — desktop retained · latest clarification on 2026-12-01

The creator clarified that Google AI Pro/AI Studio assistance motivated the Google proposal and that keeping the desktop on is acceptable. Follow the current direction at the top of the [parent lab plan](BLENDER-COMPETENCY-LAB-2026-12-01.md): local controller and Blender, optional Google model assistance, optional Colab batches, and no default separate VM rental or full Drive migration.

The cloud architecture and cost research below are preserved as fallback research. Their desktop-off premise and cloud-first recommendation are historical, not the active execution route. No cloud resource, upload or production run has been released. The single future go-ahead and existing lab gates remain.

**Plan ID:** BLENDER-LAB-CLOUD-2026-12-01
**Status:** RESEARCH RECONCILED / PROPOSED CLOUD ROUTE — no cloud resource created, no media transferred, no production release.
**Parent:** [B01–B06 laboratory and marching-shot plan](BLENDER-COMPETENCY-LAB-2026-12-01.md). Its quality gates, bounded attempts and one-go operating model remain applicable.

## 1. Latest creator direction

The creator asks to run the programme on Google Cloud so the desktop can be switched off, proposes transferring project files through Google Drive, and directs MAIN to reuse the existing Git research. This addendum replaces desktop-only execution as the proposed route. The desktop is needed for the initial file inventory and upload; production should be controlled and executed in the cloud after a verified handoff.

This is preparation. Account/project selection, private storage destination, actual quota, asset handling and a concrete cash allowance must be known before the single execution go. Do not interpret a feasibility question as permission to incur open-ended cloud charges. Do not silently amend AGENTS.md's filesystem rules: the final scoped release must identify the authorized cloud project, VM working root and private storage locations. Preserve Windows originals and prior production decisions.

## 2. Existing repository work to reuse

| Existing source | Verified content | Status / implication |
| --- | --- | --- |
| [MAIN production-method review, 29 November](../pilots/DIR-05/MAIN-PRODUCTION-METHOD-REVIEW-2026-11-29.md), section Portable work and Google services | Private Drive handoff packages; GitHub for source/manifest; relative paths, dependencies, versions and hashes; restore proof; same-region Cloud Storage/Compute Engine when justified; runtime and retained-disk cost controls | Existing research/design. Reuse it; do not repeat the broad tool survey. |
| [Cloud setup agent brief](../../chat-starters/11-bengal-cloud-render-setup.md) | Private Colab notebook proposal, L4 first, A100 only for demonstrated need, pinned Blender, actual GPU verification, EEVEE/Cycles checks, batch persistence and fresh-runtime recovery | A setup assignment, not a successful cloud run or benchmark. |
| [Full Bengal assignment](DIR-05C-BLENDER-FULL.md) and dated STATE/HANDOFF entries | Local production was independent of optional parallel cloud setup | Historical release scope. Does not release the new lab or a billed VM. |

The November 29 review recorded **6,206 files, 6.69 GiB and 44 Blender scenes in the generated folder alone**, excluding links. This is an old partial inventory, not today's complete project size.

Current canonical main was scanned by path and content, and relevant cloud commits and cloud/colab branch-name searches were inspected. No completed Colab notebook, live L4/A100 benchmark or cloud recovery result was found committed on main. These may exist on the desktop or an unrelated branch; the initial inventory must look for prior work before creating replacements. A separately discussed `cloud_gpu_review.md` is known from prior conversation but was not located in canonical main.

## 3. Recommended architecture for desktop-independent execution

Use one standard on-demand Compute Engine Linux VM as the initial simple configuration. Run both the agent controller and Blender on it. Start with `g2-standard-8`: one NVIDIA L4 (24 GB GPU memory), 8 vCPUs and 32 GiB RAM, subject to compatible drivers, zone capacity and approved quota. Use supported persistent disk storage for the working tree and checkpoints. Size it after inventory; do not preallocate large speculative storage. L4 is a starting recommendation, not a measured speedup over the RTX 5060.

Roles of storage and execution:

- GitHub: code, plans, compact evidence, dependency manifests and version history.
- Private project Google Drive folder: initial versioned transfer packages and creator-facing review copies.
- VM persistent disk: active Blender files, caches, rendered frame batches, agent session checkpoints and logs.
- Optional private same-region Cloud Storage bucket: durable machine-to-machine packages if repeated large transfers justify it. Select one authoritative store per binary version and avoid unnecessary duplication.
- Cloud agent controller: runs the bounded lab stages and independent review, writes checkpoints, handles routine resumption, and stops on exhausted budget or a material gate.

Blender supports command-line background rendering. A cloud-resident Codex CLI/non-interactive workflow is a candidate controller; OpenAI documents JSONL events, usage fields and resumption. Verify the installed version, available model, account entitlement, review tools and metering in the actual environment. Astra is accessed as a model service; the Google GPU runs Blender. Google GPU credits do not automatically pay for OpenAI model usage.

A process tied to a desktop terminal would not meet the requirement. The initial acceptance test must disconnect the desktop/interactive client and show that the cloud controller advances the next job, persists results and can be reconnected to. Use a supervised process and persistent checkpoints; no heavy multi-service orchestration is needed for this initial programme.

## 4. Colab entitlement versus persistent Compute Engine

Google AI Pro currently advertises 200 Colab compute units per month and a separate $10/month Google Cloud credit through eligible linked Google Developer Program benefits. The user's actual active balance and redemption remain unverified. Compute units are not fixed guaranteed L4/A100 hours and are not an unlimited Compute Engine allowance.

Colab is useful for bounded, recoverable render or reconstruction batches. Its documented resource availability and runtime limits remain, including possible termination when units run out. The FAQ describes generally up to 12-hour runs and up to 24-hour continuous execution for eligible Pro+ use with sufficient units; do not infer that Google AI Pro grants Pro+ background execution.

For the creator's priority of minimal involvement and multi-stage execution with the desktop off, MAIN recommends a persistent standard VM for the controller and initial Blender work. Spot/interruptible capacity is not the initial default. Colab can be evaluated later for bounded worker jobs if its actual unit allowance reduces total cost without adding operator burden.

## 5. Transfer the project safely and completely enough to reproduce

The creator's proposal to move files through Drive is workable. Prepare a versioned copy; keep the desktop originals. Reuse the earlier review's package strategy instead of a delete-propagating mirror.

1. Desktop agent inventories the authorized project and identifies current/irreplaceable native assets, media, prior failure evidence, linked dependencies and any already prepared cloud notebook/scripts. Preserve uncommitted source changes separately from the clean Git checkout.
2. Build a transfer manifest containing relative path, byte size, SHA-256, source version, purpose and applicable handling restriction. Include all required `.blend`, rig/action, texture, linked-library, font, audio/video and cache dependencies needed to reproduce the selected work.
3. Keep credentials and authentication caches out of the media archive. Recreate platform-specific executables, environments and drivers from recorded versions on Linux. Rebuildable intermediates may remain on the desktop with explicit manifest exclusions; do not delete them. If a fuller archive is requested, inventory it separately rather than mixing it with the active render package.
4. Resolve asset handling before upload. The [Nodeaxis wardrobe handoff](../../research/river-path-sharp-20261130-v1/wardrobe-kurta-f60-20261130-v1/KURTA-WARDROBE-HANDOFF.md) records a local-only project handling boundary for the kurta source and derivatives. That record is not proof that all NoAI licenses prohibit cloud storage or inference. Inspect exact applicable terms and distinguish private storage, conventional cloud rendering and external AI inspection. Quarantine unresolved items from the transfer; prefer a cleared compatible rig for the new lab.
5. Upload to the approved private project folder using versioned names and resumable transfer; compare manifest/hashes after retrieval. Do not enumerate unrelated Drive contents or make a public sharing link.
6. Restore on the approved VM persistent disk, check required relative paths, linked resources, Blender/add-on/color settings and actual GPU selection. Re-render an approved matched test frame and inspect the exact result before advancing. Do not assume that a successful file upload establishes a working scene.

The original cloud brief limited uploads to approved scene packages and expressly discouraged whole-tree mirroring. The proposed broader project migration is a new, explicit scope item for the final single release; preserve the original brief as historical evidence.

## 6. Reliability and cost controls

Cloud execution removes dependency on the desktop's power, but does not guarantee uninterrupted computing or correct animation. Standard GPU VMs can stop for host maintenance. Persist completed frames, exact settings and agent task state; restart only missing work after validating existing hashes. Perform one controlled recovery test inside the early allowance. Avoid irreplaceable data on Local SSD.

Configure STOP at a declared deadline and preserve disks. Google supports duration and absolute termination-time limits; a duration resets after restart, while an absolute deadline prevents restarting past it until changed. Track cumulative cloud running time across restarts as well as active agent effort. Do not use DELETE or automatic disk deletion under the project's no-deletion rule.

Cloud budget notifications are not a substitute for runtime limits. Google's newer spend-cap budgets also do not stop ongoing fixed compute/storage resources. Include retained-disk, network/IP and other persistent charges in the total estimate, and stop compute when the stage stops or the controller cannot proceed. Retention costs continue after compute stops.

## 7. Cost examples checked 1 December 2026

Official on-demand bundled `g2-standard-8` price used for the US/Iowa example: **$0.853624312 per running hour**. This includes the listed VM CPU/RAM/GPU; do not add a second GPU fee.

| VM running time | Compute only, USD |
| --- | ---: |
| 6 hours | $5.12 |
| 30 hours | $25.61 |
| 60 hours | $51.22 |
| 120 hours (five continuous days) | $102.43 |
| 240 hours (ten continuous days) | $204.87 |

These are arithmetic illustrations, not a full quote. They exclude storage/snapshots, transfer and IP charges, optional workstation/OS licensing, agent/API usage, assets and taxes. Total project size and actual VM uptime are unknown. The lab's 30–60 active-hour estimate is not the same as 30–60 billable VM hours. No cash allowance has yet been authorized.

Preserve the parent plan's proposed early 6-hour/1M-token gate and overall 60 active-hour/8M-token ceiling, subject to verified enforcement. Migration/bootstrap work needs an explicit allocation in the final resource ledger; do not hide it outside the budget. Cumulative tokens cover all in-scope agents/providers with clearly identified counting semantics. Retrospective logs alone do not establish a strict pre-call cap.

## 8. What the creator supplies once

- Google Cloud project/billing context: identify the intended project, or say that only Google AI Pro/Colab currently exists. Account sign-in, billing enrollment and any required consent belong to the account holder.
- A private Drive project-folder destination and permission for the reviewed transfer package. No public link or credentials in chat.
- A total cloud-infrastructure cash ceiling, separate from asset purchases and model/API allowances. Existing credit eligibility is checked before counting it toward the budget.
- Only exceptions to the parent plan's proposed rig freedom and visual target.

The desktop/cloud setup agent owns inventory, packaging, quota inspection, configuration proposal, portability checks and the recommended asset/method selection. Return one consolidated readiness report and one concrete release package. The later single go can cover the authorized upload, VM setup, cloud operating root, bootstrap tests, lab and final shot with internal continuation/stop rules. No approval per render or per module.

## 9. Sources

Repository evidence is linked above. Current public references checked for the new desktop-independent requirement:

- [Google AI Pro benefits](https://support.google.com/googleone/answer/14534406?hl=en).
- [Colab FAQ](https://research.google.com/colaboratory/faq.html?hl=en).
- [Google accelerator-optimized machine specifications](https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines).
- [Google accelerator-optimized pricing](https://cloud.google.com/products/compute/pricing/accelerator-optimized).
- [GPU host maintenance](https://docs.cloud.google.com/compute/docs/gpus/gpu-host-maintenance).
- [VM runtime limits](https://docs.cloud.google.com/compute/docs/instances/limit-vm-runtime).
- [Spend-cap budget limitations](https://docs.cloud.google.com/billing/docs/how-to/budgets-spend-caps).
- [Blender command-line rendering](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html).
- [Codex non-interactive execution, usage and resume](https://learn.chatgpt.com/docs/non-interactive-mode).
- [Codex authentication](https://learn.chatgpt.com/docs/auth?surface=cli).
