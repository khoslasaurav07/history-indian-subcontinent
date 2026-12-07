"""Revise the gate and room plates from the original storyboard recipe."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import math

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageOps


recipe_path = Path(__file__).resolve().with_name("build_board.py")
recipe_spec = spec_from_file_location("build_board", recipe_path)
v1 = module_from_spec(recipe_spec)
recipe_spec.loader.exec_module(v1)
DEST = v1.OUT / "revision-2"
SIZE = v1.FRAME


def remove_edge_halo(cutout):
    rgb = np.asarray(cutout.convert("RGB"), dtype=np.int16)
    old_alpha = cutout.getchannel("A")
    inner = np.asarray(old_alpha.filter(ImageFilter.MinFilter(15))) > 160
    red, green, blue = np.moveaxis(rgb, -1, 0)
    keep = inner | ~((green - red > 14) & (blue - red > 23) & (blue + 9 > green))
    keep &= inner | ~((red > 198) & (green > 198) & (blue > 202) & (blue + 5 > red))
    alpha = np.asarray(old_alpha.filter(ImageFilter.MinFilter(5))) * keep
    layer = cutout.copy()
    layer.putalpha(Image.fromarray(alpha.astype("uint8")).filter(ImageFilter.GaussianBlur(.6)))
    return layer


def texture(tile, shift=0):
    repeated = Image.new("RGB", SIZE)
    for y in range(-shift, SIZE[1], tile.height):
        row = tile if (y // tile.height) % 2 == 0 else ImageOps.flip(tile)
        for x in range(0, SIZE[0], tile.width):
            repeated.paste(row if (x // tile.width) % 2 == 0 else ImageOps.mirror(row), (x, y))
    return repeated


def stone(river):
    return texture(river.crop((606, 515, 1004, 551)).resize((478, 83), v1.RESAMPLE), 20)


def fill_surface(base, plane, points, color, opacity):
    merged = Image.blend(Image.new("RGB", SIZE, color), plane, opacity)
    base.paste(merged, (0, 0), v1.poly_mask(SIZE, points))


def wall(base, stone_plane, shape, color):
    fill_surface(base, stone_plane, shape, color, .33)
    joints = Image.new("RGBA", SIZE)
    d = ImageDraw.Draw(joints)
    for row, y in enumerate(range(-25, 720, 66)):
        x_shift = 84 * (row % 2)
        d.line(((0, y), (1280, y+2)), fill=(83, 58, 42, 120), width=2)
        d.line(((0, y+2), (1280, y+4)), fill=(226, 179, 130, 101), width=2)
        for x in range(x_shift, 1280, 166):
            d.line(((x, y+4), (x+1, y+65)), fill=(90, 65, 51, 100), width=2)
    joints.putalpha(ImageChops.multiply(joints.getchannel("A"), v1.poly_mask(SIZE, shape)))
    v1.overlay(base, joints)


def make_gate(river, landing, porter, hand, bale):
    stone_plane = stone(river)
    backdrop = v1.crop_to_frame(river, (10, 269, 1130, 899))
    base = v1.tone(backdrop.filter(ImageFilter.GaussianBlur(2.2)), .99, .82)
    ground = [(0, 456), (490, 447), (929, 452), (1279, 484), (1279, 719), (0, 719)]
    fill_surface(base, stone_plane, ground, (148, 112, 85), .29)
    d = ImageDraw.Draw(base)
    for y in (488, 540, 600, 712):
        d.line(((0, y+9), (1279, y-9)), fill=(116, 88, 69), width=2)
    for x in range(-450, 1850, 197):
        d.line(((702, 457), (x, 719)), fill=(122, 95, 79), width=2)

    gate_wall = base.copy()
    face = [(0, 0), (1279, 0), (1279, 581), (870, 521), (286, 482), (0, 535)]
    wall(gate_wall, stone_plane, face, (133, 97, 74))
    outer = v1.arch_mask(SIZE, 224, 1, 972, 301, 529)
    arch = v1.arch_mask(SIZE, 278, 29, 923, 304, 523)
    cut = ImageChops.subtract(v1.poly_mask(SIZE, face), outer)
    base.paste(gate_wall, (0, 0), cut)
    ring = ImageChops.subtract(outer, arch)
    base.paste(v1.tone(gate_wall, 1.05, .9), (0, 0), ring)
    d = ImageDraw.Draw(base)
    d.arc((223, 1, 973, 601), 180, 360, fill=(196, 149, 108), width=4)
    d.arc((277, 29, 923, 579), 180, 360, fill=(80, 54, 42), width=6)
    for angle in range(189, 360, 13):
        phase = math.radians(angle)
        a = (600 + 373 * math.cos(phase), 301 + 298 * math.sin(phase))
        b = (600 + 322 * math.cos(phase), 304 + 275 * math.sin(phase))
        d.line((a, b), fill=(86, 58, 43), width=2)
    fill_surface(base, stone_plane, [(279, 301), (332, 321), (332, 475), (279, 521)], (85, 65, 49), .39)
    fill_surface(base, stone_plane, [(924, 304), (871, 325), (865, 471), (922, 524)], (108, 79, 59), .32)

    fill_surface(base, stone_plane, [(338, 719), (733, 466), (773, 474), (493, 719)],
                 (186, 139, 98), .26)
    d = ImageDraw.Draw(base)
    d.line(((338, 719), (733, 466)), fill=(236, 187, 142), width=3)
    d.line(((493, 719), (773, 474)), fill=(103, 76, 60), width=4)
    v1.shade(base, [(901, 489), (1279, 565), (1279, 720), (548, 720)], opacity=63, blur=17)

    fabric = texture(landing.crop((265, 568, 352, 648)).resize((175, 151), v1.RESAMPLE))
    fill_surface(base, fabric, [(234, 462), (490, 481), (514, 560), (484, 632), (511, 719),
                                (216, 719), (209, 631), (227, 551)], (144, 117, 90), .65)
    folds = Image.new("RGBA", SIZE)
    d = ImageDraw.Draw(folds)
    d.line([(245, 524), (234, 605), (239, 684), (242, 719)], fill=(78, 54, 37, 123), width=7)
    d.line([(281, 537), (271, 601), (279, 684), (286, 720)], fill=(207, 167, 119, 93), width=5)
    d.line([(324, 511), (317, 578), (312, 637), (330, 720)], fill=(80, 60, 46, 122), width=5)
    d.line([(356, 524), (341, 599), (347, 661), (365, 720)], fill=(211, 169, 120, 103), width=5)
    d.line([(395, 548), (384, 600), (396, 682), (410, 720)], fill=(80, 60, 46, 122), width=6)
    v1.overlay(base, folds.filter(ImageFilter.GaussianBlur(1.1)))
    with_cloth = porter.copy()
    alpha = np.asarray(with_cloth.getchannel("A"), dtype=float)
    y, x = np.indices(alpha.shape)
    # Blend the hanging fabric only. Preserve the wrist and the rope silhouette.
    edge_blend = np.where(x < 304, np.clip((650-y)/56, 0, 1), 1)
    with_cloth.putalpha(Image.fromarray(np.uint8(alpha * edge_blend)))
    xy = (205, 40)
    scale = 454 / porter.width
    v1.overlay(base, v1.resize_width(with_cloth, 454), xy)
    v1.overlay(base, v1.resize_width(v1.tone(bale, .92, .93), 338), (460, 531))
    contact_xy = (round(xy[0] + (355 - 49) * scale), round(xy[1] + (600 - 37) * scale))
    v1.overlay(base, v1.resize_width(hand, round(hand.width * scale)), contact_xy)
    # The supporting side is hidden behind the load, so the near hand stays the visible contact.
    return v1.grain(base)


def clerk_at_book(landing):
    return remove_edge_halo(v1.cutout(
        landing,
        [(978, 792), (996, 745), (1012, 696), (1028, 671), (1034, 619), (1059, 570),
         (1100, 520), (1128, 474), (1158, 431), (1202, 402), (1269, 377),
         (1286, 337), (1305, 304), (1301, 261), (1309, 215), (1318, 189),
         (1347, 166), (1389, 142), (1434, 132), (1470, 137), (1517, 156),
         (1547, 181), (1566, 214), (1571, 261), (1568, 303), (1558, 351),
         (1561, 365), (1601, 400), (1641, 423), (1671, 444), (1671, 718),
         (1601, 716), (1622, 783), (1612, 791), (1013, 804)],
        (976, 128, 1672, 805),
    ))


def make_room(river, landing, porter, hand, bale):
    base = Image.new("RGB", SIZE, (153, 116, 89))
    stone_plane = stone(river)
    wall(base, stone_plane, [(0, 0), (1279, 0), (1279, 583), (0, 583)], (166, 126, 91))
    light = v1.arch_mask(SIZE, 53, 25, 445, 218, 533)
    outside = v1.crop_to_frame(river, (0, 292, 1014, 862))
    base.paste(v1.tone(outside.filter(ImageFilter.GaussianBlur(1.4)), 1.05, .87), (0, 0), light)
    v1.shade(base, [(55, 210), (101, 233), (101, 492), (55, 533)], opacity=101)
    v1.shade(base, [(440, 201), (482, 209), (489, 539), (438, 529)], opacity=113)
    d = ImageDraw.Draw(base)
    d.arc((45, 18, 456, 418), 180, 360, fill=(100, 69, 51), width=9)
    d.arc((35, 6, 470, 432), 180, 360, fill=(222, 180, 129), width=6)
    wood_tile = landing.crop((711, 813, 989, 934)).resize((408, 144), v1.RESAMPLE)
    wood_plane = texture(wood_tile)
    fill_surface(base, wood_plane, [(508, 103), (1279, 103), (1279, 133), (488, 145)],
                 (89, 57, 43), .60)
    v1.shade(base, [(527, 134), (1279, 133), (1279, 169), (500, 155)], opacity=65, blur=4)
    fill_surface(base, stone_plane, [(0, 534), (1022, 537), (1279, 580), (1279, 719), (0, 719)],
                 (135, 97, 72), .35)
    v1.shade(base, [(547, 0), (1279, 0), (1279, 719), (986, 719)], opacity=45, blur=28)

    xy = (199, 87)
    scale = 429 / porter.width
    v1.overlay(base, v1.resize_width(v1.tone(porter, .90, .86), 429), xy)
    fill_surface(base, wood_plane, [(90, 608), (802, 546), (1235, 566), (1232, 720), (84, 720)],
                 (103, 63, 44), .62)
    fill_surface(base, wood_plane, [(90, 608), (802, 546), (1235, 566), (1178, 681), (97, 691)],
                 (149, 100, 62), .55)
    d = ImageDraw.Draw(base)
    d.line(((92, 688), (1178, 680), (1235, 566)), fill=(81, 52, 38), width=5)
    v1.shade(base, [(732, 615), (1176, 620), (1228, 655), (742, 652)], opacity=132, blur=8)
    v1.overlay(base, v1.resize_width(v1.tone(clerk_at_book(landing), .90, .84), 489), (725, 154))
    v1.shade(base, [(384, 630), (661, 623), (718, 660), (395, 681)], opacity=113, blur=11)
    v1.overlay(base, v1.resize_width(v1.tone(bale, .92, .94), 302), (397, 510))
    contact_xy = (round(xy[0] + (355 - 49) * scale), round(xy[1] + (600 - 37) * scale))
    v1.overlay(base, v1.resize_width(v1.tone(hand, .90, .86), round(hand.width * scale)), contact_xy)
    fill_surface(base, wood_plane, [(1204, 0), (1279, 0), (1279, 719), (1209, 719)],
                 (74, 49, 36), .61)
    return v1.grain(base)


def landing_without_desk(river, landing):
    mark = v1.patch(
        landing,
        [(324, 795), (444, 778), (483, 876), (347, 900), (334, 876)],
        [((336+i*28, 798-i*4), (341+i*28, 813-i*4)) for i in range(4)],
    )
    back = v1.crop_to_frame(river, (615, 310, 1583, 855))
    back = v1.tone(back.filter(ImageFilter.GaussianBlur(1.3)), .94, .89)
    cropped = mark.crop((0, 8, 1006, 938)).resize((779, 720), v1.RESAMPLE)
    back.paste(cropped, (0, 0))
    pillar = landing.crop((1595, 5, 1666, 411)).resize((74, 720), v1.RESAMPLE)
    back.paste(v1.tone(pillar, .69, .83), (749, 0))
    v1.shade(back, [(820, 0), (871, 0), (871, 720), (820, 720)], opacity=65, blur=14)
    return back


def review_sheet(cover, number, group, panels):
    sheet = Image.new("RGB", (1400, 2790), (242, 232, 210))
    d = ImageDraw.Draw(sheet)
    d.rectangle((0, 0, 1400, 146), fill=(34, 53, 50))
    v1.label(d, (61, 26), "EAST INDIA COMPANY  /  OPENING STORYBOARD", 23, (231, 184, 124))
    v1.label(d, (61, 55), cover, 57, (252, 241, 218))
    d.text((1339, 42), f"{number} / 3", font=v1.font(25), fill=(233, 215, 181), anchor="ra")
    for order, index in enumerate(group):
        y = 166 + order * 860
        sheet.paste(panels[index], (60, y))
        d.line((60, y+720, 1340, y+720), fill=(151, 109, 69), width=3)
        d.rounded_rectangle((60, y+738, 120, y+775), radius=2, fill=(39, 59, 53))
        v1.label(d, (73, y+742), f"{index+1:02}", 24, (251, 237, 212))
        v1.label(d, (136, y+734), v1.TITLES[index], 24, (54, 71, 62))
        if 2 <= index <= 4:
            d.text((1336, y+737), "PROPOSED CONNECTIVE VO", font=v1.font(20),
                   fill=(139, 64, 48), anchor="ra")
        size = v1.font(31)
        words = v1.VOICE[index].split()
        lines = [words[0]]
        for word in words[1:]:
            with_word = lines[-1] + " " + word
            if size.getlength(with_word) > 1196:
                lines.append(word)
            else:
                lines[-1] = with_word
        for line_no, line in enumerate(lines):
            d.text((136, y+775+line_no*31), line, font=size, fill=(30, 39, 34))
    v1.label(d, (61, 2748), "WORKING V4 NARRATION  /  ILLUSTRATIVE RECONSTRUCTION AND EDITORIAL GRAPHICS",
             18, (70, 77, 63))
    return sheet


def main():
    river = v1.open_art(v1.V2 / "river.png")
    landing = v1.open_art(v1.V2 / "landing.png")
    boat = v1.open_art(v1.V2 / "sailboat.png", "RGBA")
    portrait = v1.open_art(v1.PORTRAIT)
    v1.VOICE = (*v1.VOICE[:2], "A bale", "comes off a boat, crosses the landing,", *v1.VOICE[4:])
    marked, bale, porter, _, hand, _ = v1.source_props(boat, landing)
    porter = remove_edge_halo(porter)
    hand = remove_edge_halo(hand)
    exterior = v1.panel_one(river, marked)
    wall_plate = v1.crop_to_frame(river, (488, 269, 1500, 838))
    interior = make_room(river, landing, porter, hand, bale)
    employer = interior.copy()
    v1.title_bar(employer, "INSIDE FORT WILLIAM", "East India Company", width=395)
    privilege = v1.panel_authority(portrait, interior)
    return_goods = v1.crop_to_frame(interior, (140, 61, 1253, 686))
    plates = [
        exterior, wall_plate, v1.panel_boat(river, marked), landing_without_desk(river, landing),
        make_gate(river, landing, porter, hand, bale), employer, privilege,
        return_goods, wall_plate.copy(),
    ]
    paths = [(f"panel-{i+1:02}.jpg", plate) for i, plate in enumerate(plates)]
    paths.extend((
        ("sheet-1-river-to-cargo.jpg", review_sheet("The river and the fort", 1, range(0, 3), plates)),
        ("sheet-2-crossing-the-gate.jpg", review_sheet("Across the threshold", 2, range(3, 6), plates)),
        ("sheet-3-trade-and-walls.jpg", review_sheet("Who gave them permission?", 3, range(6, 9), plates)),
        ("proof-without-vo.jpg", v1.contact_sheet(plates)),
    ))
    dest = v1.checked(DEST)
    targets = [(v1.checked(dest / name), art) for name, art in paths]
    if any(path.exists() for path, _ in targets):
        raise FileExistsError("Render to a new versioned output path to preserve the existing board.")
    dest.mkdir(exist_ok=True)
    for path, image in targets:
        with path.open("xb") as file:
            image.save(file, format="JPEG", quality=94, subsampling=0)
        print(f"{path.name}: {image.width} x {image.height}")


if __name__ == "__main__":
    main()
