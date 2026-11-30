# Riverbank march · one more fixed-camera test

**MAIN recommendation, 30 November 2026.** Give the current cast one more attempt. Prioritize the transfer of weight and the lead’s expression. Reuse the saved set, cast and animation capture. Use the earliest failed check to choose the external replacement. The budget proposed here is one preflight batch of poses, one 88-frame candidate if preflight passes, and $0 in new assets or render services. Set a working timebox of 90 minutes of hands-on diagnosis and setup before deciding whether to switch. This is a proposed limit, not a measured production estimate. The previous motion render took about four minutes on the RTX 5060. This assignment produced a plan; no new scene, render, download or installation was made.

## What the new candidate has to fix

The Executive Producer saw sliding and a mismatch between forward speed and stride, rigid shoulders and arms, flat skin and clothes, and sharp, high-contrast people against a softer riverbank. These are acceptance findings on the delivered film. Human Eye measured about one horizontal pixel of sandal movement in two loaded intervals. Independent QA found the pelvis passing the heel at f23–29 and f37–42. Those checks localize two working parts of the shot. They leave the speed of the swing, the transfer between feet, the feeling of taking weight and the other feet open. The previous lead’s glance across f37 had no identifiable destination. The white shorts cut into the red tunic silhouette at f32, f60 and f87. The first pass here used those written reviews and inspected source code; it did not reassess the pictures. [Human Eye](human-eye-review-v1/HUMAN-EYE.md) · [Independent QA](independent-qa-20261130-v1/INDEPENDENT-QA.md) · [Earlier method proposal](NEXT-PERFORMANCE-METHOD.md)

### 1. Establish the comparison in the current scene · Film Director and compositor

Keep the fixed original SHARP view, both actors, the dry walking lane, 1032 × 576, 24 fps and f0–87. Start with the saved transparent foreground sequence and plate. Compare the existing composite against a conventional alpha-over on a representative face, sleeve and shoe at f37 and f60. This costs no new 3D render. Inspect the stored alpha alone, and composite over both a dark and a light diagnostic background. The existing Python blend keeps low alpha inside a three-pixel expansion of nearly opaque pixels or a screen-defined ground region. That can change antialiasing, wisps and shadows. The A/B tells the compositor which edge defects originate in the matte. Preserve the old look as the control.

For scene work, use a versioned copy inside the study with a new output directory. The active scene shares objects with an older scene in the file. Check material, mesh, armature and action users before editing; make the candidate data local where needed. The existing renderer is pinned to the old blend and output folder. Adapt a versioned entry point with explicit input and output checks. [Scene builder](walk_scene.py) · [Foreground renderer](render_walk.py) · [Current compositing code](compose_walk.py)

### 2. Rebuild the walk from the captured body · Film Director and animator

1. Use M02 / CMU 82_08. The builder computes joint rotations, discards them after forward kinematics, and uses only a small wrist-track correction over procedural arm swings. Both actors share a 28 mm peak-to-peak bob and nearly the same elbow shape. Retain the captured root, pelvis and thorax rotations and relative clavicle, elbow and wrist motion. Convert the BVH axes and rest pose into the V6 rig’s local bone bases; sample at source time and maintain quaternion continuity. Compare one full left/right cycle against the capture before mapping the whole take.
2. Match contacts to the dry path. Measure each actor’s **distance traveled per same-foot cycle ÷ cycle duration**. Use one owner of forward travel. For an in-place action, animate travel along the path at the fitted speed. For a translating action, extract or use the root displacement once. Double-driving the root with a path constraint or stretching an NLA strip independently of travel will reintroduce sliding. Prefer a continuous section of the take if it covers the shot. At a loop seam, join equivalent support phases.
3. Retain the current heel and forefoot anchors where verified. After updating pelvis and chest, transform each world-space contact target through the evaluated rig transform before solving the leg. Let the opposite knee pass, the pelvis rise on support and the trailing foot push away in the source rhythm. Refit targets if leg length or ground height changes. Measure the **same mesh vertex** during each loaded heel/forefoot interval and its position relative to a stationary dirt feature. Report roll, occluded samples and any reach clamp separately. Prioritize lead f24–28 and f38–42, then opposite support f50–55 and f64–69, both follower feet, and each transfer.
4. Give the lead something to see. Use the existing notch below the right-hand reeds, around delivery pixel (872, 440). Eyes pick it up first if usable eye controls exist, then head and upper chest settle through f37. Release after f45 and return to the track by f60. The follower checks the lead’s shoulder around f40–49, checks pace and shortens an arm swing. Give the lead and follower different carriage and responses. Have an unbriefed reviewer identify the target and what the follower did from one silent viewing. [M02 movement card](../../production/generated/movement_library_v1/HUMAN-MOVEMENTS-v1.json) · [L018–L020](../../director/LESSONS-LEARNED.md)

### 3. Fit ground, shadow and light together · Lighting artist

The saved walk uses a fixed SHARP **raster** behind Cycles actors. It already has a 60 m flat catcher placed 0.6 mm below the nominal support, a warm sun at energy 3.15 with a 9° angle, and cool world fill at strength 0.67. Start from these values and measure what they do. The image shows dirt relief, but a single photograph supplies no surveyed foot elevations.

Fit a low-resolution mesh along the walking corridor to the visible broad crown and fall of the path. Use only defensible slopes, keep a smooth landing patch around each verified sole and project the mesh back into the source camera. Raycast each planted heel and forefoot onto this ground. The IK surface and shadow receiver must coincide at contact apart from a small, checked numerical bias. Pebbles belong in the plate; copying luminance into terrain height will make shoes hop. At f37 and f60 check contact shadow attachment, direction, penumbra and fade against nearby relief or rooted reeds. If shadow direction is ambiguous, state the range and choose the version that reads consistently across both people.

Start in Cycles with transparent film. Render the cast beauty and alpha separately from the shadow-catcher contribution. Set key direction first, then sun angle for penumbra, sky strength for shadow density, and finally key/fill color. The previous six-sample denoised render is a speed baseline. Compare a small face/hem region at higher samples if denoising wipes out detail. Record peak VRAM and time before committing both actors. For this locked camera the existing plate already supplies distant depth. Add a camera-aligned holdout only for a real foreground occluder. A moving camera or visibly changing set illumination is the reason to test a live PLY workflow. [Blender passes](https://docs.blender.org/manual/en/latest/render/layers/passes.html) · [Blender’s native splat implementation](https://code.blender.org/2026/10/splatting-the-gaussians-into-blender/)

### 4. Improve garment shape, then surface and skin · Cast artist

Correct the tunic/shorts fit over both rising thighs and the sleeve/forearm through the belt crossing. Inspect lead f32/35/60/87 and follower f25/57/81–83, with f37/64 as contrasting settled poses. Check the lead cuff at f21–25, f45–53 and f73–81. Use weight painting or restrained pose-driven corrective shapes before considering full cloth simulation. Keep broad folds at the belt, elbows and loaded hip; the silhouette and changing highlights read at this distance. The local joined-sleeve experiment offers a pattern; its rig names and remaining lower-garment intersections require a V6-specific fit. [Prior garment-fit method](../room-desk-view-synthesis-20261130-v1/token-cast-wardrobe-fit-v1/fit_joined_tunics.py)

Inspect the materials that actually feed the output. Earlier cast builders already supply sheen, bump and complexion detail. At a 200–350-pixel body height, prefer a readable difference between tunic, sash and shorts over larger procedural pores or a coarse weave. Use UV-mapped woven roughness and tangent-space normal or fine height, initially 1K for the shared clothing sample. Set data maps to Non-Color, albedo to sRGB. Scale the weave to the garment, keep the established dyes, vary roughness on the broad folds, and look for moiré or shimmer through swing. A licensed neutral weave can be tried immediately during execution, recolored for the approved wardrobe. Sorting out the exact historical fiber remains a separate judgment. [Poly Haven Rough Linen](https://polyhaven.com/a/rough_linen) · [CC0 terms](https://polyhaven.com/license)

Preserve each actor’s complexion. Add subtle regional roughness at forehead, nose and cheek and broad tonal variation across face, hands and ears. Check the actual head scale before changing Principled subsurface weight, radius or scale. Compare the lit cheek and shadow-side ear with the same sun and exposure. Reject waxy ears, chalky highlights, swimming noise or lost eyes. Borrow the existing skin look’s stable mapping and regional controls selectively. The prior asset uses a different character. [Local skin study](../room-desk-view-synthesis-20261130-v1/human-appearance-study-v2/APPEARANCE-HANDOFF.md)

### 5. Match the camera image · Compositor

Build this graph in the versioned scene. Use one linear working space and one display transform. The current reference used Standard. Treat the photographic PNG as sRGB and multilayer EXR passes as scene-linear data. Resize the plate once to delivery framing.

```text
SHARP plate → linearize/resize → multiply by shadow-only factor ──────┐
cast beauty + alpha → cast-only tonal/color adjustment → premultiply │
                    → matched lens softness on RGBA ────── Alpha Over → output
```

Verify a neutral shadow factor of one outside the receiver and a clean actor alpha. A separate actor beauty/holdout arrangement may be needed to avoid including the shadow in both branches. Compare lit skin, shade under the chin, the tunic’s deepest fold and the near dirt in matched lighting. Adjust cast black level, midtone, saturation and daylight warmth separately. Color-correct unassociated RGB when the operation requires it, then reassociate once. Compare the 10–90% edge transition on the sleeve and at a bank detail of comparable apparent depth. If a mismatch remains after matte repair, try fractional-pixel optical softening on premultiplied RGB **and** alpha. Keep the near eyes and shoe readable and the halo-free outline intact.

For the sharp gait diagnostic keep motion blur off. For the final candidate, only add sampled deformation blur if the captured edge calls for it, comparing the moving hand with the loaded shoe. For example a quarter-frame shutter at 24 fps is about 10.4 ms. Check subframe poses at wrist and sandal. Avoid compounding render and vector blur. Keep source-camera depth of field for the initial test; the water and trees already contain baked softness. A single actor Z pass cannot supply the missing background depth. For a later live-splat test, separately verify occlusion at reeds, foreground focus, transparent boundaries and the difference between camera and deforming-mesh blur. [Alpha Over](https://docs.blender.org/manual/en/5.0/compositing/types/color/alpha_over.html) · [Blender 5 compositor API](https://developer.blender.org/docs/release_notes/5.0/python_api/)

### Blender Python starting point

The first block runs in the existing walk scene and reports settings without saving or rendering. The second is for the candidate copy and sets up pass availability. The artist still has to fit the receiver and isolate the passes.

```python
import bpy

scene = bpy.context.scene
layer = bpy.context.view_layer
print(bpy.app.version_string, scene.name, scene.camera.name, scene.render.engine)
print(scene.frame_start, scene.frame_end, scene.render.fps, scene.view_settings.view_transform)
for obj in scene.objects:
    if obj.type == "ARMATURE":
        print(obj.name, [b.name for b in obj.pose.bones if "eye" in b.name.lower()])
    elif obj.type == "MESH" and obj.is_shadow_catcher:
        print("Receiver", obj.name, obj.matrix_world.translation)
    elif obj.type == "LIGHT":
        print("Light", obj.name, obj.data.type, obj.data.energy)
```

```python
# In the new working copy, after fitting the receiving mesh.
receiver = next(o for o in scene.objects if o.type == "MESH" and o.is_shadow_catcher)
scene.render.engine = "CYCLES"
scene.render.film_transparent = True
receiver.is_shadow_catcher = True
layer.cycles.use_pass_shadow_catcher = True
layer.use_pass_z = True
scene.render.image_settings.file_format = "OPEN_EXR_MULTILAYER"
scene.render.image_settings.color_depth = "16"
scene.render.use_compositing = True
# Blender 5.x: assign a CompositorNodeTree to scene.compositing_node_group.
# Give it an Image output socket and connect the final Alpha Over to Group Output.
# Use a fresh repository path for pass files and a separate path for the review image.
```

### 6. Decide once · Human Eye, Independent QA and MAIN

Use one preflight pose batch for both actors and the same camera. Show complete frames at delivery size plus foot, face and hem crops. Keep matched baseline and candidate stills under identical framing. If reach, floor, silhouette, cloth clearance or the direction of the gaze fails here, stop before spending the full motion batch. Stills cannot clear acting or timing.

If preflight passes, produce **one** 88-frame clip. Human Eye (GPT-6.2 Astra high) reviews the actual 24 fps performance. Independent QA checks the completed handoff. Use an unbriefed first look at normal size and a phone-size check, then review in sequence against L018/L019/M02. If normal-speed viewing is unavailable to a reviewer, mark it open and retain the other evidence. Gemini at 8 fps is optional localization for brief defects. Accept only if the lead’s weight travels over the loaded foot with no distracting skate on either actor, the follower’s reaction and lead’s target can be named, the garment keeps a continuous silhouette, and the shadows, skin and edges read in the same light as the path. Record candidate/hash, exact frame/time, observed result, correction owner, open checks, wall time, GPU peak and costs. **A failed full clip ends this method.** Keep passing components for the next approach.

## External options and triggers

| When the native test stalls | First external option | Decision on this workstation |
| --- | --- | --- |
| The two actors still skate or share a mechanical gait | Audition one different captured walk, CMU 104_36 or a named Mixamo walk on a stock skeleton. Retarget locally to a duplicate lead rig; use a distinct follower take if it earns its place. | Match stride, handedness, facing and duration before NLA blending. Blend only across matching support phases. Test the same landing and gaze beat. Adobe allows use in commercial films. Record source take, terms, corrections and cast mapping. [Adobe Mixamo FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html) |
| Faces still look synthetic after scale, light and skin have been matched | Trial one **Human Generator** head/body with the existing outfit, pose and camera. Compare face shape, eye control, shader, garment fit, fidelity to recurring identity and memory cost. | Lowest integration cost to investigate as a Blender-native option. Check installed Blender minor and asset license for the commercial documentary. If the limitation is facial controls, audition **CC4** with Blender Auto Setup. Reallusion lists CC 4.73+ and Blender 4.5 LTS–5.2 for bridge v2.4.4. Use the 5.2 route for that trial. Distinguish CC5-only features. [Human Generator installation](https://humgen3d.com/docs/guide/installation) · [Asset license](https://humgen3d.com/docs/faq/human-generator-asset-license) · [Reallusion bridge](https://www.reallusion.com/auto-setup/blender/default.html) · [Compatibility](https://cdn-www.reallusion.com/auto-setup/blender/download.html) |
| The cast looks lit correctly but the 3D set genuinely needs changed illumination or cross-shadows | First try **Splat Relight** on the existing SHARP PLY in a separate Blender 5.3 test. Its author describes neighborhood normals, partial removal of baked lighting, and a separate shadow-casting proxy for Cycles/EEVEE. Second option is **Splatlight Lite**, whose author documents relighting and Gaussian self-shadows, tested through Blender 5.2. | Use a neutral sphere and one opaque foot proxy. Check actor→ground and reeds→actor independently, identity-view fidelity, highlights on water, peak VRAM for 1.18M splats, DOF and blur. Self-shadowing or an invisible *caster* alone proves neither direction of interaction. Start with a small test region; proceed only if the full set fits 8 GB. [Splat Relight repository](https://github.com/krullmensch/Splat-Relight) · [Splatlight author FAQ](https://superhivemarket.com/products/splatlight/faq) |
| Need a fast GN camera or optical-effects experiment | **BlendSplat** advertises normal camera DOF and motion blur, especially on its Eevee path. The author explicitly lists direct shadow reception from other scene objects as a limitation. | Use it for that camera experiment and keep the separate receiver for actor shadows. Check toolkit version, renderer, alpha ordering and PLY attributes against the original view. The fixed-camera walk does not require it. [Creator’s product notes](https://soerensc.gumroad.com/l/BlendSplat) · [Creator’s version updates](https://blenderartists.org/t/blendsplat-native-gaussian-splatting-toolkit-for-blender/1639642) |
| A later march needs many background walkers | **Procedural Crowds Pro** supports custom model and action packs. **Population** offers path traffic, scanned people and motion clips; its stock looks include contemporary casual, business and sportswear. | Prototype path speed, foot contact and period silhouettes with a few distant custom walkers before scaling. Keep the foreground lead and nearest follower individually directed. These tools solve population and spacing; facial acting and shoe contact still need the same camera test. [Difffuse custom-pack documentation](https://difffuse.studio/documentation-procedural-crowds-pro) · [Population creator listing](https://superhivemarket.com/products/population?variant=7716) |

Use the first asset that addresses the observed bottleneck. A licensed 1K fabric map is a small, immediate substitution. A new cast system or live splat engine earns a side-by-side test on one actor or one receiver before migration. Record exact asset, rights for rendered commercial use, attribution, download/version and local edits in the asset ledger before a downloaded item enters a candidate. New paid tools require the producer’s purchase decision.
