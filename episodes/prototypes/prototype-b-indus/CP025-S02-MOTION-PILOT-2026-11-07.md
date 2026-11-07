# Prototype B — S02 v2.5 motion method pilot

**Date:** 2026-11-07. **Stage:** First cheap motion-method test, not final lookdev. **Visual target:** S02-VT-A (right-turn lane), already Approved in Notion. **Strategy:** v2.5, shot-driven AI video + Blender mixed media.

## Method and actual deliverables

Used the AI-generated 1672 × 941 concept keyframe `golden_lane_through_the_ancient_city.png` from the project ChatGPT conversation (SHA-256 `676ec8d6171bab99792a465ad6597e3aff51af902e69c8e9b17ba871098de79c`). **It is an artistic interpretation, not a photograph or source-backed finished reconstruction.**

Created two different **five-second, 1280 × 720, 24 fps, 120-frame H.264** animation treatments from exactly the same image:

1. **Simple single-plane camera push**: mild zoom and truck, 0.70 seconds of in-session encode time.
2. **Two-foreground-card 2.5D parallax**: two hand-traced near-wall mattes, shallow near-edge inpainting, a modest foreground/background velocity differential and global push, 4.41 seconds of in-session encode time.

Both passed `ffprobe` duration/frame/resolution checks. A versioned 5-second side-by-side diagnostic clip, two three-frame contact sheets, matte diagnostic, source script and machine-readable manifest/QA output were created. First comparison attempt failed early because of an array-slice mistake; its 261-byte incomplete file was preserved. The corrected `v2` comparison has 120 frames and is valid. Output rendering occurred in the ChatGPT **Linux container**, not the user's Windows workstation.

**Source script:** [render_s02_parallax.py](https://github.com/khoslasaurav07/history-indian-subcontinent/blob/main/production/scripts/video/render_s02_parallax.py). It requires OpenCV, NumPy, Pillow and FFmpeg and uses `--source` and `--out`. It refuses existing result output paths. Example:

```powershell
python .\production\scripts\video\render_s02_parallax.py --source .\production\assets\your_cleared_ai_street_keyframe.png --out .\production\generated\validation\prototypeB_S02_v25_motion_unique_run
```

For this run the complete source image, scripts, results, QA and contact sheets are packaged as a downloadable conversation attachment, not committed as large binaries to Git.

## Honest creative evaluation

**Technical execution: PASS. Visual method selection: UNRESOLVED.**

- The selected composition already avoids the old wall-like blocked street. This improvement comes from the **AI-generated keyframe composition**, not from 2.5D motion.
- Sampled start/middle/end frames show **very subtle** parallax; the viewer benefit over a simple push is not yet clear. The 2.5D technique costs extra mask/repair effort; choose it only if its apparent depth adds meaningful value to the finished edit.
- Because the keyframe is generated, exact rooflines, doorways, pottery, trees/vegetation and the distant human may be invented. Verify, remove or de-emphasize consequential specifics before public-facing use.
- This is **not an AI-native generative video test**, Blender render, historically approved foreground illustration, complete editorial transition or final Prototype B GO.
- All external asset/generation purchases for this *motion test* were $0; time measured here covers only clip generation (the two clips: 4.41s and 0.70s; combined pilot tool run 7.45s). Total agent/human labor, token/inference cost and video-model API pricing are unmeasured, not zero.

## Next production actions (no new method approval)

1. Inspect the diagnostic side-by-side clip and choose the *simplest effective* S02 movement style. If 2.5D's parallax is not perceptually valuable, keep the single-plane push or test an AI image-to-video clip. Do not assume 2.5D is mandatory under v2.5.
2. When access to the actual workstation S04 v7 MP4 and packed scene is available, run a short **S02 → S04 editorial cut**, optionally grade/match the lighting; fix the small known S04 sump/ground seam only if necessary for the reveal. Do not pretend the generated S04 water illustration is validated 3D.
3. Separately, compare one rights/claims-constrained **AI-native motion test** using the same visual target; inspect the entire result for invented period details, background morphing, implausible camera motion and temporal artifacts, and log provider/model/generation cost. No paid subscription or purchase without explicit authorization.
4. Keep source/rights metadata, quality and cost measurements in the shot ledger and use an existing meaningful checkpoint. Historical/editorial final, sensitive foreground, script and publication gates remain.

**Files in conversation package:** `render_s02_parallax.py`, the AI-generated input image, `test_01/S02_VT_A_2p5D_parallax_5s_720p.mp4`, `test_01/S02_VT_A_simple_push_5s_720p.mp4`, `test_01/S02_two_method_comparison_v2_5s.mp4`, `test_01/S02_2p5D_contact_sheet.png`, `test_01/S02_simple_push_contact_sheet.png`, `test_01/S02_parallax_mattes.png`, `test_01/S02_v25_pilot_manifest.json`, and `test_01/S02_video_QA.json`.

**Reason for missing S04 integration:** S04 v7 generated media remains on the Windows workstation and was not available via this session's mounted files or the user's Library search. Do not claim workstation execution or visual integration.
