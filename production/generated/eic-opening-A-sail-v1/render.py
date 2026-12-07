"""A 30-second, hand-drawn 2D treatment of the Calcutta river opening."""

import argparse
import math
from pathlib import Path
import random
import subprocess

import numpy as np
from PIL import Image, ImageDraw


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
W, H, FPS = 1280, 720, 24
EPISODE = ROOT / "episodes/east-india-company"
GUIDE = EPISODE / "OPENING-RIVER-NARRATED-30S-v6-2026-12-06.mp4"
OUTPUT = EPISODE / "OPENING-A-SAIL-v1.mp4"
FFMPEG = ROOT / "production/generated/validation/qa_dir05c_slice_v3_20261129_v1/ffmpeg-portable.exe"
RESAMPLE = Image.Resampling.BICUBIC


def clamp(x):
    return min(1, max(0, x))


def ease(a, b, t):
    v = clamp((t - a) / (b - a))
    return v * v * (3 - 2 * v)


def mix(a, b, t):
    return a + (b - a) * t


def curve(start, *sections):
    result = [start]
    for x1, y1, x2, y2, x3, y3 in sections:
        x0, y0 = result[-1]
        for i in range(1, 21):
            u = i / 20
            s = 1 - u
            result.append((
                s**3*x0 + 3*s*s*u*x1 + 3*s*u*u*x2 + u**3*x3,
                s**3*y0 + 3*s*s*u*y1 + 3*s*u*u*y2 + u**3*y3,
            ))
    return result


def paste(canvas, art, position):
    canvas.paste(art, (int(position[0]), int(position[1])), art)


def landscape():
    """Separate painted sky, river, skyline and masonry plates."""
    gx, gy = np.meshgrid(np.arange(1600), np.arange(780))
    lit = np.exp(-((gx - 1150) / 680) ** 2 - ((gy - 245) / 270) ** 2)
    depth = np.minimum(1, np.maximum(0, (gy - 386) / 400))
    sky = np.minimum(1, gy / 403)
    sun_center = np.sqrt(((gx - 1130) / 1.0)**2 + (gy - 219)**2)
    sun = np.clip((53 - sun_center) / 1.7, 0, 1) * 0.55
    rgb = [
        np.where(gy < 386, 154 + 68*sky + 28*lit + 26*sun, 84 - 55*depth + 45*lit),
        np.where(gy < 386, 161 + 31*sky + 16*lit + 17*sun, 122 - 54*depth + 22*lit),
        np.where(gy < 386, 142 + 13*sky - 12*lit - 14*sun, 113 - 38*depth),
    ]
    backdrop = Image.fromarray(np.clip(np.stack(rgb, -1), 0, 255).astype("uint8"))
    d = ImageDraw.Draw(backdrop, "RGBA")
    rng = random.Random(80)
    for i in range(170):
        x = rng.randrange(1600)
        y = rng.randrange(34, 307)
        w = rng.randrange(35, 340)
        points = curve((x, y), (x+w*.27, y-6, x+w*.72, y-2, x+w, y-5))
        d.line(points, (249, 224, 174, rng.randrange(8, 38)), width=rng.randrange(1, 5))

    bank = Image.new("RGBA", (1600, 510))
    d = ImageDraw.Draw(bank, "RGBA")
    d.polygon(curve((0, 352), (220, 288, 319, 355, 470, 323),
                    (850, 300, 1124, 366, 1315, 321), (1432, 277, 1534, 332, 1600, 310))
              + [(1600, 403), (0, 403)], "#828a70")
    for i in range(250):
        x = rng.randrange(1600)
        y = 347 + int(10 * math.cos(x / 77)) + rng.randrange(-7, 19)
        r = rng.randrange(2, 14)
        d.ellipse((x, y-r, x+r*3, y+r), fill=rng.choice(("#88866a", "#777e65", "#909275", "#9a9876")))
    d.polygon(curve((0, 374), (344, 352, 484, 390, 712, 376),
                    (1046, 355, 1224, 388, 1600, 368)) + [(1600, 397), (0, 399)], "#877f60")
    for x, y, wi, he in [(80, 372, 44, 34), (174, 375, 46, 31), (280, 369, 34, 41),
                          (356, 377, 51, 36), (420, 380, 34, 44), (1300, 381, 55, 29),
                          (1384, 379, 60, 65), (1474, 380, 34, 42)]:
        d.rectangle((x, y-he, x+wi, y), fill="#b19c73")
        d.polygon([(x-5, y-he), (x+wi*0.35, y-he-8), (x+wi+6, y-he-3), (x+wi, y-he+4)], "#886b53")
        for j in range(3):
            d.rectangle((x+6+j*wi/4, y-he+12, x+10+j*wi/4, y-he+22), fill="#75634e")
    d.rectangle((244, 294, 260, 372), fill="#a59570")
    d.rectangle((248, 300, 256, 312), fill="#6f6b55")
    d.polygon([(241, 296), (244, 285), (252, 276), (261, 285), (263, 296)], "#7d7359")
    d.line([(252, 276), (252, 268)], "#7d7359", 2)

    fort = Image.new("RGBA", (750, 450))
    d = ImageDraw.Draw(fort)
    # A01's long sea wall, splayed ends, lateral wings and higher central pavilion.
    d.polygon([(75, 310), (15, 329), (41, 384), (686, 384), (748, 336),
               (686, 316)], "#817150")
    d.polygon([(65, 304), (683, 305), (681, 365), (58, 365)], "#ad8d64")
    d.polygon([(22, 331), (65, 309), (58, 363), (29, 382), (10, 369)], "#8d7457")
    d.polygon([(681, 307), (729, 327), (745, 363), (710, 385), (675, 366)], "#9a7757")
    d.polygon([(67, 305), (684, 305), (727, 327), (702, 330), (676, 316), (65, 316),
               (24, 338), (10, 332)], "#e1bb83")
    d.polygon([(104, 302), (104, 222), (143, 227), (143, 303)], "#b69b70")
    for x, y, width, height, color in [(141, 232, 203, 71, "#d6ad77"),
            (334, 227, 71, 77, "#b59166"), (398, 200, 76, 104, "#d8b17a"),
            (473, 227, 191, 76, "#c9a16e")]:
        d.rectangle((x, y, x+width, y+height), fill=color)
        d.line([(x-4, y+1), (x+width+3, y+1)], "#816b54", 3)
        d.line([(x-4, y-6), (x+width+3, y-6)], "#e9ca91", 5)
        d.line([(x, y+height-8), (x+width, y+height-8)], "#edc895", 3)
        for k in range(int(width/21)):
            window = x+8+k*21
            d.rectangle((window-3, y+14, window+11, y+height-17), fill="#ae8c62")
            d.polygon([(window-3, y+14), (window+4, y+8), (window+11, y+14)], "#f0ce92")
            d.rectangle((window, y+20, window+8, y+height-19), fill="#5d665b")
            d.line([(window+1, y+21), (window+1, y+height-21)], "#8c8970", 1)
    d.rectangle((414, 193, 459, 201), fill="#b08d63")
    d.polygon([(396, 194), (396, 187), (467, 184), (475, 193)], "#857459")
    d.rectangle((428, 230, 453, 292), fill="#e8c488")
    d.ellipse((431, 239, 450, 271), fill="#706b56")
    d.rectangle((431, 255, 450, 289), fill="#706b56")
    d.arc((423, 320, 456, 352), 175, 365, fill="#dabb81", width=4)
    d.ellipse((426, 326, 453, 359), fill="#574b3d")
    d.rectangle((426, 340, 453, 367), fill="#574b3d")
    for i in range(1900):
        x = rng.randrange(67, 678)
        y = rng.randrange(319, 366)
        if not (421 < x < 459):
            d.line((x, y, x+rng.randrange(1, 8), y), rng.choice(("#af8e66", "#b69469", "#a68662")))
    d.polygon([(18, 386), (198, 386), (203, 381), (399, 382), (414, 372),
               (486, 372), (487, 381), (681, 381), (713, 385), (716, 400), (25, 400)], "#715f4a")
    d.line([(21, 386), (391, 386), (411, 377), (487, 377), (489, 386), (709, 387)], "#d5ac76", 3)
    for x in range(42, 700, 24):
        d.rectangle((x, 378, x+13, 387), fill="#a88b62")
    # Landing suggested by the jetty beside the gate in the engraving.
    d.polygon([(478, 388), (500, 388), (554, 410), (528, 413)], "#ac865c")
    d.line([(477, 387), (528, 409), (555, 408)], "#e3b982", 3)
    for x, y in [(495, 396), (507, 401), (521, 406), (531, 410), (547, 409)]:
        d.line((x, y, x, y+10), "#64533f", 3)
    return backdrop, bank, fort


def make_boat(big):
    art = Image.new("RGBA", (760, 670))
    d = ImageDraw.Draw(art)
    rng = random.Random(1754 if big else 1717)
    if big:
        sail = curve((405, 39), (320, 78, 215, 182, 157, 318),
                     (112, 407, 109, 463, 65, 508),
                     (166, 560, 311, 542, 435, 507), (455, 316, 452, 189, 405, 39))
        d.polygon(sail, "#e5c289")
        for k, (color, dx) in enumerate([("#c39764", 0), ("#d7ac76", 27), ("#edcd95", 60),
                                          ("#f1d6a4", 99), ("#e9c58d", 134)]):
            d.polygon(curve((405, 42), (314+dx*.35, 108, 215+dx, 338, 99+dx*1.7, 519),
                           (133+dx*1.7, 536, 186+dx*1.6, 543, 207+dx*1.55, 539),
                           (243+dx*1.4, 448, 344+dx*.75, 192, 405, 42)), fill=color)
        for i in range(12):
            u = i / 11
            x = mix(112, 428, u)
            y = 517 + 20 * math.sin(math.pi*u) - 8*u
            d.line(curve((405, 42), (340+65*u, 108, 170+250*u, 333, x, y)), "#be996c", 2 if i%3==0 else 1)
        d.line(curve((72, 508), (160, 548, 303, 547, 436, 506)), "#f7dbaa", 4)
        d.polygon(curve((433, 136), (522, 190, 562, 281, 606, 435),
                        (562, 471, 504, 492, 459, 506), (465, 392, 466, 253, 433, 136)), "#bb8759")
        d.polygon(curve((435, 137), (505, 211, 529, 304, 551, 464),
                        (529, 475, 491, 491, 455, 498), (471, 389, 457, 242, 435, 137)), "#d9ac74")
        d.line((403, 37, 446, 548), "#654b3a", 10)
        d.line((405, 41, 448, 547), "#ad8155", 3)
        for anchor in (112, 600, 639):
            d.line((410, 70, anchor, 588), "#765c46", 2)
    else:
        d.line((335, 203, 362, 555), "#5f4d3d", 8)
        d.polygon(curve((332, 215), (246, 254, 232, 383, 175, 457),
                        (240, 485, 312, 487, 351, 460), (359, 373, 349, 270, 332, 215)), "#e5c28d")
        d.polygon(curve((336, 222), (306, 286, 296, 399, 260, 476),
                        (287, 483, 314, 478, 349, 463), (360, 370, 348, 263, 336, 222)), "#c39766")
        d.line((339, 230, 535, 566), "#84694c", 2)
    for x, y, color in [(462, 528, "#bc714d"), (512, 535, "#879c86"), (575, 531, "#dbac70")]:
        d.polygon([(x-15, y+57), (x-12, y+19), (x-1, y+9), (x+11, y+12),
                   (x+20, y+45), (x+14, y+57)], color)
        d.ellipse((x-7, y-10, x+9, y+12), fill="#7b513a")
        d.arc((x-10, y-13, x+9, y+4), 164, 359, fill="#e5c38e", width=4)
    d.polygon(curve((32, 531), (185, 617, 560, 605, 720, 540),
                    (686, 598, 642, 635, 546, 650), (281, 677, 132, 657, 62, 593),
                    (44, 569, 36, 550, 32, 531)), "#44372f")
    for i, color in enumerate(("#a36c49", "#926043", "#76523c", "#71513c", "#624638")):
        d.line(curve((45+i*12, 545+i*14), (181, 619+i*10, 562, 611+i*9, 704-i*10, 552+i*14)),
               color, width=5 if i==0 else 3)
    for i in range(230):
        x = rng.randint(155, 600)
        y = rng.randint(605, 643)
        d.line((x, y, x+rng.randrange(1, 9), y), rng.choice(("#533d31", "#624636", "#49362c")))
    for x in range(174, 630, 40):
        d.ellipse((x, 603, x+3, 607), fill="#c28e61")
    return art


def square_ship():
    art = Image.new("RGBA", (280, 360))
    d = ImageDraw.Draw(art)
    d.polygon(curve((27, 296), (85, 332, 206, 325, 258, 278),
                    (250, 303, 234, 336, 209, 343), (144, 356, 76, 353, 48, 336)), "#634b3e")
    d.line(curve((34, 304), (109, 337, 226, 332, 251, 290)), "#b18457", 5)
    for x, top, wi in [(99, 64, 77), (153, 17, 96), (209, 88, 63)]:
        d.line((x-6, 328, x, top), "#66543e", 4)
        d.line((x, top+10, x-43, 302), "#8a7357", 1)
        d.line((x, top+10, x+46, 291), "#8a7357", 1)
        for j in range(3):
            y = top + 24 + j*65
            dw = wi * (0.76 + j*0.15)
            d.polygon(curve((x-dw*.52, y), (x-dw*.45, y+14, x-dw*.53, y+40, x-dw*.6, y+52),
                            (x-dw*.15, y+36, x+dw*.3, y+48, x+dw*.58, y+51),
                            (x+dw*.64, y+26, x+dw*.55, y+13, x+dw*.46, y+5)), "#d4b988")
            d.line((x-dw*.54, y, x+dw*.48, y+5), "#78634a", 2)
            d.line(curve((x-5, y+1), (x+5, y+20, x+6, y+37, x-2, y+44)), "#af9268", 1)
    return art


SKY, BANK, FORT = landscape()
PASSING, FERRY, MERCHANT = make_boat(True), make_boat(False), square_ship()
RNG = random.Random(111)
WAVES = [(RNG.random(), RNG.random(), RNG.random(), RNG.random()) for _ in range(1050)]
GRAIN_RNG = np.random.default_rng(1717)
COARSE = Image.fromarray(GRAIN_RNG.integers(20, 235, (105, 185), dtype=np.uint8)).resize((W, H), RESAMPLE)
GRAIN = (np.asarray(COARSE, dtype=np.float32) - 127) * .039 + GRAIN_RNG.normal(0, 1.65, (H, W))
GX, GY = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H))
VIGNETTE = (1 - 0.082 * (GX**2 + GY**2))[:, :, None]


def moving_water(d, t, camera):
    for fx, fy, v, tone in WAVES:
        z = fy**1.7
        y = 397 + 400*z + math.sin(t*1.6 + fx*11 + fy*24) * (1+2.1*z)
        x = (fx*1700 + t*(4 + 26*z) - camera*(0.6+z)) % 1700 - 130
        wide = (6 + 58*z) * (.29 + 0.70*v)
        color = (225, 202, 145, int(24+61*tone)) if tone > .28 else (22, 65, 68, 96)
        d.line([(x, y+1), (x+wide*.28, y-.75), (x+wide*.77, y-1.6), (x+wide, y+.3)],
               fill=color, width=max(1, int(3*z)))


def ship(canvas, art, x, water_y, scale, t, phase):
    d = ImageDraw.Draw(canvas, "RGBA")
    for i in range(7):
        ry = water_y + i*(2+scale*3)
        rw = (art.width*.36-i*13)*scale
        dx = 12*math.sin(t*2.3+i*.9+phase)*scale
        d.ellipse((x-rw+dx, ry-1, x+rw+dx, ry+1.2), (24, 49, 48, 66))
        d.line((x+1-rw+dx+i*4, ry+2, x+rw+dx+44*scale, ry+2), (224, 198, 146, 53), 1)
    bob = math.sin(t*2.1+phase)
    sizes = tuple(max(1, round(n*scale)) for n in art.size)
    layer = art.resize(sizes, RESAMPLE)
    if art is PASSING:
        width, height = sizes
        gust = math.sin(t*2.9)*6 + math.sin(t*4.4+1)*2
        lower = round(height*.80)
        mid = round(height*.35)
        layer = layer.transform(sizes, Image.Transform.MESH, [
            ((0, 0, width, mid), (0, 0, -gust, mid, width-gust, mid, width, 0)),
            ((0, mid, width, lower), (-gust, mid, 0, lower, width, lower, width-gust, mid)),
            ((0, lower, width, height), (0, lower, 0, height, width, height, width, lower)),
        ], RESAMPLE)
    layer = layer.rotate(bob*.87, resample=RESAMPLE)
    paste(canvas, layer, (x-layer.width*.5, water_y-layer.height+bob*4*scale))


def painted_river(t, camera, passing=True, closing=False):
    canvas = SKY.crop((int(camera*.14), 0, W+int(camera*.14), H))
    paste(canvas, BANK, (-camera*.4, 0))
    fort_x = (470 if not closing else 542) - camera*.8
    paste(canvas, FORT, (fort_x, 0))
    d = ImageDraw.Draw(canvas, "RGBA")
    moving_water(d, t, camera)
    for i in range(4):
        y = 397 + i*2
        d.line((fort_x+30+i*4, y, fort_x+710-i*15, y), (61, 65, 50, 69-i*11), 1)
    if closing:
        ship(canvas, MERCHANT, 1014 - (t-22)*15, 506, 0.60, t, 1)
        ship(canvas, FERRY, 330 + (t-22)*58, 565, 0.62, t, 4)
    else:
        ship(canvas, MERCHANT, 306 + t*4.4 - camera*.46, 525, .62, t, 5)
        ship(canvas, FERRY, 1110 - t*9 - camera*.67, 483, .31, t, 2)
    if passing:
        ship(canvas, PASSING, 940-106*t, 690, 1.13, t, 0)
    return canvas


def reframe(canvas, factor, cx, cy):
    width, height = W/factor, H/factor
    x = max(0, min(W-width, cx-width/2))
    y = max(0, min(H-height, cy-height/2))
    return canvas.transform((W, H), Image.Transform.EXTENT, (x,y,x+width,y+height), RESAMPLE)


def cargo_art():
    """Illustrative cargo and a ledger used as a visual metaphor for the tax claim."""
    art = Image.new("RGBA", (1500, 800))
    d = ImageDraw.Draw(art)
    rng = random.Random(1717)
    d.polygon([(0, 736), (207, 552), (1500, 495), (1500, 800), (0, 800)], "#4b453a")
    d.polygon([(0, 751), (206, 564), (1500, 505), (1500, 530), (237, 591), (35, 800), (0, 800)], "#ad825a")
    for i in range(24):
        x = i*73
        d.line((x, 800, x+424, 550), "#6a523d", 3)
    for x, y, scale, color in [(1169, 569, .91, "#997552"), (981, 630, 1.09, "#bc905d"),
                                (1261, 691, 1.28, "#ddae6f"), (725, 702, .75, "#8c654a")]:
        w, h = 140*scale, 113*scale
        d.polygon([(x-w, y), (x-w*.9, y-h*.7), (x+w*.28, y-h), (x+w*.8, y-h*.64),
                   (x+w*.86, y), (x+w*.17, y+h*.22)], color)
        d.line((x-w*.87, y-h*.72, x+w*.16, y-h*.51, x+w*.78, y-h*.66), "#ecd099", 4)
        for u in [-.3, .23]:
            d.line((x+w*u, y-h*.9, x+w*(u+.32), y-h*.54, x+w*(u+.33), y+h*.10),
                   "#69523d", max(2, int(scale*6)))
    d.polygon([(171, 689), (576, 630), (713, 745), (230, 800), (158, 749)], "#723f35")
    d.polygon([(174, 677), (572, 619), (703, 728), (263, 783)], "#daca9a")
    d.polygon([(218, 673), (568, 622), (693, 725), (286, 768)], "#c3a675")
    for i in range(8):
        d.line((239+i*6, 683+i*8, 574+i*9, 638+i*9), "#886f51", 2)
        for j in range(13):
            x = 256+i*6+j*24 + rng.randint(-4, 4)
            y = 679+i*8-j*3
            d.line((x, y, x+rng.randrange(2, 14), y-2), "#635044", 1)
    for x, y in [(573, 707), (613, 713), (636, 692)]:
        d.ellipse((x-22, y-9, x+21, y+12), "#957346")
        d.ellipse((x-22, y-12, x+21, y+7), "#e3b972")
        d.ellipse((x-17, y-9, x+16, y+4), outline="#a67c50", width=2)
    return art


CARGO = cargo_art()


def trade_insert(t):
    f = ease(11.65, 17.8, t)
    river = reframe(painted_river(t, 230+40*f, passing=False), 1.10+f*.07, 700, 397)
    paste(river, CARGO, (-151+f*68, -73-f*17))
    return river


def closing_shadow(canvas, t):
    f = ease(18.12, 20.55, t)
    lead = -420 + 2250*f
    # An editorial shadow marks the turn. It depicts no siege action.
    layer = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(layer)
    d.polygon([(-400,-5), (lead+240,-5), (lead-235,725), (-400,725)], (25, 41, 43, 117))
    d.line((lead+240, 0, lead-235,720), (32, 49, 48, 79), 4)
    paste(canvas, layer, (0,0))


def final_grade(art):
    pixels = np.asarray(art, dtype=np.float32)*VIGNETTE
    pixels += GRAIN[:, :, None]
    return Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8))


def frame(t):
    if t < 11.68:
        camera = 25 + 99*ease(2, 11.68, t)
        art = painted_river(t, camera)
        zoom = 1 + .28*ease(5.8, 11.68, t)
        art = reframe(art, zoom, 789, 353)
    elif t < 18.05:
        art = trade_insert(t)
    elif t < 22.26:
        art = painted_river(t, 122, passing=False)
        art = reframe(art, 1.54 + .18*ease(18.1, 22.26, t), 827, 352)
        closing_shadow(art, t)
    else:
        f = ease(22.26, 30, t)
        art = painted_river(t, 328-36*f, passing=False, closing=True)
        art = reframe(art, 1.06 + .11*f, 764, 412)
    return final_grade(art)


def verify_path(path):
    if not path.resolve().is_relative_to(ROOT):
        raise ValueError(f"Path escapes repository: {path}")


def sheet(filename):
    verify_path(filename)
    previews = Image.new("RGB", (960, 540))
    for i, seconds in enumerate((0.3, 2.5, 5.5, 8.4, 12.7, 16.4, 19.4, 21.5, 27.2)):
        previews.paste(frame(seconds).resize((320, 180), RESAMPLE), ((i%3)*320, (i//3)*180))
    with filename.open("xb") as output:
        previews.save(output, format="PNG")


def render():
    for path in (GUIDE, OUTPUT, FFMPEG):
        verify_path(path)
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    argv = [str(FFMPEG), "-n", "-hide_banner", "-loglevel", "warning",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "pipe:",
            "-i", str(GUIDE), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264",
            "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy",
            "-map_metadata", "-1", "-movflags", "+faststart", str(OUTPUT)]
    with subprocess.Popen(argv, stdin=subprocess.PIPE) as encoder:
        for i in range(30*FPS):
            encoder.stdin.write(frame(i/FPS).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg encode failed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sheet", metavar="NAME", help="Save a contact sheet instead of the film")
    args = parser.parse_args()
    if args.sheet:
        sheet(HERE / args.sheet)
    else:
        render()
