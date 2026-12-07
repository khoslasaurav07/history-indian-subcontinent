"""Prepare the editor's 16:9 plates from the retained artwork and portrait."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RUNS = HERE.parent / "comfyui-local-v1/runs"
SIZE = (1280, 720)


def checked(path):
    resolved = path.resolve()
    if not resolved.is_relative_to(ROOT):
        raise ValueError(f"Path escapes the project: {path}")
    return resolved


def load(path):
    with Image.open(checked(path)) as image:
        return image.convert("RGB")


def save(image, name):
    with checked(HERE / name).open("xb") as output:
        image.save(output, format="PNG")


def fort_plates():
    wide = load(RUNS / "20261207T033600Z-4c54dba9/internal-composition_00001_.png")
    wide = wide.crop((34, 23, 1186, 671)).resize(SIZE, Image.Resampling.LANCZOS)
    save(wide, "fort-counting-house.png")

    accounts = load(RUNS / "20261207T033717Z-7993365d/internal-composition_00001_.png")
    accounts = accounts.crop((0, 0, 1216, 684)).resize(SIZE, Image.Resampling.LANCZOS)
    save(accounts, "company-ledger.png")


def farrukhsiyar():
    portrait = load(HERE / "source-farrukhsiyar-portrait.jpg")
    # Let the intact painted folio carry the historical identification. The soft
    # surrounding wash uses the folio's own texture, tinted as editorial design.
    wash = ImageOps.fit(portrait, SIZE, Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(62))
    wash = Image.blend(wash, Image.new("RGB", SIZE, "#172c29"), 0.86)
    shade = Image.new("RGBA", SIZE)
    shade_draw = ImageDraw.Draw(shade)
    for y in range(SIZE[1]):
        fade = round(55 * ((y / SIZE[1]) ** 2))
        shade_draw.line((0, y, SIZE[0], y), fill=(10, 20, 18, fade))
    wash.paste(shade, mask=shade.getchannel("A"))

    height = 660
    width = round(portrait.width * height / portrait.height)
    portrait = portrait.resize((width, height), Image.Resampling.LANCZOS)
    x, y = 700, (SIZE[1] - height) // 2
    edge = ImageDraw.Draw(wash)
    edge.rectangle((x - 2, y - 2, x + width + 1, y + height + 1), fill="#a68c5e")
    wash.paste(portrait, (x, y))
    save(wash, "farrukhsiyar-court.png")


if __name__ == "__main__":
    fort_plates()
    farrukhsiyar()
