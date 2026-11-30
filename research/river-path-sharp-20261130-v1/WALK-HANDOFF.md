# River-path walking study

**Internal technical candidate ready for MAIN and independent playback.** One fixed view, two unarmed editable Bengal V6 actors, 88 frames at 24 fps, 1032 × 576, 3.667 seconds, silent H.264 MP4. The lead walks toward the right foreground and briefly looks nearer camera before returning toward the path. The follower holds staggered spacing and an independent step phase. [Playable MP4](walk-study-v1.mp4) · [Decoded representative frame](walk-study-v1-keyframe.jpg) · [Decoded chronology](walk-study-v1-chronology.jpg) · [Editable scene](walk-v2.blend)

## Set and staging

The exact original-camera 2752 × 1536 SHARP raster supplies the set. The composite resizes it to delivery dimensions without changing the framing, lens or camera position. The rendered foreground contains the two cast rigs and a shadow catcher. A separate horizontal contact plane defines the dry walking lane. The photographic set supplies the bank, ground texture, reeds, trees and water. The plane and the assumed 1.69 m camera height and 6.05° downward pitch are manual staging choices. The study has no field measurement of the path slope, actor scale or shoreline depth. The actors use their inherited V6 body scale. [Set evidence](ENVIRONMENT-HANDOFF.md) · [SHARP projection](projection-evidence-v2.json)

| Item | Evidence |
| --- | --- |
| Frame basis | Original-camera SHARP PNG SHA-256 `151be11a93ca0f9fc9776e7fee7809711df121700e9d92288df8526173137cfe` |
| Source cast | `Bengal_Production_Cast_Payroll_V6.blend` SHA-256 `944405958ab2bc039c91ae3d66e736985f69a991e37f8d205f1c4d486a22033b`. The active scene links two V6 armatures and their skin, wardrobe and groom. Their prior shot actions are replaced here. |
| Walking reference | M02, CMU 82_08 stand-still-to-casual-walk, native 120 Hz BVH, SHA-256 `9e3cb933f7e318024a3150807bd392593f3ece5d4f1a8057ace456b0e33b1784`. Native samples 1250–1440 serve as the source window. |
| Motion split | Measured BVH shoulder-relative wrist tracks inform arm swing. Periodic counter-swing, two-bone leg IK, alternating support, travel, weight sway and head turn are authored on the V6 rig. Lead and follower travel at nominal 0.86 and 0.83 m/s with 1.12 and 1.18 s gait cycles. |
| Look | The lead turn builds from f21 through f32, holds through f45 and returns by f60. The camera-facing change is a keyed head-axis proxy. Eyes and facial muscles have no independent expression animation. |

## Native-time review

The lead's planted foot alternates at f10 (right), f23 (left), f37 (right), f50 (left), f64 (right) and f77 (left). The follower's corresponding new contacts are f2,16,31,45,59,73,87. Both actors have at least one foot in stance throughout the 88 authored frames. I measured the minimum world height of all evaluated vertices of each sandal sole. During stance, the observed range is −0.0632 to +0.0001 mm versus the fitted contact plane. Swing reaches 121.7 mm. Rig-pivot planar drift measured within a single uninterrupted heel or forefoot support is at most 0.0015 mm. That last value tracks the authored support pivot. The sole heights come from evaluated meshes. They describe sampled geometry, without measured force or true center of pressure. The leg solver applied no reach clamp. [All frames](walk-v2-geometry.json) · [Reduced contact evidence](walk-v2-support-summary.json)

Lesson L015 retest on this exact candidate covers two full-body projected extents on the fitted path. The skin, headwear and sandal envelopes remained within x 25.5–76.3% and y 31.0–91.7% across the sequence. Both stay visibly inside the foreground crop in the chronological samples. The prior Human Eye V6 opening foot-plant finding was retested as alternating stance on a stationary plate. The separate camera-envelope study has no effect on this shot.

Decoded review frames are f0,12,24,36,49,61,73,87 in left-to-right, top-to-bottom order. The representative JPG is f61 at 2.542 s. Subtle contact shadows appear beneath the cast. The fixed water has no motion. The V6 garments and facial geometry retain a stylized appearance, and expression is small at delivery size. Internal checks covered all 88 decoded frames for integrity, framewise geometry and the selected images in chronological order. Independent normal-speed performance and cloth review are open. This candidate makes no historical claim or production clearance.

## Execution and recovery

First staging proof `walk-proof-f36-review.jpg`; one bounded correction improved face fill and opposed arm swing in `walk-proof-refined-f36-review.jpg`. One motion render. The original environment and both proof versions are preserved. [Build animation](walk_scene.py) · [Render saved scene](render_walk.py) · [Composite and encode](compose_walk.py) · [Reduce contact evidence](summarize_walk.py)

The saved Blender scene hash is `0a6e29845181f68568b128f7759e635223c03a69c1d0e31b830c8a32aba79edc`. Clip SHA-256 is `c787fcf00f9bca92183222b5d47d36fd1586d944c72a795337fbaf8253fea0e3`. GPU render took 241.689 s. Composite, encode and all-frame decode took 7.002 s. [Decode and encode sidecar](walk-study-v1-encode.json)

No provider spend, new software, production changes, or publication. The next recipient is MAIN for candidate disposition and assignment to independent playback review. Stop at this delivery gate.

## Producer’s delivery-size findings · 30 November 2026

On walk-study-v1.mp4 the producer saw apparent sliding and rigid upper bodies, flat garment/skin shading and unusually crisp, contrasty actor edges. No individual time was supplied for these whole-shot findings. Lead f23–42, f32/60/87, follower f25/57/81–83 and the f37/f60 matte comparison are nominated retest windows from prior QA. Film Director owns gait and gaze, cast artist owns moving fit and surfaces, lighting artist and compositor own grounding, contrast and softness. [One-attempt test plan and external options](RIVERBANK-REALISM-PLAN.md)

## Independent Human Eye review · 30 November 2026

**Stage disposition.** Independent QA returned ADJUST. MAIN retains the exact walk as the contact baseline. Film Director owns the capture-led motion and gaze retest; cast artist owns the moving hem and sleeve. This release’s staging correction and motion render were used. See the [frame-specific QA verdict](independent-qa-20261130-v1/INDEPENDENT-QA.md) and [MAIN stage record](main-review-20261130-v1/MAIN-REVIEW.md).

Human Eye recommends ADJUST for the lead’s unclear gaze target, similar upper-body acting and repeated white shorts showing through the moving tunic hem at f32,60,87. The fixed-view lead/follower travel and alternating support read. Both performers were reviewed across all 88 frames in sequence. All 390 sweep frames contain environment only. Native-speed perception remains open. Film Director and cast artist own any subsequently authorized corrections. Independent QA owns the verdict. [Findings, exact samples and retests](human-eye-review-v1/HUMAN-EYE.md)
