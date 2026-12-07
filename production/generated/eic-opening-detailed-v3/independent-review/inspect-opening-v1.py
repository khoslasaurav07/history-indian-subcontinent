"""Decode the exact export, capture its visible cuts and measure its audio."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

import numpy as np
from PIL import Image, ImageDraw


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FFMPEG = ROOT / 'production/generated/validation/qa_dir05c_slice_v3_20261129_v1/ffmpeg-portable.exe'
FPS = 24
SIZE = (480, 270)


def within_repo(path):
    path = (ROOT / path).resolve(strict=True)
    if not path.is_relative_to(ROOT):
        raise ValueError(f'Path escapes the project: {path}')
    return path


def ffmpeg(*args):
    return subprocess.run([str(FFMPEG), '-nostdin', *map(str, args)], check=True, capture_output=True)


def report(match):
    return match.group(1) if match else None


def audio_stats(path):
    output = ffmpeg('-hide_banner', '-nostats', '-xerror', '-i', path, '-map', '0:a:0',
                    '-af', 'ebur128=peak=true', '-f', 'null', 'NUL').stderr.decode('utf-8', errors='replace')
    summary = output.rsplit('Summary:', 1)[-1]
    return {
        'sha256': hashlib.file_digest(path.open('rb'), 'sha256').hexdigest(),
        'lufs': report(re.search(r'I:\s+(-?[\d.]+) LUFS', summary)),
        'true_peak_dbtp': report(re.search(r'Peak:\s+(-?[\d.]+) dBFS', summary)),
        'duration_timecode': report(re.search(r'Duration: ([\d:.]+)', output)),
    }


def contact_sheet(path, frames, ranges, labels):
    columns = 3
    sheet = Image.new('RGB', (columns * SIZE[0], ((len(ranges) + columns - 1) // columns) * (SIZE[1] + 24)), '#161616')
    draw = ImageDraw.Draw(sheet)
    for i, frame in enumerate(ranges):
        x, y = (i % columns) * SIZE[0], (i // columns) * (SIZE[1] + 24)
        draw.text((x + 8, y + 5), f'{frame / FPS:05.2f}s  f{frame:03d}  {labels.get(frame, "")}', fill='white')
        sheet.paste(Image.fromarray(frames[frame]), (x, y + 24))
    with path.open('xb') as output:
        sheet.save(output, format='JPEG', quality=92)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('movie', type=within_repo)
    parser.add_argument('tag')
    parser.add_argument('frames', nargs='*', type=int)
    args = parser.parse_args()
    if not re.fullmatch(r'[\w-]+', args.tag):
        raise ValueError('Use a simple review version tag')
    output = ffmpeg('-hide_banner', '-nostats', '-xerror', '-i', args.movie, '-map', '0:v:0',
                    '-map', '0:a:0', '-f', 'null', 'NUL').stderr.decode('utf-8', errors='replace')
    raw = ffmpeg('-v', 'error', '-xerror', '-i', args.movie, '-map', '0:v:0',
                 '-vf', f'scale={SIZE[0]}:{SIZE[1]}', '-pix_fmt', 'rgb24', '-f', 'rawvideo', 'pipe:1').stdout
    frames = np.frombuffer(raw, dtype=np.uint8).reshape((-1, SIZE[1], SIZE[0], 3))
    thumbnails = frames[:, ::3, ::3, :].astype(np.int16)
    differences = np.abs(np.diff(thumbnails, axis=0)).mean(axis=(1, 2, 3))
    cuts = [int(index + 1) for index in np.flatnonzero(differences > 12)]
    found = [0, *cuts, len(frames)]
    boundary_frames = sorted({0, len(frames) - 1, *args.frames, *cuts, *(frame - 1 for frame in cuts)})
    labels = {**{frame: 'cut in' for frame in cuts}, **{frame - 1: 'outgoing' for frame in cuts},
              0: 'first decoded frame', len(frames) - 1: 'last decoded frame'}
    contact_sheet(HERE / f'{args.tag}-boundaries.jpg', frames, boundary_frames, labels)
    contact_sheet(HERE / f'{args.tag}-phone.jpg', frames, sorted({*range(0, len(frames), 30), len(frames) - 1}), labels)
    stats = audio_stats(args.movie)
    stats.update({'target': args.movie.relative_to(ROOT).as_posix(), 'decoded_frames': len(frames),
                  'full_picture_and_audio_decode': 'success (-xerror)',
                  'stream_descriptions': [line.strip() for line in output.splitlines() if 'Stream #0:' in line][:2],
                  'cuts': cuts, 'cut_rgb_mean_abs_delta': [round(float(differences[i - 1]), 3) for i in cuts],
                  'picture_intervals': [{'start_frame': a, 'duration_frames': b - a,
                                         'mean_adjacent_frame_delta': round(float(differences[a:b - 1].mean()), 4)}
                                        for a, b in zip(found, found[1:])]})
    with (HERE / f'{args.tag}-measurements.json').open('x', encoding='utf-8') as output_file:
        json.dump(stats, output_file, indent=2)
    print(json.dumps(stats, indent=2))


if __name__ == '__main__':
    main()
