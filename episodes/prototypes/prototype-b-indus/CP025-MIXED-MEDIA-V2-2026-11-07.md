# Prototype B — quick review cut v2

2026-11-07. Creator steering: prioritize quick visible progress; defer historical-detail refinement in this prototype pass. This is an execution priority, not a claim of factual verification or publication approval.

Delivered `D:\history-indian-subcontinent\production\generated\validation\prototypeB_mixed_media_v2_20261107\PrototypeB_S02_to_S04_review_v2.mp4`: 10 seconds, 1280×720, 24 fps, 240 frames, silent. Uses preserved S02 simple push and original Blender S04 v7 footage. Warmer S04 grading, modest crop to emphasize the drainage, simplified interpretation/cutaway captions, short dip-to-black transition and opening/closing fades. No new claims, assets, AI generations, audio, purchases or S02 geometry.

Validated decode and metadata; visually inspected all 240 frames in six numbered contact sheets at 320×180 per tile. Fade, framing, reveal order and labels behave as intended. No gross new temporal artifact seen at that scale. Not real-time playback or pixel-perfect every-frame QA. Method remains AI-still animation + Blender footage; no connected native AI-video provider was available. Source uncertainties and publication gates remain as in v1. The visual styles remain distinct, now joined with an explicit editorial transition.

## Seam investigation stopped

Read local object bounds from v7: the existing earth section ends at Y=-0.895 while sliced ground begins at -0.600, a 0.295-unit void. Tested extending only existing cutaway_earth_section.001 from 0.15 to 0.455 depth toward that ground boundary; sump floor and S02 unchanged, object count still 652. Four 1080p renders at scene frames 1,72,73,120 and separate scene saved. **The blue pixel seam persists in the native crop.** The geometric gap is therefore not a sufficient explanation of the visible artifact; the earlier progress-update attribution was a hypothesis, disproved as a complete cause by the render. Candidate rejected; original v7 used. Stop further seam work under creator speed priority; do not imply fixed.

Candidate preserved at `production/generated/blender/prototypeB_S04_boundary_v2_20261107.blend`. Audit, four stills, close-up and metrics are in `production/generated/validation/prototypeB_mixed_media_v2_20261107`. This is the second seam candidate across the mixed-media workstream, not a reset of the retry count. Only one successful editorial encode in this pass.

## Measurements

Blender candidate load/change/four stills/save: 21.67076s; stills: 18.16410s (first, including initialization), 1.01661s, 0.99233s, 0.97188s. Video encode: 1.26401s; metadata 0.32192s; full decode 0.12476s; sheets 0.23213s. Source v7 blend SHA-256 unchanged: bcedd8edbc144967e902f37a7f4f5593764c7c10f008882f0a2f0de266f19f26. Media/API purchases $0; human/agent billing/electricity and total active effort unknown. See companion manifest for hashes, sizes and raw metrics.

All prior media, scripts and approvals preserved; no deletion or S02 v8. Checkpoint scripts: prototypeB_s04_boundary_audit_v2.py, prototypeB_s04_boundary_close_v2.py, prototypeB_continuity_polish_v2.py. They refuse existing output destinations. Prototype remains In progress. Next useful production work should expand the watchable sequence with available assets rather than consume another loop on this tiny seam.
