# Character and complete-scene options for the marching test

Date: 2026-12-01  
Plan: [BLENDER-LAB-2026-12-01](../../director/assignments/BLENDER-COMPETENCY-LAB-2026-12-01.md)  
Status: creator-approved planning requirement; execution, purchases and local verification remain unreleased.

## Creator's scene requirement

The creator said: “we need to build entire scene including background animated if using mixamo or other character other than superhives realistic combo but that's fine. The reason is realistic background with cartoonish human isnt going great”.

Apply this as follows:

- For Mixamo or any other non-Superhive character choice, including retaining the current Nodeaxis cast, deliver the entire scene with an animated environment whose visual treatment matches the selected humans.
- The Superhive realistic combo may reuse the existing realistic setting when the combined result meets the chosen target. Reuse is conditional on appearance, scale, light, materials, grounding and motion quality.
- Select style from the actual character and reference, not its vendor label. Mixamo is a library/service, and a specific character may be stylized or more realistic. The Superhive label alone does not establish visual coherence.
- The final environment is part of the deliverable and acceptance. A plain diagnostic floor, a still replacement backdrop or camera movement alone does not satisfy the non-Superhive animated-environment requirement.
- This is an amendment to the separate Blender R&D plan. Preserve the current history-production strategy and the single future execution go.

## Bounded complete scene

Keep the approved two-person, 6–8-second, 1920×1080, 24 fps marching target with both arm chains and feet inspectable. Use one bounded outdoor setting, with the river path as the working candidate, rather than a large world.

The set includes the visible ground/path, appropriate terrain, vegetation, water where used, sky/background, materials, lighting and contact shadows. Use existing permitted assets and adapt them to one consistent treatment. “Build the whole scene” does not require modeling every asset from scratch.

Provide visible, motivated environmental animation: for a river-path candidate, a gentle vegetation breeze and water/ripple movement are suitable starting points; cloud or atmospheric movement is optional. Only elements that should move need animation. Keep background movement restrained enough to preserve readable marching and avoid concealing arm/foot defects. Prefer simple controllable animation over unnecessary simulation.

This planning range excludes crowds, complex fluid simulation, elaborate camera choreography and new historical costumes. If an exact historical wardrobe or substantially more elaborate setting is required, re-estimate before release. Do not silently add these requirements or imply historical accuracy from a generic set.

The editable scene and dependency/retrieval manifest must include the environment, its animation and the settings required to reproduce the export.

## Internal checks and minimal creator involvement

1. Keep the early B04 motion/reviewer proof on a cheap diagnostic setup. It is not the final scene. The existing six-active-hour / one-million-token initial gate still covers setup and this proof.
2. After the motion gate passes, create an inexpensive integrated look frame and a short environmental-motion preview. Film Director and independent QA assess the actual characters, setting, shading, scale, palette, light and contact together against the agreed reference. This is an internal checkpoint, not a new routine creator approval.
3. Use the chosen environment in B03 and other relevant modules, then the final shot, where it meets each module's separate evidence requirements. Count actual shared construction once.
4. Independently inspect the exact final MP4 throughout its duration. Reject incompatible character/background treatment, floating/disconnected shadows, environmental flicker or clipping, distracting motion, and the existing critical gait/rotation/deformation defects.
5. A numerically clean rig is insufficient for the complete-scene pass. Preserve every candidate, the final editable scene, reproducibility evidence, localized findings and remaining coverage limits.

The desktop readiness report must name the character, motion, scene style, proposed environmental movement, reusable assets and the whole-scene resource estimate. MAIN owns routine choices after the single release; the creator should not have to select every shrub, shader or intermediate render.

## What the three options actually provide

### Mixamo library character with an animation applied to that character

Adobe documents choosing a library character, previewing/applying an animation and downloading the result. Its FAQ describes free availability with an Adobe ID and commercial use of the supplied characters and animations.

Engineering implication: this is the simplest of the three proposed motion paths because it can begin with a matched character/action. It does not establish that every library character suits the desired appearance, that a suitable march has already been selected, or that an exported clip needs no Blender cleanup. Applying Mixamo motion to our separate current character is a different integration route.

Primary sources:

- [Adobe Mixamo FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html)
- [Adobe character rigging and animation workflow](https://helpx.adobe.com/creative-cloud/help/mixamo-rigging-animation.html)
- [Adobe animation selection](https://helpx.adobe.com/creative-cloud/help/animate-characters-mixamo.html)

### Current Nodeaxis Indian Man In Kurta

The repo records an imported source with 73 bones, 66 head morphs, weighted eyes/fingers, a separate weighted outfit and an included vendor animation. Our implementation disabled that animation and fitted the replacement to the previous V6 pose/motion arrangement. Earlier walking combined CMU reference measurements with custom authored motion and IK. Thus the failed delivery does not prove that the original source rig is inherently defective.

The current source lacks a complete hidden torso/leg surface beneath the outfit, which limits clothing changes. The documented f60 correction failure and the later final-cut backward-elbow report must remain distinguished: the latter has not been independently remeasured. Existing project handling excludes this source/derived imagery from Gemini; inspect actual rights before changing that boundary.

Before further patching, allow a short inspection of the untouched source and vendor animation. Its suitability as a walk/march remains unknown. The estimates below refer to recovery of the modified current setup; a clean usable original action could lower them.

Canonical evidence:

- [Source import and animation replacement](../river-path-sharp-20261130-v1/f60-photo-study-20261130-v1/FILM-DIRECTOR-F60-HANDOFF.md)
- [Walk construction](../river-path-sharp-20261130-v1/WALK-HANDOFF.md)
- [Clothing/body geometry limits](../river-path-sharp-20261130-v1/wardrobe-kurta-f60-20261130-v1/KURTA-WARDROBE-HANDOFF.md)
- [Confirmed intermediate forearm correction failure](../river-path-sharp-20261130-v1/f60-photo-study-20261130-v1/INDEPENDENT-QA-F60-TWO-ACTORS-v2.md)
- [Final trial and review limits](../river-path-sharp-20261130-v1/final-march-coin-20261130-v1/STAGE-CHECKPOINT.md)

### DanilGOE Superhive realistic male/female bundle

The listing advertises male/female customization and more than 280 combined blendshapes, with ARKit facial controls. Those features concern appearance/expression; their counts do not prove locomotion quality.

The creator's detailed package instructions specify Blender 5.2 and contemporary clothing. They disclose legacy driver warnings and an FBX assistant helper that does not export animations; this is a helper limitation, not an assertion that Blender cannot animate the characters. No tested matching march, mapping preset or successful Blender 5.3 gait was established in this research. Full usable body geometry beneath removable clothing also remains a local verification item.

Superhive displayed USD 129.99 Standard, 259.99 Commercial and 519.97 Studio when checked on 2026-12-01; checkout and exact entitlements must be verified before purchase. No purchase is authorized by this note.

Primary sources and earlier research:

- [Exact Superhive product](https://superhivemarket.com/products/realistic-male--female-character-creator-bundle--rigged--280-blendshapes--arkit-52--blender-add-on)
- [Creator's detailed package instructions](https://danilgoe.itch.io/realistic-character-creator)
- [Product FAQ](https://superhivemarket.com/products/realistic-male--female-character-creator-bundle--rigged--280-blendshapes--arkit-52--blender-add-on/faq)
- [Existing paid-cast shortlist](../river-path-sharp-20261130-v1/f60-photo-study-20261130-v1/PAID-CAST-SHORTLIST-v1.md); its older prices are historical.

## Revised planning ranges

These are engineering estimates, not measured Astra 6.2 throughput or guaranteed times to a PASS. Assume a working desktop/toolchain, existing suitable motion, provided clothing, reusable environment assets and the bounded scene above. Include builder/reviewer work, relevant corrections and final handoff. Passive render/queue waits are additional elapsed time.

| Option | Initial technical motion proof | Earlier simple-scene total | Current complete-scene total active effort | Total model-token planning range |
| --- | --- | --- | --- | --- |
| Mixamo library character + matched motion | 2–5 hours | 6–12 hours | 12–24 hours | 0.6–1.6 million |
| Current modified Nodeaxis character | 6–12 hours | 14–30 hours | 22–46 hours | 1.3–3.6 million |
| Superhive bundle + acquired motion, retaining a suitable existing realistic set | 4–9 hours | 10–22 hours | 10–22 hours, conditional on useful set reuse | 0.6–1.8 million |

The complete-scene total includes the initial proof; do not add the two. Mixamo and the current cast now explicitly include building/adapting a coherent animated environment. The Superhive row preserves the creator's exception: no full environment rebuild is assumed when the existing realistic set works. It still includes integration and independent visual QA. If that route also needs additional environmental animation/adaptation, allow roughly 14–32 total hours / 0.9–2.5 million tokens; a substantially new realistic set would require its own estimate.

The added non-Superhive environment allowance is approximately 6–12 hours for Mixamo and 8–16 for recovery of the current cast. These broad ranges reflect uncertainty, not measured differences between vendors.

Token ranges include builder/reviewer usage and are particularly uncertain. Do not derive an hourly token rate or API bill from them. Keep provider usage categories and actual measurements separate.

### Relation to the B01–B06 programme and caps

The ranges above describe the standalone final scene, not the whole laboratory. Relevant scene construction and common QA/calibration can be reused across lab modules and the final scene; do not charge or estimate identical work twice. Reuse does not waive a module's separate acceptance evidence.

The original simple-scene estimate is superseded for non-Superhive choices. The original overall 30–60-hour / 3–8-million-token forecast is not a new guarantee for this expanded scope. The desktop readiness report must reconcile the selected path, shared work and remaining programme effort.

The proposed first-stage cap remains six active hours / one million cumulative tokens; the proposed overall ceilings remain 60 active hours / eight million cumulative tokens, subject to the previously required supported metering and single release. This amendment increases neither cap. If a route cannot fit, report the conflict before release or stop at the applicable cap during authorized execution; do not silently extend it.

## Decision implications

Mixamo remains the strongest candidate for a low-complexity motion baseline. With a complete animated environment included, its earlier overall delivery-time advantage narrows. The Superhive route may save setting work if it truly fits the existing realistic scene, while retaining unverified body-rig/motion integration risks.

Choose the full character–motion–environment–review combination in desktop preflight. Prioritize a coherent finished scene and a reproducible motion pass. No asset purchase or vendor label substitutes for that proof.

## Verification status

Checked canonical Git records and primary product documentation. No native character file, new scene, full motion clip or purchased package was tested in this planning session. Local performance, exact gait quality, package compatibility and final-scene acceptance remain open.
