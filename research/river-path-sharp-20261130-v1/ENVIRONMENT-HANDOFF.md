# River-path SHARP reconstruction

**Environment delivered.** MAIN cleared the original camera for an internal walk study. The nearby view is a diagnostic. The 2752 × 1536 producer-supplied JPEG is the sole scene input. It remains untouched. [Original camera](original-camera-review.jpg) · [Nearby camera](offset-plus-0p025-review.jpg) · [Three-panel comparison](river-path-proof.jpg) · [Native PLY](prediction/Empty_earthen_footpath_beside_river_39704ea6_2K.ply)

The reconstruction retains the dry-path outline and soil, waterline and reed clumps, and the far-bank trees. Compare the native frames for softened soil contrast and reeds. SHARP inferred 1,179,648 Gaussians. The original view uses identity extrinsics. The second view shifts the camera +0.025 in uncalibrated model X, with no rotation or lens change. The native pinhole intrinsics use `fx=fy=2185.2654 px`, principal point `(1375.5, 767.5)` and a 64.39° horizontal field of view. Missing source EXIF focal length invoked the existing 30 mm assumption. Wide orbit, path elevations, real distances and moving water are unverified. The foreground actor support is a separate fitted surface, not part of the splat. [Projection sidecar](projection-evidence-v2.json) · [Walk blocking](WALK-BLOCKING.md)

| Artifact | SHA-256 |
| --- | --- |
| Approved JPEG | `6e9dd9566e21352ed40caa63702a4279e2b9effe710e22950e4fdc295d714725` |
| Native PLY | `987698eddf56ff632fc2feac7f511a93b37941a26e595f6ff1dac3a91e363556` |
| Original-camera PNG | `151be11a93ca0f9fc9776e7fee7809711df121700e9d92288df8526173137cfe` |
| Nearby-camera PNG | `452e66559918946aa89ef3deb2de342efee382776ae05f5750bef96f44094795` |
| Proof JPG | `e00b28c38d8b7cb43c80d30a53d05486a6da51bcfd2745505b4ba95f5d7d842e` |

Prediction took 46.2 seconds on the RTX 5060 using the producer-authorized existing read-only SHARP checkpoint and Windows CUDA runtime. Both full rasters were saved before the first sidecar write failed on a NumPy scalar. Recovery produced a complete versioned sidecar and verified bit-exact decoded RGB for both accepted images. The partial file remains preserved. The evidence-only pass took 1.24 seconds inside the script. Provider spend was $0.
