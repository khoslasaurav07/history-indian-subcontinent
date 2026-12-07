"""Decode an exact candidate and preserve independently generated visual QA evidence."""

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw


QA = Path(__file__).resolve().parent
ROOT = QA.parents[3]
FFMPEG = ROOT / "production/generated/validation/qa_dir05c_slice_v3_20261129_v1/ffmpeg-portable.exe"
PHONE_WIDTH = 390
PHONE_HEIGHT = 220


def ffmpeg(*args):
    return [str(FFMPEG.resolve()), "-hide_banner", "-nostdin", "-xerror", *args]


def save_sheet(frames, output, width, height, columns, fps):
    label_height = 18
    rows = (len(frames) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * width, rows * (height + label_height)), "#232121")
    draw = ImageDraw.Draw(sheet)
    for index, (frame_number, frame) in enumerate(frames):
        left = index % columns * width
        top = index // columns * (height + label_height)
        sheet.paste(frame, (left, top))
        draw.text((left + 4, top + height + 2), f"f{frame_number:03}  {frame_number / fps:.3f}s", fill="white")
    with output.open("xb") as file:
        sheet.save(file, format="JPEG", quality=90, subsampling=0)


def inspect(candidate, output, sample_step, landmarks):
    decode = subprocess.run(ffmpeg("-i", str(candidate), "-f", "null", "-"), capture_output=True, check=True, text=True)
    input_header = decode.stderr.split("Stream mapping:", maxsplit=1)[0]
    video_header = next(line.strip() for line in input_header.splitlines() if "Stream #0:" in line and "Video:" in line)
    audio_headers = [line.strip() for line in input_header.splitlines() if "Stream #0:" in line and "Audio:" in line]
    fps = float(re.search(r"([0-9.]+) fps", video_header)[1])
    duration = re.search(r"Duration: ([\d:.]+)", decode.stderr)[1]

    output.mkdir(exist_ok=False)
    thumbnail_frames = []
    phone_frames = []
    landmark_frames = []
    deltas = []
    last_array = None
    frame_number = 0
    video = ffmpeg("-loglevel", "error", "-i", str(candidate), "-map", "0:v:0", "-an", "-vf",
                   f"scale={PHONE_WIDTH}:{PHONE_HEIGHT}:flags=lanczos", "-fps_mode", "passthrough",
                   "-pix_fmt", "rgb24", "-f", "rawvideo", "-")
    with subprocess.Popen(video, stdout=subprocess.PIPE) as process:
        while pixels := process.stdout.read(PHONE_WIDTH * PHONE_HEIGHT * 3):
            image = Image.frombytes("RGB", (PHONE_WIDTH, PHONE_HEIGHT), pixels)
            small = image.resize((160, 90), Image.Resampling.BOX)
            current_array = np.asarray(small, dtype=np.int16)
            if last_array is not None:
                magnitude = float(np.mean(np.abs(current_array - last_array)))
                deltas.append({"frame": frame_number, "mean_absolute_rgb_delta": round(magnitude, 4)})
            last_array = current_array
            thumbnail_frames.append((frame_number, small))
            if frame_number % sample_step == 0:
                phone_frames.append((frame_number, image))
            if frame_number in landmarks:
                landmark_frames.append((frame_number, image))
            frame_number += 1
        if process.wait() != 0:
            raise RuntimeError("QA frame extraction failed")

    for name, frames, sheet_size, width, height, columns in [
        ("all", thumbnail_frames, 120, 160, 90, 10),
        ("phone", phone_frames, 24, PHONE_WIDTH, PHONE_HEIGHT, 4),
        ("landmark", landmark_frames, 24, PHONE_WIDTH, PHONE_HEIGHT, 4),
    ]:
        for start in range(0, len(frames), sheet_size):
            save_sheet(frames[start:start + sheet_size], output / f"{name}-{start // sheet_size + 1:02}.jpg",
                       width, height, columns, fps)

    audio_measurements = None
    if audio_headers:
        audio = subprocess.run(ffmpeg("-i", str(candidate), "-map", "0:a:0", "-vn", "-af",
                                       "ebur128=peak=true,silencedetect=noise=-45dB:d=0.15", "-f", "null", "-"),
                               capture_output=True, check=True, text=True)
        summary_text = audio.stderr.partition("Summary:")[2]
        summary = re.split(r"\n\[|\nsize=", summary_text, maxsplit=1)[0].strip() or None
        quiet_lines = [line.strip() for line in audio.stderr.splitlines() if "silence_" in line]
        audio_measurements = {"ebu_r128": summary, "quiet_events_below_minus_45_dbfs_150ms": quiet_lines}

    with candidate.open("rb") as file:
        digest = hashlib.file_digest(file, "sha256").hexdigest()
    result = {
        "candidate": candidate.relative_to(ROOT).as_posix(),
        "sha256": digest,
        "container_duration": duration,
        "video_stream": video_header,
        "audio_streams": audio_headers,
        "duration_at_reported_cfr_seconds": frame_number / fps,
        "decoded_video_frames": frame_number,
        "both_streams_decode_with_ffmpeg_xerror": True,
        "largest_adjacent_frame_deltas": sorted(deltas, key=lambda row: row["mean_absolute_rgb_delta"], reverse=True)[:20],
        "deltas_by_frame": deltas,
        "audio_measurements": audio_measurements,
    }
    with (output / "measurements.json").open("x", encoding="utf-8") as file:
        json.dump(result, file, indent=2)
        file.write("\n")
    print(json.dumps({key: value for key, value in result.items() if key != "deltas_by_frame"}, indent=2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("candidate", type=Path)
    parser.add_argument("version", help="New evidence folder under this QA directory")
    parser.add_argument("--sample-step", type=int, default=6)
    parser.add_argument("--landmarks", type=int, nargs="*", default=[])
    args = parser.parse_args()
    candidate = args.candidate.resolve(strict=True)
    output = (QA / args.version).resolve()
    if args.sample_step < 1 or not candidate.is_relative_to(ROOT) or output.parent != QA:
        parser.error("Use a positive sampling step, a repository input and a fresh QA folder name.")
    if not FFMPEG.resolve().is_relative_to(ROOT):
        parser.error("FFmpeg must resolve inside the repository.")
    inspect(candidate, output, args.sample_step, set(args.landmarks))


if __name__ == "__main__":
    main()
