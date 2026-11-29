# Google Flow handoff

## What Codex sends

For each cleared shot or authorized batch, Codex sends a paste-ready prompt for each shot, plus the settings to select in Flow. The prompt describes the shot’s subject, framing, camera movement, action, continuity, and intended sound or silence. It carries relevant historical constraints and exclusions from the approved visual target. Codex supplies the exact approved reference files and how to attach them, the model and generation mode, clip settings, allowed takes and credit limit, and the full MP4 save path for each take.

## What you save and send back

1. Paste the prompt in Flow, select the specified settings and references, and check the displayed cost against the handoff before running it.
2. Download the original MP4 and save it under the path Codex gives you. If it lands in your browser’s Downloads folder, copy that file into the project. Give each take a new name such as `S01_take01.mp4` or `S01_take02.mp4`.
3. Send Codex the saved path and actual Flow model and credits used. Include the generation link or ID when available, and note any changed settings or references. Codex records the prompt, model, generation ID when available, input rights, credits, and clip path in the relevant shot or asset record.

| File | Location |
| --- | --- |
| Original MP4 | `D:\history-indian-subcontinent\production\generated\flow\<work-item>\<shot-id>\downloads\<shot-id>_take01.mp4` |
| Review snapshots | `D:\history-indian-subcontinent\production\generated\flow\<work-item>\<shot-id>\snapshots\<clip-stem>\v001` |

Use the existing work-item and shot IDs supplied with the prompt. Each extraction gets the next available version folder automatically. Originals and snapshots stay local in the Git-ignored media folder. Shot records and prompt text belong in the relevant durable project documents.

## If Codex asks for snapshots

This script uses Python and the existing FFmpeg and FFprobe commands. It reads the local MP4 and writes up to eight JPEGs spanning the clip, with a frame index and timecode list in `frames.json`. It requires no Python packages or upload.

Open PowerShell and replace the example clip path with the one in your handoff.

```powershell
Set-Location -LiteralPath 'D:\history-indian-subcontinent'
python .\production\scripts\video\extract_flow_snapshots.py '.\production\generated\flow\EXAMPLE-01\S01\downloads\S01_take01.mp4'
```

If Codex asks for specific moments, add `--at` followed by the requested seconds. The script picks the closest decoded video frames and records their actual timestamps.

```powershell
python .\production\scripts\video\extract_flow_snapshots.py '.\production\generated\flow\EXAMPLE-01\S01\downloads\S01_take01.mp4' --at 0.5 2.25 4.75
```

Send Codex the snapshot folder printed by the script. Keep the MP4 available for full-motion review and sound. If the available review tools can inspect only stills, Codex reports that scope and routes the original to full playback and independent QA before acceptance.
