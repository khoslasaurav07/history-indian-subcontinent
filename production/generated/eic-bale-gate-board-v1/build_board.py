"""Compose the nine stills and captioned review sheets from the checked-in v2 masters."""

from pathlib import Path
import math
import textwrap

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parents[3]
V2 = ROOT / "production/generated/eic-detailed-opening-v1"
PORTRAIT = ROOT / "production/generated/eic-opening-detailed-v3-pictures/source-farrukhsiyar-portrait.jpg"
OUT = ROOT / "episodes/east-india-company/bale-gate-storyboard-v1"
FRAME = (1280, 720)
RESAMPLE = Image.Resampling.LANCZOS
RNG = np.random.default_rng(1717)

TITLES = (
    "The Hooghly at Calcutta",
    "The wall behind the ships",
    "On the boat",
    "Across the landing",
    "Through the gate",
    "Inside Fort William",
    "The emperor's trade privilege",
    "Back at the counting table",
    "Back to the same wall",
)
VOICE = (
    "From the river at Calcutta, you can see the ships and, just beyond them, the walls of a fort.",
    "What does a trading company need a fort for?",
    "A bale comes off a boat,",
    "crosses the landing,",
    "and passes through the gate.",
    "The merchants worked for the East India Company.",
    "They had permission from the Mughal emperor",
    "to trade on favorable terms.",
    "Whether they could strengthen the walls around their fort was another question.",
)


def checked(path):
    resolved = path.resolve()
    resolved.relative_to(ROOT)
    return resolved


def open_art(path, mode="RGB"):
    with Image.open(checked(path)) as image:
        return image.convert(mode)


def poly_mask(size, points):
    mask = Image.new("L", size)
    ImageDraw.Draw(mask).polygon(points, fill=255)
    return mask


def overlay(base, layer, xy=(0, 0)):
    base.paste(layer, xy, layer.getchannel("A"))


def cutout(source, points, box):
    layer = source.convert("RGBA")
    mask = poly_mask(source.size, points).filter(ImageFilter.GaussianBlur(0.75))
    layer.putalpha(ImageChops.multiply(layer.getchannel("A"), mask))
    return layer.crop(box)


def resize_width(image, width):
    return image.resize((width, round(image.height * width / image.width)), RESAMPLE)


def crop_to_frame(image, box):
    return image.crop(box).resize(FRAME, RESAMPLE)


def patch(source, shape, stitches):
    """Give the cloth its recurring madder patch while retaining its original ink, folds and grain."""
    mask = poly_mask(source.size, shape).filter(ImageFilter.GaussianBlur(1.3))
    color = np.array((145, 52, 42), dtype=float)
    lum = np.asarray(source.convert("L"), dtype=float)
    tinted = color[None, None, :] * (0.52 + lum[..., None] / 280)
    tint = Image.fromarray(np.uint8(np.clip(tinted, 0, 255)))
    copy = source.copy()
    copy.paste(tint, (0, 0), mask)
    d = ImageDraw.Draw(copy)
    for a, b in stitches:
        d.line((a, b), fill=(233, 185, 129, 255), width=3)
    return copy


def source_props(boat, landing):
    marked_boat = patch(
        boat,
        [(1145, 584), (1196, 580), (1206, 628), (1153, 633), (1147, 619)],
        [((1154+i*12, 586), (1157+i*12, 594)) for i in range(4)],
    )
    bale = cutout(
        marked_boat,
        [(1067, 636), (1070, 600), (1082, 585), (1103, 576), (1127, 572),
         (1180, 567), (1213, 567), (1252, 572), (1267, 581), (1275, 593),
         (1280, 627), (1276, 651), (1263, 663), (1235, 674), (1163, 677),
         (1115, 673), (1080, 669), (1070, 661)],
        (1065, 565, 1283, 680),
    )
    porter = cutout(
        landing,
        [(54, 669), (58, 617), (106, 526), (129, 501), (106, 495), (80, 483),
         (72, 445), (100, 389), (137, 334), (169, 289), (226, 224), (278, 210),
         (293, 189), (287, 167), (298, 137), (311, 108), (329, 86), (364, 60),
         (419, 44), (481, 47), (522, 73), (530, 104), (534, 130), (545, 155),
         (534, 190), (530, 220), (551, 257), (593, 271), (620, 303), (626, 351),
         (624, 419), (625, 469), (641, 509), (638, 548), (619, 595), (601, 618),
         (571, 651), (553, 676), (582, 718), (537, 730), (482, 719), (437, 729),
         (400, 736), (370, 728), (356, 715), (346, 684), (239, 674), (158, 681),
         (108, 672)],
        (49, 37, 647, 739),
    )
    clerk = cutout(
        landing,
        [(1030, 672), (1034, 622), (1060, 569), (1100, 523), (1129, 478),
         (1158, 429), (1202, 400), (1269, 377), (1278, 337), (1303, 304),
         (1299, 258), (1309, 216), (1316, 188), (1345, 168), (1390, 141),
         (1430, 132), (1470, 135), (1518, 154), (1550, 182), (1570, 216),
         (1574, 260), (1570, 305), (1562, 354), (1565, 372), (1605, 404),
         (1671, 444), (1671, 718), (1617, 711), (1576, 702), (1435, 704),
         (1398, 699), (1362, 667), (1240, 671), (1224, 678), (1188, 675),
         (1143, 680), (1082, 679)],
        (1029, 129, 1672, 720),
    )
    hand = cutout(
        landing,
        [(519, 601), (494, 625), (461, 641), (425, 655), (405, 666), (379, 683),
         (361, 706), (355, 720), (360, 729), (372, 734), (390, 734), (405, 728),
         (422, 715), (448, 694), (470, 678), (500, 660), (533, 640)],
        (355, 600, 534, 736),
    )
    ledger = cutout(
        landing,
        [(1015, 681), (1064, 672), (1205, 678), (1256, 666), (1315, 666),
         (1411, 675), (1503, 668), (1560, 676), (1595, 717), (1621, 782),
         (1610, 792), (1000, 800), (980, 793), (984, 773)],
        (978, 663, 1623, 802),
    )
    return marked_boat, bale, porter, clerk, hand, ledger


def grain(image, strength=1.45):
    art = np.asarray(image, dtype=np.int16)
    noise = np.round(RNG.normal(0, strength, art.shape[:2])).astype(np.int16)
    return Image.fromarray(np.uint8(np.clip(art + noise[..., None], 0, 255)))


def surface(base, texture, points, color, opacity=.30):
    polygon = poly_mask(base.size, points)
    plane = texture.resize(base.size, RESAMPLE)
    plane = Image.blend(Image.new("RGB", base.size, color), plane, opacity)
    base.paste(plane, (0, 0), polygon)


def tone(image, brightness=1.0, color=1.0):
    return ImageEnhance.Color(ImageEnhance.Brightness(image).enhance(brightness)).enhance(color)


def shade(base, points, value=(44, 31, 23), opacity=90, blur=0):
    mask = poly_mask(base.size, points).point(lambda n: n * opacity // 255)
    if blur:
        mask = mask.filter(ImageFilter.GaussianBlur(blur))
    base.paste(value, (0, 0, *base.size), mask)


def panel_one(river, boat):
    base = crop_to_frame(river, (0, 79, 1672, 1019)) if river.height > 1018 else crop_to_frame(river, (0, 0, 1672, 941))
    ship = resize_width(boat, 710)
    dark = Image.new("RGBA", (697, 73))
    ImageDraw.Draw(dark).ellipse((12, 11, 671, 57), fill=(27, 54, 48, 124))
    overlay(base, dark.filter(ImageFilter.GaussianBlur(8)), (36, 574))
    overlay(base, ship, (25, 241))
    return base


def panel_boat(river, boat):
    base = crop_to_frame(river, (375, 385, 1507, 1022)) if river.height >= 1022 else crop_to_frame(river, (370, 295, 1502, 932))
    base = tone(base.filter(ImageFilter.GaussianBlur(2.7)), 0.93, 0.8)
    ship = resize_width(boat, 1610)
    overlay(base, ship, (-282, -118))
    return base


def panel_landing(landing):
    mark = patch(
        landing,
        [(324, 795), (444, 778), (483, 876), (347, 900), (334, 876)],
        [((336+i*28, 798-i*4), (341+i*28, 813-i*4)) for i in range(4)],
    )
    return crop_to_frame(mark, (0, 17, 1642, 941))


def masonry(base, river, shape, color, seam_origin=0):
    stone = river.crop((606, 518, 1003, 550))
    surface(base, stone, shape, color, .27)
    mask = poly_mask(base.size, shape)
    seams = Image.new("RGBA", base.size)
    d = ImageDraw.Draw(seams)
    for row, y in enumerate(range(seam_origin, 740, 49)):
        for offset, color in ((0, (49, 32, 22, 120)), (2, (247, 195, 127, 71))):
            d.line(((0, y+offset), (1280, y+4+offset)), fill=color, width=2)
        for x in range(-80 + (row % 2) * 62, 1280, 121):
            d.line(((x, y), (x+2, y+49)), fill=(52, 36, 27, 91), width=2)
    seams.putalpha(ImageChops.multiply(seams.getchannel("A"), mask))
    overlay(base, seams)


def arch_mask(size, left, top, right, spring, base):
    opening = Image.new("L", size)
    d = ImageDraw.Draw(opening)
    d.ellipse((left, top, right, 2 * spring - top), fill=255)
    d.rectangle((left, spring, right, base), fill=255)
    return opening


def gateway(river):
    """The two jambs, inner vault and light across the sill fix the crossing in one place."""
    base = crop_to_frame(river, (5, 277, 1173, 934))
    base = tone(base.filter(ImageFilter.GaussianBlur(2.9)), .97, .79)
    masonry(base, river, [(579, 263), (1279, 263), (1279, 562), (574, 573)], (199, 150, 100), -5)
    for x in (878, 1058, 1207):
        bay = arch_mask(FRAME, x, 295, x+91, 350, 527)
        base.paste((112, 77, 53), (0, 0, *FRAME), bay)
    paving = [(0, 535), (708, 505), (1279, 552), (1279, 719), (0, 719)]
    surface(base, river.crop((617, 528, 1000, 555)), paving, (168, 130, 96), .29)
    d = ImageDraw.Draw(base)
    for x in range(-650, 2100, 145):
        d.line(((671, 496), (x, 720)), fill=(133, 105, 81), width=2)
    for y in (551, 594, 657, 716):
        d.line(((0, y+15), (1280, y-11)), fill=(127, 96, 65), width=2)
    opening = arch_mask(FRAME, 262, 38, 915, 317, 519)
    outer = arch_mask(FRAME, 201, 0, 989, 317, 520)
    front = base.copy()
    masonry(front, river, [(0, 0), (1279, 0), (1279, 553), (0, 556)], (145, 104, 73), 10)
    room = Image.new("L", FRAME)
    ImageDraw.Draw(room).rectangle((0, 0, 1279, 519), fill=255)
    opaque = ImageChops.subtract(room, outer)
    base.paste(front, (0, 0), opaque)
    arch_ring = ImageChops.subtract(outer, opening)
    ring_fill = tone(front, .95, .85)
    base.paste(ring_fill, (0, 0), arch_ring)
    d = ImageDraw.Draw(base)
    d.arc((201, 0, 989, 634), 180, 360, fill=(194, 144, 100), width=8)
    d.arc((262, 38, 915, 596), 180, 360, fill=(73, 48, 37), width=7)
    for angle in range(190, 360, 13):
        rad = math.radians(angle)
        start = (595 + 390*math.cos(rad), 317 + 319*math.sin(rad))
        end = (589 + 325*math.cos(rad), 317 + 280*math.sin(rad))
        d.line((start, end), fill=(88, 60, 44), width=3)
    masonry(base, river, [(0, 5), (190, 0), (191, 529), (253, 577), (0, 607)], (117, 79, 55), 9)
    masonry(base, river, [(988, 10), (1279, 0), (1279, 597), (932, 562), (987, 516)], (91, 66, 54), 9)
    shade(base, [(929, 535), (1279, 589), (1279, 719), (709, 719)], opacity=69, blur=8)
    shade(base, [(260, 321), (303, 320), (302, 519), (262, 549)], opacity=117)
    shade(base, [(912, 311), (953, 310), (951, 536), (912, 519)], opacity=114)
    surface(base, river.crop((646, 530, 1004, 552)), [(410, 719), (694, 515), (733, 520), (515, 719)], (204, 158, 108), .20)
    d = ImageDraw.Draw(base)
    d.line(((410, 719), (694, 515)), fill=(237, 181, 123), width=3)
    d.line(((515, 719), (733, 520)), fill=(99, 72, 50), width=4)
    return base


def panel_gate(river, landing, porter, hand, bale):
    base = gateway(river)
    # The original head/body and hand remain together. The fabric and painted feet complete the step.
    shade(base, [(322, 655), (527, 629), (807, 660), (648, 699), (364, 696)], opacity=105, blur=15)
    linen = landing.crop((393, 545, 476, 649))
    surface(base, linen, [(404, 479), (578, 477), (593, 537), (576, 602),
                          (522, 632), (441, 624), (384, 583)], (157, 135, 110), .53)
    d = ImageDraw.Draw(base)
    d.line([(402, 580), (479, 609), (538, 595), (572, 568)], fill=(92, 71, 53), width=5)
    d.line([(446, 535), (467, 586), (478, 610)], fill=(121, 93, 70), width=6)
    d.line([(540, 526), (534, 580), (516, 602)], fill=(203, 173, 128), width=4)
    skin = landing.crop((529, 478, 581, 520))
    surface(base, skin, [(423, 595), (475, 609), (453, 641), (415, 672), (385, 686),
                         (358, 681), (365, 666), (393, 656), (412, 617)], (145, 86, 51), .31)
    surface(base, skin, [(539, 590), (579, 572), (592, 604), (614, 632), (649, 637),
                         (671, 652), (658, 662), (622, 663), (591, 652), (571, 634)], (151, 91, 53), .33)
    d = ImageDraw.Draw(base)
    d.line([(359, 681), (385, 687), (420, 674), (456, 643)], fill=(68, 45, 35), width=3)
    d.line([(588, 650), (624, 663), (655, 662), (670, 653)], fill=(67, 42, 33), width=3)
    overlay(base, resize_width(porter, 354), (294, 115))
    overlay(base, resize_width(tone(bale, .92, .94), 283), (490, 493))
    overlay(base, resize_width(hand, 106), (475, 448))
    return grain(base)


def counting_room(river, landing):
    base = Image.new("RGB", FRAME, (168, 125, 90))
    masonry(base, river, [(0, 0), (1279, 0), (1279, 552), (0, 568)], (185, 148, 107), 12)
    light = arch_mask(FRAME, 82, 44, 442, 224, 538)
    outside = crop_to_frame(river, (0, 306, 974, 854))
    outside = tone(outside.filter(ImageFilter.GaussianBlur(1.6)), 1.10, .86)
    base.paste(outside, (0, 0), light)
    shade(base, [(79, 209), (121, 208), (124, 509), (80, 539)], opacity=133)
    d = ImageDraw.Draw(base)
    d.arc((68, 31, 454, 417), 180, 360, fill=(97, 66, 48), width=11)
    d.arc((56, 16, 470, 431), 180, 360, fill=(227, 178, 120), width=7)
    d.line(((452, 223), (453, 536)), fill=(102, 71, 47), width=17)
    d.line(((63, 223), (63, 519)), fill=(204, 153, 103), width=11)
    surface(base, river.crop((663, 525, 959, 551)), [(0, 529), (444, 526), (1279, 548),
                                                    (1279, 719), (0, 719)], (139, 102, 74), .30)
    shade(base, [(448, 524), (1279, 545), (1279, 719), (575, 719)], opacity=68, blur=13)
    shade(base, [(524, 0), (1279, 0), (1279, 449), (844, 458)], opacity=37, blur=35)
    wood = landing.crop((704, 809, 929, 939))
    surface(base, wood, [(522, 112), (1210, 112), (1244, 152), (490, 152)], (85, 54, 36), .42)
    return base


def panel_inside(river, landing, porter, clerk, bale, ledger, hand):
    base = counting_room(river, landing)
    overlay(base, resize_width(tone(porter, .92, .87), 427), (213, 146))
    overlay(base, resize_width(tone(clerk, .88, .91), 466), (748, 151))
    wood = landing.crop((698, 808, 966, 940))
    surface(base, wood, [(143, 608), (960, 534), (1244, 570), (1244, 720), (119, 720)], (110, 66, 43), .56)
    surface(base, wood, [(143, 608), (960, 534), (1244, 570), (1177, 651), (134, 680)], (149, 98, 60), .40)
    d = ImageDraw.Draw(base)
    d.line(((134, 679), (1177, 651), (1244, 570)), fill=(66, 42, 34), width=5)
    d.line(((140, 685), (1175, 657)), fill=(189, 126, 75), width=2)
    shade(base, [(368, 596), (656, 573), (729, 612), (573, 638), (373, 626)], opacity=131, blur=11)
    overlay(base, resize_width(tone(bale, .94, .95), 316), (396, 459))
    overlay(base, resize_width(tone(hand, .92, .87), 128), (431, 553))
    overlay(base, resize_width(tone(ledger, .87, .82), 447), (741, 548))
    # The foreground beam conceals the source's hard right edge below the fully visible head.
    surface(base, wood, [(1179, 0), (1279, 0), (1279, 720), (1211, 720)], (76, 48, 35), .60)
    return grain(base)


def font(size):
    return ImageFont.load_default(size=size)


def label(draw, at, title, size, color):
    draw.text(at, title, font=font(size), fill=color, stroke_width=0)


def title_bar(plate, eyebrow, title, x=54, y=51, width=428):
    backing = Image.new("RGBA", plate.size)
    d = ImageDraw.Draw(backing)
    d.rounded_rectangle((x, y, x+width, y+82), radius=2, fill=(32, 49, 46, 235))
    d.rectangle((x, y, x+4, y+82), fill=(207, 155, 92, 255))
    label(d, (x+21, y+12), eyebrow, 16, (216, 184, 137))
    label(d, (x+20, y+34), title, 31, (254, 241, 214))
    overlay(plate, backing)


def panel_authority(portrait, inside):
    base = tone(crop_to_frame(inside, (160, 65, 1244, 674)).filter(ImageFilter.GaussianBlur(8)), .57, .63)
    shade(base, [(0, 0), (680, 0), (680, 720), (0, 720)], value=(26, 44, 43), opacity=156, blur=38)
    portrait = resize_width(portrait, 322)
    d = ImageDraw.Draw(base)
    d.rectangle((87, 92, 433, 598), fill=(229, 209, 166), outline=(176, 130, 73), width=3)
    base.paste(portrait, (99, 101))
    d = ImageDraw.Draw(base)
    d.line((501, 196, 1118, 196), fill=(184, 137, 79), width=2)
    label(d, (501, 151), "MUGHAL EMPEROR", 24, (234, 186, 121))
    label(d, (496, 212), "Farrukhsiyar", 78, (253, 240, 208))
    label(d, (501, 329), "1717  /  Trade privileges", 43, (254, 242, 217))
    label(d, (504, 396), "For the East India Company", 29, (223, 222, 193))
    label(d, (89, 620), "Portrait c. 1715  /  V&A IM.102-1922", 19, (239, 216, 178))
    return base


def review_sheet(cover, number, group, panels):
    sheet = Image.new("RGB", (1400, 2665), (242, 232, 210))
    d = ImageDraw.Draw(sheet)
    d.rectangle((0, 0, 1400, 146), fill=(34, 53, 50))
    label(d, (61, 26), "EAST INDIA COMPANY  /  OPENING STORYBOARD", 23, (231, 184, 124))
    label(d, (61, 55), cover, 57, (252, 241, 218))
    d.text((1339, 42), f"{number} / 3", font=font(25), fill=(233, 215, 181), anchor="ra")
    for order, index in enumerate(group):
        y = 166 + order * 825
        sheet.paste(panels[index], (60, y))
        d.line((60, y+720, 1340, y+720), fill=(151, 109, 69), width=3)
        d.rounded_rectangle((60, y+737, 120, y+774), radius=2, fill=(39, 59, 53))
        label(d, (73, y+741), f"{index+1:02}", 24, (251, 237, 212))
        label(d, (136, y+734), TITLES[index], 24, (54, 71, 62))
        if 2 <= index <= 4:
            d.text((1336, y+737), "PROPOSED CONNECTIVE VO", font=font(20),
                   fill=(139, 64, 48), anchor="ra")
        wrapped = textwrap.wrap(VOICE[index], width=91)
        for line_no, line in enumerate(wrapped):
            label(d, (136, y+768+line_no*31), line, 30, (30, 39, 34))
    label(d, (61, 2636), "WORKING V4 NARRATION  /  ILLUSTRATIVE RECONSTRUCTION AND EDITORIAL GRAPHICS", 18, (70, 77, 63))
    return sheet


def contact_sheet(panels):
    proof = Image.new("RGB", (1464, 850), (35, 49, 45))
    for index, panel in enumerate(panels):
        x = 16 + index % 3 * 482
        y = 16 + index // 3 * 278
        proof.paste(panel.resize((468, 263), RESAMPLE), (x, y))
    return proof


def main():
    river = open_art(V2 / "river.png")
    landing = open_art(V2 / "landing.png")
    boat = open_art(V2 / "sailboat.png", "RGBA")
    portrait = open_art(PORTRAIT)
    marked, bale, porter, clerk, hand, ledger = source_props(boat, landing)
    exterior = panel_one(river, marked)
    wall = crop_to_frame(river, (488, 269, 1500, 838))
    interior = panel_inside(river, landing, porter, clerk, bale, ledger, hand)
    employer = interior.copy()
    title_bar(employer, "THE MERCHANTS' EMPLOYER", "East India Company", width=399)
    privilege = panel_authority(portrait, interior)
    return_goods = crop_to_frame(interior, (170, 112, 1188, 685))
    panels = [exterior, wall, panel_boat(river, marked), panel_landing(landing),
              panel_gate(river, landing, porter, hand, bale), employer, privilege,
              return_goods, wall.copy()]
    paths = [(f"panel-{i+1:02}.jpg", plate) for i, plate in enumerate(panels)]
    paths.extend((
        ("sheet-1-river-to-cargo.jpg", review_sheet("The river and the fort", 1, range(0, 3), panels)),
        ("sheet-2-crossing-the-gate.jpg", review_sheet("Across the threshold", 2, range(3, 6), panels)),
        ("sheet-3-trade-and-walls.jpg", review_sheet("Who gave them permission?", 3, range(6, 9), panels)),
        ("proof-without-vo.jpg", contact_sheet(panels)),
    ))
    dest = checked(OUT)
    targets = [(checked(dest / name), art) for name, art in paths]
    if any(path.exists() for path, _ in targets):
        raise FileExistsError("Render to a new versioned output path to preserve the existing board.")
    dest.mkdir(exist_ok=True)
    for path, image in targets:
        with path.open("xb") as file:
            image.save(file, format="JPEG", quality=94, subsampling=0)
        print(f"{path.name}: {image.width} x {image.height}")


if __name__ == "__main__":
    main()
