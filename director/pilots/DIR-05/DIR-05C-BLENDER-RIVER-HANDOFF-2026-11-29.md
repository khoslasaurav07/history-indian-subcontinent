# Bengal Blender river revision · November 29, 2026

Film Director delivered the revised six-beat internal animation workprint with 553 frames at 24 fps, 1280 × 720 and stereo sound. Both river views use naturalized native arm poses and a layered far bank. The frozen CASTSET workprint supplies 436 unchanged source PNGs and bit-identical AAC. [CASTSET handoff and source context](DIR-05C-BLENDER-CASTSET-HANDOFF-2026-11-29.md) · [Original R3 handoff](DIR-05C-BLENDER-LOOP-R3-HANDOFF-2026-11-29.md)

## Local reproduction and review

The workspace folder is `production/generated/validation/dir05c_blender_castset_20261129_river_v1/`.

| File | SHA-256 |
| --- | --- |
| `Bengal_River_Refined_V2_Animation_Workprint_720p24.mp4` | `452b4809cec196caa1ba68b10ba4ffdda7e5b0db081da85811fd31cab2f28dc8` |
| `Bengal_River_Refined_V2.blend` | `db0998dcdefb675c419fe000225041f3ac12d5570d653ff0eccd3ebaa90f9d19` |
| `checks_v2/f0204.png` | `dac4dc002ec3c0ad3f63d4ab8a5e6c4a389c169e903691adf640d1dd6a286093` |
| `checks_v2/f0532.png` | `5895aad28ada79d4d2e2ba2820ff362c7b89f5038146f551f8796840e409defd` |

The frozen source is the sibling `dir05c_blender_castset_20261129_v1/Bengal_CastSet_Guides_V3.blend` (`07f564750f3d5cc0fab468ae432966496a34c200bec519194c88171069e35f14`) and `Bengal_CastSet_Animation_Workprint_720p24.mp4` (`75092b5eadb7ce4b76c6a2d5b7afe5297191e5902b5b1fb8ab656756f0ceda56`). Open the source in Blender 5.2.3, run `refine_river.py`, and run `refine_depth_v2.py` against its new scene. Render Blender frames 176–246 and 508–553 inclusive to `frames_v2`; this is zero-based MP4 f175–245 and f507–552. `complete_river_v2.py` copies the other 436 verified PNGs, uses baseline AAC without re-encoding, and checks a full decoder run. `render_assembly_evidence_v2.json` records hashes and raw decode output. `audit_native_pose.py` can reproduce the baseline and revised same-frame pose readbacks.

## Correction and limits

- The earlier river retarget used the same world-facing palm normal on both hands while reusing puppet wrist targets. The new native clavicle, upper arm, forearm, wrist and finger keys follow a stride-opposed swing in body space and turn the left and right palms inward. Eleven matched samples across both views show maximum hand-to-forearm angle 67.14° before and 1.34° after. At those same samples both lead feet agree with baseline. Seven payment samples likewise agree on both wrists, disk position and visibility.
- The original layered silhouettes projected behind a raised, visibly faceted bank. V2 smooths and textures the shoreline and places lower-contrast scan-derived crowns high enough to read through the closer groves. The distance cue is clearer in the oblique departure than in the side-angle march. Some crowns still repeat and some overlap head wraps in projection. None of these generic models establish historical location details. Reused Poly Haven `Island Tree 01` data are packed in the scene. [Poly Haven source](https://polyhaven.com/a/island_tree_01) · [CC0 terms](https://polyhaven.com/license)
- Fingers can still look stiff or spread on the forward swing. The retained cast has large cuffs, imperfect garment seams and a visible clerk robe intersection at the established f493 tuck sample. Six-beat timing, fitted gait and existing soundtrack carry through. The artifact remains an internal animation workprint. Synchronized viewing/listening, one-pass phone title reading and final wardrobe/appearance approval remain open.
- Independent QA returned a scoped PASS for internal workprint. They compared 16 three-way export stills, 16 gait-phase samples and native close-ups. The full file decoded at constant 24 fps, decoded PCM matched the baseline, and there was no material new silhouette loss. See the local `independent_march_qa_v2/` evidence. Final render and assembly time were 323.4 seconds for the 117 revised frames and 4.292 seconds to encode. Full-file decode took 0.313 seconds. The authorized work ran approximately 12 minutes 24 seconds from 19:22:01 to 19:34:25 CST before independent disposition. Hands-on time and peak VRAM unmeasured. Zero incremental spend, provider calls or Flow picture inputs.

