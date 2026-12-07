"""Render a same-side salt payment insert using a masked coin from the source still."""

import argparse
import hashlib
import math
import re
import subprocess
import time
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[3]
EPISODE = ROOT / "episodes/east-india-company"
FFMPEG = ROOT / "production/generated/validation/qa_dir05c_slice_v3_20261129_v1/ffmpeg-portable.exe"
FIRST = EPISODE / "SALT-COUNTER-STILL-01-v1.png"
LAST = EPISODE / "SALT-COUNTER-STILL-02-v1.png"
DELIVERY = EPISODE / "SALT-COUNTER-THREE-SHOTS-v2.mp4"
FRAMES = 240
WIDE_END = 74
INSERT_END = 139
FADE = 8
FIRST_MOVE = 23
LAND = 30
SETTLE = 38
SOURCE_CENTER = (783.5, 545.5)

# Contour of the disk, measured on the four-times-enlarged source crop.
# The couple of pixels bridging the fingertips are restored separately.
COIN_TRACE = ((316, 193), (344, 189), (367, 193), (382, 203), (396, 220),
              (405, 241), (412, 264), (416, 287), (413, 311), (407, 334),
              (394, 352), (375, 367), (357, 374), (334, 375), (310, 369),
              (292, 360), (276, 343), (265, 324), (258, 301), (253, 276),
              (254, 251), (258, 229), (272, 209), (290, 196), (307, 191))
BRIDGE_TRACE = ((332, 118), (343, 121), (348, 145), (350, 161), (347, 177),
                (343, 182), (345, 201), (310, 199), (312, 180), (323, 171),
                (325, 159), (320, 137), (321, 124))


def local(path):
    resolved = path.resolve()
    if not resolved.is_relative_to(ROOT):
        raise ValueError(f"Outside the repository: {resolved}")
    return str(resolved)


def run(*args):
    return subprocess.run([local(FFMPEG), "-hide_banner", "-nostdin", *args],
                          check=True, capture_output=True)


def source(path, width):
    raw = run("-v", "error", "-i", local(path), "-frames:v", "1",
              "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1").stdout
    return np.frombuffer(raw, np.uint8).reshape(941, width, 3)


def polygon(points, x, y):
    """Sample a source-coordinate polygon at the given subpixel positions."""
    inside = np.zeros(x.shape, dtype=bool)
    for (ax, ay), (bx, by) in zip(points, points[1:] + points[:1]):
        if ay == by:
            continue
        inside ^= ((ay > y) != (by > y)) & (x < (bx - ax) * (y - ay) / (by - ay) + ax)
    return inside


def alpha_mask(trace, x, y):
    points = tuple((700 + vx / 4, 475 + vy / 4) for vx, vy in trace)
    alpha = np.zeros(x.shape, dtype=np.float32)
    for ox in (-0.375, -0.125, 0.125, 0.375):
        for oy in (-0.375, -0.125, 0.125, 0.375):
            alpha += polygon(points, x + ox, y + oy) / 16
    return alpha


def coordinate_grid(width, height, left=0, top=0):
    y, x = np.mgrid[top:top + height, left:left + width].astype(np.float32)
    return x, y


def make_layers(original):
    left, top = 754, 503
    x, y = coordinate_grid(62, 73, left, top)
    coin = alpha_mask(COIN_TRACE, x, y)
    bridge = alpha_mask(BRIDGE_TRACE, x, y)
    clean = original.copy()
    patch = original[top:top + 73, left:left + 62].astype(np.float32)
    # Cover the antialiased exterior of the traced disk as well as the opaque core.
    has_coin = coin > 0
    expanded = has_coin.copy()
    for _ in range(3):
        previous = expanded.copy()
        expanded[:, 1:] |= previous[:, :-1]
        expanded[:, :-1] |= previous[:, 1:]
        expanded[1:] |= previous[:-1]
        expanded[:-1] |= previous[1:]
    restoration = expanded | (bridge > .2)
    # Reconstruct the river's horizontal color strokes, held to the exact surrounding
    # pixels. An anisotropic solve keeps the narrow bright horizontal reflections.
    water = patch.copy()
    water[restoration] = (102, 138, 138)
    for _ in range(700):
        neighbors = (4 * (np.roll(water, 1, axis=1) + np.roll(water, -1, axis=1))
                     + np.roll(water, 1, axis=0) + np.roll(water, -1, axis=0)) / 10
        water[restoration] = neighbors[restoration]
    clean[top:top + 73, left:left + 62] = np.rint(water).astype(np.uint8)

    # Keep straight alpha at the native coin edge; unmix the surrounding source water
    # before reusing the pixels over skin. Premultiply for subpixel transforms.
    weight = coin[..., None]
    straight = np.clip((patch - water * (1 - weight)) / np.maximum(weight, .125), 0, 255)
    rgba = np.concatenate((straight * weight, weight), axis=2)
    return clean, rgba, left, top


def bilinear(image, x, y):
    x = np.clip(x, 0, image.shape[1] - 1)
    y = np.clip(y, 0, image.shape[0] - 1)
    x0 = x.astype(np.int32)
    y0 = y.astype(np.int32)
    x1 = np.minimum(x0 + 1, image.shape[1] - 1)
    y1 = np.minimum(y0 + 1, image.shape[0] - 1)
    u = (x - x0).astype(np.float32)[..., None]
    v = (y - y0).astype(np.float32)[..., None]
    return ((image[y0, x0] * (1 - u) + image[y0, x1] * u) * (1 - v)
            + (image[y1, x0] * (1 - u) + image[y1, x1] * u) * v)


def smooth(value):
    value = min(1, max(0, value))
    return value * value * (3 - 2 * value)


def position(frame):
    if frame <= LAND:
        fall = (frame - FIRST_MOVE) / (LAND - FIRST_MOVE)
        return (SOURCE_CENTER[0] + 20 * fall, SOURCE_CENTER[1] + 53 * fall ** 1.8,
                0.07 + 0.26 * fall, 1 - 0.40 * fall)
    settle = smooth((frame - LAND) / (SETTLE - LAND))
    return (803.5 + 9 * settle, 598.5 + 9 * settle,
            0.33 - 0.56 * settle, .60 - .31 * settle)


def insert_frame(original, layers, frame):
    if frame < FIRST_MOVE:
        return original
    clean, rgba, left, top = layers
    out = clean.copy()
    cx, cy, angle, foreshorten = position(frame)
    box_x, box_y = int(cx) - 35, int(cy) - 32
    x, y = coordinate_grid(70, 65, box_x, box_y)
    dx, dy = x - cx, y - cy
    ca, sa = math.cos(angle), math.sin(angle)
    u = ca * dx + sa * dy + SOURCE_CENTER[0] - left
    v = (-sa * dx + ca * dy) / foreshorten + SOURCE_CENTER[1] - top
    coin = bilinear(rgba, u, v)
    base = out[box_y:box_y + 65, box_x:box_x + 70].astype(np.float32)
    # The contact shadow starts after the disk has crossed the thumb and reaches palm.
    shadow_strength = .32 * smooth((frame - LAND + 2) / 5)
    shadow = np.exp(-((x - cx + 1) / 15) ** 2 - ((y - cy - 4) / 5) ** 2)
    base *= 1 - shadow_strength * shadow[..., None]
    composite = base * (1 - coin[..., 3:4]) + coin[..., :3]
    out[box_y:box_y + 65, box_x:box_x + 70] = np.rint(composite).astype(np.uint8)
    return out


def frame_sequence(original, last, layers):
    dx, dy = coordinate_grid(1280, 720)
    settled = insert_frame(original, layers, SETTLE)
    held_insert = resize(original, dx, dy, 477, 365, 768)
    settled_insert = resize(settled, dx, dy, 477, 365, 768)
    for index in range(FRAMES):
        if index < WIDE_END:
            move = smooth(index / (WIDE_END - 1))
            width = 1654 - 68 * move
            yield resize(original, dx, dy, (1672 - width) * .48, (941 - width * 9 / 16) * .58, width)
        elif index < INSERT_END:
            insert_index = index - WIDE_END
            if insert_index < FIRST_MOVE:
                frame = held_insert
            elif insert_index >= SETTLE:
                frame = settled_insert
            else:
                frame = resize(insert_frame(original, layers, insert_index), dx, dy, 477, 365, 768)
            light = 1 - .84 * smooth((index - (INSERT_END - FADE - 1)) / FADE)
            yield dim(frame, light)
        else:
            move = smooth((index - INSERT_END) / (FRAMES - INSERT_END - 1))
            width = 1645 - 66 * move
            frame = resize(last, dx, dy, (1671 - width) * .34, (941 - width * 9 / 16) * .40, width)
            yield dim(frame, .16 + .84 * smooth((index - INSERT_END + 1) / FADE))


def resize(image, x, y, left, top, width):
    ratio = width / 1280
    return np.rint(bilinear(image, left + (x + .5) * ratio - .5,
                           top + (y + .5) * ratio - .5)).astype(np.uint8)


def dim(frame, factor):
    if factor >= 1:
        return frame
    return np.rint(frame * factor).astype(np.uint8)


def render(outfile, original, last, layers):
    target = local(outfile)
    if outfile.exists():
        raise FileExistsError(outfile)
    started = time.perf_counter()
    cmd = [local(FFMPEG), "-hide_banner", "-nostdin", "-loglevel", "error", "-n",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x720", "-r", "24", "-i", "pipe:0",
           "-vf", "scale=out_color_matrix=bt709,format=yuv420p", "-an", "-c:v", "libx264",
           "-preset", "medium", "-crf", "17", "-colorspace", "bt709", "-color_trc", "bt709",
           "-color_primaries", "bt709", "-movflags", "+faststart", target]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        try:
            for frame in frame_sequence(original, last, layers):
                encoder.stdin.write(frame.tobytes())
        finally:
            encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg encoding failed")
    print(f"Render and encode: {time.perf_counter() - started:.2f} s")


def picture(path, image):
    height, width = image.shape[:2]
    subprocess.run([local(FFMPEG), "-hide_banner", "-nostdin", "-v", "error", "-n",
                    "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{width}x{height}",
                    "-i", "pipe:0", "-vf", "scale=iw*3:ih*3:flags=neighbor",
                    "-frames:v", "1", "-update", "1", local(path)],
                   input=image.tobytes(), check=True)


def mask_sheet(path, original, layers):
    clean, rgba, left, top = layers
    x0, x1, y0, y1 = 682, 889, 509, 651
    alpha = np.zeros_like(original)
    h, w = rgba.shape[:2]
    alpha[top:top + h, left:left + w] = np.rint(rgba[..., 3:4] * 255).astype(np.uint8)
    sequence = [original, alpha, clean, *(insert_frame(original, layers, f) for f in (26, 28, 30, 34, 38))]
    cells = [item[y0:y1, x0:x1] for item in sequence]
    picture(path, np.concatenate([np.concatenate(cells[i:i + 4], axis=1)
                                  for i in (0, 4)], axis=0))


def verify(outfile):
    started = time.perf_counter()
    result = run("-xerror", "-progress", "pipe:1", "-i", local(outfile),
                 "-vf", "blackdetect=d=0:pix_th=0.10:pic_th=0.98", "-an", "-f", "null", "-")
    stderr = result.stderr.decode(errors="replace")
    stdout = result.stdout.decode(errors="replace").replace("\r", "")
    description = stderr.split("Stream mapping:", maxsplit=1)[0]
    streams = re.findall(r"^\s*Stream #0:\d+.*$", description, re.MULTILINE)
    frames = re.findall(r"^frame=(\d+)$", stdout, re.MULTILINE)
    if (len(streams) != 1 or not re.search(r"Video: h264\b.*\b1280x720\b.*\b24 fps\b", description)
            or not frames or int(frames[-1]) != FRAMES or "black_start:" in stderr):
        raise RuntimeError(stderr + stdout)
    print(f"Decoded {FRAMES} frames at 24 fps in {time.perf_counter() - started:.2f} s")
    print(streams[0].strip())
    print("Black detection: no frame reached 98% near-black pixels")
    for path in (FIRST, LAST, outfile):
        with Path(local(path)).open("rb") as item:
            print(f"SHA-256 {hashlib.file_digest(item, 'sha256').hexdigest()}  {path.name}")
    print(f"Output bytes: {outfile.stat().st_size}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DELIVERY)
    parser.add_argument("--mask-sheet", type=Path)
    parser.add_argument("--mask-only", action="store_true")
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    if not args.verify_only:
        original = source(FIRST, 1672)
        layers = make_layers(original)
        if args.mask_sheet:
            mask_sheet(args.mask_sheet, original, layers)
        if args.mask_only:
            return
        render(args.output, original, source(LAST, 1671), layers)
    verify(args.output)


if __name__ == "__main__":
    main()
