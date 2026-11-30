# Bengal Blender production pass · November 29, 2026

Film Director delivered a complete six-beat candidate at 1280 × 720, 24 fps and 553 frames, with the existing stereo mix. Narration and shot boundaries carry through from River V2. The 175 archive and locator PNGs at Blender frames 247–421 match before encoding. The original soundtrack AAC packets match SHA-256 `a505e3fba7d1fee6f1b3e460970dc3bc8a9dbb15839adf3eeee857e7a7818c51`. V3 is preserved as the intermediate before the creator-directed cast revision.

## Local files

Use `production/generated/validation/dir05c_blender_bengal_production_20261129_v1/` on the project workstation.

| File | SHA-256 |
| --- | --- |
| `Bengal_Production_V3_720p24.mp4` | `64ad055a2dbcecf05f556602a74725baa3ed617594d201c9f8a0c6c91bd48851` |
| `Bengal_Production_V3.blend` | `f7a5371554793ec2271f1ceb7b5ee6c1af52e0c059b28abdf76d6a48582ba00f` |
| `Bengal_Production_V3_Native_Matched.png` | `f510334840f3de7ee6263c9997609bc54d60155d005519adc91f58c3d8fa9eb9` |

Inputs include the frozen [River V2 source](DIR-05C-BLENDER-RIVER-HANDOFF-2026-11-29.md), the existing CC0 MPFB-based cast, Poly Haven CC0 Island Tree 01 and the packed archive source assets. The local Rain v4 Blender Studio file was opened with scripts disabled to study its separate gaze, lid and brow controls. No Rain data or image media entered the candidate. The frozen Flow v4 composite was an editorial and visual reference. All 378 revised picture frames were authored and rendered in Blender 5.2.3, with no Flow pixels in the resulting candidate. [Cast source and scene provenance](DIR-05C-BLENDER-CASTSET-HANDOFF-2026-11-29.md) · [Archival approvals and claims](DIR-05C-BLENDER-LOOP-R1-HANDOFF-2026-11-29.md)

To reproduce in a new run folder, open exact River V2 and run `build_bengal_production_v2.py` from the production workspace. The script imports `bengal_motion_v2.py`, `bengal_performance_v2.py` and `bengal_bank_v2.py`. Run `clear_farmer_thumb.py` against its new V2 blend to produce V3. Render frames 1–246 and 422–553 inclusive. `complete_bengal_production_v3.py` copies and checks the exact reused PNGs, copies audio packets and verifies the decoded MP4. `matched_proof_v3.py` pairs prior and new native shot samples in three columns. Within each pair the prior frame is directly above the revised frame. `verify_native_contact_v3.py` reads back native coin and hand coordinates.

## What changed and what is still open

- **Farmer payment.** Disk bottom is 0.35 mm above the measured surface in all 97 saved frames. During the slide at f92–108, the designated index pad is at most 0.116 mm from its target and the corrected thumb distal bone remains at least 8.674 mm above the tabletop. Proof frames show the rendered fingertips and disk. The geometry measurements are joint/prop measurements, with no claim of full skinned-mesh penetration coverage.
- **Payroll.** The clerk carries the disk in a thumb/index grip, then withdraws to the table. The soldier receives at f447 and brings the disk to his waist during f479–493. Changed finger, hand and forearm keys remain editable. The visible transition and perception of grip, release and tuck are for independent viewing.
- **Performance.** Twelve performers have editable gaze, eyelid and brow controls. Five marching rigs vary upper-body response and swing-foot placement. All 634 sampled planted heel positions agree with River V2. Facial finish and clothing remain stylized, especially bright highlights, cuff edges and repeated tunic geometry.
- **Riverbank.** Embedded credited trees gain softer light; filmed camera angles see brighter rippling water, varied bank surface, narrower rush leaves, seed heads, and animated wind. The broad terrain and some crowns still look simplified. There are no new named historical costume or geography claims.

Final render took 689.5 seconds, encoding took 4.158 seconds, full technical decode took 0.328 seconds. Provider spend and credits for the build were zero. Creator labor and peak VRAM were not measured. Synchronized full-speed human phone playback and publication approval remain open. Intermediate independent native checks found reliable visual slide and lay/release. The tuck reads as putting away pay while the pouch opening remains obscured. The opening disk tips in some frames. The final independent video request is reserved for the updated cast.

