# Riverbank march and camera test, 30 November 2026

## Stage decision

MAIN retains the original fixed SHARP view and the walk as a contact baseline. **ADJUST the performance.** Two unarmed walkers and their alternating footfalls read at 1032 × 576. Between f23 and f37 the lead moves forward over one planted sandal and transfers to the other. Both figures repeatedly lift a knee under a nearly upright chest. The rear walker steps on a different beat but looks like the same performance from farther away. At f32–45 the lead looks out toward the audience. The turn is visible. What caught the lead’s attention is unclear. At f32, f60 and f87 the white shorts visibly break the outline of the red tunic.

The Film Director delivered the [original 88-frame walk](../walk-study-v1.mp4) from `walk-v2.blend`. The camera artist delivered the [390-frame sweep](../camera-envelope-20261130-v1/camera-envelope-sweep.mp4). MAIN reconciled both completed jobs against their originating chat. The previous QA review stopped after inspecting camera stills. Successor reviewers inspected the saved outputs. [Walk construction and measured contact](../WALK-HANDOFF.md) · [Camera measurements and handoff](../camera-envelope-20261130-v1/CAMERA-ENVELOPE-HANDOFF.md)

Human Eye examined each performer across all 88 frames and all 390 environment frames. Independent QA confirmed that the lead’s pelvis advances about 0.21 m along the walking direction relative to the planted heel from f23–29. The repeated upright chest and abrupt raised knee weaken the impression of taking weight. Neither review established real-time perceptual playback. [Human Eye movement advisory](../human-eye-review-v1/HUMAN-EYE.md) · [Independent QA verdict and frame-local retests](../independent-qa-20261130-v1/INDEPENDENT-QA.md)

## What the camera supports

| Empty-set use | Largest supported tested move | First warning and failure |
| --- | --- | --- |
| Slide, full frame | X ±0.10 | Mud grows soft and streaks inward above this range. At f32 (1.333 s, X −0.382) and f105 (4.375 s, X +0.271) the first pixels drop below 10% opacity. By ±0.50 the black corners are visible. |
| Slide, central 84% of width and height | X ±0.25 | At −0.50 blurred soil persists inside the crop. At +0.50 a dark corner also survives. |
| Push forward, full frame | Z +0.50 at f193 (8.042 s) | At +1.00 the frame is filled, but gravel loses texture and the right reeds run out of frame. +0.25 gives a future cast test more margin for feet. |

All translations use uncalibrated SHARP model units and a fixed lens. The water reflections are baked into the source image. A moving camera with actors still needs a separately tested ground fit, complete feet and shadows. [15 measured viewpoints](../camera-envelope-20261130-v1/camera-envelope-proof.jpg) · [Crop details](../camera-envelope-20261130-v1/camera-envelope-crop-details.jpg)

## Gemini comparison

The combined standard paid-tier estimate is USD 0.0434 for 7,868 input and 4,217 output tokens including thinking. Account billing was unavailable. The 960 × 536 sweep copy decodes through all 390 frames at 24 fps. Its SHA-256 is `0d8d60da4bb19f8f03a14deef52995c3b52de0463f0bb7d1258f578e70db6dfc`. [Google standard pricing](https://aistudio.google.com/docs/pricing#gemini-4-hydrogen)

Two blind inline API calls to `gemini-4-hydrogen` completed. The march used the original MP4 at a requested 8 fps. The sweep used a 960-pixel-wide review copy at a requested 4 fps so the entire test fit the 12 MB inline limit. Both originals are silent. Actual provider sample times are unknown. Walk usage was 2,548 input and 1,647 output tokens including thinking in 14.65 seconds. Sweep usage was 5,320 input and 2,570 output tokens including thinking in 33.04 seconds. The API returned no billed amount.

* **Walk.** Gemini reported weak grounding and possible slipping over 0–3.5 s. Independent frame and rig checks found stable individual heel/forefoot support and visible forward progression at f23–29 and f37–42. Passing-leg overlap and faint contact shadows can make local contact hard to see. A continuous skid is unconfirmed. Gemini also flagged the waist at 0.75–1.375 s and swinging hands after 1.75 s. Frame review confirms a recurring garment outline defect. Mesh intersection and texture flicker require separate evidence. [Original Gemini response](277ecf8fabb6726253e58857172c1dbf2500ba39b35f9353fff5113d27af41e8.json)
* **Sweep.** Gemini located the broken lower-left and lower-right borders and the softer ground during the push. Direct native-pixel and alpha checks give the earlier frame-specific onset above. [Original Gemini response](98aceaefe9de56acdeed168bd2a5b1bd4e09ef1b9b00f646888ff3c08cd8352b.json)

## Viewing, ownership and restart

**Paper handoff completed.** The Film Director delivered the [next performance method](../NEXT-PERFORMANCE-METHOD.md). It pairs the lead’s look toward the eroded bank below the right-hand reeds with a delayed pace check from the follower. MAIN owns disposition of any separate build stage. Neither this proposal nor the older transfer instructions release a new render.

MAIN also followed both actors through all 88 consecutive decoded walk frames at review-sheet size, and the five camera legs through all 390 ordered thumbnails. In the walk the shoulders stay high while successive knees lift. On the camera sweep, the near path sweeps past the viewer while the opposite bank holds, then the exposed lower corner grows to a wedge.

MAIN examined frames decoded directly from both original clips, the full-delivery walk f61, the walk chronology, and camera benchmark/crop comparisons. MAIN’s focused walk sequence shows f18, 23, 27, 32, 37, 45, 50, 60, 77 and 87. The sweep sequence shows f0, 32, 45, 77, 105, 126, 193, 233, 300 and 389. This was sequential frame inspection. Continuous real-time viewing by MAIN remains unverified. Human Eye (GPT-6.2 Astra high) owns the movement advisory and Independent QA (GPT-6.2 Sol) owns scene disposition. [Walk frames](main-walk-footfall-sequence.jpg) · [Sweep frames](main-sweep-sequence.jpg)

**Attempts.** Walk used one staging proof, its one allowed staging correction and one motion render. Zero additional renders under that delivery release. Camera used one keyframe batch and one motion batch. The metadata-only recovery verified the same renders. Its delivery release is also complete with zero additional batches. No resumption of the coin scene. No moving-cast or final picture clearance.

**Retest on the next candidate.** Film Director’s delivered proposal uses M02 capture to drive pelvis, chest and shoulders across the support change. The viewer should locate the lead’s target and see the follower respond. Cast artist owns tunic hem and sleeve clearance across both swing legs. Compare against f23–45 and f60/87 at the same delivery size and rate. Human Eye and Independent QA own review of a future completed candidate. MAIN owns any subsequent build release. The producer has no artistic sign-off pending on these diagnostic clips.

**Evidence location.** Native MP4s, blend, splat, source JPEG, frames and visual sheets remain on the workstation. The walk SHA-256 is `c787fcf00f9bca92183222b5d47d36fd1586d944c72a795337fbaf8253fea0e3` and sweep SHA-256 is `5aeef7b9a467d87f51cf93eac478038a44a1a4c60c83f465b05e271be0a9e3e4`. Notion’s project task, Human Comments and page discussions could not be verified through the connectors exposed to this chat. Its desktop inspection was stopped by the producer. No Notion write or human approval is recorded for this stage.
