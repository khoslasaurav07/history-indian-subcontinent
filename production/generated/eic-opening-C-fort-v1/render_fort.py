import argparse
import math
from pathlib import Path
import random
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[3]
WORK = Path(__file__).resolve().parent
EPISODE = ROOT / 'episodes/east-india-company'
FFMPEG = ROOT / 'production/generated/validation/qa_dir05c_slice_v3_20261129_v1/ffmpeg-portable.exe'
MAP = ROOT / 'production/generated/assets/eic_shortlist_20261127/EIC-A02_calcutta_plan_1756_pd.png'
REFERENCE = EPISODE / 'OPENING-RIVER-NARRATED-30S-v6-2026-12-06.mp4'
DESTINATION = EPISODE / 'OPENING-C-FORT-v1.mp4'
W, H = 1280, 720
FPS = 24
S = 3

# Coordinates use the half-size east-up source plate. The tracing begins on
# the river-facing wall. The original engraved 'a' is at (1028, 597).
FORT = [(984, 622.5), (1080, 634.5), (1080, 642), (1096, 644),
        (1093, 629), (1090, 573), (1098, 571.5), (1098, 554),
        (1081, 559.5), (1081, 565), (1067, 566), (1067, 562.5),
        (1045, 563.5), (1045, 566.5), (985, 569.5), (985, 562.5),
        (967.5, 557.5), (968, 575), (978.5, 578.5), (978, 618),
        (970, 621), (969.5, 635), (984, 631), (984, 622.5)]
HOUSE = [(1036, 582), (1043.5, 582), (1043.5, 593), (1065.5, 593),
         (1065.5, 582), (1072.5, 582), (1073, 609.5), (1066, 609.5),
         (1066, 604), (1044.5, 604), (1044.5, 609.5), (1036.5, 609.5)]
SHORE = [(0, 845), (150, 771), (272, 727), (386, 699), (520, 672),
         (633, 647), (690, 636), (771, 624), (774, 643), (789, 647),
         (938, 646), (964, 642), (968, 646), (975, 647), (979, 640),
         (1015, 643), (1018, 646), (1042, 648), (1056, 649), (1056, 662),
         (1061, 662), (1062, 650), (1094, 650), (1098, 657), (1107, 658),
         (1115, 655), (1200, 677), (1238, 684), (1250, 702), (1316, 729),
         (1342, 733), (1425, 774), (1565, 801), (1621, 798), (1696, 818)]
PAPER = (244, 224, 179)
INK = (41, 39, 31)


def tone(value, start, end):
    u = min(1.0, max(0.0, (value - start) / (end - start)))
    return u * u * (3 - 2 * u)


def world(points):
    return [(round(x * S), round(y * S)) for x, y in points]


def offset(points, x=0, y=0):
    return [(px + x, py + y) for px, py in points]


def build_graphic():
    width, height = 1696 * S, 885 * S
    rng = np.random.default_rng(20261206)
    # Cached paper texture, with grain at three widely separated scales.
    cloud = Image.fromarray(rng.integers(0, 255, (18, 32), dtype=np.uint8))
    cloud = np.asarray(cloud.resize((width, height), Image.Resampling.BICUBIC), dtype=np.float32)
    grain = rng.normal(0, 2.8, (height, width)).astype(np.float32) + (cloud - 128) * 0.085
    del cloud
    rays = np.linspace(2, -6, height, dtype=np.float32)[:, None]
    field = Image.fromarray(np.clip(grain[:, :, None] + rays[:, :, None] + [35, 79, 76], 0, 255).astype(np.uint8))
    sand = Image.fromarray(np.clip(grain[:, :, None] + [174, 146, 104], 0, 255).astype(np.uint8))
    mask = Image.new('L', field.size)
    md = ImageDraw.Draw(mask)
    md.polygon(world([(0, 0), (1696, 0)] + list(reversed(SHORE))), fill=255)
    field.paste(sand, mask=mask)
    d = ImageDraw.Draw(field, 'RGBA')
    r = random.Random(20261206)
    for y in range(467, 884, 2):
        for x in range(550, 1480, 14):
            if y > np.interp(x, [p[0] for p in SHORE], [p[1] for p in SHORE]) + 3:
                x0 = x + r.uniform(-6, 5)
                y0 = y + r.uniform(-0.7, 0.7)
                width = r.uniform(1.3, 16)
                points = [(x0, y0), (x0 + width * .6, y0 + r.uniform(-1.0, .45)), (x0 + width, y0 - .4)]
                tint = (116, 160, 141, r.randint(12, 37)) if r.random() < .75 else (13, 47, 48, r.randint(15, 40))
                d.line(world(points), fill=tint, width=r.choice([1, 1, 2]))
    for dz, width, color in [(9, 8, (177, 191, 138, 24)), (6, 4, (185, 197, 151, 48)),
                             (3.5, 5, (25, 54, 49, 133)), (2, 3, (179, 184, 129, 102)),
                             (0, 3, (94, 76, 48, 255))]:
        d.line(world(offset(SHORE, y=dz)), fill=color, width=width, joint='curve')

    # Soft dry brush on land without creating specific street or building claims.
    for _ in range(26000):
        x, y = r.uniform(520, 1480), r.uniform(420, 820)
        if y < np.interp(x, [p[0] for p in SHORE], [p[1] for p in SHORE]) - 3:
            length = r.uniform(.35, 2.7)
            color = r.choice([(75, 57, 35, 25), (225, 205, 158, 60), (99, 81, 44, 37)])
            d.line(world([(x, y), (x + length, y + length * .25)]), fill=color, width=1)

    d.polygon(world(offset(FORT, 2.6, 4.7)), fill=(58, 51, 35, 118))
    d.polygon(world(FORT), fill=(197, 168, 117, 230))
    for boundary in (FORT[:5], FORT[5:]):
        d.line(world(offset(boundary, 0.8, 1.4)), width=15, fill=(72, 57, 41, 198), joint='curve')
        d.line(world(boundary), width=11, fill=(163, 126, 81, 255), joint='curve')
        d.line(world(boundary), width=5, fill=(223, 190, 130, 255), joint='curve')
    for n, (a, b) in enumerate(zip(FORT, FORT[1:])):
        if n == 4:
            continue  # The source has a gap next to the separate warehouse (key b).
        dist = math.dist(a, b)
        for j in range(1, round(dist / 2.8)):
            q = j * 2.8 / dist
            x = a[0] + q * (b[0] - a[0])
            y = a[1] + q * (b[1] - a[1])
            nx = (b[1] - a[1]) / dist
            ny = (a[0] - b[0]) / dist
            d.line(world([(x - nx, y - ny), (x + nx, y + ny)]), fill=(70, 52, 34, 155), width=1)
    d.polygon(world(offset(HOUSE, 1.4, 2.8)), fill=(71, 57, 38, 126))
    d.polygon(world(HOUSE), fill=(145, 107, 66, 255))
    d.line(world(HOUSE + [HOUSE[0]]), width=3, fill=(232, 196, 128, 220), joint='curve')

    # Water-adjacent small marks are graphic atmosphere only.
    for _ in range(3000):
        x = r.uniform(883, 1130)
        y = r.uniform(622, 669)
        bank_y = np.interp(x, [p[0] for p in SHORE], [p[1] for p in SHORE])
        if bank_y - 2 < y < bank_y + 2:
            d.point((round(x * S), round(y * S)), fill=(228, 217, 154, r.randint(72, 168)))
    return field


def camera(t):
    # Graceful widening on the first question and the dated transition.
    open_out = tone(t, 1.5, 9.0)
    map_out = tone(t, 18.05, 28.8)
    drift = tone(t, 9.0, 17.8)
    x = 1031 + 1 * open_out - 9 * drift - 81 * map_out
    y = 649 - 38 * open_out - 16 * drift - 87 * map_out
    scale = 10.4 * (3.4 / 10.4) ** open_out * (3.05 / 3.4) ** drift * (1.18 / 3.05) ** map_out
    return x, y, scale


def plate_crop(plate, x, y, scale, density):
    s = density / scale
    return plate.transform((W, H), Image.Transform.AFFINE,
                           (s, 0, density * x - W * s / 2, 0, s, density * y - H * s / 2),
                           Image.Resampling.BICUBIC, fillcolor=(227, 213, 180))


def path_fraction(points, fraction):
    lengths = [math.dist(a, b) for a, b in zip(points, points[1:])]
    left = sum(lengths) * fraction
    result = [points[0]]
    for a, b, segment in zip(points, points[1:], lengths):
        if left <= segment:
            ratio = left / segment
            result.append(tuple(x + (y - x) * ratio for x, y in zip(a, b)))
            return result
        result.append(b)
        left -= segment
    return result


def sail(draw, t, point, x0, y0, length, side, opacity):
    if opacity <= .001:
        return
    x = x0 + t * 2.7 * side
    y = y0 + .28 * math.sin(t * 1.3 + y0)

    def p(dx, dy):
        return point(x + dx * side * length, y + dy * length)

    def ink(rgb, a):
        return (*rgb, int(a * opacity))

    wakes = [(3.1, .30, 38), (2.15, .17, 71), (1.25, .11, 114)]
    for extent, spread, alpha in wakes:
        for direction in [-1, 1]:
            draw.line([p(-.45, .04), p(-extent * .68, (spread * .55) * direction),
                       p(-extent, spread * direction)], fill=ink((168, 189, 161), alpha), width=2)
    draw.polygon([p(-.50, 0), p(-.28, -.14), p(.29, -.14), p(.55, .01),
                  p(.27, .14), p(-.33, .14)], fill=ink((32, 38, 32), 240))
    draw.line([p(-.35, .08), p(.30, .08)], fill=ink((99, 73, 48), 220), width=2)
    draw.polygon([p(-.19, -.18), p(.09, -.12), p(.16, .09), p(-.19, .14),
                  p(-.255, -.015)], fill=ink((227, 206, 162), 233))
    draw.line([p(-.14, -.15), p(-.135, .11)], fill=ink((166, 142, 103), 226), width=2)


def label(draw, pos, value, size, color, opacity, *, anchor=None):
    draw.text(pos, value, font=ImageFont.load_default(size=size), fill=(*color, round(255 * opacity)), anchor=anchor)


def frame(t, graphic, original):
    x, y, z = camera(t)
    point = lambda px, py: ((px - x) * z + W / 2, (py - y) * z + H / 2)
    result = plate_crop(graphic, x, y, z, S)
    trace = tone(t, 5.5, 10.25)
    arrival = tone(t, 17.65, 20.15)
    d = ImageDraw.Draw(result, 'RGBA')
    sail(d, t, point, 994, 668, 13.4, 1, 1 - tone(t, 13.3, 17.1))
    sail(d, t, point, 1077, 684, 10.8, -1, .9 * (1 - tone(t, 13.3, 17.1)))
    sail(d, t, point, 1005, 730, 9.8, 1, .7 * (1 - tone(t, 13.3, 17.1)))
    for i in range(18):
        speed = .42 + (i % 3) * .13
        wx = 923 + 13.6 * i + 1.4 * math.sin(t * .75 + i)
        wy = 667 + (i * 19 % 64) + 2 * math.sin(t * speed + i * 1.33)
        alpha = (1 - arrival) * (14 + 17 * (1 + math.sin(t * .85 + i)) / 2)
        d.line([point(wx - 4.1, wy + .12), point(wx, wy), point(wx + 3.8, wy + .1)],
               fill=(184, 205, 177, round(alpha)), width=1)
    if arrival > 0:
        result = Image.blend(result, plate_crop(original, x, y, z, 2), arrival)
        d = ImageDraw.Draw(result, 'RGBA')
    if trace > 0:
        path = [point(px, py) for px, py in path_fraction(FORT, trace)]
        warm = (225, 162, 83)
        cooled = (150, 64, 40)
        line = tuple(round(ca + (cb - ca) * arrival) for ca, cb in zip(warm, cooled))
        intensity = 1 - .43 * tone(t, 22.0, 28.3)
        for boundary in (path[:5], path[5:]):
            if len(boundary) > 1:
                d.line(boundary, fill=(*line, round(232 * intensity)), width=round(2.8 + 1.1 * (1 - arrival)), joint='curve')
    title_in = tone(t, 19.05, 20.55)
    if title_in:
        # Keep the editorial title in river space clear of the printed shoreline.
        title_x = 64
        title_y = 598
        d.line((title_x, title_y - 13, title_x + 46, title_y - 13), fill=(150, 64, 40, round(255 * title_in)), width=3)
        label(d, (title_x, title_y), 'Calcutta, 1756', 40, INK, title_in)
        tx, ty = 69, 660
        d.line((tx, ty - 13, tx, ty + 2), fill=(*INK, round(255 * title_in)), width=2)
        d.line([(tx - 4, ty - 9), (tx, ty - 14), (tx + 4, ty - 9)], fill=(*INK, round(255 * title_in)), width=2)
        label(d, (tx + 13, ty + 4), 'East at top', 19, INK, title_in, anchor='lb')
    fort_in = tone(t, 8.0, 9.1) * (1 - tone(t, 25.1, 26.4))
    if fort_in:
        px, py = point(1027, 651)
        col = tuple(round(ca + (cb - ca) * arrival) for ca, cb in zip(PAPER, INK))
        d.line((px, py + 4, px, py + 41), fill=(*col, round(220 * fort_in)), width=2)
        label(d, (px, py + 50), 'Fort William', 31, col, fort_in, anchor='mt')
    return result


def within_project(path):
    resolved = path.resolve()
    if not resolved.is_relative_to(ROOT):
        raise RuntimeError(f'Path escapes the project: {path}')
    return resolved


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--preview', action='store_true')
    args = parser.parse_args()
    for path in (WORK, FFMPEG, MAP, REFERENCE, DESTINATION):
        within_project(path)
    graphic = build_graphic()
    original = Image.open(MAP).convert('RGB')
    if args.preview:
        times = [0, 3, 6, 9.5, 14, 18.25, 20.75, 23.5, 26, 29.5]
        sheet = Image.new('RGB', (1280, 900), (32, 33, 30))
        for i, t in enumerate(times):
            thumb = frame(t, graphic, original).resize((320, 180), Image.Resampling.LANCZOS)
            col, row = i % 4, i // 4
            sheet.paste(thumb, (col * 320, row * 210))
            label(ImageDraw.Draw(sheet, 'RGBA'), (col * 320 + 8, row * 210 + 184), f'{t:0.2f}s', 18, PAPER, 1)
        with within_project(WORK / 'picture-timing-preview-v2.png').open('xb') as out:
            sheet.crop((0, 0, 1280, 630)).save(out, format='PNG')
        return
    cmd = [str(FFMPEG), '-nostdin', '-n', '-hide_banner', '-loglevel', 'warning',
           '-f', 'rawvideo', '-pixel_format', 'rgb24', '-video_size', f'{W}x{H}', '-framerate', str(FPS), '-i', '-',
           '-i', str(REFERENCE), '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'libx264', '-preset', 'fast',
           '-crf', '17', '-pix_fmt', 'yuv420p', '-threads', '4', '-c:a', 'copy', '-movflags', '+faststart', str(DESTINATION)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
        for f in range(30 * FPS):
            process.stdin.write(frame(f / FPS, graphic, original).tobytes())
        process.stdin.close()
        if process.wait() != 0:
            raise RuntimeError('FFmpeg could not deliver the candidate.')


if __name__ == '__main__':
    main()
