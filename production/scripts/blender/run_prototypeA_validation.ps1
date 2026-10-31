[CmdletBinding()]
param(
    [string]$BlenderExe = $env:BLENDER_EXE,
    [string]$DataDir,
    [string]$Report,
    [int]$MinWorldSplines = 1000,
    [int]$MaxWorldSplines = 3000
)
$ErrorActionPreference = 'Stop'
$started = $false
try {
    $repoRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\..\..'))
    if (-not $DataDir) { $DataDir = Join-Path $repoRoot 'production\generated\geology' }
    if (-not $Report) { $Report = Join-Path $repoRoot 'production\generated\validation\prototypeA_scene_validation.json' }
    $Report = [IO.Path]::GetFullPath($Report)
    $validator = Join-Path $PSScriptRoot 'validate_prototypeA_scene.py'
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
                                    [PSCustomObject]@{ Path = $candidate; Version = [version]$Matches[1] }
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
    if (-not $BlenderExe) { throw 'Blender not found. Set BLENDER_EXE to the full blender.exe path.' }
    # A failed launch cannot leave a stale PASS report from a previous invocation.
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $Report) | Out-Null
    @{status='RUNNING'; launcher=$PSCommandPath} | ConvertTo-Json | Set-Content -LiteralPath $Report -Encoding UTF8
    $started = $true
    $arguments = @('--background', '--factory-startup', '--python-exit-code', '1',
                   '--python', $validator, '--', '--data-dir', $DataDir, '--report', $Report,
                   '--min-world-splines', "$MinWorldSplines", '--max-world-splines', "$MaxWorldSplines")
    & $BlenderExe @arguments
    $code = $LASTEXITCODE
    $result = Get-Content -LiteralPath $Report -Raw | ConvertFrom-Json
    if ($code -ne 0 -or $result.status -ne 'PASS') {
        if ($result.status -ne 'FAIL') {
            @{status='FAIL'; error="Blender exited $code without a completed report"} |
                ConvertTo-Json | Set-Content -LiteralPath $Report -Encoding UTF8
        }
        throw "Blender validation failed (exit $code). Report: $Report"
    }
    exit 0
} catch {
    Write-Host "RESULT: FAIL - $($_.Exception.Message)"
    if ($Report) {
        try {
            $prior = if (Test-Path -LiteralPath $Report) { Get-Content -LiteralPath $Report -Raw | ConvertFrom-Json }
            if (-not $started -or -not $prior -or $prior.status -ne 'FAIL') {
                New-Item -ItemType Directory -Force -Path (Split-Path -Parent $Report) | Out-Null
                @{status='FAIL'; error=$_.Exception.Message} | ConvertTo-Json |
                    Set-Content -LiteralPath $Report -Encoding UTF8
            }
        } catch { Write-Host "Could not write failure report: $($_.Exception.Message)" }
    }
    exit 1
}
