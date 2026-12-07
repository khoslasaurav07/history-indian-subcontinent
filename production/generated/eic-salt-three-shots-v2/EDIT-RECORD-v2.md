# Salt counter continuity repair v2

This [silent 10-second repair](../../../episodes/east-india-company/SALT-COUNTER-THREE-SHOTS-v2.mp4) tests one same-side counter insert and a single wave-through. It uses the two original wide stills. The middle shot is digitally reframed from the first still. The change in shot scale and foreground action establishes the insert without introducing a new camera perspective.

| Frames, zero-based | Time | What the viewer sees |
| --- | --- | --- |
| 0–73 | 0.000–3.042 s | The wide holds the existing sight lines and pushes gently toward the first coin offer. |
| 74–96 | 3.083–4.000 s | A direct cut to a hands-and-bowl insert from the same side. The coin remains with the fingertips briefly. |
| 97–112 | 4.042–4.667 s | The single coin leaves the fingertips and descends into the waiting palm. It tips flatter over several frames and remains in the palm. The coin moves in 2D and the drawn hands keep their original poses. |
| 113–138 | 4.708–5.750 s | The shot holds on the coin in the palm. The image dims in the last eight frames. |
| 139–239 | 5.792–9.958 s | The later encounter rises from the dim point to show the sideways wave once and the coin against the merchant's chest. The pictures never overlap. |

## Reproduce or verify

Use the existing repository Python environment with NumPy and the existing portable FFmpeg 7.1 binary. The script refuses existing output filenames.

```powershell
& .venv/Scripts/python.exe -B production/generated/eic-salt-three-shots-v2/render_cut.py --verify-only
& .venv/Scripts/python.exe -B production/generated/eic-salt-three-shots-v2/render_cut.py --output production/generated/eic-salt-three-shots-v2/SALT-COUNTER-THREE-SHOTS-repro-v2.mp4
& .venv/Scripts/python.exe -B production/generated/eic-salt-three-shots-v2/render_cut.py --mask-only --mask-sheet production/generated/eic-salt-three-shots-v2/source-mask-repro-v2.png
```

The [refined source comparison](source-mask-refined-v2.png) shows the original, antialiased coin cutout, restored river and local insert frames 26, 28, 30, 34 and 38 in reading order at three times native scale. The first fill pass had a persistent round imprint and is retained as process evidence. The refined fill expands across the original contour and reconstructs the water from its immediate surroundings, leaving a small softer area below the fingertip. The landing uses the original gold disk, a shrinking vertical axis, a small rotation and a localized contact shadow. The rendered picture offers an illustrative transfer through the visible center of the palm. Contact is estimated from the drawing, with no finger articulation or physical simulation.

## Export readback

The [decoded edit sheet](decoded-edit-frames-v2.jpg) shows frames 73, 74, 97, 100, 104, 112, 138, 139 and 146. The [delivery-pixel coin crops](decoded-coin-actual-scale-v2.jpg) show frames 96, 98, 100, 102, 104, 108, 112 and 121. The editor inspected both sheets. A single gold coin appears throughout the transfer. After release the former coin location reads as a slightly softer patch of river. The two darkest transition frames retain visible picture content. Sight-line clarity, perceived contact and the reading of the two visits are for the independent review.

FFmpeg fully decoded 240 frames and found one 1280 × 720 H.264 High profile stream at 24 fps. No frame reached the black detection threshold of 98% near-black pixels. The output contains no audio, captions or graphics. SHA-256 `88e5b7100008b2c82ec6576c6d7c764dfb11d3358e442090d603536bdda4aee1`, 5,774,036 bytes.

The final local render and encode took 28.70 seconds and decode verification took 0.23 seconds. The edit incurred no paid generation or encoding spend. Authoring and review time and power cost were not measured.
