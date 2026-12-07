# Salt counter three-shot continuity candidate

The [silent edit](../../../episodes/east-india-company/SALT-COUNTER-THREE-SHOTS-v1.mp4) lasts 10.500 seconds. The same merchant and booth anchor two encounters. The first image offers the coin toward the collector. The collector gestures onward in the new angle, and the last image shows the merchant holding the coin against his chest.

## Timing

Timecodes below are measured from the first frame of the export and frame numbers start at zero.

| Frames | Time (s) | Source and treatment |
| --- | --- | --- |
| 0–82 | 0–3.417 | `SALT-COUNTER-STILL-01-v1.png`. Ease the camera inward by 5.5 percentage points, centered over the coin and hands with both faces in view. Frame 82 begins the dissolve at its fully outgoing endpoint. |
| 83–89 | 3.458–3.708 | Visible blend. The eight-frame transition interval starts at frame 82 and ends at the fully incoming frame 90. It cues a later encounter. |
| 90–159 | 3.750–6.625 | `SALT-COUNTER-ANGLE-v1.png`. Ease slightly back from the collector, leaving room for the sideways palm and empty bowl. The merchant stays screen-left. |
| 160–251 | 6.667–10.458 | Straight cut back to `SALT-COUNTER-STILL-02-v1.png`. Ease in toward the merchant's face and the coin at his chest, keeping the collector's gesture visible. |

## Reproduce and verify

From the repository root, use Python and the portable FFmpeg 7.1 binary already in the repository. The renderer refuses to replace an existing output. Use a new local filename to rerender.

```powershell
python -B production/generated/eic-salt-three-shots-v1/render_cut.py --verify-only
python -B production/generated/eic-salt-three-shots-v1/render_cut.py --output production/generated/eic-salt-three-shots-v1/SALT-COUNTER-THREE-SHOTS-repro-v1.mp4
```

FFmpeg decoded all 252 frames with error checking. The MP4 contains one H.264 High profile, YUV 4:2:0 video stream at 1280 × 720, square pixels and 24 fps. No frame reached the black detection threshold of 98% near-black pixels. The render uses three full-frame pictures with no graphics or audio layers. The [decoded frame sheet](decoded-edit-frames-v1.jpg) shows 0, 81, 82, 86, 89, 90, 159, 160 and 251 in reading order. The editor checked the crops and source changes at the sampled boundaries. Mid-dissolve superimposes the two images briefly. The changed gesture and coin placement carry the reversal, while the context for the change remains open to viewer interpretation. The independent first-look test remains with QA.

| File | SHA-256 |
| --- | --- |
| `SALT-COUNTER-STILL-01-v1.png` | `878e61ff9b0ad6b33c3b921262f8b844285593c1eb566776ecb883090612fb57` |
| `SALT-COUNTER-ANGLE-v1.png` | `aa571fff6e7ad39628f6cc7f6e697d1f6a7af718b3b99095d377fac787755ac8` |
| `SALT-COUNTER-STILL-02-v1.png` | `dcfe5d8a69d58ee24a4d4a7bb6e0060fe59248baa846731cd9c58c73210e244c` |
| `SALT-COUNTER-THREE-SHOTS-v1.mp4` | `544e650b54e2394470149964672db47605b41a424a5b8f3d847882a536e0ee25` |

## Measured editing cost

One local encode took 2.46 seconds and the full decode took 0.27 seconds. The MP4 uses 5,892,800 bytes. The local edit used existing software and incurred no paid editing or encoding spend. Authoring and screening time, power cost and image generation cost were outside these measurements.
