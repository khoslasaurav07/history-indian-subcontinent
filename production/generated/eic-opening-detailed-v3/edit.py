"""Cut the six-sentence opening to the delivered guide read, at 24 fps."""
from pathlib import Path
import json
import math
import runpy
import subprocess
import sys
import wave

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ART = HERE.parent / "eic-opening-detailed-v3-pictures"
base = runpy.run_path(str(HERE.parent / "eic-detailed-opening-v1/render.py"))
SIZE = (1280, 720)
FPS = 24


def plate(path):
    with Image.open(base["local"](path)) as im:
        image = im.convert("RGB")
    if image.size == SIZE:
        return image
    # Preserve the entire composition, including original headroom.
    image.thumbnail(SIZE, Image.Resampling.LANCZOS)
    matte = Image.new("RGB", SIZE, "#28261f")
    matte.paste(image, ((SIZE[0] - image.width) // 2, (SIZE[1] - image.height) // 2))
    return matte


def identification(im, name, subhead):
    im = im.copy()
    overlay = Image.new("RGBA", SIZE)
    draw = ImageDraw.Draw(overlay)
    for y in range(510, 720):
        draw.line((0, y, 1279, y), fill=(16, 24, 23, round(194 * ((y - 510) / 209) ** .8)))
    draw.rectangle((58, 604, 62, 679), fill="#edc180")
    draw.text((80, 600), subhead, fill="#f6dcab", font=ImageFont.load_default(size=22))
    draw.text((78, 629), name, fill="#fff6e5", font=ImageFont.load_default(size=41))
    im.paste(overlay, mask=overlay.getchannel("A"))
    return im


def encode(path, images, audio=None):
    args = base["ffmpeg"]("-n", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", "1280x720", "-r", FPS, "-i", "pipe:0")
    if audio:
        args += ["-i", str(audio), "-c:a", "aac", "-b:a", "192k"]
    args += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
             "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
             "-movflags", "+faststart", str(path)]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as process:
        for im in images:
            process.stdin.write(im.tobytes())
        process.stdin.close()
        if process.wait():
            raise RuntimeError("Encoding failed")


def exterior():
    scene = base["Opening"]()
    for i in range(7 * FPS):
        t = i / FPS
        picture = scene.river.view(base["Camera"](1.0, .5, .5), t)
        # Locked vessel and camera registration. Animate only water, sail and gentle roll.
        scene.boat.composite(picture, t, 342, 613, 567, wake=.14)
        yield picture


def movie(config):
    scene = base["Opening"]()
    interior = plate(ART / config["interior"])
    company = plate(ART / config["company"])
    emperor = plate(ART / config["emperor"])
    if config["label_company"]:
        company = identification(company, "East India Company", "Fort William, Calcutta")
    if config["label_emperor"]:
        emperor = identification(emperor, "Emperor Farrukhsiyar", "Mughal court  /  Trading privileges, 1717")
    plan = plate(HERE.parent / "eic-opening-C-fort-v1/encoded-a02-20.75sec.png")
    cuts = [round(t * FPS) for t in config["cuts"]]
    last = math.ceil(config["duration"] * FPS)
    if not 0 < cuts[0] < 7 * FPS or not all(a < b for a,b in zip(cuts, cuts[1:] + [last])):
        raise ValueError("Check the cue order and locked exterior duration.")
    # Decode the approved locked river composition at full frame rate.
    with subprocess.Popen(base["ffmpeg"]("-v", "error", "-i", HERE / "river-locked.mp4",
            "-frames:v", cuts[0], "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"),
            stdout=subprocess.PIPE) as river:
        for i in range(cuts[0]):
            yield Image.frombytes("RGB", SIZE, river.stdout.read(1280 * 720 * 3))
        if river.wait():
            raise RuntimeError("River decode failed")
    for i in range(cuts[0], last):
        if i < cuts[1]:
            yield scene.river.view(base["Camera"](1.66, .66, .60), i / FPS, strength=.65)
        elif i < cuts[2]:
            yield interior
        elif i < cuts[3]:
            yield plan
        elif i < cuts[4]:
            yield company
        else:
            yield emperor


if __name__ == "__main__":
    if sys.argv[1] == "exterior":
        encode(HERE / "river-locked.mp4", exterior())
    else:
        config = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
        encode(base["local"](ROOT / config["output"]), movie(config), base["local"](ROOT / config["audio"]))
