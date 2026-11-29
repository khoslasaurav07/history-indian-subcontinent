# DIR-05C-SLICE v3 · Independent QA · 2026-11-29

**ADJUST for the departure continuity. Full audiovisual clearance is BLOCKED.** The repair removes the old table collision and static locator. The cut at 21.125 s still jumps the clerk's position. This session decoded the entire cut and inspected frames across the full timeline, but could not perceive audio or review synchronized 24 fps playback. No picture lock or publication clearance follows.

## Candidate and coverage

- Live GitHub `main` and local HEAD matched `1d988a6a40c4ac75816608d0c613047a3652d8ff` at review start. The exact local file was `production/generated/validation/pilot_dir05c_slice_20261129/DIR05C_Bengal_silver_disk_review_v3.mp4`, 9,342,230 bytes, SHA-256 `26cbac605fd82cb70b19704eb0f61e7cd21d1ba1cf23acf2c69edcbaa9407df9`.
- FFmpeg 7.1 decoded the full H.264 video and stereo AAC-LC audio without errors. Video is 1280×720 at 24 fps, 553 frames, 23.041667 s by frame count. Audio is 48 kHz, −15.9 LUFS integrated, 1.7 LU LRA, −4.1 dBTP, with no clipped decoded PCM samples and no intervals meeting −40 dBFS for 0.25 s or more.
- Visual review used 93 timeline samples at 4 fps, 66 departure samples at 12 fps, all 30 frames in three targeted 24 fps frame sequences, eight 640-pixel detail frames and eight 360-pixel stills. Frame indices are zero based. Native playback cadence, simultaneous sound and picture, actual phone reading, creator listening and independent viewer comprehension remain unverified.

## Timecoded findings

| Time | Finding | Evidence and scope |
| --- | --- | --- |
| 0.000–3.250 and 17.542–21.125 | **PASS** · payroll mattes | Sampled payroll views are full bleed. Across all 164 checked frames, the darkest mean among the outer three picture rows was 99.37/255 at the top and 89.19/255 at the bottom in 320×180 grayscale. No residual horizontal black band was visible. |
| 3.250–7.292 | **PASS** · farmer timing | Same cut points as v2. The wider preserved farmer, march and painting block, f78–330, averaged 0.306/255 luma levels of difference across corresponding v2 and v3 frames after scaling to 320×180. This is consistent with re-encoding the same picture. |
| 10.250–13.792, especially 12.000–13.750 | **OPEN** · painting attribution | “Later painting, c. 1818 (Benjamin West)” could be read in the paused 360-pixel samples. It is small and angled along the bottom of the mount. A single normal-speed phone pass remains outstanding. |
| 13.792–17.542 | **PASS** · locator motion and paused date reading | The river and delta visibly reframe over 90 frames. All 89 adjacent pairs changed within a 320×180 central region excluding the dates, with median normalized luma MAE 0.000854 versus 0.000000 across 78 v2 pairs from its shorter map hold. “12 August 1765” and “Rennell locator · 1776” were readable in samples at 13.792, 14.875, 15.958 and 17.500 s. Single-pass phone readability is open. |
| 18.458–18.792 | **OPEN** · clink audibility | The clerk's fingers reach the sepoy's palm near the 18.550 cue. The coin itself is partly obscured in the sampled transfer. The effect stem peaks within the first 80 ms at 18.552688 s and is 25.87 dB below the narration stem by RMS in that window. That level suggests possible masking. Audible alignment and intelligibility were not checked. |
| 19.500–20.125 | **PASS** · original collision | All f468–483 show the sepoy withdrawing his hand toward his waist while remaining clear of the table and seated clerk. Samples through f506 and the cut pair show the new edit skips the original crossing. |
| 20.590–22.910 | **OPEN** · footsteps | The stem has two onset windows before the 21.125 cut and five after. The first starts 0.535 s before the cut, while the sepoy remains at the table in the sampled picture. Early steps sit beneath narration. Whether they sound like a useful lead-in or premature movement is unverified. |
| 21.125, f506→507 | **ADJUST** · clerk position | Frame 506 shows the beige-turbaned clerk seated at screen right. Frame 507 cuts to the file beside the gate with the apparently same clerk upright in the left foreground. The cut skips the collision but leaves a visible position and posture jump. The sepoy's dark turban, blue coat, bag and long gun carry across the cut. Normal-speed impact remains unverified. |
| 22.208, f532→533 | **OPEN** · equipment match in motion | The tighter gate view cuts to a wider rear view. The visible long guns, straps and satchels carry through at the checked cut frames without a visible dissolve. The wider view exposes details previously occluded, so exact item-by-item continuity and normal-speed distraction remain open. |

The narration WAV hash `0daff462655a9a6a56520cf5bb979b3b9635e9ee948b6d829f14b79cbb1e3880` matches the measured cue record. Recombining narration, Foley and underscore matches the delivered premix to −99.1 dBFS residual after a fitted gain. The decoded AAC and the premix have 0.999960 same-index sample correlation over their common span. This corroborates the approved narration asset in the v3 mix. Fresh listening for wording, pronunciation, pacing and masking was not performed. Prior cue measurements give 172.6 spoken WPM over 21.556 s, above the L013 145–165 range, and 161.4 WPM over the cut. Delivery impact remains open.

## Stage handoff

| Field | Record |
| --- | --- |
| Task ID | DIR-05C-SLICE v3 |
| Owner | Independent QA Supervisor |
| Deliverables | This timecoded report, evidence JSON, frame sheets, and decoded audio evidence |
| Status | ADJUST on the visible cut. Full audiovisual clearance BLOCKED pending normal-speed sound-on and phone review. |
| Next recipient | Film Director receives findings. MAIN owns stage disposition after the one approved repair. QA Head on standby. |
| Blockers | 21.125 s clerk continuity and missing full-rate sound-on/phone checks. Creator playback and viewer comprehension unverified. Any further repair requires stage disposition. |

[Operational task](https://app.notion.com/p/424f022467708179adf6c68accdeb1a0) and [v3 release](https://app.notion.com/p/427f0224677081c98ed6ee210b3bbce0) read during QA. Release status **Approved** and Human Comments blank. No discussions were returned and the connector reported suggested-edit access requires an upgrade. Completeness of discussion visibility could not be established. Release covers one internal repair. QA added $0, zero provider calls or credits, and zero new production renders. Reported cumulative production usage was 49 included Flow credits and $0.034 narration cash.

Frame sheets and decoded audio are under `production/generated/validation/qa_dir05c_slice_v3_20261129_v1/`. The report and JSON are the separate versioned checkpoint for STATE/HANDOFF continuity under the local write restrictions.
