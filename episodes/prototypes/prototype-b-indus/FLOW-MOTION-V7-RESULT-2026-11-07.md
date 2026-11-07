# Prototype B — native AI motion and merged review cut

## Result

Executed two real Google Flow / Omni 1.2 Flash image-to-video jobs, each six seconds at 1280x720/24 fps. Created a 12-second AI-only pair and a 19-second mixed-media review cut, using the existing seven-second v5 Blender detail frames for the explanatory reveal. No new Blender render or procedural patching. This is a motion/continuity checkpoint, **ADJUST**, not a completed documentary, script lock, or publication approval.

The earlier take-01 report's pending detail upload was resolved by the creator's explicit authorization to share `detail_covered_ai_plate.png` with Google Flow. Both originals and all prior work are retained.

## Outputs

Root: `D:\history-indian-subcontinent\production\generated\validation\prototypeB_flow_v7_20261107`.

- `PrototypeB_street_to_drainage_v7.mp4`: 19 seconds, 456 frames, 8,298,076 bytes; SHA256 `8c631923e207efcc9e6878c42c57406e8a3c6d40fad638628dffd047ff3f6133`. Silent visual review.
- `PrototypeB_AI_motion_pair_v7.mp4`: 12-second AI-only comparison, silent.
- `S02_flow_omni12_take01_original.mp4` and `S04_flow_omni12_take01_original.mp4`: untouched provider downloads, including original generated audio. Audio has not been auditioned and is excluded from review edits.
- Source and output contact sheets, probe/decode reports, assembly logs and metrics remain in the same folder.

## Provenance and measured costs

Flow project: https://flow.google.com/u/1/project/c4ec994f-3559-4cf7-9d0a-ea154a0c51b9

Street media ID `c2d38f88-63b4-41a3-b0cd-5d398d409c1d`; detailed input/specification in `FLOW-MOTION-V7-TAKE01-2026-11-07.md`.

Detail media ID `831fac05-f19b-4082-8593-b086ebca7fc8`. Input `production/generated/validation/prototypeB_lived_in_v5_20261107/assets/detail_covered_ai_plate.png`, SHA256 `dd54472dcb1d4360ad39569269e012e6084d3f338b91bee912cfcd6e026c9937`. Retained download `C:\Users\saura\Downloads\Archaeological_reconstruction_ca…_32cca314.mp4`, 4,391,915 bytes. Actual Downloads known-folder location verified before copying.

**Actual credit balance: 1,050 before, 1,014 after; 36 credits used.** Each job quoted 18 credits before generation. Two successful jobs; no failed generation or regeneration. No purchases or subscription changes by agent. Cash equivalent of included credits, subscription cost allocation, creator effort and agent billing unknown.

Street approval approximately 20:39:10 UTC, file downloaded by 20:40:10 UTC (~60 s); detail approval approximately 20:43:50 UTC, file downloaded by 20:45:12 UTC (~82 s). These are approval-to-download upper bounds including queue and UI work, not isolated compute time. Setup, permission waits, QA and editing additional.

AI-pair encode 1.752 s; mixed-sequence encode 2.328 s. Final probe 1.089 s, full decode 0.297 s, sheets 0.431 s. Detail probe 0.469 s, decode 0.166 s, sheets 0.273 s.

## Detail generation specification

Requested one six-second 16:9 720p Omni 1.2 Flash video from the newly uploaded detail image, with cost confirmation first:

> A cinematic archaeological reconstruction: restrained slow lateral-forward camera glide descending slightly toward the brick bathing platform and adjacent short channel, with genuine depth parallax. Keep the circular brick well, platform, short channel and pale covered street drain exactly in their original positions and proportions. Match the previous street clip warm golden light, earthen plaster, texture detail and measured camera pace. Every cover stays firmly in place throughout. No opening covers, no cutaway, no flowing water, no pipe from the well, no people, new objects, writing or mechanisms. No geometry morphing, zoom-only motion, cuts, titles, speech or music. Maintain legible spatial continuity. One clip only, no extra images.

## Editorial assembly and QA

0–6 s: native AI street movement and distant walking figure. 6–12 s: native AI well/platform/covered-drain detail. 12–19 s: preserved v5 Blender lift/fade cutaway, labelled explanatory rather than literal historical cover motion. No fabricated water flow. Both AI shots use related existing plaster references, consistent warm light, and 24 fps; no freeze frames, footage stretching or invented new 3D construction. Unreviewed AI audio excluded.

All 288 original AI frames inspected chronologically in eight contact sheets (320x180 tiles); street midpoint also inspected full size. No gross structural morphing, invented pipes, moving covers in the generated detail clip, or abrupt internal cuts observed at that scale. Walking figure is visible and moves independently; clothing/anatomy are generated and not historically certified. Final full decode/frame count passed. Final boundary sections and complete reused reveal inspected in output sheets; not every final frame at full resolution or real-time audiovisual QA.

The detail-to-cutaway boundary changes camera position/scale and remains visibly an edit. The first AI shot improves motion, but the environment remains sparse and the reveal retains its older illustrative appearance. This is measurable method progress, not final cinematic acceptance. No claim that the original tiny v7 seam was repaired. Source v7 SHA256 rechecked unchanged: `bcedd8edbc144967e902f37a7f4f5593764c7c10f008882f0a2f0de266f19f26`.

## Next production decision

Retain these two native-motion candidates. Prioritize narration/sound and stronger shot motivation over more geometry patches. The AI-only pair isolates the new motion method; the longer cut tests whether the existing explanation earns its place. Creator visual acceptance remains open. Historical/editorial final script, sensitive depiction, rights clearance and publication gates unchanged; C/A/G/S approvals and A009/A010 holds preserved. No public distribution or asset-license certification occurred.

Reproduction: `production/scripts/video/prototypeB_flow_v7_assemble.py` and `prototypeB_flow_v7_review.py` preserve existing files and use exclusive reports / FFmpeg no-overwrite mode. Provider outputs are not deterministic or regenerated by these scripts.
