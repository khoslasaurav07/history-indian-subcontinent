# Prototype A Blender helpers

Small manual-invoked utilities, tested with Blender **5.2.3 LTS** on Windows / RTX 5060.
No add-on, external Python package, pyGPlates inside Blender, or background service.
Older Blender versions are not validated. Work is limited to the existing Plate 501
rigid-motion prototype; this is not final scientific feature selection or Prototype A acceptance.

## Files and provenance

- `build_prototypeA_scene.py`: refined from the creator's locally validated, previously
  untracked builder. Keeps the same sphere, graticule, Plate 501 polygon outlines,
  hidden 60 Ma reference and quaternion logic. Adds input preflight and ownership guards.
- `prototype_a.py`: small command-line / console helpers for build, motion, camera,
  presets and benchmark rendering.
- `check_prototype_a.py`: integration checks inside Blender, using your real data.

The existing local `animate_plate501.py` duplicates a manually imported source collection.
It is not required here: the clean builder already creates and animates that geometry.
These helpers do not run or modify that older script or the geology generators.

## Inputs

Generate these with the existing geology scripts outside Blender. Supply the directory
with `--data-dir`; the default is `production/generated/geology` relative to this checkout:

- `reconstructed_pygplates_100.00Ma.geojson`
- `reconstructed_pygplates_60.00Ma.geojson`
- `plate501_motion_100Ma_to_60Ma.json`

Only `PLATEID1 == 501` Polygon/MultiPolygon rings are imported, as outlines, with the
existing longitude/latitude-to-XYZ convention and radius 1.005. No surrounding continents
are imported. All selected coordinates are checked before an existing scene is removed.
The motion schema is the existing generator's `plate_id`, `reference_time_ma`, `fps`,
`start_frame`, `end_frame`, and 600 `frames` records containing `frame`, `axis_xyz`,
`angle_rad` (radians). Axes describe rotations relative to the **100 Ma geometry**, not
incremental per-frame motion. Frames 1–600 represent 100–60 Ma at 24 fps. The validated
identity and frame-600 rotation checks are retained; do not loosen them to accept a new model.

## PowerShell usage

Run from the repo root, using a separate checkout of this branch. Your existing local
builder is untracked: back it up before checking out a branch that adds the same path.
Do not overwrite an active working scene. The commands below create a new `.blend` file.

```powershell
$blender = 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
$helper = 'production\scripts\blender\prototype_a.py'
$data = 'D:\history-indian-subcontinent\production\generated\geology'

& $blender --background --factory-startup --python-exit-code 1 --python $helper -- build --data-dir $data --frame 300 --save production\generated\prototypeA_helpers.blend

# One warmup render, then frame 300 to PNG. Each output directory must be NEW.
& $blender --background production\generated\prototypeA_helpers.blend --python-exit-code 1 --python $helper -- render --engine eevee --frame 300 --output production\generated\renders\eevee_run01
& $blender --background production\generated\prototypeA_helpers.blend --python-exit-code 1 --python $helper -- render --engine cycles --frame 300 --output production\generated\renders\cycles_run01

# Short sequence (inclusive; capped at 48 frames to avoid accidental long renders).
& $blender --background production\generated\prototypeA_helpers.blend --python-exit-code 1 --python $helper -- render --engine eevee --frame 300 --end 347 --output production\generated\renders\eevee_sequence01

# Camera helper: globe stays centered, camera faces Plate 501 at frame 600.
& $blender --background production\generated\prototypeA_helpers.blend --python-exit-code 1 --python $helper -- camera --frame 600 --save production\generated\prototypeA_camera600.blend

# Reapply the existing validated motion, replacing only the managed root's animation.
& $blender --background production\generated\prototypeA_helpers.blend --python-exit-code 1 --python $helper -- motion --motion "$data\plate501_motion_100Ma_to_60Ma.json" --save production\generated\prototypeA_rekeyed.blend
```

`--save` is optional and refuses an existing path. Without it, changes live only in the
current Blender session. `preset --engine eevee|cycles` applies settings without rendering.
`render` always reapplies its selected preset, keeps the saved camera, restores the current
frame and output path afterwards, and does not change timeline start/end. Use `--warmup 0`
for an explicitly cold run; default is 1, maximum 3. Check PowerShell `$LASTEXITCODE`.
The headless process does not touch the Blender window you have open.

## Inside Blender

In the Python Console, adjust the path to your checkout:

```python
import sys
sys.path.insert(0, r'D:\history-indian-subcontinent\production\scripts\blender')
import prototype_a as pa
pa.main(['build', '--data-dir', r'D:\history-indian-subcontinent\production\generated\geology'])
pa.frame_globe()     # Preserve camera viewing direction, center/fill the globe.
pa.frame_globe(600)  # Face Plate 501 at frame 600, then restore current timeline frame.
pa.preset('eevee')
pa.benchmark(r'D:\history-indian-subcontinent\production\generated\renders\console_run01', 300)
```

The `build` command selects a dedicated `PA_Benchmark` scene. Other scenes, including the
default cube/camera/light, remain untouched and do not appear in that scene's render.
The build command creates a simple Sun and 50 mm camera, with the globe occupying about
80% of the narrower image dimension. Lighting/composition differ from the prior manual
benchmark, so compare engines using the **same saved helper scene**, not by treating old
and new timings as identical experiments. The camera helper edits only its own camera and
the active-camera selection; it restores the timeline and never edits geological transforms
or keyframes. Its optional frame chooses a viewing direction, not a camera animation.

## Rerun safety and limits

- Only a tagged `PrototypeA` collection is eligible for replacement. An old untagged
  `PrototypeA` collection causes an error; use a fresh file rather than silently adopting it.
- Unowned objects/collections added inside that collection, unowned children parented to its
  objects, or generated objects/collections linked elsewhere cause an error before deletion.
  Move those manual additions outside the generated hierarchy before rebuilding.
- Manual objects elsewhere remain untouched. Generated geometry and motion are disposable;
  keep manual artistic edits in separate objects. Rebuild replaces the managed geometry.
- Motion reapply replaces all animation on the managed motion root. Keep custom animation
  on a separate rig. Camera helpers refuse unowned name collisions and rigged/shared cameras.
- Render output directories must not already exist; there is no silent overwrite or resume.
  After interruption, retain the partial run and request only missing frames in a new directory.
  JSON is updated atomically after each completed frame; abrupt process termination can leave
  status `running`. This means interrupted/unknown, not successful. No automatic cleanup occurs.
- Generated data, `.blend` files and PNGs stay local. No user preferences are saved.
  OptiX device selection affects the current Blender process only; unavailable OptiX fails
  explicitly instead of producing a misleading CPU benchmark.

## Benchmark settings and log

Both presets: 1920×1080 at 100%, square pixels, 24 fps, RGB 8-bit PNG, compression 15,
Standard view transform, zero exposure, gamma 1; no render border, motion blur, compositor,
sequencer, or persistent render data. Eevee: 64 render samples. Cycles: OptiX GPU-only,
64 maximum samples, adaptive threshold 0.01, OpenImageDenoise on, fixed seed 0, explicit
bounce limits. No viewport sampling changes. Existing scene materials/lighting are retained.

Each run writes `benchmark.json`: Blender/engine/settings, input and script SHA-256 hashes,
camera matrix/lens, object count, selected Cycles devices, per-frame wall seconds/PNG bytes,
separate warmup records, and completion/failure status. Timed PNG frames include encoding
and disk write; these are **not** pure Blender UI render times. The saved scene is the full
reproducibility artifact; JSON is a small measurement log, not a replacement scene format.
GPU memory is deliberately null: observe total VRAM separately (for example with
`nvidia-smi -l 1`) and distinguish it from Blender host RAM. Review output images manually.

## Validation performed, 2026-10-31

Blender 5.2.3 LTS loaded the real local generated data: 8 Plate 501 outlines at 100 Ma,
8 hidden reference outlines at 60 Ma, 16 graticule objects, and 600 keyed frames.
The integration checks passed for repeated builds without object/data/action growth,
unrelated-object preservation, frame 1/300/600 rotations, reapplying motion, camera containment
and non-mutation, invalid-input protection, unowned/shared-object guards, and render limits.
Two 1080p Eevee PNGs and one Cycles/OptiX PNG rendered successfully with a warmup each.
The Eevee image was visually inspected for full-globe framing and visible Plate 501 outlines.
This is short-run automation validation, not a new scientific validation or long-run VRAM test.

To repeat the non-render checks:

```powershell
& $blender --background --factory-startup --python-exit-code 1 --python production\scripts\blender\check_prototype_a.py -- $data
```

Still manual: generating/validating geology, final India/Greater India feature decisions,
surrounding geography, final lighting/editorial composition, image/scientific review, VRAM
observation, long-run acceptance, and selecting/assembling the final sequence.
