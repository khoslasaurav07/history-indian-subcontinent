"""Assemble the narrated opening from timed acting clips and the original river artwork."""
import argparse
import json
import math
import runpy
import subprocess
import wave
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SIZE = (1280, 720)
FPS = 24
legacy = runpy.run_path(str(HERE.parent / "eic-detailed-opening-v1/render.py"))
board = runpy.run_path(str(HERE.parent / "eic-bale-gate-board-v1/build_board.py"))
ffmpeg = legacy["ffmpeg"]
Camera = legacy["Camera"]


def local(path):
    path = path.resolve()
    path.relative_to(ROOT)
    return path


def marked_boat():
    boat = legacy["Sailboat"]()
    with Image.open(board["V2"] / "sailboat.png") as source:
        painted = board["patch"](
            source.convert("RGBA"),
            [(1145, 584), (1196, 580), (1206, 628), (1153, 633), (1147, 619)],
            [((1154 + i * 12, 586), (1157 + i * 12, 594)) for i in range(4)],
        )
    bounds = painted.getchannel("A").point(lambda x: 255 if x > 18 else 0).getbbox()
    left, top, right, bottom = bounds
    painted = painted.crop((max(0, left-3), max(0, top-3), min(right+3, painted.width), min(bottom+3, painted.height)))
    painted = painted.resize(boat.image.size, Image.Resampling.LANCZOS)
    painted.putalpha(boat.image.getchannel("a"))
    boat.image = painted.convert("RGBa")
    return boat


def render_setting(kind, count):
    scene = legacy["Opening"]()
    boat = marked_boat() if kind in ("river", "cargo") else None
    for i in range(count):
        t = i / FPS
        if kind == "river":
            frame = scene.river.view(Camera(1, .5, .5), t)
            boat.composite(frame, t, 345, 609, 600, wake=.12)
        elif kind == "cargo":
            frame = scene.river.view(Camera(1.32, .55, .52), t)
            boat.composite(frame, t, 546, 631, 1308, wake=.12)
        elif kind == "gate_return":
            u = legacy["smooth"](i/max(1, count-1))
            frame = scene.river.view(Camera(2.67-.38*u, .64, .62), t, strength=.6)
        else:
            u = legacy["smooth"](i/max(1, count-1))
            frame = scene.river.view(Camera(1.52 + .065*u, .63, .60), t, strength=.84)
        yield frame


def write_video(path, frames, audio=None):
    path = local(path)
    if path.exists():
        raise FileExistsError(path)
    cmd = ffmpeg("-n", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x720",
                 "-r", FPS, "-i", "pipe:0")
    if audio:
        cmd += ["-i", str(local(audio)), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-c:v","libx264","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",
            "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",
            "-movflags","+faststart",str(path)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for picture in frames:
            encoder.stdin.write(picture if isinstance(picture,bytes) else picture.tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("Video encoder failed")


def clip_frames(path, count, source_count, first=0, last=None):
    # Sample the full acting interval, retaining endpoints even on a shorter edit.
    last = source_count - 1 if last is None else last
    indices = [round(first + (last-first)*i/max(1,count-1)) for i in range(count)]
    byte_count = SIZE[0]*SIZE[1]*3
    with subprocess.Popen(ffmpeg("-v","error","-i",local(path),"-an","-pix_fmt","rgb24",
                                 "-f","rawvideo","pipe:1"), stdout=subprocess.PIPE) as decoder:
        index = 0
        for n in range(source_count):
            raw = decoder.stdout.read(byte_count)
            if len(raw) != byte_count:
                raise ValueError(f"Short source {path} at {n}")
            while index < len(indices) and indices[index] == n:
                yield raw
                index += 1
        if decoder.stdout.read(1) or decoder.wait() or index != count:
            raise ValueError(f"Source length mismatch in {path}")


def emperor_frames(count):
    # A complete period portrait. The slow change in size retains the whole painted border.
    with Image.open(board["PORTRAIT"]) as source:
        portrait = source.convert("RGB")
    with Image.open(HERE.parent / "eic-opening-detailed-v3-pictures/farrukhsiyar-court.png") as source:
        background = source.convert("RGB").crop((0,0,600,720)).resize(SIZE)
    type_layer = background.copy()
    pen = ImageDraw.Draw(type_layer)
    pen.line((80,277,150,277),fill="#c6a371",width=3)
    pen.text((78,302),"Mughal emperor",font=ImageFont.load_default(size=30),fill="#e3cba3")
    pen.text((75,343),"Farrukhsiyar",font=ImageFont.load_default(size=58),fill="#fff2dd")
    pen.text((78,435),"Trade privileges, 1717",font=ImageFont.load_default(size=27),fill="#e3dccc")
    for i in range(count):
        h = 640 + round(12 * legacy["smooth"](i/max(count-1,1)))
        w = round(portrait.width * h / portrait.height)
        x, y = 935-w//2, (720-h)//2
        frame = type_layer.copy()
        ImageDraw.Draw(frame).rectangle((x-2,y-2,x+w+1,y+h+1),fill="#b79462")
        frame.paste(portrait.resize((w,h), Image.Resampling.LANCZOS), (x,y))
        yield frame


def ledger_frames(count, pen_on_right=False):
    # Work within the existing hand and page. Pin the sleeve to the table side
    # while the fingertips and pen draw one small entry in the open ledger.
    with Image.open(board["V2"] / "landing.png") as source:
        desk = source.convert("RGB").crop((920,440,1672,940))
    nib = (304,244)
    caption = Image.new("RGBA", SIZE, (0,0,0,0))
    caption_draw = ImageDraw.Draw(caption)
    for y in range(538, SIZE[1]):
        opacity = round(183 * ((y-538)/(SIZE[1]-538))**.86)
        caption_draw.line((0,y,SIZE[0],y), fill=(32,23,17,opacity))
    caption_draw.text((61,618), "East India Company", font=ImageFont.load_default(size=43),
                      fill=(255,244,223,255), stroke_width=1, stroke_fill=(77,53,37,210))
    strokes = [(0,0),(3,-1),(4,-3),(5,0),(8,-1),(10,-3),(11,-1),
               (13,-2),(16,-2),(18,-4),(19,-2),(22,-3),(26,-4)]
    xs = sorted(set([0,desk.width,*range(72,481,14)]))
    ys = sorted(set([0,desk.height,*range(20,315,12)]))
    def pin(x,y):
        side = math.exp(-((x-258)/104)**4)
        vertical = math.exp(-((y-176)/121)**6)
        return side*vertical
    for i in range(count):
        u = min(1.,max(0.,(i/max(count-1,1)-.06)/.75))*(len(strokes)-1)
        j = min(int(u),len(strokes)-2)
        a,b = strokes[j:j+2]
        dx,dy = (a[k]+(b[k]-a[k])*(u-j) for k in (0,1))
        lift = max(0.,(i/max(count-1,1)-.84)/.16)*3
        def point(x,y):
            w = pin(x,y)
            return x-dx*w, y-(dy-lift)*w
        mesh = [((l,t,r,b),(*point(l,t),*point(l,b),*point(r,b),*point(r,t)))
                for l,r in zip(xs,xs[1:]) for t,b in zip(ys,ys[1:])]
        art = desk.transform(desk.size,Image.Transform.MESH,mesh,Image.Resampling.BICUBIC)
        weight=pin(*nib)
        path = [(nib[0]+sx*weight,nib[1]+sy*weight) for sx,sy in [*strokes[:j+1],(dx,dy)]]
        if len(path)>1:
            ImageDraw.Draw(art).line(path,fill=(83,62,47),width=1)
        framed = art.crop((97,95,609,383)).resize(SIZE, Image.Resampling.LANCZOS)
        if pen_on_right:
            framed = framed.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        framed.paste(caption, (0,0), caption)
        yield framed


def final_frames(shots):
    frame = 0
    for shot in shots:
        end = shot["end_frame"]
        count = end - frame
        if count <= 0:
            raise ValueError("Shot boundaries must increase")
        if shot["kind"] == "portrait":
            yield from emperor_frames(count)
        elif shot["kind"] == "ledger":
            yield from ledger_frames(count, shot.get("pen_on_right",False))
        else:
            yield from clip_frames(HERE / shot["file"], count, shot["source_frames"],
                                   shot.get("first",0), shot.get("last"))
        frame = end


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["prepare","gate_return","final"])
    parser.add_argument("edit", nargs="?")
    args = parser.parse_args()
    if args.mode == "prepare":
        for kind, frames in (("river",132),("cargo",54),("wall",144)):
            write_video(HERE / f"{kind}-v1.mp4",render_setting(kind,frames))
    elif args.mode == "gate_return":
        write_video(HERE / "fort-return-v1.mp4", render_setting("gate_return",152))
    else:
        spec = json.loads(local(HERE / args.edit).read_text(encoding="utf-8-sig"))
        audio = local(HERE / spec["audio"])
        with wave.open(str(audio),"rb") as voice:
            frames = round(voice.getnframes() * FPS / voice.getframerate())
        assert spec["shots"][-1]["end_frame"] == frames
        write_video(ROOT / "episodes/east-india-company" / spec["output"], final_frames(spec["shots"]),audio)
