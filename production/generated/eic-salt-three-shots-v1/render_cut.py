"""Render or verify the local, silent EIC salt-counter continuity candidate."""

import argparse
import hashlib
import re
import subprocess
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
EPISODE = ROOT / "episodes" / "east-india-company"
FFMPEG = ROOT / "production/generated/validation/qa_dir05c_slice_v3_20261129_v1/ffmpeg-portable.exe"
SOURCES = (
    EPISODE / "SALT-COUNTER-STILL-01-v1.png",
    EPISODE / "SALT-COUNTER-ANGLE-v1.png",
    EPISODE / "SALT-COUNTER-STILL-02-v1.png",
)
DELIVERY = EPISODE / "SALT-COUNTER-THREE-SHOTS-v1.mp4"
FPS = 24
DISSOLVE = 8
SHOT_FRAMES = (90, 78, 92)
TOTAL_FRAMES = sum(SHOT_FRAMES) - DISSOLVE


def local_path(path):
    resolved = path.resolve()
    if not resolved.is_relative_to(ROOT):
        raise ValueError(f"Path is outside the repository: {resolved}")
    return str(resolved)


def camera(index, first, last, x_anchor, y_anchor):
    frames = SHOT_FRAMES[index]
    zoom = f"{first}+({last}-{first})*(1-cos(PI*on/{frames - 1}))/2"
    x = f"(iw-iw/zoom)*{x_anchor}"
    y = f"(ih-ih/zoom)*{y_anchor}"
    return (
        f"[{index}:v]scale=3840:2160:force_original_aspect_ratio=increase:"
        "flags=lanczos:out_color_matrix=bt709,format=yuv444p,crop=3840:2160,"
        f"zoompan=z='{zoom}':x='{x}':y='{y}':d={frames}:s=1280x720:fps={FPS},"
        f"setsar=1,settb=1/{FPS}[shot{index}]"
    )


def ffmpeg(*args):
    return subprocess.run(
        [local_path(FFMPEG), "-hide_banner", "-nostdin", *args],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True, encoding="utf-8", errors="replace",
    )


def render(outfile):
    if outfile.exists():
        raise FileExistsError(f"Already exists: {outfile}. Choose a new output filename.")

    inputs = []
    for path in SOURCES:
        if not path.is_file():
            raise FileNotFoundError(path)
        inputs.extend(("-i", local_path(path)))

    dissolve_at = (SHOT_FRAMES[0] - DISSOLVE) / FPS
    first_two = sum(SHOT_FRAMES[:2]) - DISSOLVE
    filters = ";".join((
        camera(0, 1.010, 1.065, 0.48, 0.58),
        camera(1, 1.040, 1.018, 0.56, 0.46),
        camera(2, 1.015, 1.060, 0.35, 0.43),
        f"[shot0][shot1]xfade=transition=fade:duration={DISSOLVE / FPS:.9f}:"
        f"offset={dissolve_at:.9f},trim=end_frame={first_two},setpts=PTS-STARTPTS[pair]",
        "[pair][shot2]concat=n=2:v=1:a=0,format=yuv420p[out]",
    ))
    started = time.perf_counter()
    ffmpeg(
        "-n", *inputs, "-filter_complex_threads", "3", "-filter_complex", filters,
        "-map", "[out]", "-an", "-sn", "-dn", "-c:v", "libx264", "-preset", "medium",
        "-crf", "17", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries",
        "bt709", "-color_trc", "bt709", "-r", str(FPS), "-movflags", "+faststart",
        local_path(outfile),
    )
    print(f"Encode elapsed: {time.perf_counter() - started:.2f} s")


def verify(outfile):
    started = time.perf_counter()
    result = ffmpeg(
        "-xerror", "-progress", "pipe:1", "-i", local_path(outfile),
        "-vf", "blackdetect=d=0:pix_th=0.10:pic_th=0.98",
        "-an", "-f", "null", "-",
    )
    source_description = result.stderr.split("Stream mapping:", maxsplit=1)[0]
    streams = re.findall(r"^\s*Stream #0:\d+.*$", source_description, re.MULTILINE)
    frames = re.findall(r"^frame=(\d+)$", result.stdout, re.MULTILINE)
    expected = all((
        len(streams) == 1,
        bool(re.search(r"Video: h264\b.*\b1280x720\b.*\b24 fps\b", source_description)),
        bool(frames) and int(frames[-1]) == TOTAL_FRAMES,
        "black_start:" not in result.stderr,
    ))
    if not expected:
        raise RuntimeError(result.stderr + result.stdout)
    print(f"Decode elapsed: {time.perf_counter() - started:.2f} s")
    print(f"Decoded {frames[-1]} frames at {FPS} fps ({TOTAL_FRAMES / FPS:.3f} s)")
    print(streams[0].strip())
    print("Black detection: no frame reached 98% near-black pixels")
    for path in (*SOURCES, outfile):
        with Path(local_path(path)).open("rb") as source:
            digest = hashlib.file_digest(source, "sha256").hexdigest()
        print(f"SHA-256 {digest}  {path.name}")
    print(f"Output bytes: {outfile.stat().st_size}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-only", action="store_true")
    parser.add_argument("--output", type=Path, default=DELIVERY)
    args = parser.parse_args()
    try:
        if not args.verify_only:
            render(args.output)
        verify(args.output)
    except subprocess.CalledProcessError as exc:
        parser.exit(exc.returncode, exc.stderr)


if __name__ == "__main__":
    main()
