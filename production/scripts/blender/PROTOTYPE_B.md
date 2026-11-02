# Prototype B — Indus Greybox Blender Tooling

The Prototype B greybox builder is intentionally **asset-independent**. It creates only low-cost procedural/proxy geometry so archaeological form, camera readability and workstation burden can be tested before CC0 materials, Mixamo motion or hero artifacts are integrated.

Canonical evidence boundaries are in:

- `episodes/prototypes/prototype-b-indus/CLAIM-LEDGER.md`
- `episodes/prototypes/prototype-b-indus/GEOMETRY-EVIDENCE.md`
- `episodes/prototypes/prototype-b-indus/SHOT-REQUIREMENTS.md`
- `episodes/prototypes/prototype-b-indus/C004-C009-DEEP-DIVE.md`

## Preferred one-command run

From repository root on the approved Windows workstation:

```powershell
& .\production\scripts\blender\run_prototypeB_greybox.ps1
```

The wrapper discovers Blender 5.2 from `BLENDER_EXE`, `PATH`, or the normal Blender Foundation installation directory, then runs the deterministic builder and verifies the expected outputs. A custom Blender path can be supplied with `-BlenderExe`.

The wrapper does **not** delete project files. It writes only generated outputs under `production/generated/` unless explicit output paths are provided.

## Direct Blender invocation

The underlying command remains available for troubleshooting or automation:

```powershell
$blender = 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
$script = 'production\scripts\blender\build_prototypeB_indus_greybox.py'
$out = 'production\generated\blender\prototypeB_indus_greybox.blend'
$previews = 'production\generated\validation\prototypeB_indus_greybox'

& $blender --background --factory-startup --python-exit-code 1 --python $script -- --output $out --preview-dir $previews
```

Generated files stay under the already-ignored `production/generated/` directory.

## Expected outputs

- `production/generated/blender/prototypeB_indus_greybox.blend`
- `production/generated/blender/prototypeB_indus_greybox.validation.json`
- `production/generated/validation/prototypeB_indus_greybox/prototypeB_S02_greybox.png`
- `production/generated/validation/prototypeB_indus_greybox/prototypeB_S03_greybox.png`
- `production/generated/validation/prototypeB_indus_greybox/prototypeB_S04_greybox.png`
- `production/generated/validation/prototypeB_indus_greybox/prototypeB_S05_greybox.png`

The builder sets Eevee, 1920x1080 and 24 fps for the saved scene. Preview renders temporarily use 640x360 and restore the scene resolution before saving.

The wrapper reports `RESULT: PASS` only when Blender exits successfully, the `.blend` and validation JSON exist, `validation.ok` is true, and all four expected previews exist.

## What the greybox tests

- G001 street/facade scale and camera readability;
- G002 representative 1:2:4-looking brick module;
- G003 circular well built from wedge-sector courses;
- G004 bathing-platform drain, covered street drain and explanatory cutaway/sump;
- G005 weight/bead prop scale;
- G006 abstract human scale proxy;
- separate S02/S03/S04/S05 cameras.

The **specifications for G001–G006 are creator-approved**. This does not mean the generated frames are visually validated yet; the local run and preview inspection remain the execution half of Checkpoint 02.

## What it deliberately does not do

- no exact site-replica claim;
- no full-city model;
- no marketplace Mohenjo-daro assets A009/A010;
- no final textures/HDRI;
- no Mixamo import yet;
- no costume/person reconstruction;
- no seal or Indus-script geometry;
- no final narration or editorial lock.

All numeric dimensions in the Python file are tagged as **greybox proxies** unless a later evidence note explicitly replaces them with a cited excavated measurement.

## Validation / recovery

The Python builder owns only the `PrototypeB_Indus_Greybox` collection plus `PB_`-prefixed materials/lights/world data it creates. It removes/rebuilds its owned collection on rerun and does not intentionally delete unrelated scene objects.

The validation JSON checks that:

- S02–S05 cameras exist;
- the expected well-course count exists;
- covered drain slabs exist;
- a human scale proxy exists;
- the greybox contains no seal/inscription geometry;
- proxy dimensions and historical-boundary notes are written beside the build.

The PowerShell wrapper additionally checks the output `.blend`, validation result and all four preview images. If Blender fails before the `.blend` is saved, rerun the same wrapper. The output is deterministic procedural geometry; no manual repair of a partial scene should be necessary.

## Next step after a successful local run

Inspect the four generated previews against `GEOMETRY-EVIDENCE.md` and record any visual/technical problems before texture/lookdev expansion.

C004 and C009 are now backed by a completed deep-dive research note and are returned to the Human Review Queue for the creator's final framing decision. Their pending state does **not** prevent this greybox run, but factual foreground polish and locked narration remain gated by those decisions.
## CP02.5 visual blockout v5 — 2026-11-01

S02/S04 v5 is complete with **ADJUST**, not visual PASS. See `episodes/prototypes/prototype-b-indus/CP025-VISUAL-BLOCKOUT-V5-2026-11-01.md`. Run `production/scripts/blender/run_prototypeB_visual_blockout_v5.ps1`; outputs already exist, so use new repository-local `-RunFolder` and `-BlendPath` values for reruns. The launcher refuses to overwrite files. Builder reuses the canonical greybox helper file and requires six A003/A004 JPGs from `production/generated/assets/prototypeB_v5/`; API source JSON and acquisition hashes are retained. The saved blend packs its image textures. Technical success does not establish visual acceptance. Creator-confirmed C004/C009 approvals remain in force; older pending-review text above is historical.
