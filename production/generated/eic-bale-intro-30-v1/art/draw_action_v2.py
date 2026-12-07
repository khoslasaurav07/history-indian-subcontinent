"""Animate hand-drawn 2D performances around the original v2 painted cargo."""

import argparse
import math
from pathlib import Path
import runpy
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
assert ROOT == Path(r"D:\history-indian-subcontinent")
BOARD = runpy.run_path(str(ROOT / "production/generated/eic-bale-gate-board-v1/build_board.py"))
FFMPEG = ROOT / "production/generated/validation/qa_dir05c_slice_v3_20261129_v1/ffmpeg-portable.exe"
W, H, FPS, FRAMES = 1280, 720, 24, 108
SIZE = W, H
AA = 2
HQ = Image.Resampling.LANCZOS
INK = (70, 39, 30)
SKIN = (168, 99, 61)
LIGHT = (212, 137, 78)
SHADE = (128, 70, 47)
LINEN = (198, 163, 117)
LINEN_LIGHT = (238, 207, 153)
LINEN_SHADE = (136, 107, 77)
GOLD = (201, 138, 51)
GOLD_LIGHT = (237, 176, 77)
GOLD_DARK = (139, 79, 38)
INDIGO = (65, 62, 80)
NAMES = {"A": "A-landing-v2", "B": "B-gate-v2", "C": "C-clerk-v2"}


def color_between(a, b, weight):
    return tuple(round(x + (y - x) * weight) for x, y in zip(a, b))


def clamp(x):
    return max(0, min(1, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def lerp(a, b, amount):
    return a + (b - a) * amount


def between(a, b, amount):
    return tuple(lerp(x, y, amount) for x, y in zip(a, b))


def curve(points, closed=False):
    """Sample a Catmull-Rom contour through drawn control points."""
    if len(points) < 3:
        return points
    points = list(points)
    padded = ([points[-1]] + points + points[:2] if closed
              else [points[0]] + points + [points[-1]])
    result = []
    for p0, p1, p2, p3 in zip(padded, padded[1:], padded[2:], padded[3:]):
        for u in (0, .25, .5, .75):
            result.append(tuple(.5 * (2*b + (c-a)*u + (2*a-5*b+4*c-d)*u*u +
                                        (3*b-a-3*c+d)*u**3)
                                for a, b, c, d in zip(p0, p1, p2, p3)))
    return result + [points[0] if closed else points[-1]]


class Painter:
    def __init__(self, layer, origin=(0, 0), scale=1, direction=1, angle=0, tone=0):
        self.layer = layer
        self.draw = ImageDraw.Draw(layer)
        self.origin = origin
        self.scale = scale
        self.direction = direction
        self.cs, self.sn = math.cos(angle), math.sin(angle)
        self.tone = tone

    def at(self, point):
        x, y = point
        x *= self.direction
        return (round((self.origin[0]+self.scale*(self.cs*x-self.sn*y))*AA),
                round((self.origin[1]+self.scale*(self.sn*x+self.cs*y))*AA))

    def pigment(self, fill):
        return color_between(fill, (70, 46, 41), self.tone)

    def shape(self, points, fill, edge=None, weight=1.35, smooth=True):
        points = curve(points, True) if smooth else [*points, points[0]]
        points = [self.at(point) for point in points]
        self.draw.polygon(points, self.pigment(fill))
        if edge:
            self.draw.line(points, self.pigment(edge), max(1, round(weight*self.scale*AA)), joint="curve")

    def stroke(self, points, fill, weight=1, smooth=True):
        points = curve(points) if smooth else points
        points = [self.at(point) for point in points]
        self.draw.line(points, self.pigment(fill), max(1, round(weight*self.scale*AA)), joint="curve")


def face(layer, point, scale, direction, angle, blue=False, turn=1.0, blink=False, tone=0):
    """Adult head, sideburns, nose, moustache and textile folds drawn in local space."""
    p = Painter(layer, point, scale, direction, angle, tone)
    skin = SKIN if not blue else (181, 112, 72)
    hair = (56, 38, 31)
    light = LIGHT if not blue else (229, 160, 102)
    cloth, shade, lit = ((INDIGO, (42, 39, 59), (112, 106, 124)) if blue else
                        ((211, 178, 128), (154, 110, 72), (246, 211, 151)))
    nose = lerp(13, 33, turn)
    p.shape([(-16,-12),(12,-9),(19,18),(11,26),(-17,24),(-22,10)], skin, INK)
    p.shape([(-18,-7),(-5,4),(16,13),(11,25),(-9,17),(-22,9)], SHADE)
    p.shape([(-30,-38),(-6,-51),(18,-47),(24,-31),(nose,-12),(nose-2,-8),
             (24,-5),(24,4),(18,15),(5,17),(-12,10),(-24,0),(-32,-19)], skin, INK)
    p.shape([(-4,-39),(14,-39),(18,-27),(21,-23),(nose-1,-12),(23,-11),
             (15,-13),(10,1),(0,5),(-5,-7),(3,-18)], light)
    p.shape([(-29,-31),(-18,-10),(-9,2),(11,12),(20,8),(16,14),(4,16),(-15,7),(-29,-3)], SHADE)
    p.shape([(-31,-37),(-22,-48),(12,-45),(18,-37),(9,-34),(-1,-29),(-10,-20),
             (-16,-13),(-14,-1),(-23,3),(-32,-10),(-36,-25)], hair, INK)
    p.shape([(-17,-19),(-9,-18),(-7,-9),(-11,-3),(-17,-5),(-20,-13)], skin, INK)
    p.stroke([(-18,-13),(-14,-16),(-12,-10),(-14,-8)], SHADE, 1.3)
    eye = lerp(3, 16, turn)
    p.stroke([(eye-10,-24),(eye-4,-27),(eye+3,-26),(eye+5,-24)], hair, 2.5)
    if blink:
        p.stroke([(eye-6,-21),(eye-2,-20),(eye+3,-21)], INK, 1.5)
    else:
        p.shape([(eye-7,-20),(eye-2,-22),(eye+3,-20),(eye-1,-18)], (218,187,146), INK, .65)
        p.stroke([(eye,-22),(eye,-19)], hair, 1.9)
    p.stroke([(17,-25),(19,-17),(nose-3,-12)], color_between(light, SHADE, .3), 1.1)
    p.stroke([(nose-8,-9),(nose-4,-9),(nose-3,-8)], INK, 1.4)
    p.shape([(10,-4),(17,-7),(23,-6),(26,-2),(21,0),(15,-1),(9,1)], hair)
    p.stroke([(14,4),(20,4),(23,2)], (97,55,44), 1.2)
    p.stroke([(13,8),(18,9),(21,8)], light, 1.05)
    p.stroke([(-2,-15),(-2,-7),(1,-4)], color_between(SHADE, LIGHT, .22), .8)
    for i in range(12 if blue else 7):
        x = -9 + i * 2.45
        y = 4 + min(i,9)*.93 if blue else 6 + i*.63
        p.stroke([(x,y),(x+.7,y+2.3)], hair, .55)
    p.shape([(-39,-42),(-36,-55),(-27,-68),(-7,-73),(9,-71),(24,-65),(33,-53),
             (31,-43),(23,-37),(6,-37),(-13,-31),(-29,-34)], cloth, INK)
    p.shape([(-37,-44),(-26,-45),(-11,-40),(13,-44),(29,-49),(28,-40),(8,-35),
             (-12,-31),(-28,-36)], shade)
    p.shape([(-30,-56),(-19,-69),(1,-70),(19,-65),(13,-61),(-8,-58),(-22,-51)], lit)
    folds = [([(-38,-45),(-22,-54),(3,-59),(26,-61)], shade, 1.45),
             ([(-31,-47),(-10,-53),(6,-54),(31,-54)], lit, 1.25),
             ([(-28,-40),(-9,-45),(9,-49),(30,-48)], shade, 1.2),
             ([(-32,-52),(-15,-59),(4,-63),(14,-66)], shade, 1.05),
             ([(-20,-36),(-7,-40),(16,-42),(28,-44)], lit, 1.0)]
    for line, fill, width in folds:
        p.stroke(line, fill, width)
    stripe = (143,124,103) if blue else (162,80,60)
    p.stroke([(-12,-71),(-7,-65),(-8,-58),(-20,-49),(-28,-37)], stripe, 2.2)
    p.stroke([(-8,-71),(-3,-65),(-4,-58),(-17,-47),(-25,-36)], stripe, .78)


def limb(p, a, elbow, wrist, width, palette, sleeve=None):
    """Tapered silhouette stays connected through shoulder, elbow and wrist."""
    base, shadow, light = palette
    def normal(origin, end):
        dx, dy = end[0]-origin[0], end[1]-origin[1]
        length = max(1, math.hypot(dx, dy))
        return -dy/length, dx/length

    def add(point, vec, radius):
        return point[0]+vec[0]*radius, point[1]+vec[1]*radius

    n0, n1 = normal(a, elbow), normal(elbow, wrist)
    joint = between(n0, n1, .5)
    r0, r1, r2 = width
    edges = [add(a,n0,-r0), add(elbow,joint,-r1), add(wrist,n1,-r2),
             add(wrist,n1,r2), add(elbow,joint,r1), add(a,n0,r0)]
    p.shape(edges, base, INK, 1.25)
    p.shape([add(a,n0,r0*.4), add(elbow,joint,r1*.42), add(wrist,n1,r2*.58),
             add(wrist,n1,r2*.94), add(elbow,joint,r1*.91), add(a,n0,r0*.90)], shadow)
    p.stroke([add(between(a,elbow,.2),n0,-r0*.44),add(elbow,joint,-r1*.46),
              add(between(elbow,wrist,.84),n1,-r2*.48)], light, 2.0)
    if sleeve:
        cuff = between(elbow, wrist, .67)
        p.shape([add(a,n0,-r0*1.18), add(elbow,joint,-r1*1.19), add(cuff,n1,-r2*1.32),
                 add(cuff,n1,r2*1.36), add(elbow,joint,r1*1.20), add(a,n0,r0*1.16)], sleeve, INK)
        p.stroke([add(between(a,elbow,.3),n0,-r0*.65),add(elbow,joint,-r1*.75),
                  add(cuff,n1,-r2*.88)], LINEN_LIGHT, 2.5)
        p.stroke([add(between(a,elbow,.26),n0,r0*.68),add(elbow,joint,r1*.62),
                  add(cuff,n1,r2*.6)], LINEN_SHADE, 1.8)
        p.stroke([add(cuff,n1,-r2*1.26),cuff,add(cuff,n1,r2*1.24)], LINEN_SHADE, 1.3)


def hand(layer, point, scale, angle, side, tone=0):
    p = Painter(layer, point, scale, side, angle, tone)
    p.shape([(-9,-6),(1,-8),(8,-14),(14,-14),(14,-9),(10,-4),(24,-5),
             (28,-1),(23,4),(18,7),(6,9),(-6,8)], SKIN, INK, 1.05)
    p.shape([(-4,-5),(5,-6),(11,-12),(13,-11),(9,-4),(21,-3),(22,0),(9,2),(2,4)], LIGHT)
    for index in range(3):
        p.stroke([(16+index*2.2,2+index*.9),(11+index*2.2,4+index*1.05)], SHADE, .72)


def porter(layer, hip, scale, lean, feet, near, far, gate=False, tone=0, blink=False):
    """Porter built in the current pose. His hand positions are supplied by the cargo."""
    x, y = hip
    def at(dx, dy):
        return x+dx*scale, y+dy*scale

    chest = at(12+lean*62,-106+lean*34)
    head = at(22+lean*73,-151+lean*42)
    p = Painter(layer, hip, scale, tone=tone)
    d = lambda xy: ((xy[0]-x)/scale, (xy[1]-y)/scale)
    nc, fc = d(chest), (d(chest)[0]+36, d(chest)[1]+11)

    if feet:
        for slot, foot in enumerate(feet):
            ankle = d(foot)
            desaturated = slot == 0
            knee = ((ankle[0]+(-21 if desaturated else 4))*.64+16*lean, (ankle[1]+14)*.54)
            root = (-13 if desaturated else 17, 9)
            limb(p, root, knee, ankle, (17, 13.5, 8),
                 ((151, 109, 73), (105, 65, 49), (185, 141, 92)) if desaturated else
                 (SKIN, SHADE, LIGHT))
            a,b = ankle
            p.shape([(a-7,b-6),(a+5,b-6),(a+14,b+1),(a+25,b+7),(a+24,b+13),
                     (a+7,b+13),(a-8,b+10)], SKIN, INK)
            p.stroke([(a-5,b+10),(a+6,b+11),(a+22,b+10)], SHADE, 1.1)
        front = d(feet[1])
        back = d(feet[0])
        p.shape([(-32,-16),(-40,16),(back[0]-13,back[1]*.63+8),
                 (-12,max(back[1],front[1])*.72),(front[0]+14,front[1]*.63),
                 (32,25),(39,-9)], LINEN, INK, 1.6)
        p.shape([(-31,-8),(-21,19),(-27,52),(-12,max(back[1],front[1])*.68),
                 (4,60),(5,19),(20,-10)], LINEN_SHADE)
        p.shape([(14,7),(16,34),(front[0]+7,front[1]*.57),
                 (front[0]-3,front[1]*.60),(3,34)], LINEN_LIGHT)
        for idx in range(5):
            p.stroke([(-27+idx*12,2),(-29+idx*12+(front[0]/7),27),
                      (-31+idx*13+(front[0]/4),54)], LINEN_SHADE, .85)

    # Draw the far upper arm first. Its visible palm is layered on the bale separately.
    a = d(far)
    limb(p, fc, (lerp(fc[0],a[0],.54)+7, lerp(fc[1],a[1],.59)+14), a,
         (16, 12, 7.2), (SKIN, SHADE, LIGHT))
    c,e = nc
    p.shape([(-35,9),(-38,-24),(c-29,e+25),(c-25,e+8),(c-9,e-9),
             (c+17,e-11),(c+37,e+4),(c+41,e+24),(c+37,e+53),(35,4),(19,20),(-15,21)],
            LINEN, INK, 1.65)
    p.shape([(c+10,e-5),(c+33,e-2),(c+29,e+36),(c+10,e+53),(c-4,e+38)], SKIN, INK, .85)
    p.shape([(c+15,e+6),(c+27,e+5),(c+24,e+30),(c+11,e+42),(c+3,e+32)], LIGHT)
    p.stroke([(c+5,e+11),(c+13,e+12),(c+21,e+19)], SHADE, 1.4)
    p.stroke([(c+27,e+11),(c+24,e+20),(c+17,e+34)], SHADE, 1.3)
    p.shape([(c+36,e+12),(c+40,e+27),(c+30,e+57),(27,-3),(10,12),
             (-16,18),(-31,12),(-22,3),(6,-1),(c+14,e+46)], LINEN_SHADE)
    for index in range(7):
        p.stroke([(c+30-index*3,e+33+index*4),(c+18-index*4,e+55+index*4),
                  (18-index*6,1+index*1.7)], LINEN_LIGHT if index % 3 else LINEN_SHADE,
                 1.1 if index % 2 else 1.55)
    p.stroke([(-32,1),(-10,-4),(11,-4),(33,-8)], LINEN_LIGHT, 3.4)
    p.stroke([(-34,9),(-13,8),(15,9),(31,2)], (113,82,56), 1.1)
    face(layer, head, scale*1.04, 1, .07+lean*.22, turn=.61 if gate else .94,
         blink=blink, tone=tone)

    # Ochre shoulder cloth changes angle with the performance.
    tail = -30 - lean*4 - (7 if gate else 0)
    p.shape([(c-26,e+7),(c-17,e-8),(c-5,e-9),(c+8,e+2),(c+4,e+18),(c-4,e+33),
             (tail+10,-6),(tail+5,43),(tail-10,38),(tail-22,42),
             (tail-18,11),(c-31,e+33)], GOLD, INK, 1.2)
    p.shape([(c-21,e+9),(c-7,e-7),(c+1,e+0),(c-11,e+21),(tail-10,23),(tail-12,39),
             (tail-19,38),(tail-15,6),(c-24,e+31)], GOLD_LIGHT)
    p.stroke([(c+3,e+8),(c-5,e+24),(tail+4,11),(tail+2,38)], GOLD_DARK, 2.5)
    p.stroke([(c-14,e+9),(c-24,e+34),(tail-15,29)], GOLD_DARK, 1.0)
    p.stroke([(tail-20,32),(tail-11,28),(tail+6,34)], (153,65,47), 2.6)
    p.stroke([(tail-20,36),(tail-11,32),(tail+5,38)], LINEN_LIGHT, 1.25)
    return d, nc, p


def porter_front(layer, rig, near, far, cargo, scale, tone=0, released=0):
    d, shoulder, p = rig
    w = d(near)
    s = (shoulder[0]-16, shoulder[1]+15)
    elbow = (lerp(s[0],w[0],.38)-12, lerp(s[1],w[1],.57)+22)
    limb(p, s, elbow, w, (16, 12.2, 7.5), (SKIN, SHADE, LIGHT))
    hand(layer, near, scale*.84, -.18-.6*released, 1, tone)
    if released < .62:
        hand(layer, far, scale*.61, 2.60, 1, min(.35,tone+.08))


def clerk(layer, collar, scale, lean, near, far, head_angle, turn, blink=False, top=False):
    x, y = collar
    p = Painter(layer, collar, scale, -1, tone=.12)
    near_local = ((x-near[0])/scale,(near[1]-y)/scale)
    far_local = ((x-far[0])/scale,(far[1]-y)/scale)
    if top:
        shoulder = (34,22)
        elbow = (lerp(shoulder[0],near_local[0],.45)-8, lerp(shoulder[1],near_local[1],.69)+23)
        limb(p, shoulder, elbow, near_local, (22,17,8.2), (SKIN,SHADE,LIGHT), LINEN)
        hand(layer, near, scale*.78, .10+.25*lean, -1, .12)
        return
    shoulder = (-39,25)
    elbow = (lerp(shoulder[0],far_local[0],.46)-18, lerp(shoulder[1],far_local[1],.6)+17)
    limb(p, shoulder, elbow, far_local, (19,15,7.7), (SKIN,SHADE,LIGHT), LINEN_SHADE)
    p.shape([(-30,-4),(-53,11),(-66,41),(-59,114),(-59,155),(-29,169),(33,166),
             (55,139),(62,75),(55,29),(40,6),(22,-4)], LINEN, INK, 1.65)
    p.shape([(-53,16),(-51,43),(-33,66),(-39,102),(-33,145),(-14,163),(-56,155),
             (-64,96),(-61,51)], LINEN_SHADE)
    p.shape([(16,0),(41,11),(51,33),(37,48),(28,38),(17,67),(-3,99),(-17,133),
             (-15,93),(5,54),(12,19)], LINEN_LIGHT)
    p.stroke([(-24,1),(-15,18),(4,34),(24,35),(43,23)], LINEN_SHADE, 2.8)
    p.stroke([(34,19),(20,44),(2,77),(-9,123),(-5,159)], INK, 1.3)
    p.stroke([(40,21),(26,48),(10,80),(-3,124),(5,160)], LINEN_LIGHT, 2.0)
    for i in range(3):
        u,v=19-i*8,45+i*24
        p.stroke([(u-7,v-2),(u,v),(u+8,v+2)], (132,101,69), 2.1)
        p.stroke([(u-5,v-3),(u,v+2),(u+8,v+1)], LINEN_LIGHT, .9)
    for i in range(6):
        p.stroke([(45-i*5,51+i*2),(43-i*6,97+i*2),(30-i*3,151)], LINEN_SHADE, .84)
    face(layer, (x-4*scale,y-21*scale), scale*1.07, -1, head_angle,
         blue=True, turn=turn, blink=blink, tone=.10)


class OpeningArt:
    def __init__(self):
        source = ROOT / "production/generated/eic-detailed-opening-v1"
        self.river = BOARD["open_art"](source / "river.png")
        self.landing = BOARD["open_art"](source / "landing.png")
        boat = BOARD["open_art"](source / "sailboat.png")
        _, self.bale, _, _, _, _ = BOARD["source_props"](boat, self.landing)
        self.wood = self.landing.crop((719,849,990,928)).resize((582,174), HQ)
        self.plates = {"A": self.landing_plate(), "B": self.gate_plate(), "C": self.room_plate()}
        self.table = self.make_table()
        self.ledger = self.draw_ledger()
        y, x = np.mgrid[0:H,0:W]
        vignette = np.minimum(1.4, ((x - 632)/749)**2 + ((y - 307)/526)**2)
        rng = np.random.default_rng(1550)
        paper = rng.normal(0,1.13,SIZE[::-1]) - (vignette**1.28)*8
        self.grain = paper.astype(np.int16)[...,None]
        fleck = Image.fromarray(np.uint8(np.clip(rng.normal(128,38,(130,225)), 0,255)))
        self.wash = np.asarray(fleck.resize(SIZE,HQ),dtype=np.int16)-128
        self.wash = (self.wash*.22+rng.normal(0,2,SIZE[::-1])).astype(np.int16)

    def wood_surface(self, image, poly, color, strength=.48):
        BOARD["surface"](image, self.wood, poly, color, strength)

    def landing_plate(self):
        back = BOARD["crop_to_frame"](self.river, (307,234,1667,999))
        back = BOARD["tone"](back.filter(ImageFilter.GaussianBlur(1.9)), .98, .76)
        self.wood_surface(back, [(19,568),(483,489),(1069,511),(1279,632),(1279,719),(36,719)],
                          (128,83,55), .55)
        d = ImageDraw.Draw(back)
        for points in [((2,624),(1160,559)),((2,658),(1230,591)),((3,701),(1279,627)),
                       ((141,594),(703,507)),((1036,668),(799,518)),((365,684),(658,532))]:
            d.line(points, fill=(83,54,42), width=3)
            d.line([(x,y+3) for x,y in points], fill=(180,129,81), width=2)
        # The small loading bench remains visible after the bale leaves it.
        self.wood_surface(back, [(424,573),(638,553),(758,579),(687,617),(430,622)], (190,126,70), .48)
        self.wood_surface(back, [(430,609),(685,609),(756,578),(743,652),(687,691),(433,676)],
                          (94,61,45), .44)
        d = ImageDraw.Draw(back)
        d.line([(428,609),(684,607),(755,578)],fill=(207,140,81),width=6)
        d.line([(431,620),(685,617),(751,587)],fill=(80,48,34),width=5)
        d.line([(460,595),(681,587),(707,575)],fill=(111,69,51),width=2)
        d.line([(481,583),(624,574),(672,569)],fill=(246,181,104),width=2)
        for x0 in (457,491,562,633,679,704):
            d.line(((x0,619 if x0<675 else 607),(x0,674 if x0<675 else 655)),
                   fill=(74,46,37),width=3)
        self.wood_surface(back, [(16,24),(46,19),(65,46),(75,636),(14,651),(3,40)], (76,51,39), .58)
        self.wood_surface(back, [(0,0),(1004,0),(618,22),(268,54),(0,93)], (81,53,35), .65)
        d = ImageDraw.Draw(back)
        for height in range(250,292,7):
            d.arc((-40,height,101,height+37),10,173,fill=(162,112,64),width=5)
        return back

    def gate_plate(self):
        # This is the reverse view. Nearby masonry and the indoor floor frame the river.
        back = BOARD["gateway"](self.river)
        back = ImageEnhance.Color(back).enhance(.87)
        BOARD["shade"](back, [(0,0),(206,0),(157,301),(202,546),(141,719),(0,719)],
                       opacity=84, blur=35)
        BOARD["shade"](back, [(1095,0),(1279,0),(1279,719),(973,719),(1046,504)],
                       opacity=74, blur=47)
        return back

    def room_plate(self):
        back = BOARD["counting_room"](self.river, self.landing)
        self.wood_surface(back, [(1198,0),(1279,0),(1279,719),(1211,719)], (78,48,31), .45)
        # Shallow timber shelving on the back wall supplies an inside-room read.
        for y in (266,416):
            self.wood_surface(back, [(1038,y),(1189,y-5),(1194,y+9),(1038,y+14)], (91,58,45), .48)
        return back

    def make_table(self):
        table = self.plates["C"].copy()
        shape = [(116,586),(960,508),(1280,558),(1280,720),(97,720)]
        self.wood_surface(table, shape, (92,57,39), .62)
        self.wood_surface(table, [(116,586),(960,508),(1280,558),(1197,654),(104,686)],
                          (153,98,61), .66)
        d = ImageDraw.Draw(table)
        d.line(((104,684),(1197,653),(1280,558)),fill=(66,40,32),width=5)
        d.line(((110,690),(1198,659)),fill=(163,105,69),width=2)
        d.line(((117,645),(1199,601)),fill=(102,60,42),width=2)
        mask = BOARD["poly_mask"](SIZE, shape)
        table.putalpha(mask)
        return table

    @staticmethod
    def draw_ledger():
        """The earlier painted ledger crop included fingers. Draw this clean prop."""
        ledger = Image.new("RGBA", (420*AA,110*AA))
        p = Painter(ledger)
        p.shape([(4,91),(26,39),(169,21),(214,35),(357,19),(399,36),(418,86),
                 (224,105),(204,99),(14,104)], (77,44,35), INK, smooth=False)
        p.shape([(13,86),(34,38),(168,23),(210,38),(361,17),(393,34),(411,82),
                 (341,92),(219,101),(202,93),(116,99),(17,97)], (162,100,57), INK, smooth=False)
        p.shape([(17,84),(34,40),(165,23),(209,37),(196,88),(129,96),(24,94)],
                (226,186,127), (139,87,53), smooth=False)
        p.shape([(209,37),(352,19),(392,34),(407,80),(361,90),(216,93),(196,88)],
                (213,177,124), (139,87,53), smooth=False)
        p.shape([(31,85),(39,44),(165,29),(200,41),(189,82),(123,89)], (241,204,146))
        p.shape([(212,44),(349,24),(386,38),(398,74),(322,84),(204,85)], (232,196,140))
        p.stroke([(210,38),(204,58),(198,75),(197,89)], (143,96,66), 2.9)
        p.stroke([(208,40),(211,60),(205,79),(203,87)], (245,215,163), 1.5)
        for y in range(49,85,7):
            p.stroke([(43,y),(110,y-7),(169,y-9),(188,y-8)], (167,124,83), .75)
            p.stroke([(218,y),(277,y-5),(338,y-13),(381,y-9)], (171,123,84), .75)
            for x in range(53,175,19):
                dy=((x+y)*7)%4
                p.stroke([(x,y-2-dy),(x+4,y-5-dy),(x+8,y-3-dy)], (125,89,65), .71)
            for x in range(234,367,20):
                dy=((x+y)*11)%5
                p.stroke([(x,y-5-dy),(x+5,y-7-dy),(x+9,y-5-dy)], (125,89,65), .72)
        return ledger.resize((420,110),HQ)

    def shadow(self, back, position, extent, strength):
        x,y = position
        a,b = extent
        layer = Image.new("RGBA", SIZE)
        ImageDraw.Draw(layer).ellipse((x-a,y-b,x+a,y+b),fill=(49,31,26,strength))
        BOARD["overlay"](back,layer.filter(ImageFilter.GaussianBlur(7)))

    def cargo(self, back, center, width, angle=0, shade=0):
        im = self.bale.resize((round(width), round(width*self.bale.height/self.bale.width)), HQ)
        if shade:
            im = ImageEnhance.Brightness(im).enhance(1-shade)
        im = im.rotate(angle*180/math.pi, resample=Image.Resampling.BICUBIC, expand=True)
        BOARD["overlay"](back, im, (round(center[0]-im.width/2),round(center[1]-im.height/2)))

    def apply(self, back, layer):
        rgba = np.array(layer.resize(SIZE,HQ))
        alpha = Image.fromarray(rgba[:,:,3])
        pigment = np.int16(rgba[:,:,:3]) + self.wash[:,:,None]
        back.paste(Image.fromarray(np.uint8(np.clip(pigment,0,255))),(0,0),alpha)

    @staticmethod
    def fresh():
        return Image.new("RGBA", (W*AA,H*AA))

    def lift(self, back, f):
        lift = ease((f-25)/40)
        ready = ease((f-4)/19)
        walk = ease((f-69)/38)
        shift = ease((f-70)/21)
        s = 1.34
        hip = (366-24*ready+22*lift+112*walk, 428+42*ready-96*lift+4*math.sin(walk*math.pi))
        lean = .35+.48*ready-.72*lift
        pos = (574-37*lift+110*walk, 522-127*lift+3*math.sin(walk*math.tau))
        # The lower hand first reaches around the left rim, then takes its load.
        near = (pos[0]-113-34*(1-ready),pos[1]+38-45*(1-ready))
        far = (pos[0]+83-104*(1-ready),pos[1]-37-17*(1-ready))
        swing = 29*math.sin(math.pi*clamp((f-68)/22))
        second_swing = 24*math.sin(math.pi*clamp((f-88)/22))
        feet = [(295+115*ease((f-88)/19),652-second_swing),(377+112*shift,641-swing)]
        self.shadow(back, (sum(p[0] for p in feet)*.5+21,652),(115,19),126)
        self.shadow(back, (pos[0]+10,587),(104,9),round(151-124*lift))
        ink = self.fresh()
        rig = porter(ink,hip,s,lean,feet,near,far,blink=f in range(61,64))
        self.apply(back,ink)
        self.cargo(back,pos,252,-.065*lift+.035*math.sin(walk*math.tau), .025)
        ink = self.fresh()
        # Move the two hands with the prop once the grip settles.
        rig = (rig[0],rig[1],Painter(ink,hip,s))
        porter_front(ink,rig,near,far,pos,s)
        self.apply(back,ink)

    def cross(self, back, f):
        u = f/(FRAMES-1)
        step = u*3.0
        s = .84 + u*.27
        bob = -4.5*math.sin(step*math.tau)**2
        hip = (432+551*u,411+113*u+bob)
        lean = .10 + .04*math.cos(step*math.tau)
        pos = (hip[0]+123*s,hip[1]-33*s+2.7*math.sin(step*math.tau))
        near = (pos[0]-86*s,pos[1]+35*s)
        far = (pos[0]+72*s,pos[1]-33*s)
        feet = []
        for offset in (0,.5):
            cycle = step + offset
            phase = cycle % 1
            stride = 181
            planted_x = 450+stride*(math.floor(cycle)-offset)
            swing = clamp((phase-.47)/.53)
            feet.append((planted_x+stride*ease(swing),
                         539+41*(math.floor(cycle)-offset+ease(swing))-25*math.sin(math.pi*swing)))
        self.shadow(back,(hip[0]+20,hip[1]+130*s),(85*s,14*s),113)
        amber = .15 + .13*ease((u-.42)/.58)
        ink = self.fresh()
        rig = porter(ink,hip,s,lean,feet,near,far,gate=True,tone=amber,blink=f in range(63,66))
        self.apply(back,ink)
        self.cargo(back,pos,205*s,-.045+math.sin(step*math.tau)*.021, .06+amber*.24)
        ink = self.fresh()
        porter_front(ink,(rig[0],rig[1],Painter(ink,hip,s,tone=amber)),near,far,pos,s,amber)
        self.apply(back,ink)

    def receive(self, back, f):
        enter = ease(f/47)
        place = ease((f-29)/37)
        release = ease((f-63)/21)
        look = ease((f-8)/21) * (1-ease((f-71)/20))
        touch = ease((f-24)/26)
        return_hand = ease((f-69)/23)
        hip = (354+110*enter-18*release,515+26*place)
        scale = 1.42
        pos = (481+144*enter+16*place,453+65*place)
        near = (pos[0]-111-(31*release),pos[1]+35+15*release)
        far = (pos[0]+89-36*release,pos[1]-37+63*release)
        collar = (1003-81*look,350+12*look)
        receiver = between((941,553),(pos[0]+111,pos[1]-3),touch)
        receiver = between(receiver,(868,554),return_hand)
        writing = ease((f-81)/15)
        pen_up = ease((f-10)/16)*(1-writing)
        writing_shift = ease((f-95)/12)
        pen = (1024-41*look+22*writing_shift,526-25*pen_up+5*writing_shift)
        ink = self.fresh()
        rig = porter(ink,hip,scale,.12+.18*place,None,near,far,tone=.09,blink=f in range(74,77))
        clerk(ink,collar,1.47,look,receiver,pen,-.37+.38*look,.32+.65*look,blink=f in range(74,77))
        self.apply(back,ink)
        BOARD["overlay"](back,self.table)
        self.shadow(back,(pos[0]+17,577),(134,12),round(38+91*place))
        self.cargo(back,pos,256,(-.057+place*.057), .10)
        BOARD["overlay"](back, self.ledger, (810,516))
        ink = self.fresh()
        porter_front(ink,(rig[0],rig[1],Painter(ink,hip,scale,tone=.09)),near,far,pos,scale,.09,release)
        clerk(ink,collar,1.47,look,receiver,pen,-.37+.38*look,.32+.65*look,top=True)
        far_arm = Painter(ink)
        shoulder = (collar[0]+69,collar[1]+41)
        elbow = (collar[0]+73,465)
        limb(far_arm,shoulder,elbow,pen,(23,20,11), (SKIN,SHADE,LIGHT), LINEN)
        pen_painter = Painter(ink, pen, 1, -1, .18)
        pen_painter.stroke([(-5,-38),(1,-11),(10,30)], (69,43,32), 3.6, False)
        pen_painter.stroke([(-5,-38),(1,-11),(9,27)], (206,150,74), 1.6, False)
        hand(ink,pen,1.14,-.12,-1,.16)
        self.apply(back,ink)

    def frame(self, shot, frame):
        back = self.plates[shot].copy()
        render = {"A":self.lift,"B":self.cross,"C":self.receive}[shot]
        render(back,frame)
        return Image.fromarray(np.uint8(np.clip(np.asarray(back,dtype=np.int16)+self.grain,0,255)))


def output(name):
    path = (HERE / name).resolve()
    if path.parent != HERE or path.exists():
        raise FileExistsError(f"Expected an unused output path inside {HERE}: {path}")
    return path


def render(art, shot):
    path = output(f"{NAMES[shot]}.mp4")
    args = [str(FFMPEG.resolve()), "-nostdin", "-n", "-v", "warning", "-f", "rawvideo", "-pix_fmt",
            "rgb24", "-s", "1280x720", "-framerate", "24", "-i", "pipe:0", "-an", "-c:v", "libx264",
            "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", str(path)]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as encoder:
        for f in range(FRAMES):
            encoder.stdin.write(art.frame(shot,f).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError(f"FFmpeg failed to encode {path}")
    print(path, flush=True)


def previews(art, shots):
    frames = (0,23,45,67,86,107)
    size = (427,240)
    for shot in shots:
        canvas = Image.new("RGB", (size[0]*3,size[1]*2))
        for index,f in enumerate(frames):
            pose = art.frame(shot,f).resize(size,HQ)
            canvas.paste(pose, (size[0]*(index%3),size[1]*(index//3)))
        canvas.save(output(f"{NAMES[shot]}-poses.jpg"), quality=94)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("shots", choices=NAMES, nargs="+")
    cli.add_argument("--previews",action="store_true")
    args = cli.parse_args()
    art = OpeningArt()
    if args.previews:
        previews(art,args.shots)
    else:
        for shot in args.shots:
            render(art,shot)
