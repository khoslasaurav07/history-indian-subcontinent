# Bengal v4 review-efficiency pilot · 29 November 2026

The pilot used the already delivered CFR export for a separate review. The [approved v4 release](https://app.notion.com/p/427f022467708172998dc3dee728837c), [original handoff](DIR-05C-SLICE-REVIEW-HANDOFF-v4.md) and live GitHub main at `2f502a708bb45f18cc1f955ac81edb4ba80368bd` identified the candidate. The release's Human Comments field was blank. The connector returned no discussions and reported that suggested edits require an upgrade. The creator explicitly requested the pilot in chat.

## Candidate and preflight

- Candidate under the workstation project root: `production/generated/validation/pilot_dir05c_slice_20261129/DIR05C_Bengal_silver_disk_review_v4_cfr.mp4`. SHA-256 `fc6df145c3ad9f78961dfe70b7ea304a58b82581a90bd5487ce33a74c37cf191`.
- Portable FFmpeg 7.1 finished in **0.31 s**, decoding all 553 frames at 24 fps and the 48 kHz stereo audio. It reported zero decode errors and no black interval at the 0.041 s threshold. The EBU R128 scan measured −15.9 LUFS integrated and −4.1 dBTP.
- The 320×180 freeze scan at −60 dB for 0.25 s flagged **13.792–14.042 s**, the start of the locator move. Check that opening during playback. The detector measures small pixel changes and the flag does not establish a faulty freeze.
- The single 1096×700 JPEG took **0.55 s** to prepare. Stored locally at `production/generated/validation/pilot_dir05c_slice_20261129/review_efficiency_v4_20261129_v1/bengal_v4_changed_shots.jpg` (178,314 bytes, SHA-256 `9a3bf4595f39464f68cc4fb32fad527cdc752ff9f02020c9b2bbb900034fadf9`). Zero-based CFR frames in row order are 99, 246, 290, 330, 445, 506, 507, 513 and 549.

## Review and measurement

| Metric | V3 baseline | V4 pilot |
| --- | --- | --- |
| Still review files prepared | 10 archived QA sheets, about 23 MiB. The Film Director's total and actual image opens were unlogged. | **1** new sheet, about 174 KiB. The Film Director opened it **once** and saw nine tiles. QA opened zero images. |
| Full synchronized QA playback | Unavailable in the recorded agent review. | Blocked. Zero playback passes and zero seconds perceived. |
| Scoped model input tokens | Unavailable. | Unavailable for both roles. |
| Elapsed time | Comparable role timings unavailable. | Preflight 0.31 s and sheet prep 0.55 s. Film Director review 5.415 s (0.090 min). QA capability check 5 s (0.083 min). |

Nine fewer still files were prepared than in the archived v3 QA folder, a 90% reduction in prepared files for this partial comparison. V3 image opens, review minutes and role token counts were not measured. The prior v4 delivery also used timeline and detail sampling before this pilot. A completed-review saving cannot be calculated from this run. Incremental provider calls, credits and cash were zero. [V3 QA coverage and source](qa-v3-2026-11-29-v1/review.md).

Film Director used one image view in GPT-6.2 Sol at low reasoning effort. At 10.250, 12.083 and 13.750 s the credit was readable at sheet scale and appeared before the painting reveal. The 21.083–21.125 s cut reads from exchange aftermath to riverbank departure in the still pair. Caption reading time, cut cadence, temporal continuity and the sounds still require playback.

## Independent QA handoff · sound-on pass blocked

The independent GPT-6.2 Astra reviewer verified the local source commit and candidate hash. Available tools expose stills or standalone audio. The reviewer could not perceive a continuous synchronized audiovisual stream and made no new content disposition.

The sound-capable Independent QA Supervisor receives the exact CFR export above. Play it continuously at normal speed with sound. Check the coin slide around 3.9 s, the hand transfer around 18.55 s, the departure cut at 21.125 s, footstep alignment from 21.375 s and narration clarity and pace. At phone viewing size during a normal-speed pass, check the painting credit and both locator dates. Return timecoded findings with viewing conditions, playback pass count, any additional still opens, elapsed minutes and scoped input tokens if available. MAIN owns stage disposition. Picture lock and publication remain held.
