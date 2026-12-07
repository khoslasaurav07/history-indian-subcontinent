"""Prepare editorial plates for the source-led v3 assembly."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ART = HERE.parent / "eic-opening-detailed-v3-pictures"


def save(im, name):
    with (ART / name).open("xb") as out:
        im.save(out, format="PNG")


def label(draw, x, y, text, size, color):
    draw.text((x, y), text, font=ImageFont.load_default(size=size), fill=color)


interior = Image.open(ART / "fort-counting-house.png").convert("RGB")
interior = interior.crop((282, 154, 1274, 712)).resize((1280, 720), Image.Resampling.LANCZOS)
draw = ImageDraw.Draw(interior)
draw.rounded_rectangle((44, 40, 383, 93), radius=4, fill="#30352e")
label(draw, 60, 52, "Inside Fort William", 30, "#fff6e6")
save(interior, "inside-fort-v3.png")

source = Image.open(HERE.parent / "assets/eic_shortlist_20261127/EIC-A01_fort_william_1754_rijksmuseum_cc0.jpg")
plate = Image.new("RGB", (1280, 720), "#f3e5cd")
detail = source.crop((1600, 2150, 6440, 3950)).resize((1280, 476), Image.Resampling.LANCZOS)
plate.paste(detail, (0, 0))
draw = ImageDraw.Draw(plate)
label(draw, 60, 502, "Fort William, Calcutta  /  1754", 26, "#655445")
label(draw, 56, 541, "East India Company", 62, "#2d3530")
label(draw, 60, 638, "Jan van Ryne  ·  Rijksmuseum", 23, "#655445")
save(plate, "company-engraving-v3.png")

emperor = Image.open(ART / "farrukhsiyar-court.png").convert("RGB")
draw = ImageDraw.Draw(emperor)
draw.rectangle((66, 265, 139, 269), fill="#caa670")
label(draw, 64, 291, "Mughal emperor", 37, "#ead7ae")
label(draw, 60, 345, "Farrukhsiyar", 65, "#fff7e7")
label(draw, 64, 452, "Trading privileges, 1717", 32, "#e3ddce")
save(emperor, "emperor-titled-v3.png")
