# v4 image-generation record

All calls used built-in `image_gen.imagegen`, `transparent_background=false`, with explicit `referenced_image_paths`. Three successful calls. Model/billing not exposed. These prompts request cinematic interpretation, not archaeological certification.

## 1. Street appearance

Input 1: `production/generated/validation/prototypeB_shared_world_v3_clear_20261107/frames/0001.png` (geometry target).
Input 2: `production/generated/validation/prototypeB_mixed_media_v1_20261107/imported/golden_lane_through_the_ancient_city.png` (style only).

Exact prompt:

> Use case: sketch-to-render / historical-scene. Image 1 is the EXACT geometry and camera layout to preserve, image 2 is ONLY the cinematic material, light, photographic quality reference. Produce a single 16:9 production matte at the same framing as image 1. Transform image 1 from crude 3D into a richly detailed cinematic illustrative Indus street, with tactile irregular weathered warm terracotta brick faces, fine gritty ochre earth, natural worn earthen plaster with exposed brick at wall bases, beautiful low golden light from upper left, nuanced deep warm shadows on right, subtle distant atmospheric haze. CRITICAL preserve precisely the silhouettes, location and dimensions of the circular brick well, square platform, connecting small channel, ALL pale rectangular covered-drain slabs and every foreground wall/door outline from image 1; do not shift camera or perspective. Put realism inside the existing surfaces. Do not add objects or change architecture. No people, pottery, trees, signs, text, inscriptions, invented decoration or water. Keep ground dry. Preserve sky area, can add natural fine warm clouds. This is a color projection texture for original Blender geometry: alignment of all object boundaries is more important than invention. No collage, no comparison, no labels.

## 2. Covered well/drain detail

Input 1: `production/generated/validation/prototypeB_projection_v4_20261107/detail_covered_reference.png` (geometry target).
Input 2: `production/generated/validation/prototypeB_projection_v4_20261107/assets/street_ai_plate.png` (same-environment appearance).

Exact prompt:

> Use case: sketch-to-render. Image 1 is exact camera and geometry. Image 2 is exact appearance/lighting reference for SAME street and same well. Render image1 as a photoreal cinematic production projection matte, same 16:9 framing and exact pixel positions of every silhouette. Preserve circular well, square brick platform, two narrow connecting channel walls, full row of pale drain cover slabs. Keep original dimensions, locations, object edges, perspective and ground plane without any changes. Match the rich golden terracotta, tactile irregular brick, worn earthen plaster and sandy gritty earth of image2. Same warm sunlight from upper left, fine surface roughness, natural warm shadows, subtly varied stone covers. Only improve surface finish and lighting; do NOT invent props, people, vegetation, channels, water, ornament or text. This image will be projected onto original 3D geometry so exact alignment is critical. Surrounding ground is level unbroken earth, all street-drain covers remain closed as image1. No arrows, no labels, no collage.

## 3. Open drain detail

Input 1: `production/generated/validation/prototypeB_projection_v4_20261107/assets/detail_covered_ai_plate.png` (edit target).
Input 2: `production/generated/validation/prototypeB_projection_v4_20261107/detail_open_reference.png` (exact reveal geometry).

Exact prompt:

> Use case: precise-object-edit. Image1 is the EDIT TARGET: keep every pixel outside the drain reveal as unchanged as possible: identical well/platform/buildings/earth/lighting/camera, same16:9 framing. Image2 is an exact GEOMETRY GUIDE showing which covers and earth section are removed for explanatory archaeological cutaway. ONLY replace the long central covered drain and foreground sump region in image1 with the exact OPEN brick-lined drain and lowered square sump geometry visible in image2. Preserve the open trench width, depth, wall heights, slope, intersection with small connecting channel and sump positions precisely. Keep remaining pale covers at both ends exactly where image2 shows them. Apply image1's rich golden terracotta tactile weathered brick surfaces to exposed interior. Interior is dry, dirt-toned floor and shadow, no water, pipes or invented mechanisms. The near trench wall and sump front slice are absent exactly as image2; this is an explanatory cutaway, not excavation rubble. No new props, text, labels, arrows, people or decoration. Critical alignment: background, well, platform MUST remain unchanged from image1 and exposed drainage outlines MUST match image2. Do not move camera, crop or change perspective.

Observed images are broadly aligned but not guaranteed pixel-exact despite prompt requirements. Geometry-based projection and full-motion QA are required; these images must not be described as independently validated historic reconstructions.
