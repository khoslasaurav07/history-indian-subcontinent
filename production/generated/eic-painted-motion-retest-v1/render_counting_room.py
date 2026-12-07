"""Make one interior shot from the painted clerk and photographic-style painted plates."""
from pathlib import Path
import math
import runpy
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter


HERE = Path(__file__).resolve().parent
GEN = HERE.parent
ROOT = GEN.parents[1]
FPS = 24
SIZE = (1280, 720)
HQ = Image.Resampling.LANCZOS
board = runpy.run_path(str(GEN / "eic-bale-gate-board-v1/build_board_v2.py"))
opening = runpy.run_path(str(GEN / "eic-bale-intro-30-v1/assemble.py"))


def ramp(x):
    x = max(0., min(1., x))
    return x * x * (3 - 2*x)


def grade(layer, exposure, color):
    rgb = ImageEnhance.Color(layer.convert("RGB")).enhance(color)
    rgb = ImageEnhance.Brightness(rgb).enhance(exposure)
    rgb.putalpha(layer.getchannel("A"))
    return rgb


def render():
    master = GEN / "eic-detailed-opening-v1"
    with Image.open(master / "landing.png") as im:
        landing = im.convert("RGBA")
    with Image.open(master / "sailboat.png") as im:
        boat = im.convert("RGBA")
    with Image.open(GEN / "eic-opening-detailed-v3-pictures/fort-counting-house.png") as im:
        # Only the architectural upper wall and curtain. The lowest sampled point
        # is above the first person's turban in this background source.
        room = im.convert("RGB").crop((0,4,820,390)).resize(SIZE,HQ)
        room = ImageEnhance.Color(room).enhance(.77).filter(ImageFilter.GaussianBlur(2.3))
    clerk = grade(board["clerk_at_book"](landing), .93, .91)
    # Trace the edges of the original turban, curls, nose and shoulder where
    # pale river architecture previously showed through the loose board matte.
    profile = [(0,313),(16,299),(39,285),(76,275),(110,270),(127,268),
               (125,258),(128,247),(127,237),(125,232),(131,222),(139,216),
               (133,216),(133,205),(136,197),(135,190),(140,179),(145,171),
               (141,164),(140,160),(136,159),(136,155),(132,152),(130,145),
               (126,142),(126,136),(130,130),(135,126),(128,120),(129,112),
               (134,106),(139,104),(145,106),(145,93),(147,84),(152,78),
               (153,70),(160,62),(167,50),(175,43),(191,42),(198,37),
               (206,34),(214,33),(224,31),(232,33),(244,25),(255,23),
               (259,24),(265,31),(274,29),(283,31),(292,40),(294,43),
               (315,48),(328,52),(336,57),(341,69),(343,72),(351,74),
               (362,79),(367,84),(367,96),(377,101),(388,111),(392,119),
               (393,133),(397,140),(398,147),(393,155),(394,163),(397,173),
               (397,185),(394,194),(385,201),(377,203),(372,212),(369,219),
               (357,229),(359,234),(366,237),(368,245),(367,251),(361,258),
               (356,261),(374,263),(385,268),(391,274),(407,279),(426,289),
               (430,306),(439,316),(449,330),(462,351),(480,377),(500,403),
               (500,820),(-230,820),(-230,313)]
    matte=Image.new("L",clerk.size)
    ImageDraw.Draw(matte).polygon([(196+x,y-16) for x,y in profile],fill=255)
    # At the low shoulder the original matte already defines the complete sleeve.
    clerk.putalpha(ImageChops.multiply(clerk.getchannel("A"),matte.filter(ImageFilter.GaussianBlur(.65))))
    parcel = grade(board["v1"].source_props(boat,landing)[1], .80, .91)
    # Original countertop, in a low-angle foreground with the clerk behind it.
    wood = landing.crop((693,815,1667,938)).resize((1280,164),HQ).convert("RGB")
    wood = ImageEnhance.Brightness(wood).enhance(.70)
    room.paste(wood,(0,556))
    drop = Image.new("RGBA",SIZE)
    draw = ImageDraw.Draw(drop)
    draw.ellipse((512,624,1294,705),fill=(49,26,13,105))
    draw.ellipse((-151,608,464,717),fill=(49,26,13,128))
    room.paste(drop.filter(ImageFilter.GaussianBlur(13)),(0,0),drop.getchannel("A").filter(ImageFilter.GaussianBlur(13)))
    actor_scale = .93
    actor = clerk.resize((round(clerk.width*actor_scale),round(clerk.height*actor_scale)),HQ)
    parcel = parcel.resize((547,288),HQ)
    # Local pen movement in original-master coordinates. The face and both
    # sleeves retain their painted anatomy throughout the take.
    nib=(1224-976,683-128)
    xs=[0,*range(45,390,13),clerk.width]
    ys=[0,*range(312,630,13),clerk.height]
    for f in range(78):
        t=f/77
        focus=ramp((t-.05)/.50)
        travel=ramp(t)
        pen_move=ramp((t-.43)/.49)
        def src(x,y):
            w=math.exp(-((x-(nib[0]-26))/85)**4-((y-(nib[1]-52))/105)**4)
            return (x-13*pen_move*w,y+(2.1*math.sin(13*pen_move)+1.2*pen_move)*w)
        mesh=[((x,y,r,b),(*src(x,y),*src(x,b),*src(r,b),*src(r,y)))
              for x,r in zip(xs,xs[1:]) for y,b in zip(ys,ys[1:])]
        layer=clerk.transform(clerk.size,Image.Transform.MESH,mesh,Image.Resampling.BICUBIC)
        layer=layer.resize(actor.size,HQ)
        if focus<.999:
            layer=layer.convert("RGBa").filter(ImageFilter.GaussianBlur(2.6*(1-focus))).convert("RGBA")
        frame=room.copy()
        # The source drawing ends at the clerk's right sleeve. Keep that edge
        # past the camera boundary while retaining his complete turban.
        x,y=1285-actor.width,round(32-2*travel)
        frame.paste(layer,(x,y),layer)
        near=parcel.convert("RGBa").filter(ImageFilter.GaussianBlur(.6+2.4*focus)).convert("RGBA")
        frame.paste(near,(round(-125-14*travel),435),near)
        yield frame


if __name__ == "__main__":
    opening["write_video"](HERE/"counting-room-painted-v2.mp4",render())
