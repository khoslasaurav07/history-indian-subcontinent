"""Render Candidate A's 30-second illustrated opening from three preserved masters."""

import argparse
from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFilter


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
EPISODE = ROOT / "episodes/east-india-company"
FFMPEG = ROOT / "production/generated/validation/qa_dir05c_slice_v3_20261129_v1/ffmpeg-portable.exe"
GUIDE = EPISODE / "OPENING-RIVER-NARRATED-30S-v6-2026-12-06.mp4"
OUTPUT = EPISODE / "OPENING-RIVER-DETAILED-v1.mp4"
W, H, FPS, FRAMES = 1280, 720, 24, 720
SIZE = W, H
RESAMPLE = Image.Resampling.BICUBIC
LANDING_CUT = 281
REVERSAL_CUT = 433
RETURN_CUT = 534
SAMPLES = (0, 43, 97, 144, 188, 214, 248, 280, 281, 320, 393, 432, 433, 460, 533, 534, 603, 673, 719)


def local(path):
    path = path.resolve()
    if not path.is_relative_to(ROOT):
        raise ValueError(f"Path escapes the project: {path}")
    return path


def mix(a, b, u):
    return a + (b - a) * u


def fraction(t, first, last):
    return min(1.0, max(0.0, (t - first) / (last - first)))


def smooth(u):
    return u * u * (3 - 2 * u)


def screen(image, scale, at_x, at_y):
    """Sample the plate at subpixel precision across the available overscan."""
    step = 1 / scale
    return image.transform(SIZE, Image.Transform.AFFINE, (step, 0, at_x, 0, step, at_y), RESAMPLE)


@dataclass(frozen=True)
class Camera:
    zoom: float
    x: float
    y: float

    def between(self, other, u):
        return Camera(mix(self.zoom, other.zoom, u), mix(self.x, other.x, u), mix(self.y, other.y, u))


def ripples(picture, mask, t, strength):
    """Displace painted reflections inside the water mask only, with tapered depth."""
    start_y = mask.getbbox()[1]
    mesh = []
    rows = {}
    for y in (*range(start_y, H, 8), H):
        depth = (y - start_y) / (H - start_y)
        x = strength * depth * (2.1 * math.sin(y * .101 - 2.2 * t) + .82 * math.sin(y * .271 + 1.1 * t))
        drift = strength * depth * .63 * math.sin(y * .139 - 2.8 * t)
        rows[y] = (x, y + drift)
    for top, bottom in zip(rows, list(rows)[1:]):
        x0, y0 = rows[top]
        x1, y1 = rows[bottom]
        for left, right in ((0, W // 2), (W // 2, W)):
            # Keep the outermost edges inside the sampled plate.
            a0, b0 = (0, x0) if left == 0 else (x0, 0)
            a1, b1 = (0, x1) if left == 0 else (x1, 0)
            mesh.append(((left, top, right, bottom), (
                left + a0, y0, left + a1, min(H, y1), right + b1, min(H, y1), right + b0, y0,
            )))
    changed = picture.transform(SIZE, Image.Transform.MESH, mesh, RESAMPLE)
    picture.paste(changed, (0, 0), mask)


class Plate:
    def __init__(self, name, water_shapes):
        with Image.open(local(HERE / name)) as source:
            self.image = source.convert("RGB")
        self.mask = Image.new("L", self.image.size)
        width, height = self.image.size
        cut = ImageDraw.Draw(self.mask)
        for shape in water_shapes:
            cut.polygon([(int(x * width), int(y * height)) for x, y in shape], fill=255)
        self.mask = self.mask.filter(ImageFilter.GaussianBlur(5))
        self.fill_scale = max(W / width, H / height)

    def view(self, camera, t, strength=1.0):
        scale = self.fill_scale * camera.zoom
        px = (self.image.width - W / scale) * camera.x
        py = (self.image.height - H / scale) * camera.y
        picture = screen(self.image, scale, px, py)
        water_mask = screen(self.mask, scale, px, py)
        if water_mask.getbbox():
            ripples(picture, water_mask, t, strength)
        return picture


class Sailboat:
    def __init__(self):
        with Image.open(local(HERE / "sailboat.png")) as source:
            rgba = source.convert("RGBA")
        alpha = rgba.getchannel("A")
        if alpha.getextrema()[0] == 255:
            raise ValueError("The sailboat master requires transparent background.")
        bounds = alpha.point(lambda value: 255 if value > 18 else 0).getbbox()
        if bounds is None:
            raise ValueError("The sailboat master has no usable silhouette.")
        rgba = rgba.crop((
            max(0, bounds[0] - 3), max(0, bounds[1] - 3),
            min(rgba.width, bounds[2] + 3), min(rgba.height, bounds[3] + 3),
        ))
        # Suppress small red key-background flecks along the spars and sail edges.
        rgba_data = np.array(rgba)
        red, green, blue, opacity = rgba_data.transpose(2, 0, 1).astype(np.int16)
        edge = np.asarray(rgba.getchannel("A").filter(ImageFilter.MinFilter(5))) < 36
        above_hull = np.arange(rgba.height)[:, None] < rgba.height * .79
        residual = edge & above_hull & (red > 1.95 * green) & (red - green > 50) & (blue < red * .52)
        rgba_data[:, :, 3] = np.where(residual, 0, opacity).astype(np.uint8)
        self.image = Image.fromarray(rgba_data).convert("RGBa")
        self.image.thumbnail((1090, 545), Image.Resampling.LANCZOS)

    def cloth(self, t):
        width, height = self.image.size
        motion = 5.4 * math.sin(t * 2.04 - .2) + 2.0 * math.sin(t * 3.16 + 1.9)

        def point(x, y):
            u, v = x / width, y / height
            outer = mix(.555, .074, fraction(v, .09, .704))
            mast = mix(.56, .525, fraction(v, .09, .704))
            span = smooth(fraction(u, outer, outer + .11)) * (1 - smooth(fraction(u, mast - .09, mast)))
            height_mask = smooth(fraction(v, .18, .40)) * (1 - smooth(fraction(v, .63, .74)))
            pressure = span * height_mask
            scarf = (
                smooth(fraction(u, .855, .875)) * (1 - smooth(fraction(u, .899, .917)))
                * smooth(fraction(v, .446, .463)) * (1 - smooth(fraction(v, .540, .566)))
            )
            return x - motion * (.48 * pressure + .22 * scarf), y + motion * (pressure + .37 * scarf)

        xs = [int(width * x) for x in (0, .10, .20, .30, .36, .42, .49, .55, .61, .84, .875, .9, .93, 1)]
        ys = [int(height * y) for y in (0, .16, .27, .37, .44, .48, .53, .56, .64, .7, .75, 1)]
        mesh = []
        for top, bottom in zip(ys, ys[1:]):
            for left, right in zip(xs, xs[1:]):
                quad = (*point(left, top), *point(left, bottom), *point(right, bottom), *point(right, top))
                mesh.append(((left, top, right, bottom), quad))
        return self.image.transform(self.image.size, Image.Transform.MESH, mesh, RESAMPLE)

    def composite(self, picture, t, x, y, width, wake=1.0):
        bob = 1.8 * math.sin(t * 1.83 + .3) + .55 * math.sin(t * 3.86)
        y += bob
        scale = width / self.image.width
        vertical = self.image.height * scale
        tilt = math.radians(.54 * math.sin(t * 1.83 - .9) + .13 * math.sin(t * 3.12))
        cosine, sine = math.cos(tilt) / scale, math.sin(tilt) / scale
        # Pivot low on the hull. All framing is in continuous screen coordinates.
        x0, y0 = max(0, math.floor(x - width / 2 - 15)), max(0, math.floor(y - vertical - 15))
        x1, y1 = min(W, math.ceil(x + width / 2 + 15)), min(H, math.ceil(y + 17))
        if x1 <= x0 or y1 <= y0:
            return
        ox, oy = x0 - x, y0 - y
        float_at = self.image.height * .987
        boat = self.cloth(t).transform((x1 - x0, y1 - y0), Image.Transform.AFFINE, (
            cosine, sine, self.image.width / 2 + ox * cosine + oy * sine,
            -sine, cosine, float_at - ox * sine + oy * cosine,
        ), RESAMPLE).convert("RGBA")
        self.reflect(picture, boat, t, x0, y0, y)
        self.wake(picture, t, x, y, width, wake)
        # A few pixels of water lap over the flat underside of the cutout.
        xs = np.arange(x0, x1)
        water_height = y - 2.2 + 1.1 * np.sin(xs * .052 + t * 4.8) + .53 * np.sin(xs * .113 - t * 6.5)
        submerged = np.arange(y0, y1)[:, None] - water_height
        shore_alpha = np.asarray(boat.getchannel("A")) * np.clip(1 - submerged * .47, 0, 1)
        boat.putalpha(Image.fromarray(shore_alpha.astype(np.uint8)))
        picture.paste(boat, (x0, y0), boat)

    @staticmethod
    def reflect(picture, boat, t, x0, y0, waterline):
        top = max(0, int(waterline) - 1)
        bottom = min(H, top + 73)
        if top >= bottom:
            return
        x1 = x0 + boat.width
        xs = np.arange(boat.width)[None, :]
        depth = np.arange(bottom - top)[:, None]
        ripple = 4.5 * np.sin(depth * .49 - t * 4.7) + 3.0 * np.sin(depth * .17 + xs * .018 + t * 2.1)
        x_map = np.clip(np.rint(xs + ripple).astype(np.int32), 0, boat.width - 1)
        y_map = np.clip(int(waterline - y0) - 4 - np.rint(depth * 1.36).astype(np.int32), 0, boat.height - 1)
        pixels = np.asarray(boat)[y_map, x_map].astype(np.float32)
        water = np.asarray(picture.crop((x0, top, x1, bottom)), dtype=np.float32)
        pulse = .71 + .29 * np.sin(depth * .82 + t * 5.4 + xs * .023)
        fade = .37 * (1 - depth / 73) ** 2 * pulse * (pixels[:, :, 3] / 255)
        reflected = water * (1 - fade[:, :, None]) + pixels[:, :, :3] * (.80 * fade[:, :, None])
        picture.paste(Image.fromarray(reflected.astype(np.uint8)), (x0, top))

    @staticmethod
    def wake(picture, t, x, y, width, amount):
        top = max(0, math.floor(y - 9))
        bottom = min(H, math.ceil(y + 84))
        if top >= bottom:
            return
        wake = Image.new("RGBA", (W, bottom - top))
        draw = ImageDraw.Draw(wake)
        depth = y - top
        draw.ellipse((x - width * .39, depth - 4, x + width * .35, depth + 9),
                     fill=(42, 64, 57, int(51 * amount)))
        # Stroke sections slip astern while the boat continues screen-left.
        for arm, delta in enumerate((5.0, 14.5, 24.0, 36.0)):
            points = []
            for n in range(32):
                u = n / 31
                vx = x + width * (-.43 + .51 * u + u * u * .64)
                vy = depth + delta * u * u + 2.1 * math.sin(5 * u + t * 2.9 + arm)
                points.append((vx, vy))
            for n in range(0, 30, 3):
                fade = (1 - n / 36) * (.66 + .34 * math.sin(n * .4 - t * 4 + arm))
                opacity = int(amount * (69 - 8 * arm) * fade)
                draw.line(points[n:n + 3], fill=(231, 222, 188, opacity), width=2)
        picture.paste(wake, (0, top), wake)


class Opening:
    def __init__(self):
        self.river = Plate("river.png", (
            ((0, .672), (.18, .682), (.36, .666), (.53, .669), (.73, .665), (.89, .688), (1, .664),
             (1, 1), (0, 1)),
        ))
        self.landing = Plate("landing.png", (
            ((0, .359), (.077, .354), (.06, .415), (.044, .481), (.039, .539), (.044, .59),
             (.032, .686), (0, .697)),
            ((.376, .344), (.427, .342), (.418, .377), (.386, .376), (.38, .429), (.424, .467),
             (.428, .515), (.456, .494), (.451, .569), (.423, .581), (.404, .634), (.383, .644)),
        ))
        self.boat = Sailboat()

    def frame(self, index):
        t = index / FPS
        if index < LANDING_CUT:
            reveal = smooth(fraction(t, 3.2, 11.65))
            camera = Camera(1.017, .46, .60).between(Camera(1.195, .70, .62), reveal)
            picture = self.river.view(camera, t)
            x = 892 - 14.0 * t - .56 * t * t
            y = 595 - 2.25 * t
            width = 648 - 6.0 * t
            self.boat.composite(picture, t, x, y, width, wake=.82)
            return picture
        if index < REVERSAL_CUT:
            u = fraction(index, LANDING_CUT, REVERSAL_CUT - 1)
            camera = Camera(1.015, .38, .41).between(Camera(1.092, .40, .36), u)
            return self.landing.view(camera, t, strength=.62)
        if index < RETURN_CUT:
            u = fraction(index, REVERSAL_CUT, RETURN_CUT - 1)
            camera = Camera(1.51, .65, .681).between(Camera(1.59, .66, .667), u)
            return self.river.view(camera, t, strength=.83)
        u = fraction(index, RETURN_CUT, FRAMES - 1)
        camera = Camera(1.159, .44, .35).between(Camera(1.245, .66, .39), u)
        return self.landing.view(camera, t, strength=.81)


def make_sheet(filename, frames):
    filename = local(filename)
    width, height = 320, 180
    columns, step = 4, height + 24
    sheet = Image.new("RGB", (columns * width, math.ceil(len(SAMPLES) / columns) * step), "#262a2b")
    draw = ImageDraw.Draw(sheet)
    for i, (index, frame) in enumerate(zip(SAMPLES, frames, strict=True)):
        x, y = i % columns * width, i // columns * step
        sheet.paste(frame.resize((width, height), Image.Resampling.LANCZOS), (x, y))
        draw.text((x + 8, y + height + 5), f"{index / FPS:06.2f}s  |  frame {index:03d}", fill="#ece4d1")
    with filename.open("xb") as file:
        sheet.save(file, format="PNG")


def ffmpeg(*args):
    return [str(local(FFMPEG)), "-hide_banner", *map(str, args)]


def render(opening, output):
    output = local(output)
    if output.exists():
        raise FileExistsError(output)
    args = ffmpeg(
        "-n", "-loglevel", "warning", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", FPS, "-i", "pipe:0", "-i", local(GUIDE),
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-preset", "fast",
        "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
        "-color_trc", "bt709", "-c:a", "copy", "-map_metadata", "-1", "-movflags", "+faststart", output,
    )
    with subprocess.Popen(args, stdin=subprocess.PIPE) as encoder:
        for index in range(FRAMES):
            encoder.stdin.write(opening.frame(index).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg could not encode the candidate.")


def sha256(path):
    with local(path).open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def audio_hash(path):
    return subprocess.check_output(ffmpeg(
        "-v", "error", "-i", local(path), "-map", "0:a:0", "-c:a", "copy",
        "-f", "hash", "-hash", "sha256", "-",
    ), text=True).strip().removeprefix("SHA256=")


def decoded_frames(movie):
    select = "+".join(f"eq(n\\,{index})" for index in SAMPLES)
    data = subprocess.check_output(ffmpeg(
        "-v", "error", "-i", local(movie), "-map", "0:v:0", "-vf", f"select={select}",
        "-fps_mode", "vfr", "-an", "-pix_fmt", "rgb24", "-f", "rawvideo", "pipe:1",
    ))
    length = W * H * 3
    if len(data) != length * len(SAMPLES):
        raise ValueError(f"Unexpected frame byte count {len(data)}.")
    for offset in range(0, len(data), length):
        yield Image.frombytes("RGB", SIZE, data[offset:offset + length])


def verify(movie, evidence):
    movie = local(movie)
    sheet = local(evidence.with_suffix(".png"))
    proof = local(evidence.with_suffix(".json"))
    for path in (sheet, proof):
        if path.exists():
            raise FileExistsError(path)
    probe = subprocess.run(ffmpeg(
        "-v", "info", "-xerror", "-nostats", "-progress", "pipe:1", "-i", movie,
        "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-",
    ), check=True, capture_output=True, text=True)
    frame_count = int(re.findall(r"^frame=(\d+)", probe.stdout, re.MULTILINE)[-1])
    packet_hash = audio_hash(movie)
    if frame_count != FRAMES or packet_hash != audio_hash(GUIDE):
        raise ValueError("Decoded frame count or copied audio packet digest differs from the reference.")
    video_info = next(line.strip() for line in probe.stderr.splitlines() if "Video: h264" in line)
    audio_info = next(line.strip() for line in probe.stderr.splitlines() if "Audio: aac" in line)
    duration = next(line.strip() for line in probe.stderr.splitlines() if "Duration:" in line)
    if "1280x720" not in video_info or "24 fps" not in video_info or "00:00:30.00" not in duration:
        raise ValueError("Encoded dimensions, rate, or duration differ from the brief.")
    make_sheet(sheet, decoded_frames(movie))
    report = {
        "movie": movie.relative_to(ROOT).as_posix(),
        "sha256": sha256(movie),
        "decoded_frames": frame_count,
        "decode_errors": 0,
        "encoded_format": [video_info, audio_info, duration],
        "guide": GUIDE.relative_to(ROOT).as_posix(),
        "guide_sha256": sha256(GUIDE),
        "shared_aac_packet_sha256": packet_hash,
        "source_sha256": {name: sha256(HERE / name) for name in ("river.png", "sailboat.png", "landing.png")},
        "picture_cuts_frames": [LANDING_CUT, REVERSAL_CUT, RETURN_CUT],
        "contact_sheet_sample_frames": list(SAMPLES),
        "technical_scope": "File decode and packet parity. Independent creative and historical review pending.",
    }
    with proof.open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=2)
        file.write("\n")
    print(json.dumps(report, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--preview", type=Path, help="Write a pre-encode contact sheet.")
    modes.add_argument("--verify", type=Path, help="Write decoded contact sheet and JSON using this stem.")
    parser.add_argument("--movie", type=Path, default=OUTPUT, help="Project movie path. Must be new for render.")
    args = parser.parse_args()
    if args.verify:
        verify(args.movie, local(args.verify))
        return
    opening = Opening()
    if args.preview:
        make_sheet(args.preview, (opening.frame(index) for index in SAMPLES))
        return
    render(opening, args.movie)


if __name__ == "__main__":
    main()
