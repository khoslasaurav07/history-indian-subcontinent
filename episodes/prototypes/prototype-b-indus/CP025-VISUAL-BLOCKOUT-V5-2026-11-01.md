# CP02.5 visual blockout v5 — 2026-11-01 (America/Chicago)

**Classification: ADJUST.** Technical execution passes. Both shots improve substantially over v4 and support an economical modular method, but this does not establish the requested 60–70% visual-language target or full CP02 visual acceptance. This is the agent's technical/visual assessment, not a creator approval.

## Scope and retained authority

Only S02 and S04 were built/rendered. S03/S05 were not polished. Creator instructions retain C004/C009 Approved, G001–G006 Approved specifications, S01–S07 Approved, A001–A008 Approved within existing caveats, and A009/A010 Hold / Do Not Use. Older pending-review prose elsewhere is historical and superseded by this session's explicit creator instruction; no review-row status was changed.

Repository started at 66046bb, synchronized with origin/main (0 ahead/0 behind). Existing local v2–v4 scripts and workstation report were left untouched. No files were deleted. Both new intermediate attempts, builder snapshots, and all v1–v4 outputs remain available.

## Deliverables

- Builder: `production/scripts/blender/build_prototypeB_indus_visual_blockout_v5.py`
- Launcher: `production/scripts/blender/run_prototypeB_visual_blockout_v5.ps1`
- Scene: `production/generated/blender/prototypeB_indus_visual_blockout_v5.blend`
- Assessed JSON: `production/generated/blender/prototypeB_indus_visual_blockout_v5.validation.json`
- Frames: `production/generated/validation/prototypeB_indus_visual_blockout_v5/prototypeB_S02_visual_blockout_v5.png` and `prototypeB_S04_visual_blockout_v5.png`
- Side-by-side comparisons in that folder: `S02_v4_vs_v5.png`, `S04_v4_vs_v5.png` (v4 left, v5 right).
- The pre-inspection JSON is preserved there as `validation_before_visual_inspection.json`.

## Changes and visual comparison

| Shot | v4 | v5 | Remaining weakness / judgment |
|---|---|---|---|
| S02 | Test-room planes, central mannequin, competing craft/drain props, flat color | Eye-height 1.64 m proxy camera; foreground, middle and distant facade bays; recessed openings/returns; changing heights; selective brick; textured ground/plaster; warm sun/cool fill and cast shadows; distant figure at 39% image width; craft omitted through separate shot scene | **Yes, spatially a reconstructed street and plausibly capable of documentary quality after further bounded composition/lookdev.** It remains a generic modular lane: wall planes and repeated door proportions are too uniform, the distant return is blunt, lighting is serviceable rather than compelling, and mannequin remains visibly a proxy. Do not claim final historical authenticity from material finish. |
| S04 | Near overhead; junction covered; table competes; sump covered; flat masonry | Three-quarter perspective; exposed outlet-to-channel connection; modeled masonry courses; deeper sump opening; 71.89% of 14 m proxy drain length covered; visible cover thickness and continuation; brick-built well; table absent; interior fill; ground voids corrected | **The physical drainage chain is much easier to follow and warrants retaining the proposed 20–30 second beat.** Its function is not yet instant to an unbriefed viewer: the sump reads as a deeper recess, flow direction is implicit, regular covers feel manufactured, and background wall occupies too much attention. The still does not validate 20–30 seconds of pacing. |

The reviewed final images show no pipes, grates, valves, manholes, invented signs, costume, face or hairstyle. Covers dominate physical length and visibly continue beyond the opening, but image-space coverage was not segmented or measured. Cutaway is explanatory, not normal operating appearance. Dimensions, topology and finishes remain representative composition proxies, not an intact excavated chain or citywide sewer claim.

## Technical corrections and validation

- Uses separate S02/S04 scenes; default scene remains retained and excluded from rendering. No destructive edit to v4.
- Reuses canonical greybox primitive, wedge-well, camera and mannequin helpers via `runpy`; no new framework or external model dependency.
- Split street-drain wall at outlet; slabs stop before the junction. Sump end walls are below channel invert so they do not form a blocking dam.
- Ground tessellation leaves drain/sump voids; thicker adjacent earth closes blue-background leaks. Extended street ground closes distant edge gap.
- First attempt failed the human projection check because camera transforms were not evaluated before projection. Corrected scene evaluation; final screen position is (0.3902, 0.4790). This is a projection check, not an occlusion test.
- Final checks: eye height, off-center/in-frame proxy, multiple facade planes, majority physical cover length, outlet wall gap, sump below channel floor. All pass; JSON `ok=true`, `errors=[]` means technical checks only.
- Visual judgments are explicitly recorded as inspection findings. Render completion never sets a visual pass. A fresh rerun writes UNASSESSED until inspected.
- Blender 5.2.3 LTS, Eevee with ray tracing, 1920×1080 RGB PNG, 24 fps; 164 S02 and 642 S04 meshes. Six material images packed into blend. No animation.
- Warnings: Blender reports future `use_nodes` deprecation and factory brush-library paths that cannot be made relative. Those unused default-scene brush references are not hero-shot texture dependencies.

## Reuse, license and cost

Searched existing repository assets and the approved asset ledger first. No approved textures were locally present. Reused A003 Poly Haven Clay Plaster (Amal Kumar) and A004 Sand 01 (Rob Tuytel), 2K diffuse/roughness/normal sources; CC0 verified at https://polyhaven.com/license on this pass. API source metadata and original JPGs are retained under `production/generated/assets/prototypeB_v5/`; SHA-256 acquisition manifest accompanies this report. These are generic materials, not evidence of exact ancient finishes. Texture color is muted/recolored; normal RGB is used only as provisional microrelief, not accurate tangent-space normal mapping. A005 HDRI was unnecessary; lighting is procedural with no modern photographic background. A006 motion is outside this still test. A009/A010 were not used.

Custom work stays within approved gaps: facade box arrangement, masonry rows, junction and sump geometry. Reusable outputs are these small modules, shot-separated scenes, material setup, and overwrite-refusing launcher.

Asset purchases and paid media generation: **$0**. Agent subscription/inference and electricity costs were not measured. Active creator hours and peak VRAM were not measured and must not be recorded as zero. This test demonstrates quick still generation, not sustainable animation throughput.

Final build/render/save: **15.27 s**; shell launcher: **17.25 s**; measured final render calls S02 **1.52 s**, S04 **0.99 s**. Preserved attempt 1: 15.16 s (projection validation failure); attempt 2: 25.54 s (includes first ray-tracing shader warmup, S02 render 12.09 s). Three build/render/save totals: about **56 s**, excluding analysis, implementation, downloads, approvals and review. Human time remains unknown.

## Bounded next action

Keep ADJUST. Before expanding lookdev, refine only the S02 far-end composition/near-wall rhythm and S04 sump/flow emphasis, ideally with a simple staged explanatory reveal rather than more bespoke assets. Do not add historical detail to solve compositional problems. No further character work, paid acquisition, new architecture claims or technical framework is justified by this pass. Full CP02, animation/pacing and creator final visual approval remain open.
