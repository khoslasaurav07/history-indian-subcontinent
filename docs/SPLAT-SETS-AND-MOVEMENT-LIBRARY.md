# Producing historical scenes with Gaussian splats and reusable movement

MAIN production research · 29 November 2026

The creator chose Gaussian-splat backgrounds for staged reconstructions, 10–60 seconds in a scene as the story warrants, credited archival inserts, and a reusable library of human, animal and object movement. **Budget separately for each location, each camera setup and each performance.** A new action can reuse a room. A reverse angle can expose a wall the source never showed. A second actor can double the contact work even when the camera stays still. The scenarios, tools and pilot below are research recommendations. [Strategy §9](../strategy/STRATEGY.md#9-visual-system)

## What the Bengal work established

The three evidence links below open in the project workspace. The full-resolution generated evidence stays local.

| Existing test | Observed result | Production implication |
| --- | --- | --- |
| Native splat room V3 | Blender 5.3 reopened 2,385,595 authored splats and rendered one 2752 × 1536 view. The furnished and cleared references have the same viewpoint. The reconstructed shutter, records and desk differed visibly from the reference. | The workstation can stage a native splat. A high point count and two images of the same view tell us little about a camera move or an unseen wall. [V3 artist’s report](../production/generated/validation/dir05c_bengal_payment_room_splat_20261129_flow_staging_v3/ROOM-HANDOFF.md) |
| Fixed-camera room V4 | The clean Flow still preserved the shutter, tied records and vessel. The desk, writing tools, coins and contact shadow remained editable. The artist recorded 125.1 seconds for one full-resolution still. | Use V4 as the quality reference at that camera. It provides one actor-free view. Its still-render time cannot forecast full-HD splat footage with actors. [V4 artist’s report](../production/generated/validation/dir05c_bengal_payment_room_splat_20261129_flow_staging_v4/ROOM-HANDOFF.md) |
| Six-beat V6 film | QA examined every frame of the three payment windows. The repaired receiving wrist held, but the farmer’s spare arm appeared to end in the desk and the viewer could not see the coin enter a pouch. The march lacked weight variation. | Close-up interactions require a performance test in the delivery camera. A better setting alone would leave these failures visible. [Independent review on the workstation](../production/generated/validation/dir05c_blender_bengal_cast_20261129_v1/independent_whole_cut_qa_v1/review.md) |

## How many sets fit into 15 minutes?

Start with the script. Mark the seconds that need staged action, then group those passages by historically compatible location and time. Record each **appearance** of a setting, the **distinct set** it uses and each **camera setup** required. Two visits can use the same set. A camera cut can also stay within a single visit.

| Illustrative edit | Time in staged settings | Mean time per appearance | Appearances | Distinct sets if each serves three appearances |
| --- | ---: | ---: | ---: | ---: |
| The creator’s high-side case | 15 min | 20 s | 45 | 15 |
| A mix of reconstruction, sources and maps | 10 min | 25 s | 24 | 8 |
| An archive-led account | 6 min | 30 s | 12 | 4 |

Three appearances per set is an illustrative assumption. If the first script visits 24 different places, 24 appearances can still require 24 sets. Count unique locations after reading the actual story. A minute-long room scene can move from a wide introduction to a payment close-up and the recipient’s reaction. Each setup earns its time by showing something the narration asks the viewer to understand. A document, map or painting can carry that passage when it supplies better evidence.

For published episodes, mark scene entries, returns, archival inserts and changes of action on the edit timeline. Compare those timestamps with audience retention. YouTube reports where viewers skip, leave or rewatch. Use the accompanying narration and action to interpret a dip before attributing it to the length of a hold. This gives the channel a way to refine its 10–60-second range from its own audience. [YouTube’s retention guide](https://support.google.com/youtube/answer/9314415?hl=en)

## Choose a source that supports the camera

| Route | Best use | What to verify |
| --- | --- | --- |
| Licensed existing splat or a reconstruction from overlapping views of a real place | Returning to one courtyard, interior or riverbank from multiple positions | Confirm the camera path is covered. Check date, renovations and modern fittings against sources. A present-day scan records the site at capture. Original 3DGS optimizes views from calibrated images. [Kerbl et al.](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/) |
| Splat inferred from a single approved image | A restrained push or sideways move near the source view | Inspect near/far edges, gaps behind pillars, writing and repeated motifs at delivery size. Apple’s SHARP paper specifically describes nearby views. Its released model is licensed for noncommercial scientific research, which excludes using those weights for the channel’s production pipeline. [SHARP research](https://apple.github.io/ml-sharp/) · [Apple model license](https://raw.githubusercontent.com/apple/ml-sharp/main/LICENSE_MODEL) |
| Generated historical environment | Places for which no surviving site or licensed multiview asset serves the story | Use dated references for architecture and dressing. Compare the actual path to those references. Treat invented surfaces as reconstruction. World Labs has demonstrated exportable generated splats. Its terms tie commercial rights to eligible access **at generation**. A later upgrade does not clear an earlier low-tier output. [World Labs demonstration](https://worldlabs.ai/blog/bigger-better-worlds) · [Terms §§2.3 and 9.30](https://worldlabs.ai/terms-of-service) |

For local evaluation, Brush accepts COLMAP or Nerfstudio datasets and supports Windows/NVIDIA. Its repository carries Apache 2.0. SuperSplat can trim stray points and crop a set. Blender 5.3 can import Gaussian PLY and SPZ. These serve different jobs: reconstruction, cleanup and staging. The reference 3DGS implementation lists 24 GB for its paper-quality training configuration. Start by importing a suitable existing splat on the 8 GB workstation. Benchmark training separately if a shot requires it. [Brush](https://github.com/ArthurBrussee/brush) · [SuperSplat editor](https://developer.playcanvas.com/user-manual/supersplat/editor/) · [Blender PLY](https://docs.blender.org/manual/en/5.3/modeling/geometry_nodes/input/import/ply.html) · [Blender SPZ](https://docs.blender.org/manual/en/5.3/modeling/geometry_nodes/input/import/spz.html) · [Reference training requirements](https://github.com/graphdeco-inria/gaussian-splatting#hardware-requirements)

For a locked camera, render the **approved splat view once** and reuse that plate beneath moving actors. Where an actor passes behind a post or touches a surface, use a simple Blender occluder, desk or floor to establish depth and receive shadows. For a moving camera, cache the background along the approved path and match foreground camera, lens and timing. Keep water, moving foliage, people, animals and vehicles separate wherever their movement matters. Match light direction and foot contact before adding detail. This is a proposed way to reduce repeated renders and preserve the editable master.

## Build the movement library from recurring actions

| Family | First useful entries | What makes the entry reusable |
| --- | --- | --- |
| Human locomotion | Walk, stop, turn, wait with a weight shift, walk carrying a load | Fit the action to the recurring cast rig. Save ground speed, footfalls, start/end poses and an in-place or travelling variant as needed. Check for sliding feet and synchronized crowd strides at delivery scale. Adobe permits Mixamo characters and animation in commercial films. Its library and auto-rigger support bipedal humanoids. [Adobe FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html) |
| Human and prop interaction | Reach, slide, grasp, receive, pocket and withdraw | Save a paired action with prop scale, transfer frame, contact markers, gaze, spare-hand position and supported camera angles. Film an original reference against a matching desk if licensed stock and existing reference do not establish the gesture. Play it once in the final camera and ask a fresh viewer who gave what to whom and where it went. [Bengal V6 evidence](../director/pilots/DIR-05/DIR-05C-CAST-PAYROLL-V6-HANDOFF-2026-11-29.md) |
| Animal movement | Walk, halt and turn for the first species the script calls for | Evaluate gait for that species, foot order, load, harness and terrain. Quaternius offers a CC0 animated animal pack suitable for a cheap rig test. Compare locomotion against primary reference such as Muybridge’s 20 phases of a rider and horse. Validate historical tack and local breed separately. [Quaternius](https://quaternius.com/packs/ultimateanimatedanimals.html) · [Library of Congress plate 636](https://www.loc.gov/item/91727224/) |
| Objects and vehicles | Coin transfer, opening a ledger, a cart rolling and stopping, or a car passing when the period supports it | Reuse the mechanism as well as the mesh. Record pivots, hand targets, wheel radius and ground path. For a rolling wheel without slip, rotation in radians is distance travelled divided by radius. Fit draft-animal pace to the cart, and keep a carried prop attached to its holder until the transfer frame. |

Use Blender Actions for reusable motion. For each entry retain the source, license, rig/version, units, preview, known failure angles and the shots that actually used it. Track **usable after retargeting**, **accepted in one shot** and **accepted again on reuse** separately. Start with movement the script repeats or that V6 already showed to be expensive. Count retargeting, costume fitting, finger cleanup and independent review as part of the cost. [Blender Actions](https://docs.blender.org/manual/en/5.1/animation/actions.html)

## Archive can do editorial work that a set cannot

The EIC ledger already gives the editor two strong inserts. The Rennell/Dury map dates to 1776 and can locate the region. Benjamin West’s painting dates to about 1818 and needs the existing later-painting disclosure when discussing 1765. These dates matter as much as the image credits. [EIC-A04 and EIC-A07](../episodes/east-india-company/EIC-ASSET-LEDGER-v1.md)

For additional stills, The Met publishes Open Access images. Its public-domain eighteenth-century textile fragment is attributed to India, probably Jahangirabad. An insert could illustrate a textile discussion with that qualification. For film, BFI’s curator identifies an 1899 panorama titled *Calcutta* as footage of **Varanasi**. BFI provides a separate commercial licensing service. That clip is a discovery lead requiring rights and location checks. For twentieth-century newsreels, the U.S. National Archives lists the Universal collection and its acquisition terms. Check the exact item, including sound and any embedded material, before editing. [Met item record](https://www.metmuseum.org/art/collection/search/447108) · [BFI curator’s note](https://www.bfi.org.uk/features/exploring-india-film-1899-1947) · [BFI licensing](https://www.bfi.org.uk/archive-content-sales-licensing/archive-footage-sales) · [National Archives newsreels](https://www.archives.gov/research/motion-pictures/newsreels)

Keep the short written credit beside the image or in the end credits as appropriate, and the full source link and reuse details in the description and ledger. Record creator, title, holding institution, accession number, date, license and edits. CC BY 4.0 requires appropriate attribution, a license link and disclosure of modifications. Credit public-domain material too under the creator’s editorial direction. Label a later illustration or generated reconstruction according to what it can establish. [Creative Commons BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## First production decision to test

I recommend one **12–20-second payment-room test** when the creator releases production. Use one actual splat, an editable desk, two people and one coin. Select a source-supported camera path that reveals the depth of the jamb or desk. Stage a readable handoff, a visible end position for the coin and a motivated reaction. Compare the starting view to the V4 plate, then inspect the whole move for newly exposed gaps, unstable detail, drifting shadows and broken contact. Keep the frozen V6 and V4 as comparison evidence.

Have independent QA watch the delivered clip at normal speed before examining individual frames. Record whether the transfer reads on first viewing and which frames explain any failure. Reuse the same set for a second framing or action and record the **additional** effort. First use measures the cost of building a set and fitting a performance. Second use measures the proposed library’s payoff.

For both uses, record creator time, agent effort, generation or license cost, peak VRAM, disk footprint, render time, rework and accepted screen seconds. Also record proposed and usable camera angles. Estimate an episode only after separating one-time set costs, one-time action preparation and per-appearance staging and QA. The largest cost could be movement, acquiring credible backgrounds or historical clearance. The pilot gives production a way to tell.
