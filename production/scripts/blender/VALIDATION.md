# Headless Prototype A validation

From repository root:

```powershell
.\production\scripts\blender\run_prototypeA_validation.ps1
```

No rendering, interactive Blender operations, saved `.blend`, or external Python packages.
The wrapper starts a separate background Blender process with factory settings. The
validator imports the adjacent current builder, builds twice, and returns exit code 0
only for PASS. Errors and assertions return a nonzero process exit code. In PowerShell,
inspect `$LASTEXITCODE` after running the wrapper. If local execution policy blocks scripts,
use `powershell.exe -NoProfile -ExecutionPolicy Bypass -File` followed by the script path
for this invocation only.

Executable discovery: explicit `-BlenderExe`, then `BLENDER_EXE`, then `blender.exe` on
PATH, then the newest Blender 5.2 installation under either Program Files / Blender
Foundation directory. An invalid explicit override fails instead of silently using another
installation. The actual Blender version appears in stdout and the JSON report.

```powershell
$env:BLENDER_EXE = 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
.\production\scripts\blender\run_prototypeA_validation.ps1
```

Optional parameters: `-DataDir`, `-Report`, `-MinWorldSplines` (1000),
`-MaxWorldSplines` (3000). Default data and report paths are relative to the checkout,
not the caller's current directory. The broad spline bounds are a smoke-test check for
the current reconstruction, not a scientific invariant; exact geometry is also compared
with the supplied GeoJSON. Changed source reconstructions may require adjusting the bounds.

The report is written to `production/generated/validation/prototypeA_scene_validation.json`,
already covered by the repository's `production/generated/` ignore rule. It includes
PASS/FAIL, any failing condition, Blender version, input/builder hashes, spline/point
counts, sampled rotations, owned counts, and rerun results. Each run replaces the previous
report. The wrapper marks it RUNNING before launching, so an interrupted run cannot be
mistaken for an earlier PASS. Avoid concurrent runs using the same report path.

Checks cover:

- Expected collection hierarchy, Earth, graticule, world CURVE, animated India root and
  curves, and hidden 60 Ma Plate 501 debug references.
- One world object with closed POLY splines, sensible spline count, and exact actual
  point count.
- `EXCLUDE_HIGHLIGHTED_PLATE_FROM_WORLD = True` by default. World ring coordinates are
  independently reconstructed from the complete GeoJSON and compared with Blender's
  float32 points, with Plate ID 501 omitted. The separately animated curves are independently
  compared with the Plate 501 source rings. Source files are read only.
- Frames 1–600 at exactly 24 fps including `fps_base`; rotations at frames 1/300/600 match
  the precomputed JSON and endpoints meaningfully differ; world transform remains static.
- Default full 60 Ma world debug is disabled and absent.
- Second build in the same process retains identical owned/global object and collection
  names and curve spline counts. An unrelated sentinel object remains unchanged.

Validated with Blender 5.2.3 LTS and the current generated data: 1,903 world splines,
57,947 world points, 8 Plate 501 rings excluded, 8 separate animated curve objects.
No scene-design or scientific feature changes beyond omitting the duplicate static Plate 501.

Still manual: inspecting visual layering, line thickness, lighting/camera composition,
scientific/editorial interpretation, and reviewing the final visual result before committing.
This checks structural rerun safety in a disposable scene; the existing builder still treats
everything inside `PrototypeA` as generated and may delete manual additions there.
The test does not certify safety for arbitrary modified interactive scenes, action-datablock
leaks, rendered output, or full-sequence performance.
