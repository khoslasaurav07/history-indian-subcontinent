# Prototype A Blender tooling

The approved all-plates review build animates the 243 plate IDs represented in the
existing 100 Ma coastline snapshot through 100–0 Ma, over frames 1–600 at 24 fps.
India is separately highlighted; a fixed midpoint-facing camera keeps the whole globe
and India visible. The context is grouped into 242 other curve objects.

This is rigid transport of the existing coastline snapshot using the Müller 2019 model
and anchor plate 0. It does not model evolving coastline topology, feature birth/death,
deformation, or oceanic boundaries absent from the input. Final scientific/editorial
review remains separate from this technical implementation.

## Rebuild from repository root

Use the existing geology scripts to generate the 100 Ma/60 Ma GeoJSON files and the
original Plate 501 motion JSON in `production/generated/geology` first. Those existing
inputs remain required by the baseline scene builder. Then:

```powershell
$blender = 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
$data = 'production\generated\geology'
$scripts = 'production\scripts\blender'

& .\.venv\Scripts\python.exe "$scripts\generate_world_motion.py" --geojson "$data\reconstructed_pygplates_100.00Ma.geojson" --rotations 'C:\Users\saura\Downloads\gplate_test\Muller_etal_2019_CombinedRotations.rot' --output "$data\world_motion_100_to_0Ma.json"

& $blender --background --factory-startup --python-exit-code 1 --python "$scripts\build_all_plates.py" -- --data-dir $data --motion "$data\world_motion_100_to_0Ma.json" --output 'production\generated\blender\prototypeA_all_plates_lit.blend'
```

The generator uses the existing pyGPlates environment; Blender needs no external Python
packages. Adjust installation and input paths for your workstation. Each build requires
a new output filename and runs in its own background process. It does not affect an open
interactive file. The saved blend is self-contained for playback and rendering.
Generated files stay under the already-ignored `production/generated/` directory.

## Readable render lighting

The all-plates builder calls `map_lighting.py` before saving. `PrototypeA_World` uses a
Background node color (0.015, 0.020, 0.028), strength 0.5. Blender 5.2 creates its node tree
automatically; no deprecated `World.use_nodes` assignment or warning suppression is used.
Three neutral camera-facing Sun lights provide key/fill/top illumination, with energies
1.5 / 1.2 / 0.5, 20-degree angles and shadows disabled for map readability.

World/India/graticule materials retain Principled shading with emission strengths
0.35 / 0.6 / 0.08. The graticule is subdued; Earth retains its original dark-blue shaded
material. No textures, HDRIs, atmosphere, glow effects or expensive GI were added.
Owned deterministic lights and World are reused on helper reruns. Unowned name collisions
and shared lighting data are refused; unrelated lights and Worlds are not deleted.
The active scene uses Eevee, 64 samples, 1920x1080, frames 1–600, 24 fps, and the validated
`PrototypeA_IndiaCamera`.

## Validation

`build_all_plates.py` checks per-plate motion and camera/India visibility at frames 1,
300 and 600, coastline counts, and the assigned World plus owned lighting before saving.
It writes a `.validation.json` beside the blend. Source motion generation checks every
plate for missing rotations across all 600 frames and stage/total point parity at the
three review frames. Existing checks for the single-highlighted-plate baseline remain
available through `run_prototypeA_validation.ps1`; see `VALIDATION.md`. That wrapper does
not replace the all-plates checks.

For the lighting regression test, keep the previous unlit review blend under generated
data as a comparison artifact, then run:

```powershell
& $blender --background 'production\generated\blender\prototypeA_all_plates_lit.blend' --python-exit-code 1 --python "$scripts\test_map_lighting.py" -- --baseline 'production\generated\blender\prototypeA_all_plates_100_to_0Ma.blend' --output 'production\generated\validation\lighting'
```

The test checks geometry hashes, sampled transforms, lighting rerun counts, preservation
of unrelated user lighting, configuration, and three 640x360 PNG renders with nonblack
globe quadrants. It does not save temporary low-resolution settings into the blend.

Validated on Blender 5.2.3 LTS / RTX 5060: all 243 represented plate IDs moved; camera and
geometry were unchanged by the lighting fix; lighting rerun and preservation checks passed.
Frame 1/300/600 smoke renders returned FINISHED and produced nonzero readable PNGs.
Wall times including PNG output: 11.409 s cold, then 0.233 s and 0.232 s. These are
low-resolution smoke tests, not replacement production benchmarks. The creator visually
approved the lit result on 2026-10-31.

The baseline builder still owns everything inside `PrototypeA`; keep manual additions
outside that hierarchy. No arbitrary-scene safety or long-run performance claim is made.
