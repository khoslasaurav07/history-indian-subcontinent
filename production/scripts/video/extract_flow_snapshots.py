"""Extract review stills from one locally downloaded Google Flow MP4."""

import argparse
import json
import math
import shutil
import subprocess
from itertools import count
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[3]
FLOW_FOLDER = PROJECT_ROOT / "production" / "generated" / "flow"
DEFAULT_SNAPSHOTS = 8


def get_clip(path):
    flow_root = FLOW_FOLDER.resolve()
    if not flow_root.is_relative_to(PROJECT_ROOT):
        raise ValueError("The Flow media folder must resolve inside the project.")
    clip = path.resolve(strict=True)
    if not clip.is_relative_to(flow_root):
        raise ValueError(f"Save the MP4 under {FLOW_FOLDER} first.")
    relative_clip = clip.relative_to(flow_root)
    if (
        len(relative_clip.parts) != 4
        or clip.parent.name != "downloads"
        or clip.suffix.lower() != ".mp4"
        or not clip.is_file()
    ):
        raise ValueError("Expected flow/<work-item>/<shot-id>/downloads/<clip>.mp4.")
    return clip, flow_root


def frame_times(ffprobe, clip):
    result = subprocess.run(
        [ffprobe, "-v", "error", "-protocol_whitelist", "file", "-f", "mov",
         "-select_streams", "v:0", "-show_frames",
         "-show_entries", "frame=best_effort_timestamp_time", "-of", "json",
         str(clip)],
        check=True,
        capture_output=True,
        text=True,
    )
    frames = json.loads(result.stdout).get("frames", [])
    try:
        timestamps = [float(frame["best_effort_timestamp_time"]) for frame in frames]
    except (KeyError, ValueError):
        raise ValueError("The MP4 contains a video frame without a timestamp.") from None
    if not timestamps or not all(map(math.isfinite, timestamps)):
        raise ValueError("The MP4 has no usable video frame timestamps.")
    return [timestamp - timestamps[0] for timestamp in timestamps]


def select_indices(timestamps, requested):
    if requested is None:
        sample_count = min(DEFAULT_SNAPSHOTS, len(timestamps))
        if sample_count == 1:
            return [0]
        return [
            round(index * (len(timestamps) - 1) / (sample_count - 1))
            for index in range(sample_count)
        ]
    last_time = max(timestamps)
    if any(not math.isfinite(time) or not 0 <= time <= last_time for time in requested):
        raise ValueError(f"Each requested time must be between 0 and {last_time:.6f} seconds.")
    return sorted({
        min(range(len(timestamps)), key=lambda index: abs(timestamps[index] - time))
        for time in requested
    })


def extract_snapshots(ffmpeg, clip, flow_root, timestamps, indices):
    destination = (clip.parent.parent / "snapshots" / clip.stem).resolve()
    if not destination.is_relative_to(flow_root):
        raise ValueError("The snapshot folder must resolve inside the Flow media folder.")
    destination.mkdir(parents=True, exist_ok=True)
    for version in count(1):
        output = destination / f"v{version:03d}"
        try:
            output.mkdir()
            break
        except FileExistsError:
            continue

    selection = "+".join(rf"eq(n\,{index})" for index in indices)
    result = subprocess.run(
        [ffmpeg, "-hide_banner", "-loglevel", "error", "-nostdin", "-n",
         "-protocol_whitelist", "file", "-f", "mov", "-i", str(clip),
         "-map", "0:v:0", "-an", "-sn", "-dn",
         "-vf", rf"select={selection},scale=min(iw\,960):-2",
         "-fps_mode", "passthrough", "-q:v", "3", "-start_number", "1",
         "frame_%03d.jpg"],
        cwd=output,
        check=True,
        capture_output=True,
        text=True,
    )
    if result.stderr:
        raise ValueError(f"FFmpeg reported a decode error: {result.stderr.strip()}")
    if len(list(output.glob("frame_*.jpg"))) != len(indices):
        raise ValueError(f"FFmpeg returned an unexpected frame count. Check {output}.")

    manifest = {
        "source": clip.relative_to(PROJECT_ROOT).as_posix(),
        "frames": [
            {
                "file": f"frame_{number:03d}.jpg",
                "source_frame_index": index,
                "time_seconds": round(timestamps[index], 6),
            }
            for number, index in enumerate(indices, start=1)
        ],
    }
    with (output / "frames.json").open("x", encoding="utf-8") as file:
        json.dump(manifest, file, indent=2)
        file.write("\n")
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clip", type=Path, help="Original Flow MP4 in the shot's downloads folder.")
    parser.add_argument("--at", nargs="+", type=float, metavar="SECONDS",
                        help="Extract the frames nearest these timestamps.")
    args = parser.parse_args()
    ffmpeg, ffprobe = shutil.which("ffmpeg"), shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        parser.exit(1, "Both ffmpeg and ffprobe must be available in PowerShell.\n")

    try:
        clip, flow_root = get_clip(args.clip)
        timestamps = frame_times(ffprobe, clip)
        indices = select_indices(timestamps, args.at)
        output = extract_snapshots(ffmpeg, clip, flow_root, timestamps, indices)
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"{Path(error.cmd[0]).name}: {error.stderr.strip()}\n")
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"{error}\n")

    print(f"Saved {len(indices)} review snapshots and frames.json to:")
    print(output)


if __name__ == "__main__":
    main()
