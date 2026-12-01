# B01–B06 — reusable Blender resources and sources

**Checked:** 2026-12-01  
**Status:** Source research complete; native files and local compatibility untested.  
**Execution entry point:** [Blender laboratory plan](../../director/assignments/BLENDER-COMPETENCY-LAB-2026-12-01.md).

## 1. Recommendation

This note records existing free/open and paid resource candidates, their primary sources, and the small amount of validation still required. B01–B06 are capability categories. Existing resources should supply most example scenes, rigs and methods; custom construction should address a specific remaining gap.

A source listing or a vendor demo establishes availability and provenance, not successful operation in a new environment. No candidate was downloaded, installed, purchased, rendered or accepted by this research. Existing execution scope, approvals and limits remain governed by the parent plan.

## 2. Module-to-resource mapping

Source identifiers resolve to the primary links in section 8.

| Module | Existing candidates | Work that reuse can remove | Remaining local acceptance evidence |
| --- | --- | --- | --- |
| **B01 — lighting/materials** | Official Classroom and lighting demos [S01]; Poly Haven HDRIs/PBR materials [S02] | Building a teaching environment, material library or lighting system from scratch | Reproduce a baseline; make one intentional lighting/material change; save and reopen. Verify the actual render engine and color settings. |
| **B02 — mechanical motion** | Official Chains Compound Collision physics example [S01] | Authoring an initial contact/constraint demonstration | Short sequence with expected contact/constraint behavior and one controlled change. This is a candidate physics exercise, not a verified gear/piston mechanism. Select a more specific source if the actual B02 brief requires it. |
| **B03 — environment** | Poly Haven's downloadable assembled The Shed scene and its constituent assets [S03]; reusable assets under [S02] | Modeling and dressing a complete environment from zero | Dependencies, scale, camera change, renderer compatibility and memory fit on the desktop. An attractive source render does not establish these locally. |
| **B04 — human motion** | Mixamo library character with an applied animation [S06–S07]; Blender Studio Rain/Snow rigs [S05]; Auto-Rig Pro only if necessary [S08–S09] | Custom character construction, basic rig controls, original gait authoring, or a bespoke retargeter, depending on the selected source | Exact action and appearance selection, import integrity, both full arm chains, posed mesh/clothes, foot contact, body/root motion, two full cycles and independent motion review. A rig alone does not provide a march. |
| **B05 — compositing** | Official Lone Monk renderer/Compositor Exposure-node demo [S01]; production shot setups [S04] | Creating the entire node workflow from scratch | Baseline reproduction and a controlled adjustment. The chosen moving subject still needs specific edge, grounding, light and shadow checks. An exposure demo alone cannot clear moving-character compositing. |
| **B06 — integration** | Blender Studio Open Movie shot files/Vault [S04]; official Cosmos Laundromat production demo [S01] | Inventing every part of an example pipeline | Reproduce a small relevant reference and a meaningful variation. Assembly of our selected components remains an integration task. Keep the parent plan's integrated-demo and separate final-march deliverables. |

Select a bounded shot or resource, not a whole production archive. Match versions and dependencies before spending render time. Public catalogue presence is not an assertion that the file is compatible with the current workstation.

## 3. Human marching: choose the combination before choosing more tools

### Preferred first candidate

Choose a character with an acceptable walking/marching performance already applied to its own skeleton, preferably a native Blender scene or a demonstrably matched export. This reduces the number of new mappings and transformations introduced by our workflow.

Mixamo's official documentation establishes a library-character/animation workflow and free access with an Adobe ID, including royalty-free use in commercial films [S06–S07]. **No exact current march clip was selected or visually inspected in this research.** Free access does not mean public domain, open-source service, or unrestricted redistribution of raw assets.

Rain and Snow are openly licensed Blender-native reference rigs. The indexed Rain v4 page identifies Blender 5.2 LTS and CC-BY; Snow v4 identifies CC-BY and a publisher compatibility range [S05]. These are publisher statements, not our Blender 5.3 test results. Neither inspected listing establishes a bundled marching action.

### Paid options

A finished compatible character-and-motion package with demonstrated performance and editable source can remove more shot-specific work than a static model advertised as rigged. No particular paid package has yet been selected or approved.

Auto-Rig Pro is a candidate when the required cast makes retargeting necessary. Its creator's storefront showed **USD 50** on the research date, perpetual use, and optional yearly update renewal at **USD 12.50** after the first year [S08]. The current pricing notice takes precedence over older free-update wording elsewhere on that page; reconfirm at any future purchase.

The developer explicitly warns that automatic source-to-target bone guesses can be wrong and must be checked [S09]. Retargeting software can replace custom tooling; it does not remove pose, orientation, scale, skinning or final-motion validation. Bone mapping and rotation errors are possible integration risks; this research does not establish the cause of any particular previous failure.

### Sequence after the future execution release

1. Preserve the untouched source and record versions, license, provenance and exact file identity.
2. Reproduce at least two full motion cycles before adding new clothes, changing proportions, retargeting, or dressing the scene.
3. Inspect both complete arm chains and the evaluated surface, alongside foot contact, support changes and root motion.
4. Introduce required shot changes incrementally and compare against the preserved baseline.
5. Use retargeting only when a target requirement justifies it. Keep its integration test bounded under the parent limits.
6. Maintain independent clean/seeded-failure QA. A baseline pass belongs to that exact character, motion, configuration and evidence coverage.

## 4. Existing benchmarks and control integrations

### BlenderGym — a research reference, not a complete marching laboratory

BlenderGym is a published benchmark with 245 scenes in five editing categories: geometry, lighting, procedural materials, blend shapes and object placement. Start/goal examples include scene files, scripts, reference images and descriptions [S10].

It is relevant to selecting compact editing exercises. It does not establish human gait, temporal defect detection, clothing integration or full-film competency. Its public code and dataset have **not had reusable license terms established by this review**; verify the applicable terms before copying/adopting them. Do not treat public availability as a permissive license.

Its existing framework/model adapters are not verified against the desktop environment or the proposed current model. No inference should be drawn about Astra 6.2 performance from older published benchmark results. Select a small useful subset if adoption is justified; do not run the full benchmark merely because it exists.

### MCP for Blender — available connection tooling

The community project formerly called BlenderMCP exposes Blender manipulation, Python execution, asset import and visual-inspection functions [S11]. Its documented features establish that control integrations exist, not that it produces accepted motion or supplies independent QA.

Inventory the project's existing local controller first. Add or change the connection layer only for a concrete missing capability. No installation, automatic installer, system configuration change or replacement of the working control path is authorized by this research.

## 5. Meaning of “well tested”

Distinguish three levels:

- **Production provenance:** Blender Studio's source files correspond to actual Open Movies [S04]. This is strong evidence of an upstream working production, within that production's versions and dependencies.
- **Documented/maintained component:** A publisher provides controls, versions, workflows, examples and known limitations [S05–S09]. That supports considering the resource, not certifying our use.
- **Locally accepted combination:** The exact selected files reproduce their expected result and survive our specified changes on the desktop. This level remains unverified for every new candidate in this note.

No native asset file, animation clip or final render was downloaded, opened, executed or visually validated during this research. No local compatibility, speed, VRAM use or successful end-to-end result is claimed. Official indexed pages were used where full webpage access was unavailable; this is source research, not file inspection.

## 6. Minimal acceptance sequence

For a selected resource:

1. Identify the exact source/version, permitted uses, dependencies and expected reference output.
2. Reproduce the baseline in the intended environment before modifying it.
3. Make one controlled change that serves the actual deliverable.
4. Save, reopen and reproduce the changed result; preserve the untouched baseline.
5. Record the exact files, settings, observed result and remaining limitations.

A character test additionally needs both complete arm chains, evaluated surface/clothes, foot contact, body/root motion and at least two full cycles. Independent reviewers should distinguish clean controls from deliberately introduced motion defects, localize findings and state actual temporal coverage. Import success or a generic model response is insufficient.

Use one source for multiple modules when appropriate. Avoid downloading entire production archives, running an entire research benchmark, or adding new tools when the current workflow already supplies the needed capability.

## 7. Executor selection handoff

Read this note during the parent plan's existing readiness assessment. Consult primary sources for the selected candidates or unresolved claims rather than repeating the entire survey. Follow the existing preparation/execution boundary; this note adds no spending or installation authorization.

For each selected resource, record:

| Field | Required content |
| --- | --- |
| Module(s) | Capability requirements covered |
| Exact candidate | Publisher URL, asset ID/release and existing local location if applicable |
| Rights/access | License, attribution, permitted review/redistribution, and actual account availability |
| Compatibility | Stated Blender/engine/dependencies and what has been confirmed locally |
| Baseline/change | Expected reference and the specific adaptation to test |
| Evidence status | Not run, documented upstream evidence, or an actual local result |
| Remaining work | Concrete custom work still needed and why existing resources do not cover it |
| Effort/cost | Candidate price if relevant, incremental work and uncertainty |

Prefer a character with suitable motion already applied to its own skeleton. A static rigged model and a retargeting add-on are different products from a demonstrated character-and-motion package. Select the exact animation before making a delivery estimate.

Treat the earlier estimate as provisional, not required consumption. Keep the parent plan's cumulative limits, independent review and deliverables; no replacement budget or faster completion promise is established here.

## 8. Primary source register

All sources below were checked for this research on **2026-12-01**. Links identify the original publisher/developer. Prices, compatibility and availability are snapshots; verify the selected release before adoption.

| ID | Primary source | Evidence used and boundary |
| --- | --- | --- |
| **S01** | [Blender official demo files](https://www.blender.org/download/demo-files/) | Indexed official listings for Classroom, lighting examples, Chains Compound Collision, Lone Monk, Cosmos Laundromat and animation examples. Per-file licenses/versions differ. Classroom is listed CC0; Cosmos Laundromat CC-BY. Individual terms for every candidate were not established. |
| **S02** | [Poly Haven asset license](https://polyhaven.com/license) · [asset library](https://polyhaven.com/) | Publisher states its HDRIs, textures and models are CC0 and permits commercial use/redistribution. This does not describe other publishers' assets. |
| **S03** | [The Shed: project and scene download](https://blog.polyhaven.com/the-shed/) | Publisher offers the assembled scene built around community assets. No native file or local render was inspected. |
| **S04** | [Blender Studio Vault](https://studio.blender.org/vault/) · [Open Movies](https://studio.blender.org/films/) | Indexed publisher description of production repositories/shot files, frames, audio and FX resources; subscription access. Exact account access and selected asset terms remain to be checked. |
| **S05** | [Rain v4](https://studio.blender.org/characters/rain/v4/) · [Snow v4](https://studio.blender.org/characters/snow/v4/) | Indexed official rig listings, license labels, controls and version statements. Free CC-BY rigs; no bundled march established. |
| **S06** | [Adobe Mixamo FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html) | Free Adobe-ID access, commercial-film usage and humanoid restrictions; Adobe does not provide third-party-software troubleshooting. |
| **S07** | [Adobe Mixamo character/animation workflow](https://helpx.adobe.com/creative-cloud/help/mixamo-rigging-animation.html) | Library characters, applying animation and rigging workflow. No exact current march selection verified. |
| **S08** | [Auto-Rig Pro creator storefront](https://artell.gumroad.com/l/autorigpro) | Rigging/retargeting features and dated base/update pricing. A candidate, not a purchase recommendation or authorization. |
| **S09** | [Auto-Rig Pro Remap documentation](https://www.lucky3d.fr/auto-rig-pro/doc/remap_doc.html) | Source/target setup, mapping and explicit warning about wrong automatic bone matches. |
| **S10** | [BlenderGym project](https://blendergym.github.io/) · [code](https://github.com/richard-guyunqi/BlenderGym-Open) · [dataset](https://huggingface.co/datasets/richard-guyunqi/BG_bench_data) | Published task categories, reference structure, code/data availability. Code/data reuse licensing, current-model support and local execution are not established. |
| **S11** | [MCP for Blender official project repository](https://github.com/ahujasid/mcp-for-blender) | Community control/inspection integration; not affiliated with Blender Foundation. Features were reviewed, not installed or tested in our pipeline. |

## 9. Completion and next step

The source catalogue and recommendations are ready for the executing agent. Exact asset/action selection, per-file permissions, native-file inspection, local tests and independent reviewer calibration remain open. Start by inventorying existing resources and selecting a small number of candidates under the parent plan.
