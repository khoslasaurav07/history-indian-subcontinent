# Bengal silver disk · v4 internal review

The [Executive Producer release](https://app.notion.com/p/427f022467708172998dc3dee728837c) authorized one local candidate. Workstation playback is `production/generated/validation/pilot_dir05c_slice_20261129/DIR05C_Bengal_silver_disk_review_v4_cfr.mp4` under the project root. SHA-256 `fc6df145c3ad9f78961dfe70b7ea304a58b82581a90bd5487ce33a74c37cf191`. Final decode verified 553 frames at 24 fps, 1280×720 stereo. The preliminary encode dropped the last picture frame. The delivered encode uses the same source edit and mix with an explicit 24 fps output rate. V3 and the native sources are preserved.

| Time | Director's cut and inspection |
| --- | --- |
| 3.890–4.490 s | Replaced the three ringing transients with one low noise-friction slide where the fingertips move the coin on wood in the farmer close-up. Farmer picture timing and the earlier payroll handoff are preserved. |
| 10.250–13.792 s | Held a horizontal credit across the full painting reveal. “Later painting” and “Benjamin West, c. 1818” read in the director's 360-pixel stills. The locator follows with the separate event and map dates. |
| 18.550 s | Removed the hand-to-hand coin strike from the effects stem. Retained the separate clothing rustle during pocketing. |
| 21.125–23.042 s | After the sepoy pockets his pay, cut straight to the file marching by the river. The cropped legs from approved P3 Flow take 73a71f0e, source frames [50,96), run continuously to the end. The cut returns to the earlier march as the payoff, avoids showing the clerk a second time, and removes the 22.208 s angle change. The close crop enlarges the 360p source. |
| 21.375 s onward | First departure footfall spotted to output frame 513, then 526, 537 and 549. Alignment and naturalness need confirmation in synchronized playback. |

The director checked timeline samples, the marching source frame sequence, cut boundaries and phone-width credit/map stills. The delivered stream decoded and measured −15.9 LUFS integrated and −4.1 dB peak in the true-peak scan. Same approved 62-word narration WAV and underscore as v3. Prior measurement was 172.6 spoken WPM, 161.4 over the cut. Audio input was unavailable for perceptual listening, so the director's synchronized normal-speed pass remains incomplete.

Assembly script, versioned Foley and premix, screen-fixed credit and inspection sheets are in the candidate's adjacent `repair_v4/` directory. Six storyboard beats by primary method: four Flow, two Blender (archive and locator), plus local editing and Foley. Added spend $0 and zero provider calls or credits. Recorded cumulative production spend remains 49 included Flow credits and $0.034 narration cash.

Independent QA receives the exact export for a separate verdict. Verify natural slide, silent hand transfer, visible step and sound agreement, departure continuity, spoken clarity and one-pass phone reading of the painting attribution and both locator dates. MAIN owns stage disposition after QA. Picture lock and publication remain held.

## Independent QA return to MAIN

The separate reviewer verified the final CFR hash and decoded all 553 frames, including f552. **STOP on full sound-on clearance.** At 3.75–4.25 s the finger advances the disk. The slide is present in the effects stem, the handoff window is silent in that stem and there are no departure steps before 21.375 s. At 21.125 s the seated clerk cuts directly to marching legs. This communicates the movement of the file collectively. The close view does not identify an individual soldier. The reviewer read the painting credit at 12.083 s and both dates at 17.250 s in 360-pixel stills. The 1776 locator line remains small.

The final decoded PCM matched the preliminary listening export. Actual listening was unavailable to both sessions. Perceived sync, slide timbre, narration pace and intelligibility, and one-pass phone reading remain open. MAIN receives these scoped findings and the existing v4 for sound-capable independent playback.
