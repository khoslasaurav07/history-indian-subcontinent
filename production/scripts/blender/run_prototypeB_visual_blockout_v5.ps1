[CmdletBinding()]
param([string]$BlenderExe='C:\Program Files\Blender Foundation\Blender 5.2\blender.exe',[string]$RunFolder='production/generated/validation/prototypeB_indus_visual_blockout_v5',[string]$BlendPath='production/generated/blender/prototypeB_indus_visual_blockout_v5.blend')
$ErrorActionPreference='Stop'
$repoRoot=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../..'))
$blend=[IO.Path]::GetFullPath((Join-Path $repoRoot $BlendPath))
$preview=[IO.Path]::GetFullPath((Join-Path $repoRoot $RunFolder))
$validation=[IO.Path]::ChangeExtension($blend,'.validation.json')
foreach($p in @($blend,$validation,$preview)) {if(-not $p.StartsWith($repoRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outputs must remain in repository'}}
$watch=[Diagnostics.Stopwatch]::StartNew()
& $BlenderExe --background --factory-startup --python-exit-code 1 --python (Join-Path $PSScriptRoot 'build_prototypeB_indus_visual_blockout_v5.py') -- --output $blend --validation $validation --preview-dir $preview
if($LASTEXITCODE -ne 0){throw "Blender failed: $LASTEXITCODE"}
foreach($p in @($blend,$validation,(Join-Path $preview 'prototypeB_S02_visual_blockout_v5.png'),(Join-Path $preview 'prototypeB_S04_visual_blockout_v5.png'))) {if(-not(Test-Path -LiteralPath $p)){throw "Missing: $p"}}
$v=Get-Content -LiteralPath $validation -Raw | ConvertFrom-Json
if(-not $v.ok){throw 'Technical validation failed'}
Write-Host "TECHNICAL EXECUTION COMPLETE ($($watch.Elapsed.TotalSeconds) seconds). CP02.5 VISUAL VERDICT REQUIRES INSPECTION."
