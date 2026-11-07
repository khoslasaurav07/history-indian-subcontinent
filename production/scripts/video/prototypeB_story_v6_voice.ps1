$ErrorActionPreference='Stop'
$root='D:\history-indian-subcontinent\production\generated\validation\prototypeB_story_v6_20261107'
Add-Type -AssemblyName System.Speech
$voice=New-Object System.Speech.Synthesis.SpeechSynthesizer
$voice.SelectVoice('Microsoft Zira Desktop')
$voice.Rate=-1
$voice.Volume=100
$timer=[Diagnostics.Stopwatch]::StartNew()
try {
 foreach($shot in (Get-Content -Raw -LiteralPath "$root\story.json" | ConvertFrom-Json)) {
  $path=Join-Path $root ($shot.id+'_voice.wav')
  if(Test-Path -LiteralPath $path){throw "Preserve existing output: $path"}
  $voice.SetOutputToWaveFile($path)
  $voice.Speak($shot.narration)
  $voice.SetOutputToNull()
 }
} finally {$voice.Dispose()}
@{seconds=$timer.Elapsed.TotalSeconds;provider='Windows System.Speech';voice='Microsoft Zira Desktop';rate=-1;purpose='temporary timing narration; not a final voice or authentic historical voice'} | ConvertTo-Json | Out-File -LiteralPath "$root\voice_metrics.json" -NoClobber
