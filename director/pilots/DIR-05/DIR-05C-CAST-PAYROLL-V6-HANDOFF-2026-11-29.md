# Bengal cast and payroll V6 · November 29, 2026

The final local candidate contains the full six-beat, 23.041667-second cut at 1280 × 720 and 24 fps. Whole-file decode returned 553 frames with zero errors. Cast V2 supplied 389 unchanged PNGs, Payroll V4 supplied 148, and Payroll V6 supplied 16 revised donor withdrawal frames. All reused PNGs matched their source bytes. The existing AAC stream remained bit-identical at SHA-256 `a505e3fba7d1fee6f1b3e460970dc3bc8a9dbb15839adf3eeee857e7a7818c51`. Independent QA received this exact file after native checks.

## Local artifacts

In `production/generated/validation/dir05c_blender_bengal_cast_20261129_v1/`:

| File | SHA-256 |
| --- | --- |
| `Bengal_Production_Cast_Payroll_V6_720p24.mp4` | `5e8344decd5640b4e0878484b438b7fd0f759cae68a1630693c4840f166ceb2f` |
| `Bengal_Production_Cast_Payroll_V6.blend` | `944405958ab2bc039c91ae3d66e736985f69a991e37f8d205f1c4d486a22033b` |
| `Bengal_Cast_Payroll_V6_Full_Matched_Faces.png` | `e864ac5de9f577e6d6640476f4fee4b2be6c6efd7d6bb6b22c3a08b09eb252ea` |
| `payroll_alternate_v4/alternate_0446.png` | `8fa09c12d4895d5be3869595c9be4919f9fdade5259a013c85eaad6828483002` |
| `payroll_alternate_v4/alternate_0493.png` | `823445b61c7d2c3f6b20695e910c6a9bdff080af5a82ebc7c94dc8a1494c2a69` |

`frames_payroll_v6/` is the exact native PNG sequence. `render_assembly_payroll_v6.json` records source hashes and decode. The face sheet places the exact Production V3 appearance on the left and final V6 appearance on the right. Rows use Blender frames 48, 159, 445 and 532. The alternate camera images use V4, whose f446 and f493 poses and native picture frames are reused in V6.

## Change, verification, and limits

- The farmer, pay clerk, revenue clerk, recurring lead and four followers have individual jaw and cheek profiles, nasal shape, eyelid contour, skin finish, and facial hair treatment. The lead and relevant followers retain their identity in payroll and march coverage. The new brows use tapered surface-projected hairs with the inherited independent brow timing. The older raised angular brow meshes are disabled. Differences are strongest in the nearer shots. At march scale the common wardrobe and underlying anatomical family still read as stylized.
- Both payroll shots now use a continuous arm solve and less clenched idle poses for visible waiting soldiers. The former lead palm folded away from the forearm by up to 142.7°. Actual saved armature samples across 164 frames and ten hands show a maximum 9.84° forearm-to-palm angle after the revision. The donor's specific retraction snap from f460 to f461 was eased without changing the preceding pay handoff. Across f450–470, the measured donor forearm frame-to-frame maximum went from 38.75° to 5.86°, wrist 39.16° to 5.74°. Independent same-camera and actual alternate views verified visible cuff-to-wrist continuity at f446 and f493 and grounded the earlier coat-through visual finding. The pouch mouth remains obscured in the shot. The active farmer slide, synchronized placements and stylized river treatment come from Production V3/Cast V2.
- The final keeps the 175 archival and locator source frames, all cut timings, the full mix, and the reconstruction disclosures. Blender 5.2.3 rendered every rebuilt picture and used the existing CC0 MPFB cast, generic Poly Haven textures/trees and verified historical plates. Rain served as native facial-control reference earlier and contributes no model or pixels. Flow v4 served as picture/production reference. No Flow material entered the candidate. [Production V3 handoff](DIR-05C-BLENDER-PRODUCTION-V3-HANDOFF-2026-11-29.md) · [Cast licensing and provenance](DIR-05C-BLENDER-CASTSET-HANDOFF-2026-11-29.md)

Reproduce from frozen Production V3 with `refine_cast_faces_v2.py`. `payroll_hand_polish_v4.py` creates the corrected payroll ranges (Blender f1–78 and f422–507), and `smooth_payroll_donor_v6.py` refines only f453–468. Render those ranges from the respective sources and use `complete_cast_payroll.py V6` to rebuild in a clean in-root review folder. The read-back scripts are `verify_payroll_axes.py` and the upstream `verify_native_contact_v3.py`. Use `proof_cast_framing_v2.py frames_payroll_v6 Payroll_V6_Full` for the exact face comparison.

Cast V2 rendering took about 829 seconds, Payroll V4 about 432 seconds and the V6 patch 67.1 seconds. Some processes overlapped. Final encoding took 4.142 seconds and full technical decode took 0.309 seconds. Build spend was $0. Peak VRAM and hands-on labor were unmeasured. Final independent visual disposition and actual synchronized phone-size listening are separate from this technical handoff.

