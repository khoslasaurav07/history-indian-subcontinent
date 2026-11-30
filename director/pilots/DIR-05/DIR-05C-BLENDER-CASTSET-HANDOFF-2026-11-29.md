# Bengal native cast and sets · camera proof · November 29, 2026

**STOP at camera proof.** Film Director fitted the native adult cast and revised sets across all six beats in Blender. Independent QA stopped the separate CASTSET stage before full rendering. Both native march views show implausible rearward legs and poor ground contact. The adult anatomy and textured environments are visible advances, while the garment joins, facial finish and staging still fall short of the storyboard look. R3 remains the complete playable Blender cut. This attempt delivered an editable project and one matched proof sheet.

## Exact local delivery

The folder is `production/generated/validation/dir05c_blender_castset_20261129_v1/`.

| Artifact | SHA-256 |
| --- | --- |
| `Bengal_CastSet_Candidate.blend` | `189f7dd94d364f9bce960daeaa2cbdc949c58119ad4e97678258b41db9e1be8a` |
| `Bengal_CastSet_Camera_Proof.png` | `b1be7d2af5524d50f238c8e6ed876932b4d4d594887e789d811560ae67526663` |
| `Bengal_CastSet_Candidate_fit.json` | `3f4bf773b89d2dbdd4b4f5697790defe3c10078823aec7a553148b4c03331dcc` |
| `retarget_castset.py` | `3af1b56920c63f02b3addcf2b28358a64bec8088715fb8b01622e356ce3f9a7e` |
| `castset_environment.py` | `6550a6a582714df12ffffbbf3b454fd014ecf1e3dc873e623dea4242f4c4a5b6` |

The sheet puts the approved storyboard on the left, exact v4 source frames in the middle and the native result on the right at Blender frames 48, 145, 204, 317, 399, 447 and 532. V4 uses zero-based indexing. Painted archive f317 and locator f399 came from R3, whose editable shot objects and camera markers carry forward. Reference images appear only in the comparison sheet. The recast picture in Blender uses its own geometry and cleared archival sources.

The .blend reopened with 12 native performer armatures, 21 packed images, four packed WAVs, zero external linked libraries, both scenes bound to frames 1–553, and seven existing camera markers. Compared with R3, the archive locator and painting stills remain readable. The attempted native pay gesture uses a resized coin and authored hand anchors. The palm target audit reports zero positional clamp at key transfer and tuck samples, but that audit checks a calculated target rather than visible hand/coin contact or cloth deformation.

The final dressed cast v3 is in the R1 sibling `dressed_cast_v3/`, SHA-256 `3e800fba7f3be5e17be16279db92e25c65c02edfa8587fc3a9df0002d75fe6da`. It uses CC0 MPFB anatomy and rigging with authored clothes, heads, sandals and pockets. The local cast handoff records exact append collection names, source licenses and neutral fit results. The local Poly Haven model Island Tree 01 supplies linked generic foliage silhouettes, with 2K Clay Plaster and Sand 01 forming the generic PBR surfaces. No land or costume inference is approved from these assets. [R3 handoff](DIR-05C-BLENDER-LOOP-R3-HANDOFF-2026-11-29.md) · [Poly Haven Island Tree 01](https://polyhaven.com/a/island_tree_01) · [Poly Haven license](https://polyhaven.com/license)

## Verified gait failure

The retarget build excluded the old calf and sleeve guide objects from Blender viewport evaluation before reading their animated world transforms. Their matrices were stale while the roots progressed. In the saved recast lead, both ankles trail the root by approximately 0.68–0.70 m at f204, and their heights are approximately 0.40–0.46 m above the root. The no-save readback toggled the source calf's viewport exclusion. With the guide evaluated, the intended right ankle target changes from x +0.153 m, z 0.074 m relative to source root at f194 to x −0.093 m, z 0.237 m at f204. The same native fault appears in the closing shot at f532. This confirms a transform capture defect in addition to gait needing physical review. No repaired pose or new render was produced under this released stage.

A future released attempt should sample evaluated limb guides before hiding them or leave them evaluable with render visibility disabled. Validate per-frame source transform variation, ankle trajectories and contact tolerances before another camera proof. Front-facing table clothes need a cuff and shoulder pass in actual posed frames. The independently observed canopy repetition and hard shoreline still call for look clearance.

The dressed v3 integration took 21.4 seconds. The five native stills took about 61.3 seconds including Blender startup and cold draw. The technical v1 integration took 22.8 seconds and was superseded before the single reviewed proof. The proof was sent around 19:03:38 CST after an 18:53:30 stage start. Agent hands-on time, creator time and peak VRAM were unmeasured. Incremental provider spend and credits were zero. No full CASTSET MP4 exists. Synchronized human playback and historical wardrobe review remain open.

