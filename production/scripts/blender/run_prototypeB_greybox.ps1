[CmdletBinding()]
param(
    [string]$BlenderExe = $env:BLENDER_EXE,
    [string]$OutputBlend,
    [string]$PreviewDir,
    [string]$ValidationReport
)

$ErrorActionPreference = 'Stop'

try {
    $repoRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\..\..'))
    $builder = Join-Path $PSScriptRoot 'build_prototypeB_indus_greybox.py'

    if (-not (Test-Path -LiteralPath $builder -PathType Leaf)) {
        throw "Prototype B builder not found: $builder"
    }

    if (-not $OutputBlend) {
        $OutputBlend = Join-Path $repoRoot 'production\generated\blender\prototypeB_indus_greybox.blend'
    }
    if (-not $PreviewDir) {
        $PreviewDir = Join-Path $repoRoot 'production\generated\validation\prototypeB_indus_greybox'
    }
    if (-not $ValidationReport) {
        $ValidationReport = [IO.Path]::ChangeExtension($OutputBlend, '.validation.json')
    }

    $OutputBlend = [IO.Path]::GetFullPath($OutputBlend)
    $PreviewDir = [IO.Path]::GetFullPath($PreviewDir)
    $ValidationReport = [IO.Path]::GetFullPath($ValidationReport)

    if ($BlenderExe) {
        if (-not (Test-Path -LiteralPath $BlenderExe -PathType Leaf)) {
            throw "BLENDER_EXE / -BlenderExe does not exist: $BlenderExe"
        }
    } else {
        $onPath = Get-Command blender.exe -ErrorAction SilentlyContinue
        if ($onPath) { $BlenderExe = $onPath.Source }

        if (-not $BlenderExe) {
            $candidates = foreach ($base in @($env:ProgramFiles, ${env:ProgramFiles(x86)})) {
                if ($base) {
                    $foundation = Join-Path $base 'Blender Foundation'
                    if (Test-Path -LiteralPath $foundation) {
                        Get-ChildItem -LiteralPath $foundation -Directory | ForEach-Object {
                            if ($_.Name -match '^Blender (5\.2(?:\.\d+)?)$') {
                                $candidate = Join-Path $_.FullName 'blender.exe'
                                if (Test-Path -LiteralPath $candidate -PathType Leaf) {
                                    [PSCustomObject]@{
                                        Path = $candidate
                                        Version = [version]$Matches[1]
                                    }
                                }
                            }
                        }
                    }
                }
            }
            $best = $candidates | Sort-Object Version -Descending | Select-Object -First 1
            if ($best) { $BlenderExe = $best.Path }
        }
    }

    if (-not $BlenderExe) {
        throw 'Blender 5.2 not found. Set BLENDER_EXE or pass -BlenderExe with the full blender.exe path.'
    }

    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $OutputBlend) | Out-Null
    New-Item -ItemType Directory -Force -Path $PreviewDir | Out-Null
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $ValidationReport) | Out-Null

    $arguments = @(
        '--background',
        '--factory-startup',
        '--python-exit-code', '1',
        '--python', $builder,
        '--',
        '--output', $OutputBlend,
        '--validation', $ValidationReport,
        '--preview-dir', $PreviewDir
    )

    Write-Host "Prototype B greybox builder"
    Write-Host "Blender:    $BlenderExe"
    Write-Host "Output:     $OutputBlend"
    Write-Host "Validation: $ValidationReport"
    Write-Host "Previews:   $PreviewDir"

    & $BlenderExe @arguments
    $code = $LASTEXITCODE

    if ($code -ne 0) {
        throw "Blender exited with code $code."
    }
    if (-not (Test-Path -LiteralPath $OutputBlend -PathType Leaf)) {
        throw "Expected blend output was not created: $OutputBlend"
    }
    if (-not (Test-Path -LiteralPath $ValidationReport -PathType Leaf)) {
        throw "Expected validation report was not created: $ValidationReport"
    }

    $validation = Get-Content -LiteralPath $ValidationReport -Raw | ConvertFrom-Json
    if ($validation.ok -ne $true) {
        $details = if ($validation.errors) { $validation.errors -join '; ' } else { 'validation.ok was not true' }
        throw "Greybox structural validation failed: $details"
    }

    $expectedPreviews = @(
        'prototypeB_S02_greybox.png',
        'prototypeB_S03_greybox.png',
        'prototypeB_S04_greybox.png',
        'prototypeB_S05_greybox.png'
    )
    $missing = @()
    foreach ($name in $expectedPreviews) {
        $path = Join-Path $PreviewDir $name
        if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
            $missing += $path
        }
    }
    if ($missing.Count -gt 0) {
        throw "Missing expected preview render(s): $($missing -join ', ')"
    }

    Write-Host "RESULT: PASS"
    Write-Host "Mesh objects: $($validation.mesh_object_count)"
    Write-Host "Cameras: $($validation.cameras -join ', ')"
    Write-Host "Review the four preview PNGs against episodes/prototypes/prototype-b-indus/GEOMETRY-EVIDENCE.md."
    exit 0
}
catch {
    Write-Host "RESULT: FAIL - $($_.Exception.Message)"
    exit 1
}
