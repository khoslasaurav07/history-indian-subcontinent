[CmdletBinding()]
param([string]$RunId='prototypeB_indus_visual_blockout_v7',[switch]$StillsOnly,[string]$BlenderExe='C:\Program Files\Blender Foundation\Blender 5.2\blender.exe')
$ErrorActionPreference='Stop'
$repo=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../..'))
if($RunId -notmatch '^[a-zA-Z0-9_-]+$'){throw 'RunId must be a simple name'}
$pre=Join-Path $repo ('production/generated/validation/'+$RunId)
$extra=@(); if($StillsOnly){$extra+='--stills-only'}
& $BlenderExe --background --python-exit-code 1 --python (Join-Path $PSScriptRoot 'build_prototypeB_indus_visual_blockout_v7.py') -- --run-id $RunId @extra
if($LASTEXITCODE -ne 0){throw 'Blender v7 failed; outputs preserved'}
if(-not $StillsOnly){
 & ffmpeg -n -loglevel warning -framerate 12 -i (Join-Path $pre 'reveal_frames/%04d.png') -vf fps=24 -c:v libx264 -crf 20 -pix_fmt yuv420p -an (Join-Path $pre 'prototypeB_S04_reveal_v7.mp4')
 if($LASTEXITCODE -ne 0){throw 'Preview encoding failed; frames preserved'}
}
Write-Host 'Technical run complete. A visual classification still requires inspection of both stills and reveal.'
