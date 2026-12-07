# Treatment A | A sail reveals the walls

Picture comparison for EIC-PP01. The 30-second guide uses the exact mono AAC stream from the v6 preview. It retains the known scratch-voice pronunciation issue.

| Picture time | Discovery | Narration cue |
| --- | --- | --- |
| 0.00–7.89 | The nearest boat passes left across the frame. Its sail clears the raised pavilion and reveals the waterfront defenses behind the ships. | River, ships, fort walls |
| 7.89–11.68 | The frame closes in on the shore while the boats continue moving. | What does a trading company need a fort for? |
| 11.68–18.05 | A foreground cutaway brings cargo, a ledger and coins in front of the fort. The ledger and coins are a graphic suggestion of fiscal power. | The future claim on taxes |
| 18.05–22.26 | A broad editorial shadow overtakes the walls and gate. | The Company will lose the fort |
| 22.26–30.00 | Wide river traffic returns. A near boat crosses a merchant ship's sightline in the direction of the landing. | East India Company merchants and their favorable trade terms |

Original 2D illustrative reconstruction. The opening staging and warm sail against cool water use [Channel Look Study v1](../../../episodes/east-india-company/CHANNEL-LOOK-STUDY-v1.svg) as a visual guide. Fort details follow EIC-A01 in the [asset ledger](../../../episodes/east-india-company/EIC-ASSET-LEDGER-v1.md), *Fort William in the Kingdom of Bengal*, Jan van Ryne, published by Robert Sayer, 1754, Rijksmuseum RP-P-1932-440, CC0. The print supports the relative form of the long wall with splayed ends, raised pavilion and wings, and landing beside the gateway. Boat designs, cargo, people, atmospheric effects and the river choreography are interpretive.

`render.py` uses Python, Pillow, NumPy and the verified repository FFmpeg. Run with bytecode writes disabled. Its default render refuses to replace the versioned MP4. `--sheet <new-name>.png` saves storyboard frames in this directory.

Independent L022 viewer retest remains open. Ask a new viewer at phone size with sound muted what the cargo and fort have to do with each other, and when the walls became legible.

## Candidate verification

The full [MP4](../../../episodes/east-india-company/OPENING-A-SAIL-v1.mp4) decoded to 720 frames in 30.000 seconds. Video is 1280 × 720 H.264 at 24 fps. Audio is mono AAC at 48 kHz. FFmpeg's stream hash of the copied AAC packets matches v6. The [contact sheet](frames-final.png) shows sampled picture compositions.

- MP4 SHA-256 `e55561fa70e1c2c0a1f94591a724bce3666b30e926b2984777636538ed2bf810`
- AAC packet SHA-256 `6728f39c4a8a1b3ee1e226c1b7e4025e42c743081a5292f1113e1b4abc45f91d`
