# Bengal Blender benchmark · round 1 handoff · November 29, 2026

Film Director delivered the separate 23.041667-second internal rough to Independent QA at 17:58:46 CST. The full sequence has 553 native 1280 × 720 frames at 24 fps and stereo 48 kHz audio. H.264/AAC decoded end to end with zero errors. The six storyboard beats occupy the v4 cut ranges. The seventh camera is the closing angle inside beat six.

The creator authorized the separate full-sequence benchmark in the current chat. The existing Human Review Queue entries cover the aligned 62-word narration and the earlier v4 repair respectively. On recheck, both entries were Approved, both Human Comments fields were blank, and neither returned discussion comments. The operational director task preserves the v4 ending and Foley observations. Local and live canonical main initially matched `b7170381eeb3b1f46644302cdbb5836e6bb4db78`. MAIN reported a later independent planning commit `13a1e35`; the rough did not require changes to its source inputs. [Narration and recovery approval](https://app.notion.com/p/426f022467708173812cd69b098dcf6c) · [Earlier repair approval](https://app.notion.com/p/427f022467708172998dc3dee728837c) · [Operational task](https://app.notion.com/p/424f022467708179adf6c68accdeb1a0)

## Local files

In `D:\history-indian-subcontinent\production\generated\validation\dir05c_blender_recreation_20261129_r1\`:

| File | SHA-256 |
| --- | --- |
| `Bengal_Blender_R1_720p24.mp4` | `6a17b250e066d891355f0aaf1960b466e8f4d4395bd430db733c6d5967768055` |
| `Bengal_Blender_R1_v2.blend` | `3de96721e2aee829c90bbda3790762b67b7550f60aab14621ba20fdff6351a75` |
| `build_bengal_v2.py` | `55305387dd3285b079f9ea7de77e6444bce5ab346667fdee8aa0a800deda52a2` |
| `prepare_sound.py` | `53adf25e67f1ae99067addc4c21909246be57132e2837bb09d2e27d272c5531e` |
| `assemble_bengal.py` | `798b7f50517d13aec1857d6f4a83031de26fc27ae2705e9c7f41f9fecbae925c` |
| `bengal_foley_rspotted.wav` | `74dc717af3661cc8249259c6dc3753e43ed473ece83e546cdfd97325fd795e8c` |

`render_assembly_evidence.json` records the frame contract, decoded duration and input hashes. `render_r1.log` records each rendered frame. The exact v4 performance reference is the frozen `production/generated/validation/pilot_dir05c_slice_20261129/DIR05C_Bengal_silver_disk_review_v4_cfr.mp4`, SHA-256 `fc6df145c3ad9f78961dfe70b7ea304a58b82581a90bd5487ce33a74c37cf191`. The original storyboard is `production/templates/exec-23074471-68fd-4544-b072-826153cd0e64.png`, SHA-256 `81dde4b8ee983267bd05c2aabb7c5fc7960334fb54bcb45069b2451993b4994e`. Both were visually inspected as references and are absent from the render inputs. [Storyboard](DIR-05C-SILVER-DISK-EXAMPLE.md) · [v4 source handoff](DIR-05C-SLICE-REVIEW-HANDOFF-v4.md)

## Picture and sound

| 0-based frames | Editable beat and inputs |
| --- | --- |
| [0,78) | Pay table and waiting hand. Original stylized staging and disk. The cut leaves a visible gap. |
| [78,175) | Farmer's distinct coins and a revenue clerk with ledger. Camera pulls back to show crop rows. Original staging. |
| [175,246) | Riverbank march. Original animated figures, layered near reeds, water and far bank. |
| [246,331) | Blender hinge opens over an unwarped West EIC-A07 painting. The horizontal credit identifies Benjamin West, c. 1818, and the image as a later painting. |
| [331,421) | Orthographic push and sequential labels over the existing EIC-A04-derived locator. Fixed dates distinguish the 1765 grant and 1776 map. The exact historical scan is packed in the project for source comparison. |
| [421,553) | Return to the same pay desk. The recipient carries the coin toward his waist. The 21.125-second cut returns to the riverbank file and includes the recurring sepoy face and gold-toned head dressing. The same character design, edit controls and march scene are reusable. |

Blender 5.2.3 LTS reopened the compressed file with 1,259 editable picture objects, seven cameras, five staging collections, a picture strip, and three editable audio strips. All six images and all three WAV sources are packed. Edit the camera markers and objects in **Bengal • editable picture** and the sound strips in **Bengal • edit and sound**. Rebuilding the package from the local scripts uses the project asset paths, Python's standard library, the installed Blender and the existing project-local FFmpeg 7.1. No external media, add-ons or Flow pixel inputs are used.

The exact approved mono narration is reused at original timing. The existing synthesized underscore and v4 Foley are reused. The farmer's approved slide is retained, the payroll handoff remains silent in the Foley and reused departure foot transients are placed at Blender frames 519, 531, 543 and 552. The measured export is −18.9 LUFS and −7.1 dBTP, 3 dB below v4. FFmpeg's mono-to-stereo rematrix lowered the voice contribution. Any later mix pass should restore the source routing and be checked against the final picture. Technical timing and levels do not establish perceived sound sync.

EIC-A04 and EIC-A07 hashes matched the verified public-domain asset ledger. The approved source claims C09–C13 and C15 distinguish the Diwani grant, local fiscal administration and the Company's fiscal-military relationship. The payments are illustrative, with different disks and no exact amounts. The stylized civilian and sepoy figures are original articulated stand-ins. Local search found no cleared fitted wardrobe or comparable production rig. No exact 1765 uniform, unit or individual is asserted. The period comparison sources bound the interpretation and did not enter the image inputs. [Asset ledger](../../../episodes/east-india-company/EIC-ASSET-LEDGER-v1.md) · [Claim ledger](../../../research/sources/eic-episode-1-source-ledger-2026-10-31.md) · [Met c. 1760–65 comparison](https://www.metmuseum.org/art/collection/search/825636) · [Dean Mahomet’s later account](https://publishing.cdlib.org/ucpressebooks/public/book/the-travels-of-dean-mahomet-an-eighteenth-century-journey-through-india.html)

## Timing and remaining review

- From verified preflight at 17:50:27 CST to delivery at 17:58:46 CST, elapsed time was approximately 8 minutes 19 seconds. Separate hands-on time and creator active time were not measured. The seven-still check took 18.875 seconds including Blender start. It exposed gaps in the handoff and screen-pinned disclosure, which were adjusted before the single full render.
- The full render ran from 17:56:41 to 17:58:35 CST, 114.3 seconds elapsed. Encoding took 3.941 seconds and full decode took 0.338 seconds. A GPU spot sampled 2,112 MiB total system GPU memory during render. Peak GPU use was unmeasured. No provider calls, credits or incremental cash were used.
- Director still inspection identified a temporary foreground occlusion of the reconstruction caption in the farmer close-up and unfinished contact, cloth and gait detail. Independent QA owns the visual verdict, including whether the pay transfer and recipient's continuity read without briefing. Creator will nominate a reviewer for synchronized unbroken phone-size playback. Perceived audio sync, full-speed reading, historical wardrobe fit and production quality remain open.
- R1 submitted for independent review. Round 2 and the one bounded Round 3 change depend on applicable scoped clearance. Final picture lock and publication remain held. Earlier rough files and the frozen source are preserved.

