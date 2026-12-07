# Illustrated river opening | EIC-PP01

Candidate A's detailed remake uses three 2D illustration masters over the 30-second v6 guide track. [V1](../../../episodes/east-india-company/OPENING-RIVER-DETAILED-v1.mp4) is the preserved first edit. [V2](../../../episodes/east-india-company/OPENING-RIVER-DETAILED-v2.mp4) is the version for independent review.

| V2 picture time | Discovery |
| --- | --- |
| 0.00–7.83 | The foreground trading boat glides left on the daylight river. Its sail, mast, bales and two boatmen lead the frame. |
| 7.83–11.71 | The sail clears the gateway by 8.92 seconds. The camera continues toward the walls under the trading-company question. |
| 11.71–18.04 | At the landing, a trader works a rope while a seated merchant holds a pen over the open ledger. The cut provides the commercial setting while the narration previews the claim on taxes. |
| 18.04–22.25 | A daylight close view holds on the old fort as the narrator says the Company will lose it. |
| 22.25–30.00 | A same-side close insert glides from the hands and bale rope to the pen and ledger. The two faces stay out of this crop. The change in scale and subject is the editorial payoff of the return to trade. |

The Film Director used `river.png` for the waterfront, `sailboat.png` for the moving foreground, and `landing.png` for both trading views. The AI illustrations use the geometry and position of Old Fort William in [EIC-A01](../../../episodes/east-india-company/EIC-ASSET-LEDGER-v1.md), Jan van Ryne's 1754 view published by Robert Sayer, Rijksmuseum RP-P-1932-440, CC0, as historical reference. Everyday clothes, cargo, boats, lighting and textures are illustrative reconstruction. The ledger's marks are illustrative. The historical image itself is a reference in this edit. The commercial landing depicts generic cargo handling and bookkeeping.

The sail layer uses subpixel translation, a low-amplitude roll, localized cloth movement, and a reflected and partially submerged hull. The river and exposed water at the landing have animated ripples. The merchant insert keeps the existing hand contact and changes the camera position to lead the eye. The short narration is the existing local Piper scratch voice and river bed. The recorded pronunciation issue remains open.

## Evidence and handoff

- V1 [decoded temporal contact sheet](decoded-v1.png) and [technical record](decoded-v1.json).
- V2 [decoded temporal contact sheet](decoded-v2.png), [technical record](decoded-v2.json) and [splice verification](decoded-v2-splice.json).
- Both clips decoded through all 720 frames at 1280 × 720 and 24 fps. V2 matches v1 for all 534 decoded frames and picture timestamps through the first 22.25 seconds. Its AAC packet payload, configuration and timestamps match the guide.
- Independent QA owns the viewing verdict. Apply L021 to a first-view phone-size pass with sound and L022 to a muted pass about the fort and trade. Under L025, check that the close insert reads as the same shore and direction, and that the return does not imply a second gesture or exact repeated exchange. See the [lesson index](../../../director/LESSONS-LEARNED.md).

## Reproduction

Run from the repository root with the existing embedded Python and FFmpeg. Deliverable and evidence paths are exclusive so existing attempts stay available. The v2 edit stream-copies the preceding v1 picture and the guide AAC, with only the final tabletop shot rendered fresh.

```powershell
$projectPython = 'production/generated/comfyui-local-v1/portable-v0.47.0/ComfyUI_windows_portable/python_embeded/python.exe'
$openingDir = 'production/generated/eic-detailed-opening-v1'
& $projectPython -B "$openingDir/render.py"
& $projectPython -B "$openingDir/render.py" --verify "$openingDir/decoded-v1"
& $projectPython -B "$openingDir/render_v2.py"
& $projectPython -B "$openingDir/render_v2.py" --verify "$openingDir/decoded-v2"
```
