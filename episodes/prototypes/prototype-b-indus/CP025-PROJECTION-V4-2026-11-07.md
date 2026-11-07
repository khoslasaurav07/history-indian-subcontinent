# Prototype B — AI appearance on Blender geometry, v4

## Reason for the method change

Creator rejected the gap between the approved AI image's cinematic richness and the procedural Blender reconstruction. Approved a hybrid approach matching a common visual reference, retaining Blender spatial control and concentrating detail on the well/drain. Creator also explicitly allowed this project's generated images in Codex's generated-images folder before copying into the repository; originals remain there. Work resumed after the creator's stop/continue messages, without restarting previous steps.

This is an actual hybrid rendering test, not another color-grade pass. Three newly generated AI **stills** supply appearance. Their color/lighting is projected through fixed reference cameras onto the existing 3D meshes. Blender renders changed camera positions, depth-dependent parallax, cover visibility and the exposed drainage geometry. No native AI-video model, optical-flow animation, water simulation, new provider subscription or purchase was used.

## Visual and motion design

- S02: 4 seconds, 96 individually rendered frames, modest 3D forward movement with lateral offset. Warm worn plaster, rough brick and gritty ground derived from the approved golden-lane style reference; geometry remains the shared well/street environment.
- S04: 6 seconds, 144 individually rendered frames, same appearance on the well/platform and real 3D drainage. Separate closed/open appearance plates preserve the revealed interior. Small camera movement avoids exposing unpainted sides. Original reveal animation retimed to this shot.
- One editorial cut joins the wide street view to the closer well/drain view. No morphing transition between differently framed structures. The shared well, platform, drain, palette and lighting carry continuity.
- Matte projection bakes light into color; this is not a fully relightable PBR asset. Large camera rotations would expose stretching/occlusion errors. Small AI/mesh silhouette differences and softness remain, especially near edges; motion is deliberately bounded. No living street action or historically moving covers are claimed.

## Sources and provenance

Original preserved S04 v7 source: `production/generated/blender/prototypeB_v7_final_20261107.blend`; expected SHA-256 `bcedd8edbc144967e902f37a7f4f5593764c7c10f008882f0a2f0de266f19f26`. Adapted shared-world v3-clear scene is the immediate source. No frozen S02 v8 build or new architecture.

Style source: imported `production/generated/validation/prototypeB_mixed_media_v1_20261107/imported/golden_lane_through_the_ancient_city.png`, originating from the earlier user-selected AI imagery. It remains an illustration, not evidence of exact construction or period finishes. Existing project geometry approvals and material provenance remain as documented in the asset ledger; approvals do not certify the new synthetic appearance. No held A009/A010 models integrated.

Image service: built-in `image_gen.imagegen` tool. Underlying model name, generation billing and provider generation IDs were not exposed; do not infer a model or zero generation cost. Three successful image edits, zero failed image-generation calls. Tool output filenames are retained identifiers, not asserted provider generation IDs:

| Asset in v4 `assets/` | Tool output filename |
|---|---|
| `street_ai_plate.png` | `exec-636becc1-6d20-43ad-8d4f-5c6b152d87aa.png` |
| `detail_covered_ai_plate.png` | `exec-448d5c80-36f6-40aa-9ac9-399616f8f143.png` |
| `detail_open_ai_plate.png` | `exec-c5418705-5cef-4d69-9e3e-95d5be63530f.png` |

Original output directory: `C:\Users\saura\.codex\generated_images\01a1b71d-c34f-7f60-9fa0-9390870b6710`. Specific project outputs copied into the repository with original files retained. Local image rights/provenance are retained for prototype review; publication/rights/editorial clearance remains separate. Full generation specifications in the companion prompt record. No people, costumes, ornaments, inscriptions, pottery, water or unsupported mechanisms requested or intentionally added.

## Paths

All project-relative paths use root `D:\history-indian-subcontinent`.

- Final video: `production/generated/validation/prototypeB_projection_v4_20261107/PrototypeB_AI_Blender_projection_v4.mp4`.
- Packed editable scenes: `production/generated/blender/prototypeB_projection_v4_final_street_motion_20261107.blend` and `prototypeB_projection_v4_final_detail_motion_20261107.blend`.
- Images, reference renders, all motion frames, preview attempts, timings, decode logs and numbered review sheets: `production/generated/validation/prototypeB_projection_v4_20261107/`.
- Reproduction: `production/scripts/blender/prototypeB_projection_v4_references.py`, `prototypeB_projection_v4.py` (preserved first attempt), `prototypeB_projection_v4_final.py`; `production/scripts/video/prototypeB_projection_v4_encode.py`.

## Rework and gates

Initial street projection previews worked. Initial detail previews incorrectly used the cover image on the small channel and settling-sump floor, producing pale slab-like patches. Explicit material assignments corrected those floors. A targeted ray audit identified the remaining junction patch on `ground_1_1` and the small curb; final assignments use the open plate there. Initial previews and scripts remain preserved. No files deleted or previous scenes overwritten.

Three AI image calls total; no independent per-frame AI enhancement, hence no per-frame image-generation identity changes. Final technical/visual QA is separate from creator acceptance. No review-row status change, new factual claim, final script approval or publication action. Historical-detail refinement remains deferred as requested; this is not a claim of historical accuracy. Paid external assets/purchases: $0; built-in image generation billing, creator time, agent billing, electricity and peak VRAM unknown. Generation duration was not instrumented. Blender and encoding timings are measured in the manifest.

## Final verification and timing

Delivered 10.000 s H.264, 1280x720, 24 fps, 240 independently rendered frames, 3,517,169 bytes, silent. Encoding and full decode passed. All 240 encoded frames inspected in six numbered contact sheets at 320x180 per tile, plus full-resolution street endpoints and corrected exposed cutaway. No gross unplanned texture jumps, geometry identity changes, blue sky leaks or camera intersections observed at that scale. Cut at frame 96 is intentional. Sequential covers/sump slice are explanatory visibility changes, not physical cover motion. This is not real-time playback, pixel-perfect every-frame QA, historical certification or audience testing.

Street rendering/build/save measured 61.867 s; detail 87.301 s; combined 149.168 s. Encode 1.361 s; probe/frame count 0.492 s; decode 0.186 s; contact sheets 0.295 s. Preview costs are additional and retained in their preview_metrics.json files. Image generation service time/billing unmeasured, not zero. Original v7 SHA-256 verified unchanged by the encoding manifest. All previous assets and failed previews retained.

Result: a materially improved common appearance with actual Blender depth and reveal motion. Creator visual acceptance remains open. Remaining limits: fixed baked light, mild projection softness/silhouette mismatch, bounded camera travel and empty street activity. Do not expand the camera orbit without further appearance coverage. Do not treat this as native AI video or a generally relightable 3D asset.
