# Prototype B — first workstation S02 → S04 mixed-media cut

2026-11-07, America/Chicago. Strategy v2.5. **Technical assembly PASS; cinematic continuity ADJUST; publication NOT cleared.**

## What actually ran

Verified Windows desktop connection by enumerating apps and capturing the existing Explorer window. Verified readable project root and obtained command authorization after Git initially returned Permission denied. Blender executable reports **5.2.3 LTS**, build e13b728c6880. Local HEAD was ed7c474; remote was 5989a21. Fetched and fast-forwarded the clean tracked checkout to the approved v2.5 history. Seven pre-existing untracked greybox/report files were left untouched.

Read AGENTS, strategy/STRATEGY, DECISIONS, CHANGELOG, HUMAN-REVIEW-WORKFLOW, S02 targets and motion pilot, and S04 v7 report/manifest. Notion strategy confirms v2.5; main task is In progress. S02-VT-01 is Approved for composition A; Human Comments is blank, fetched discussion output shows no discussion text (suggested edits require upgrade). No review properties or historical approvals changed. A009/A010 remain held according to the existing task record.

The verified Windows Downloads location contained PrototypeB_Test_Package.zip (16,656,244 bytes). Imported its 12 entries into a fresh project run folder after checking entry destinations stay inside that folder. Source image SHA-256 matches the prior pilot: 676ec8d6171bab99792a465ad6597e3aff51af902e69c8e9b17ba871098de79c. No Library claim was assumed; no remote Library retrieval was necessary.

**S02 source is an AI-generated STILL animated previously using Python/OpenCV/FFmpeg. It is neither native generative video nor a Blender render.** The original generator's exact model/version, prompt, seed and rights clearance remain unavailable. The package's provenance/rights caveats are preserved. No connected AI-video generation tool was exposed in this session; no provider job, purchase or AI-native motion generation ran. This does not establish absence of a provider account elsewhere.

**S04 source is the actual local v7 Blender reveal**, SHA-256 d24f76bc325209cada7402f987ddac73b5fe0fcc3e7bdf13497d85ac3b64a411. Its packed scene hash matches the v7 manifest: bcedd8edbc144967e902f37a7f4f5593764c7c10f008882f0a2f0de266f19f26. The existing scene opened in Blender with 652 S04 objects and six packed texture images.

## Result and exact locations

All paths below are relative to D:\history-indian-subcontinent.

Primary video:
`production/generated/validation/prototypeB_mixed_media_v1_20261107/edit_attempt_03/PrototypeB_S02_to_S04_continuity_v1.mp4`

Verified H.264, 1280×720, 24 fps, 240 decoded frames, 10.000 seconds, 1,687,260 bytes, silent. Five seconds of S02 simple push followed by five seconds of original S04 v7. Reduced S02 saturation slightly, warmed S04 slightly, and used a direct editorial cut at frame 120. On-screen labels distinguish AI-still interpretation from an explanatory 3D cutaway; the S04 caption explicitly disclaims historical cover movement and water simulation. There is no claim of an exact site-continuous camera move. No narration, music or publication master was produced.

Imported source and both comparison clips:
`production/generated/validation/prototypeB_mixed_media_v1_20261107/imported/`

Complete-frame QA sheets, metadata, decode logs and transition detail:
`production/generated/validation/prototypeB_mixed_media_v1_20261107/edit_attempt_03/`

Rejected seam experiment scene:
`production/generated/blender/prototypeB_S04_seam_mixed_v1_20261107.blend`

Seam experiment still, 60 render samples and measurements:
`production/generated/validation/prototypeB_mixed_media_v1_20261107/`

Original scene and video remain unchanged in `production/generated/blender/prototypeB_v7_final_20261107.blend` and `production/generated/validation/prototypeB_v7_final_20261107/prototypeB_S04_reveal_v7.mp4`.

## Full-duration visual inspection and decision

Decoded every frame of S02 simple push, S02 parallax, original S04, and final cut without decode errors. Visually inspected all 120 frames of each source and all 240 final-cut frames as sequential numbered contact sheets, 24 frames per sheet at 320×180 per tile. Also inspected the full S02 keyframe, 1080p S04 opening/experimental exposed image, the original seam crop and the four frames across the edit at source-resolution extraction (displayed sheet resized by viewer). This is full-duration **frame-sheet review**, not real-time playback, pixel-perfect every-frame inspection, archaeological validation or audience comprehension testing.

- **S02 method:** Simple push provisionally preferred for this cut. Extra two-card parallax is too subtle to establish a useful advantage. No gross temporal object appearance, brick morphing, black edges or sudden discontinuities visible in the ordered review. The distant person, vegetation and shadows remain frozen with the image; this is not live human/environment action.
- **Historical risks:** Exact lintels, roof beams, pottery, raised threshold/curb details, plants and distant clothing remain unverified illustrative details inherited from the generated still. No readable invented inscription or obvious new mechanism appeared, but these small sheets cannot clear fine detail. Composition approval is not historical/rights approval. Retain all public-use gates.
- **S04:** Cover and ground slices occur as documented; most drain run remains covered. No water or hydraulic simulation. The tiny blue sump boundary remains visible in detailed still review, and geometric materials remain schematic. Do not represent covers disappearing as an ancient mechanism.
- **Transition:** Palette is closer but S02's atmospheric photographic interpretation and S04's sparse diagram still differ visibly in texture, lighting richness, viewpoint and scale. A labelled explanatory cut is defensible for a method test; a seamless cinematic world is **not achieved**. The 1.25-second covered hold after the cut gives context before the reveal. No dissolve was used to suggest the two spaces are one exact excavated location.
- **Outcome:** Integration workflow demonstrated. Freeze this reviewable ten-second baseline. Do not mark Prototype B GO, historical visual acceptance, final pacing or publication approved. Do not restart S02 procedural v8.

## Bounded seam experiment — not accepted

One local Blender attempt applied only the previously documented floor Y extent correction, with dependency-graph evaluation: Settling_sump_deeper_floor changed from approximately 1.07×1.07×0.10 to 1.07×1.80×0.10 at its existing location. Saved a new packed scene and rendered a 1080p exposed still plus 60 samples. Original source hash remained unchanged. No S02 scene edits, new historical objects, asset acquisition or cover timing changes.

**The blue edge persists.** The filename S04_seam_fixed_exposed_1080p.png describes the attempted fix, not an accepted outcome. Reject this candidate for the cut, preserve its evidence, and retain original v7. The earlier assumption that extending floor depth alone would close the seam is not visually supported. Further correction needs local boundary diagnosis, not a blanket no-gap pass or another blind patch.

## Actual measurements and rework

| Work | Seconds |
|---|---:|
| Blender exposed still | 2.01194 |
| Blender 60 sample animation renders | 34.21223 |
| Blender load / correction / still / save / samples total | 36.55474 |
| Final continuity encoding | 1.13963 |

Blender total excludes process startup and all inspection. Detailed FFprobe/decode/sheet times are in edit_measurements.json. Two earlier encoding attempts failed on default Fontconfig lookup and Windows font-path escaping. Both scripts/logs and any partial artifacts remain; the third attempt uses explicit quoted Arial font path and succeeds. Those failed-attempt durations and total agent active time were not instrumented and are unknown. This is one creative cut, three technical encoding attempts, one seam geometry attempt, zero AI-native generations. No further iteration was run.

New media/assets/API purchases: **$0**. Human supervision, agent billing, electricity, peak VRAM and original AI-image cost are unknown, not zero. Run folder before this report contained 129,535,133 bytes; new blend is additional. Manifest records current file sizes/hashes. Total cost per accepted cinematic second is undefined because cinematic acceptance remains ADJUST; do not divide zero purchases by ten seconds and call that total production cost.

## Reproducibility and checkpoint boundaries

Scripts: production/scripts/blender/prototypeB_s04_seam_mixed_v1.py and production/scripts/video/prototypeB_mixed_media_v1.py, v2.py, v3.py. V1/v2 video scripts are retained failed attempts; v3 is the successful implementation. They use exclusive/new output paths and FFmpeg -n; running again against this run must refuse existing outputs. Use a new versioned run directory for reproduction. No software installation, deletion, destructive overwrite, historical approval edits, new subscriptions or publication occurred. Heavy media remains outside Git.

Canonical checkpoint: this report, CP025-MIXED-MEDIA-V1-MANIFEST-2026-11-07.json and the four scripts. Notion main task remains In progress with this checkpoint appended; historical records remain intact. Remaining work: source/rights/detail clearance, genuinely connected AI-video comparison if available, S04 boundary diagnosis and coherent final look/sound/editorial review.
