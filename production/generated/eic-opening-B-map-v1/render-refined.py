"""Render the Calcutta river-to-map treatment from project source assets."""
import argparse
import math
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = Path(__file__).resolve().parents[3]
WORK = Path(__file__).resolve().parent
EPISODE = ROOT / "episodes/east-india-company"
FFMPEG = ROOT / "production/generated/validation/qa_dir05c_slice_v3_20261129_v1/ffmpeg-portable.exe"
ASSETS = ROOT / "production/generated/assets/eic_shortlist_20261127"
TRACK = EPISODE / "OPENING-RIVER-NARRATED-30S-v6-2026-12-06.mp4"
OUTPUT = EPISODE / "OPENING-B-RIVER-MAP-v1.mp4"
W, H, FPS = 1280, 720, 24
SIZE = W, H
RESAMPLE = Image.Resampling.BICUBIC
FONT = {s: ImageFont.load_default(s) for s in (20, 22, 24, 27, 32, 42, 65)}
INK = (28, 50, 48)
TEAL = (24, 76, 79)
PAPER = (241, 228, 191)
OCHRE = (149, 88, 44)

# Locations read directly from the A02 preview normalized to 1500 pixels wide.
# Plan uses east at top. Fort corners were checked against the high-res crop.
VIEW_X, VIEW_Y = 397, 278
SCALE = 1.196
BANK = [
    (390, 605), (432, 591), (470, 585), (504, 579), (542, 572),
    (574, 567), (598, 562), (629, 560), (655, 557), (682, 551),
    (683, 562), (693, 572), (704, 574), (714, 570), (729, 571),
    (747, 573), (761, 571), (780, 572), (810, 569), (832, 573),
    (846, 573), (853, 573), (858, 578), (867, 578), (877, 571),
    (899, 573), (916, 573), (925, 579), (935, 579), (936, 586),
    (941, 586), (943, 576), (960, 574), (968, 574), (969, 581),
    (976, 583), (981, 576), (990, 581), (1001, 585), (1020, 590),
    (1039, 593), (1047, 597), (1057, 596), (1068, 600), (1079, 605),
    (1102, 615), (1118, 624), (1139, 635), (1152, 644), (1170, 644),
    (1178, 636), (1185, 645), (1195, 653), (1207, 654), (1216, 663),
    (1242, 670), (1259, 678), (1270, 678), (1295, 687), (1300, 696),
    (1324, 703), (1357, 709), (1370, 704), (1402, 708), (1434, 710),
    (1435, 701), (1444, 699), (1457, 712), (1477, 719)
]
# Bastion envelope around the plan's "a. Fort William" and H-shaped central block.
FORT = [
    (856, 494), (871, 499), (871, 504), (922, 501), (922, 498),
    (925, 498), (925, 503), (931, 503), (931, 499), (946, 499),
    (946, 502), (965, 500), (965, 495), (981, 490), (981, 507),
    (975, 507), (975, 557), (979, 557), (980, 570), (967, 568),
    (966, 561), (871, 550), (871, 557), (858, 562), (858, 548),
    (864, 545), (864, 510), (856, 507)
]
# The fort label points to the bastion line. The H-shaped central building is
# left as original engraved ink visible beneath the wall outline via the fill alpha.


def prepare_paths():
    for path in (WORK, EPISODE, FFMPEG, TRACK, ASSETS, OUTPUT):
        if not path.resolve().is_relative_to(ROOT) or ROOT.drive.upper() != "D:":
            raise RuntimeError(f"Path outside project: {path}")
    if ROOT.name != "history-indian-subcontinent":
        raise RuntimeError("Unexpected project root")


def geo(x, y):
    return (x - VIEW_X) * SCALE, (y - VIEW_Y) * SCALE


def smooth(a, b, t):
    x = min(1, max(0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


def rgba(color, alpha):
    return (*color, max(0, min(255, round(alpha))))


def camera(im, zoom, center):
    left = center[0] - W / (2 * zoom)
    top = center[1] - H / (2 * zoom)
    return im.transform(SIZE, Image.Transform.AFFINE, (1 / zoom, 0, left, 0, 1 / zoom, top), RESAMPLE)


def tracked(d, xy, string, font, ink, spacing=2, stroke=0):
    x, y = xy
    for letter in string:
        d.text((int(x), y), letter, fill=ink, font=FONT[font], anchor="lt",
               stroke_width=stroke, stroke_fill=ink)
        x += FONT[font].getlength(letter) + spacing


def mask_polygon(points):
    large = Image.new("L", (W * 3, H * 3), 0)
    ImageDraw.Draw(large).polygon([(round(x * 3), round(y * 3)) for x, y in points], fill=255)
    return large.resize(SIZE, Image.Resampling.LANCZOS)


BANK_PIXELS = [geo(x, y) for x, y in BANK]
FORT_PIXELS = [geo(x, y) for x, y in FORT]
RIVER = mask_polygon(BANK_PIXELS + [(W + 80, H + 100), (-90, H + 100)])
YY, XX = np.ogrid[:H, :W]
GRAIN = np.random.default_rng(122).normal(0, 0.8, (H, W)).astype("float32")
VIGNETTE = 1.0 - 0.10 * (((XX - 690) / 830) ** 2 + ((YY - 320) / 630) ** 2)
RIVER_PIXELS = np.asarray(RIVER, dtype="float32") / 255
BANK_Y = np.interp(np.arange(W), [p[0] for p in BANK_PIXELS], [p[1] for p in BANK_PIXELS])
SOFT_BANK = np.convolve(np.pad(BANK_Y, 33, mode="edge"), np.ones(67) / 67, mode="valid")
WATER_BASE = np.array(TEAL, dtype="float32")
PAPER_BASE = np.array(PAPER, dtype="float32")


def load_land():
    src = Image.open(ASSETS / "EIC-A02_calcutta_plan_1756_pd.png").convert("RGB")
    scaler = src.width / 1500
    sx = scaler / SCALE
    gray = src.convert("L").transform(SIZE, Image.Transform.AFFINE,
                                     (sx, 0, VIEW_X * scaler, 0, sx, VIEW_Y * scaler), RESAMPLE,
                                     fillcolor=245)
    gray = ImageEnhance.Contrast(gray).enhance(1.20)
    pigment = (255 - np.asarray(gray, dtype="float32")) / 255
    # Reduce ink behind the only two location labels.
    panel = 0.78 - 0.23 * np.exp(-((XX - 195) / 230) ** 2 - ((YY - 120) / 130) ** 2)
    land = PAPER_BASE[None, None, :] - pigment[:, :, None] * (110 * panel[:, :, None])
    water = (WATER_BASE[None, None, :] + ((H - YY[:, :, None]) * 0.038)
             + (9 * np.exp(-((XX[:, :, None] - 450) / 530) ** 2)))
    shore = np.exp(-np.maximum(0, YY - BANK_Y[None, :]) / 15) * RIVER_PIXELS
    water = water + shore[:, :, None] * 14
    base = land * (1 - RIVER_PIXELS[:, :, None]) + water * RIVER_PIXELS[:, :, None]
    base = base * VIGNETTE[:, :, None] + GRAIN[:, :, None]
    return Image.fromarray(base.clip(0, 255).astype("uint8"))


def load_print():
    raw = Image.open(EPISODE / "OPENING-RIVER-v3-2026-12-06.jpg").convert("RGB")
    raw = raw.resize(SIZE, Image.Resampling.LANCZOS)
    pixels = np.asarray(ImageEnhance.Contrast(raw).enhance(1.07), dtype="float32")
    waterTint = np.maximum(0, YY - 445)[:, :, None] / 580
    pixels = pixels * (1 - waterTint) + WATER_BASE[None, None, :] * waterTint
    pixels = pixels * (VIGNETTE[:, :, None] + 0.030)
    raw = Image.fromarray(pixels.clip(0, 255).astype("uint8"))

    # Move two selected paper cutouts from A01 and patch their former positions
    # with nearby water texture. No marks on their boats or people are redrawn.
    boats = []
    for box, outline, dx, shift in [
        ((632, 495, 689, 568), [(636, 559), (649, 527), (660, 500), (675, 498),
                              (679, 515), (677, 545), (672, 552), (676, 562), (651, 567)],
         -68, -18),
        ((518, 625, 647, 665), [(526, 655), (539, 642), (552, 633), (565, 637), (580, 634),
                               (604, 632), (618, 630), (637, 631), (640, 647), (631, 655),
                               (609, 661), (556, 661)], -110, 29),
    ]:
        x0, y0, x1, y1 = box
        local = [(x - x0, y - y0) for x, y in outline]
        patch = raw.crop(box)
        matte = Image.new("L", patch.size, 0)
        ImageDraw.Draw(matte).polygon(local, fill=255)
        matte = matte.filter(ImageFilter.GaussianBlur(0.8))
        fill = raw.crop((x0 + dx, y0, x1 + dx, y1))
        patch_mask = Image.new("L", fill.size, 0)
        ImageDraw.Draw(patch_mask).polygon(local, fill=255)
        patch_mask = patch_mask.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(2))
        raw.paste(fill, (x0, y0), patch_mask)
        boats.append((patch, matte, x0, y0, shift))
    return raw, boats


LAND = load_land()
PRINT, BOATS = load_print()


def print_frame(t):
    board = PRINT.copy()
    for patch, matte, x0, y0, shift in BOATS:
        travel = min(t / 8.8, 1.23) * shift
        bob = 0.8 * math.sin(1.6 * t + x0)
        board.paste(patch, (int(x0 + travel), int(y0 + bob)), matte)
    zoom = 1.015 + 0.105 * smooth(0, 8.5, t)
    board = camera(board, zoom, (640 - 25 * smooth(0, 7, t), 361 + 15 * smooth(0, 6, t)))
    ann = Image.new("RGBA", SIZE, (0, 0, 0, 0))
    a = smooth(1.15, 2, t) * (1 - smooth(5.00, 6.2, t))
    if a:
        d = ImageDraw.Draw(ann)
        d.line((62, 68, 92, 68), fill=rgba(INK, a * 195), width=2)
        tracked(d, (107, 58), "CALCUTTA RIVERFRONT / 1754 PRINT", 20, rgba(INK, a * 224), 1.5)
    return Image.alpha_composite(board.convert("RGBA"), ann).convert("RGB")


def transform_coords(p, zoom, center):
    return ((p[0] - center[0]) * zoom + W / 2, (p[1] - center[1]) * zoom + H / 2)


def map_frame(t):
    board = LAND.copy()
    currents = Image.new("RGBA", SIZE, (0, 0, 0, 0))
    d = ImageDraw.Draw(currents)
    # Fine stroke groups read as engraved water marks with soft flowing light.
    for row, offset in enumerate((16, 24, 35, 48, 63, 83, 105, 134, 166, 209, 260, 313)):
        for i in range(-1, 22):
            x0 = ((i * 76 + row * 31 + 13 * math.sin(i * 2.4 + row) + t * (6.7 + row * 0.31)) % (W + 72)) - 36
            pts = []
            for k in range(5 + (i * 7 + row) % 5):
                x = x0 + 5 * k
                idx = min(W - 1, max(0, round(x)))
                near = 0.82 if row > 3 else 0.97
                y = SOFT_BANK[idx] * near + 355 * (1 - near) + offset + math.sin(t * .50 + x * .012 + row * .73) * 3.0
                if y > BANK_Y[idx] + 5:
                    pts.append((x, y))
            if len(pts) > 1:
                a = 20 + math.sin(t * 1.2 + row + i * 1.9) * 10 + max(0, 8 - row)
                d.line(pts, fill=rgba((237, 242, 206), a), width=1 if row > 4 else 2)
    board = Image.alpha_composite(board.convert("RGBA"), currents).convert("RGB")

    entering = 1 - smooth(7.6, 12.2, t)
    losing = smooth(17.8, 20.7, t) * (1 - smooth(21.4, 26.1, t))
    departing = smooth(24.2, 29.9, t)
    z = 1.012 + entering * 0.18 + losing * 0.155 + departing * 0.036
    c = (641 + entering * 51 + losing * 28 - departing * 10,
         361 + entering * 28 - losing * 21 + departing * 15)
    board = camera(board, z, c)

    if losing:
        # Brief loss of warmth at the story turn. The line remains legible so
        # the viewer has the same fort in mind when the next sentence begins.
        focus = transform_coords(geo(921, 523), z, c)
        falloff = 1 - np.exp(-((XX - focus[0]) / 540) ** 2 - ((YY - focus[1]) / 300) ** 2)
        shade = Image.fromarray((falloff * losing * 43).astype("uint8"))
        board = Image.composite(Image.new("RGB", SIZE, (25, 50, 49)), board, shade)

    annotations = Image.new("RGBA", SIZE, (0, 0, 0, 0))
    d = ImageDraw.Draw(annotations)
    city = smooth(9.65, 11.0, t)
    if city:
        tracked(d, (65, 48), "FROM THE 1756 PLAN", 24, rgba(INK, city * 255), 2.15)
        d.text((60, 83), "Calcutta", fill=rgba(INK, city * 255), font=FONT[65], anchor="lt",
               stroke_width=1, stroke_fill=rgba(INK, city * 255))
        d.line((65, 158, 106, 158), fill=rgba(OCHRE, city * 255), width=2)
        tracked(d, (122, 149), "EAST AT TOP", 22, rgba(INK, city * 230), 2.2)

    fort_in = smooth(9.1, 10.55, t)
    p = [transform_coords(q, z, c) for q in FORT_PIXELS]
    if fort_in:
        d.polygon(p, fill=rgba((237, 170, 78), (106 - 103 * losing) * fort_in))
        d.line(p + [p[0]], fill=rgba(OCHRE, (250 - 55 * losing) * fort_in), width=3, joint="curve")
    name_in = smooth(10.2, 11.55, t)
    if name_in:
        bx, by = transform_coords(geo(965, 498), z, c)
        # Static screen-space typography tracks the traced corner via its leader.
        sx, sy = round(bx + 39), round(by - 64)
        leader = [(bx, by), (bx + 21, by - 51), (sx - 10, by - 51)]
        d.line(leader, fill=rgba(INK, name_in * 220), width=2)
        d.ellipse((bx - 3, by - 3, bx + 3, by + 3), fill=rgba(INK, name_in * 250))
        d.rounded_rectangle((sx - 6, sy - 6, sx + 256, sy + 35), radius=3,
                            fill=rgba(PAPER, name_in * 229))
        d.text((sx, sy), "Old Fort William", font=FONT[32], fill=rgba(INK, name_in * 255),
               anchor="lt", stroke_width=1, stroke_fill=rgba(INK, name_in * 255))

    result = Image.alpha_composite(board.convert("RGBA"), annotations)
    return result.convert("RGB")


def frame(t):
    if t <= 6.70:
        return print_frame(t)
    if t >= 10.45:
        return map_frame(t)
    a = smooth(6.70, 10.45, t)
    # The advancing blend starts in the water. The slightly curved leading
    # edge is a dissolve between two perspectives, never a geographic border.
    curve = 12 * np.sin(XX / 160 + a * 3.0) + 21 * np.sin(XX / 340 - .3)
    line = H + 220 - a * (H + 440) + curve
    mix = np.clip((YY - line) / 182 + 0.5, 0, 1)
    mix = mix * mix * (3 - 2 * mix)
    return Image.composite(map_frame(t), print_frame(t), Image.fromarray((mix * 255).astype("uint8")))


def render(preview):
    prepare_paths()
    if preview:
        for n, t in enumerate((0.1, 3.3, 6.4, 8.45, 10.4, 12.5, 19.9, 28.9)):
            with (WORK / f"key-02-{n}.jpg").open("xb") as out:
                frame(t).save(out, format="JPEG", quality=90)
        return
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    cmd = [
        str(FFMPEG), "-hide_banner", "-loglevel", "error", "-n",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}",
        "-framerate", str(FPS), "-i", "pipe:0", "-i", str(TRACK),
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264",
        "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
        "-threads", "4", "-c:a", "copy", "-movflags", "+faststart", str(OUTPUT),
    ]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE, cwd=ROOT) as ff:
        for ix in range(30 * FPS):
            ff.stdin.write(frame(ix / FPS).tobytes())
            if ix % 120 == 0:
                print(f"Rendered {ix // FPS}s", flush=True)
        ff.stdin.close()
        if ff.wait():
            raise RuntimeError("ffmpeg render failed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    render(parser.parse_args().preview)

