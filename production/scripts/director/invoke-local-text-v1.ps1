#Requires -Version 7.3
[CmdletBinding(DefaultParameterSetName = 'File')]
param(
    [Parameter(Mandatory, ParameterSetName = 'File')]
    [string] $PromptPath,

    [Parameter(Mandatory, ParameterSetName = 'Text')]
    [string] $Prompt,

    [ValidateSet('Coding', 'Writing')]
    [string] $Task = 'Writing',

    [ValidateSet('Routine', 'Smoke')]
    [string] $Model = 'Routine',

    [ValidateRange(16, 2048)]
    [int] $MaxTokens = 384,

    [ValidateRange(1, 32)]
    [int] $Threads = 6
)

throw 'Qwen is disabled for this project by creator decision.'

$ErrorActionPreference = 'Stop'
$PSNativeCommandArgumentPassing = 'Standard'
$root = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../..'))
if ($root -ne 'D:\history-indian-subcontinent') {
    throw 'Run this script from its installed directory in D:\history-indian-subcontinent.'
}

function Resolve-ProjectFile([string] $Path) {
    $fullPath = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Path)
    $relative = [IO.Path]::GetRelativePath($root, $fullPath)
    if ([IO.Path]::IsPathRooted($relative) -or $relative -match '^\.\.(?:[\\/]|$)' -or $relative.Contains(':')) {
        throw 'Use a regular file inside the project repository.'
    }

    $current = Get-Item -LiteralPath $root
    foreach ($segment in ($relative -split '[\\/]')) {
        if ($current.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            throw "Reparse paths are unsupported: $($current.FullName)"
        }
        $current = Get-Item -LiteralPath (Join-Path $current.FullName $segment)
    }
    if ($current.PSIsContainer -or $current.Attributes -band [IO.FileAttributes]::ReparsePoint) {
        throw "Expected a regular project file: $fullPath"
    }
    return $current.FullName
}

if ($PSCmdlet.ParameterSetName -eq 'File') {
    $Prompt = [IO.File]::ReadAllText((Resolve-ProjectFile $PromptPath))
}
if ([string]::IsNullOrWhiteSpace($Prompt)) {
    throw 'The prompt is empty.'
}
if ($Prompt -match '<\|(?:im_start|im_end|endoftext)\|>') {
    throw 'Remove Qwen chat control markers from the prompt.'
}

$data = Join-Path $root 'production/generated/local-text-v1'
$exe = Resolve-ProjectFile (Join-Path $data 'llama-b13034-cpu/llama-completion.exe')
$checkpoint = if ($Model -eq 'Smoke') {
    @{ Name = 'Qwen3-0.6B-Q8_0.gguf'; Size = 639446688 }
} else {
    @{ Name = 'Qwen3-8B-Q4_K_M.gguf'; Size = 5027783488 }
}
$modelPath = Resolve-ProjectFile (Join-Path $data $checkpoint.Name)
if ((Get-Item -LiteralPath $modelPath).Length -ne $checkpoint.Size) {
    throw "Checkpoint $($checkpoint.Name) is incomplete or has the wrong size."
}

$rule = if ($Task -eq 'Coding') {
    'Draft the requested code or review. Do not claim you ran tests or accessed files. Prefer minimal changes. Output only the format requested.'
} else {
    'Draft only from the facts supplied. Preserve names, source IDs, caveats and review status. Do not invent claims, citations or approvals. Output only the format requested.'
}
$formattedPrompt = "<|im_start|>system`n$rule<|im_end|>`n<|im_start|>user`n$Prompt<|im_end|>`n<|im_start|>assistant`n<think>`n`n</think>`n`n"

# Keep the exact prompt for follow-up and avoid native command-line quoting or length limits.
$promptCopy = Join-Path $data "prompt-$([guid]::NewGuid().ToString('N')).txt"
$stream = [IO.File]::Open($promptCopy, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
try {
    $bytes = [Text.Encoding]::UTF8.GetBytes($formattedPrompt)
    $stream.Write($bytes, 0, $bytes.Length)
} finally {
    $stream.Dispose()
}

$previousEncoding = [Console]::OutputEncoding
try {
    [Console]::OutputEncoding = [Text.Encoding]::UTF8
    $answer = & $exe --offline --model $modelPath --file $promptCopy --no-escape --no-conversation --no-display-prompt `
        --gpu-layers 0 --threads $Threads --ctx-size 4096 --predict $MaxTokens --seed 42 `
        --temp 0.35 --top-p 0.9 --no-context-shift --perf | Out-String
    if ($LASTEXITCODE -ne 0) {
        throw "Local inference exited with code $LASTEXITCODE. Prompt retained at $promptCopy"
    }
    ($answer -replace '[ \t]*\[end of text\]\s*\z', '').TrimEnd("`r", "`n")
} finally {
    [Console]::OutputEncoding = $previousEncoding
}
