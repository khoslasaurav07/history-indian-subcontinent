# Prototype B — first native AI motion, Flow take 01

2026-11-07. Technical motion test, not picture lock or historical acceptance.

## Actual execution

- Google Flow authenticated in Chrome; account displayed Pro and 1,050 credits before generation. No subscription or purchase performed by the agent.
- Creator explicitly approved Flow's image-rights agreement for the existing street image.
- Project: https://flow.google.com/u/1/project/c4ec994f-3559-4cf7-9d0a-ea154a0c51b9
- Generated media/editor ID: c2d38f88-63b4-41a3-b0cd-5d398d409c1d.
- Model shown: Omni 1.2 Flash. One 6-second 16:9 720p clip, quoted 18 existing credits. Actual post-job balance not yet checked. No retry.
- Generation approved approximately 20:39:10 UTC; completed file downloaded by 20:40:10 UTC. Approximately 60 seconds approval-to-download, including queue and interaction; provider compute duration unknown.
- Download retained: `C:\Users\saura\Downloads\Ancient_Indus_reconstruction_cam…_031c662e.mp4`. Actual Downloads known-folder location verified. Copied without overwriting into the repository.
- Local original: `production/generated/validation/prototypeB_flow_v7_20261107/S02_flow_omni12_take01_original.mp4`.
- 3,892,658 bytes; SHA256 `1bc20827d11ab85c5f0c611552cd183921202f3cb883caf3a89d623d8c00df5e`.
- Probe: 1280x720, 24 fps, 144 video frames, 6.000 seconds; audio stream 6.037333 seconds. Audio contents not auditioned or cleared for the edit.

## Input and generation specification

Input: `production/generated/validation/prototypeB_lived_in_v5_20261107/assets/street_ai_plate.png`; SHA256 `59c423a41c4df49c09ab048cfd8e031c2e50efa6f9e3aa1e0aced898775ba352`. Existing project-generated image, not archaeological evidence; original publication-rights and historical caveats retained.

Submitted motion specification (also displayed in generated media history):

> Camera slowly dollies forward at eye level with real depth parallax, not a digital zoom. Preserve the exact warm plastered buildings, brick well, platform, covered channel, doorways, proportions and golden light direction. One small distant anonymous backlit adult crosses the far end naturally, no close face or costume detail. Subtle dust in sunlight, restrained natural movement. No new ornaments, writing, vehicles, pipes, flowing water or moving drain covers. No morphing buildings, floating feet, cuts, titles, narration or music. This is an illustrative ancient Indus reconstruction, not archaeological evidence.

The surrounding request specified one clip, starting from the uploaded image, cost confirmation first, no additional image generation. Flow quoted 18 credits and confirmed 6 seconds/16:9/720p/Omni 1.2 Flash before approval.

## Review performed

Full video decode passed. All 144 frames inspected chronologically in four 6x6 sheets at 320x180 per tile, plus full-resolution midpoint. Observable forward-camera perspective change and independently walking background figure; no obvious structural morphing or abrupt cuts at that review scale. This is native generated video, unlike the earlier still/Python and Blender-projection tests.

Limits: not full-resolution every-frame or real-time audiovisual QA. Background figure has generated clothing/anatomy that are not historically validated; no identity inference. Street remains visually sparse. Publication rights, final script and historical/editorial gates remain open. Result supports continuing a bounded matching-shot test, not declaring the documentary finished.

## Pending second shot

Matching detail source: existing `detail_covered_ai_plate.png` from the same v5 assets folder. Automatic approval review rejected this separate image upload because explicit egress permission named only the street image. A specific Google Flow upload authorization was requested; no workaround or second generation submitted. Preserve the first result and all earlier versions.

No new Blender render. No deletion or destructive overwrite. Cash purchase this pass: none; credits are not assumed to have zero economic cost. Creator time, agent billing and provider compute duration unknown.
