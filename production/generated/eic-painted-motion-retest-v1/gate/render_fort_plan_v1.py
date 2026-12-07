"""Render a river-to-Fort William editorial insert from the original EIC-A02 scan."""

import math
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont


OUT = Path(__file__).resolve().parent
ROOT = Path(r"D:\history-indian-subcontinent").resolve(strict=True)
GENERATED = ROOT / "production/generated"
assert OUT == GENERATED / "eic-painted-motion-retest-v1/gate"
PLAN = GENERATED / "assets/eic_shortlist_20261127/EIC-A02_calcutta_plan_1756_pd.png"
FFMPEG = GENERATED / "validation/qa_dir05c_slice_v3_20261129_v1/ffmpeg-portable.exe"
VIDEO = OUT / "fort-william-river-plan-v1.mp4"
REVIEW = OUT / "fort-william-river-plan-phone-v1.jpg"
WIDTH, HEIGHT = 1280, 720
FPS, FRAMES = 24, 71
FONT = ImageFont.load_default(34)
EDGE = (144, 72, 44)
INK = (48, 43, 34)

# Fort envelope from the documented source trace for plan legend item a.
# Coordinates are in the 1500-pixel-wide source preview, east up as engraved.
FORT = [
    (856, 494), (871, 499), (871, 504), (922, 501), (922, 498),
    (925, 498), (925, 503), (931, 503), (931, 499), (946, 499),
    (946, 502), (965, 500), (965, 495), (981, 490), (981, 507),
    (975, 507), (975, 557), (979, 557), (980, 570), (967, 568),
    (966, 561), (871, 550), (871, 557), (858, 562), (858, 548),
    (864, 545), (864, 510), (856, 507),
]


def ease(start, end, frame):
    value = min(1, max(0, (frame - start) / (end - start)))
    return value * value * (3 - 2 * value)


def indicator(progress):
    # This curved leader ends in open water, offshore from the fort envelope.
    # Its purpose is to direct attention to the landmark from the printed river.
    return (747 + 173 * progress, 666 - 27 * progress - 46 * progress**2)


def draw_frame(source, frame):
    push = ease(0, 62, frame)
    crop_width = 870 - 35 * push
    left = 300 + 18 * push
    top = 251 + 18 * push
    crop_scale = crop_width / WIDTH
    source_scale = source.width / 1500
    image = source.transform(
        (WIDTH, HEIGHT), Image.Transform.AFFINE,
        (crop_scale * source_scale, 0, left * source_scale,
         0, crop_scale * source_scale, top * source_scale),
        Image.Resampling.BICUBIC,
    ).convert("RGBA")

    def screen(point):
        x, y = point
        return (x - left) / crop_scale, (y - top) / crop_scale

    graphics = Image.new("RGBA", image.size)
    draw = ImageDraw.Draw(graphics)
    reveal = ease(8, 44, frame)
    trace = ease(32, 53, frame)
    if trace:
        envelope = [screen(point) for point in FORT]
        draw.line(envelope + [envelope[0]], fill=(*EDGE, round(213 * trace)), width=3, joint="curve")
    if reveal:
        for start in range(0, 100, 10):
            begin = start / 100
            end = min(reveal, (start + 5.8) / 100)
            if end > begin:
                draw.line([screen(indicator(begin)), screen(indicator(end))], fill=(*EDGE, 239), width=4)
        tip = screen(indicator(reveal))
        behind = screen(indicator(max(0, reveal - 0.03)))
        direction = math.atan2(tip[1] - behind[1], tip[0] - behind[0])
        fins = [(tip[0] - 17 * math.cos(direction + angle), tip[1] - 17 * math.sin(direction + angle))
                for angle in (-0.56, 0.56)]
        draw.line([fins[0], tip, fins[1]], fill=(*EDGE, 249), width=4, joint="curve")
    label = ease(39, 56, frame)
    if label:
        draw.text(screen((1005, 635)), "Fort William", fill=(*INK, round(250 * label)),
                  font=FONT, anchor="mm", stroke_width=1, stroke_fill=(247, 236, 207, round(210 * label)))
    return Image.alpha_composite(image, graphics).convert("RGB")


def render():
    for path in (PLAN, FFMPEG):
        assert path.resolve(strict=True).is_relative_to(ROOT)
    if VIDEO.exists() or REVIEW.exists():
        raise FileExistsError("Use fresh versioned names for another render")
    with Image.open(PLAN) as scan:
        source = ImageEnhance.Contrast(scan.convert("RGB")).enhance(1.12)

    ffmpeg = [FFMPEG, "-n", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
              "-video_size", f"{WIDTH}x{HEIGHT}", "-framerate", str(FPS), "-i", "pipe:0", "-an", "-c:v",
              "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", VIDEO]
    phone = Image.new("RGB", (1170, 219))
    with subprocess.Popen(ffmpeg, cwd=OUT, stdin=subprocess.PIPE) as output:
        for frame in range(FRAMES):
            picture = draw_frame(source, frame)
            output.stdin.write(picture.tobytes())
            if frame in (0, 31, 70):
                slot = (0, 31, 70).index(frame)
                phone.paste(picture.resize((390, 219), Image.Resampling.LANCZOS), (390 * slot, 0))
        output.stdin.close()
        if output.wait() != 0:
            raise RuntimeError("FFmpeg encoding failed")
    with REVIEW.open("xb") as output:
        phone.save(output, "JPEG", quality=95, subsampling=0)


if __name__ == "__main__":
    render()
