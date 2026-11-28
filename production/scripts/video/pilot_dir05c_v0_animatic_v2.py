"""Deterministic $0 audio-locked v0 animatic builder & self-preflight (Attempt 2/3, fast pre-scaled plates).

Preserves aborted Attempt 1 outputs in parent directory untouched and writes cleanly to v2/.
Fixes the 54 MP EIC-A04 per-frame re-decode/scale bottleneck by rasterizing each cropped/graded
base still ONCE into prepped_plates/*.png before encoding 24fps CFR shot segments (< 30s total).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import struct
import subprocess
import time
import zlib

import numpy as np

REPO_ROOT = pathlib.Path(r"D:\history-indian-subcontinent")
ASSETS_DIR = REPO_ROOT / "production" / "generated" / "assets" / "eic_shortlist_20261127"
EDL_PATH = REPO_ROOT / "director" / "pilots" / "DIR-05" / "DIR-05C-V0-EDL-v1.json"
FROZEN_WAV = (
    REPO_ROOT
    / "production"
    / "generated"
    / "validation"
    / "pilot_dir05c_voice_exec_20261127"
    / "master_v3"
    / "DIR05C_en_narration_leveled_v3.wav"
)
QA_PERIODICITY_PY = REPO_ROOT / "production" / "scripts" / "director" / "qa_audio_periodicity.py"
VENV_PY = REPO_ROOT / ".venv" / "Scripts" / "python.exe"

EXPECTED_WAV_SHA256 = "6c8d3c7f2551631f893b12a52624789bcd30dd0ccd4a7cfd3cce38e86543ee64"
EXPECTED_PLATE_SHA256 = {
    "EIC-A01": "1e1ce156b43733170fc299a6651d62ada6022ef727c439df8bc8775603839da3",
    "EIC-A02": "66ec1ad1d002fc13f4f972bfc22529cf57ff792bdac2a3000cf9a482391dae8f",
    "EIC-A04": "3b9a298429ad93c029d1ae75580c08f9d9e26c483e511352f84eb06c4266112d",
    "EIC-A07": "46af41378f201f6fca62d3f3cfb9542a02da19fd2769020ce2e00b376288ecbb",
}

A01 = ASSETS_DIR / "EIC-A01_fort_william_1754_rijksmuseum_cc0.jpg"
A02 = ASSETS_DIR / "EIC-A02_calcutta_plan_1756_pd.png"
A04 = ASSETS_DIR / "EIC-A04_rennell_dury_bihar_bengal_1776_pd.jpg"
A07 = ASSETS_DIR / "EIC-A07_west_diwani_c1818_pd.jpg"

PARENT_DIR = REPO_ROOT / "production" / "generated" / "validation" / "pilot_dir05c_v0_animatic_20261127"
OUT_DIR = PARENT_DIR / "v2"
PLATES_DIR = OUT_DIR / "prepped_plates"
OVERLAY_DIR = OUT_DIR / "assets_overlays"
TEXT_DIR = OUT_DIR / "text_blocks"
SHOTS_DIR = OUT_DIR / "shots"
AUDIO_DIR = OUT_DIR / "audio"
QC_DIR = OUT_DIR / "qc_frames"
FINAL_MP4 = OUT_DIR / "DIR05C_v0_animatic_24fps.mp4"
PADDED_WAV = AUDIO_DIR / "DIR05C_v0_audio_padded_2114f.wav"
CONCAT_LIST = SHOTS_DIR / "concat_v0.txt"
PERIODICITY_JSON = OUT_DIR / "qa_audio_periodicity_v0.json"
MANIFEST_PATH = OUT_DIR / "v0_animatic_manifest.json"

# Conservative upper bound of Attempt 1 elapsed wall time (19:21:09 -> 19:23:37 local) preserved untouched in parent dir
PRIOR_ATTEMPT_1_ABORTED_WALL_S = 148.0
STAGE_WALL_CAP_S = 2100.0
V0_CUM_CAP_S = 300.0
TOTAL_FRAMES = 2114
FPS = 24
TARGET_AUDIO_SAMPLES = TOTAL_FRAMES * (48000 // FPS)  # 4,228,000 samples = 88.083333s exact

FONTS = {
    "serif": r"C\:/Windows/Fonts/georgia.ttf",
    "serif_b": r"C\:/Windows/Fonts/georgiab.ttf",
    "serif_i": r"C\:/Windows/Fonts/georgiai.ttf",
    "sans": r"C\:/Windows/Fonts/segoeui.ttf",
    "sans_b": r"C\:/Windows/Fonts/segoeuib.ttf",
    "mono_b": r"C\:/Windows/Fonts/consolab.ttf",
}


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_rgba_png(path: pathlib.Path, rgba: np.ndarray) -> None:
    if path.exists():
        raise FileExistsError(f"Refusing to overwrite PNG overlay: {path}")
    h, w, c = rgba.shape
    if c != 4:
        raise ValueError("Expected RGBA image")
    raw = b"".join(b"\x00" + rgba[y].tobytes() for y in range(h))

    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack("!I", len(data)) + tag + data + struct.pack("!I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack("!IIBBBBB", w, h, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b"")
    with path.open("xb") as f:
        f.write(png)


def draw_thick_segment(
    canvas: np.ndarray,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    thickness: float,
    color: tuple[int, int, int, int],
) -> None:
    h, w, _ = canvas.shape
    pad = int(thickness + 4)
    min_x = max(0, int(min(x0, x1)) - pad)
    max_x = min(w - 1, int(max(x0, x1)) + pad)
    min_y = max(0, int(min(y0, y1)) - pad)
    max_y = min(h - 1, int(max(y0, y1)) + pad)
    if max_x < min_x or max_y < min_y:
        return
    yy, xx = np.mgrid[min_y : max_y + 1, min_x : max_x + 1]
    dx, dy = x1 - x0, y1 - y0
    seg_len2 = dx * dx + dy * dy
    if seg_len2 <= 1e-6:
        dist = np.hypot(xx - x0, yy - y0)
    else:
        t = np.clip(((xx - x0) * dx + (yy - y0) * dy) / seg_len2, 0.0, 1.0)
        dist = np.hypot(xx - (x0 + t * dx), yy - (y0 + t * dy))
    alpha = np.clip(thickness * 0.5 + 0.75 - dist, 0.0, 1.0) * (color[3] / 255.0)
    region = canvas[min_y : max_y + 1, min_x : max_x + 1]
    rgb = np.array(color[:3], dtype=np.float32)
    cur_a = region[..., 3].astype(np.float32) / 255.0
    out_a = alpha + cur_a * (1.0 - alpha)
    safe_a = np.where(out_a > 1e-6, out_a, 1.0)
    out_rgb = (
        rgb * alpha[..., None] + region[..., :3].astype(np.float32) * cur_a[..., None] * (1.0 - alpha[..., None])
    ) / safe_a[..., None]
    region[..., :3] = np.clip(np.round(out_rgb), 0, 255).astype(np.uint8)
    region[..., 3] = np.clip(np.round(out_a * 255.0), 0, 255).astype(np.uint8)


def draw_filled_triangle(
    canvas: np.ndarray,
    pts: tuple[tuple[float, float], tuple[float, float], tuple[float, float]],
    color: tuple[int, int, int, int],
) -> None:
    h, w, _ = canvas.shape
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    min_x = max(0, int(min(xs)) - 2)
    max_x = min(w - 1, int(max(xs)) + 2)
    min_y = max(0, int(min(ys)) - 2)
    max_y = min(h - 1, int(max(ys)) + 2)
    yy, xx = np.mgrid[min_y : max_y + 1, min_x : max_x + 1]

    def edge(a: tuple[float, float], b: tuple[float, float]) -> np.ndarray:
        return (xx - a[0]) * (b[1] - a[1]) - (yy - a[1]) * (b[0] - a[0])

    e0 = edge(pts[0], pts[1])
    e1 = edge(pts[1], pts[2])
    e2 = edge(pts[2], pts[0])
    inside = ((e0 >= 0) & (e1 >= 0) & (e2 >= 0)) | ((e0 <= 0) & (e1 <= 0) & (e2 <= 0))
    region = canvas[min_y : max_y + 1, min_x : max_x + 1]
    region[inside] = np.array(color, dtype=np.uint8)


def build_s04_vector_overlays() -> dict[str, pathlib.Path]:
    specs = {
        "arr_12": (694, 240, 747, 240, (74, 64, 54, 255)),
        "arr_23": (973, 240, 1026, 240, (74, 64, 54, 255)),
    }
    out_paths: dict[str, pathlib.Path] = {}
    for key, (x0, y0, x1, y1, col) in specs.items():
        img = np.zeros((720, 1280, 4), dtype=np.uint8)
        draw_thick_segment(img, x0, y0, x1 - 12, y1, 4.0, col)
        draw_filled_triangle(img, ((x1, y1), (x1 - 14, y1 - 8), (x1 - 14, y1 + 8)), col)
        p = OVERLAY_DIR / f"s04_{key}.png"
        write_rgba_png(p, img)
        out_paths[key] = p

    arc = np.zeros((720, 1280, 4), dtype=np.uint8)
    arc_col = (143, 36, 36, 235)
    draw_thick_segment(arc, 1139, 186, 1139, 158, 3.0, arc_col)
    for sx in range(588, 1134, 24):
        draw_thick_segment(arc, sx, 158, min(1139, sx + 14), 158, 3.0, arc_col)
    draw_thick_segment(arc, 581, 158, 581, 184, 3.0, arc_col)
    draw_filled_triangle(arc, ((581, 187), (574, 173), (588, 173)), arc_col)
    p_arc = OVERLAY_DIR / "s04_cycle_arc.png"
    write_rgba_png(p_arc, arc)
    out_paths["cycle_arc"] = p_arc
    return out_paths


def run_ffmpeg(cmd: list[str], target_path: pathlib.Path) -> float:
    if target_path.exists():
        raise FileExistsError(f"Refusing to overwrite target: {target_path}")
    t0 = time.monotonic()
    res = subprocess.run(cmd, capture_output=True, text=True)
    dt_s = time.monotonic() - t0
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed for {target_path.name}:\n{res.stderr}")
    return dt_s


def prepare_scaled_plates() -> tuple[dict[str, pathlib.Path], float]:
    """Rasterize cropped/graded archival plates ONCE as fast 720p PNGs instead of looping 54MP inputs."""
    t0 = time.monotonic()
    plates: dict[str, pathlib.Path] = {}

    jobs = [
        (
            "s01_desk",
            [str(A04), str(A07)],
            "color=c=0xE6DBC4:s=1280x720:d=1[bg];"
            "[0:v]scale=1380:-1,crop=1280:684:50:80,format=rgba,colorchannelmixer=rr=0.85:gg=0.80:bb=0.72:aa=0.14[mapbg];"
            "[bg][mapbg]overlay=0:0:shortest=1[desk];"
            "[1:v]scale=716:506[west];"
            "[desk]drawbox=x=46:y=56:w=740:h=530:color=0x2B2118@0.28:t=fill,"
            "drawbox=x=38:y=48:w=740:h=530:color=0xFAF5E8:t=fill,"
            "drawbox=x=38:y=48:w=740:h=530:color=0x8B6F47:t=2,"
            "drawbox=x=806:y=54:w=436:h=524:color=0x2B2118@0.22:t=fill,"
            "drawbox=x=800:y=48:w=436:h=524:color=0xF7F1E3:t=fill,"
            "drawbox=x=800:y=48:w=436:h=524:color=0x9C7E54:t=2,"
            "drawbox=x=824:y=98:w=388:h=2:color=0x8B4513:t=fill[base];"
            "[base][west]overlay=50:60:shortest=1",
        ),
        (
            "s02_stage",
            [str(A04), str(A01)],
            "color=c=0x13181F:s=1280x720:d=1[bg];"
            "[0:v]crop=4200:3504:3200:1850,scale=820:684,format=rgb24,"
            "colorchannelmixer=rr=0.92:gg=0.86:bb=0.72,eq=brightness=0.04:contrast=1.24,vignette=PI/6[mapview];"
            "[1:v]scale=376:237,format=rgb24,colorchannelmixer=rr=0.94:gg=0.89:bb=0.78,eq=contrast=1.10[inset];"
            "[bg][mapview]overlay=0:0:shortest=1[stage];"
            "[stage]drawbox=x=24:y=22:w=432:h=34:color=0x0E1319@0.90:t=fill,"
            "drawbox=x=24:y=22:w=432:h=34:color=0xB89352:t=1,"
            "drawbox=x=24:y=566:w=566:h=96:color=0x0E1319@0.92:t=fill,"
            "drawbox=x=24:y=566:w=566:h=96:color=0xB89352:t=1,"
            "drawbox=x=820:y=0:w=4:h=684:color=0xB89352:t=fill,"
            "drawbox=x=844:y=28:w=408:h=261:color=0x1D252F:t=fill,"
            "drawbox=x=844:y=28:w=408:h=261:color=0xB89352:t=2,"
            "drawbox=x=844:y=308:w=408:h=354:color=0x1A212B:t=fill,"
            "drawbox=x=844:y=308:w=408:h=354:color=0x4E5C6E:t=1,"
            "drawbox=x=864:y=356:w=368:h=2:color=0xB89352:t=fill[panels];"
            "[panels][inset]overlay=860:40:shortest=1",
        ),
        (
            "s03a_p1",
            [str(A02)],
            "color=c=0x13181F:s=1280x720:d=1[bg];"
            "[0:v]scale=776:405[plan1756];"
            "[bg][plan1756]overlay=22:130:shortest=1,"
            "drawbox=x=24:y=22:w=432:h=34:color=0x0E1319@0.90:t=fill,"
            "drawbox=x=24:y=22:w=432:h=34:color=0xB89352:t=1,"
            "drawbox=x=24:y=576:w=560:h=80:color=0x0E1319@0.92:t=fill,"
            "drawbox=x=24:y=576:w=560:h=80:color=0xB89352:t=1,"
            "drawbox=x=820:y=0:w=4:h=684:color=0xB89352:t=fill,"
            "drawbox=x=844:y=28:w=408:h=634:color=0x1A212B:t=fill,"
            "drawbox=x=844:y=28:w=408:h=634:color=0x4E5C6E:t=1,"
            "drawbox=x=864:y=92:w=368:h=2:color=0xB89352:t=fill",
        ),
        (
            "s03a_p2",
            [str(A04)],
            "color=c=0x13181F:s=1280x720:d=1[bg];"
            "[0:v]crop=3400:2835:3600:2100,scale=820:684,format=rgb24,"
            "colorchannelmixer=rr=0.92:gg=0.86:bb=0.72,eq=brightness=0.04:contrast=1.24,vignette=PI/6[map57];"
            "[bg][map57]overlay=0:0:shortest=1,"
            "drawbox=x=24:y=22:w=432:h=34:color=0x0E1319@0.90:t=fill,"
            "drawbox=x=24:y=22:w=432:h=34:color=0xB89352:t=1,"
            "drawbox=x=24:y=576:w=560:h=80:color=0x0E1319@0.92:t=fill,"
            "drawbox=x=24:y=576:w=560:h=80:color=0xB89352:t=1,"
            "drawbox=x=820:y=0:w=4:h=684:color=0xB89352:t=fill,"
            "drawbox=x=844:y=28:w=408:h=634:color=0x1A212B:t=fill,"
            "drawbox=x=844:y=28:w=408:h=634:color=0x4E5C6E:t=1,"
            "drawbox=x=864:y=92:w=368:h=2:color=0xB89352:t=fill,"
            "drawbox=x=864:y=220:w=368:h=2:color=0x4E5C6E:t=1",
        ),
        (
            "s03b_stage",
            [str(A04)],
            "color=c=0x13181F:s=1280x720:d=1[bg];"
            "[0:v]crop=4000:3336:500:750,scale=820:684,format=rgb24,"
            "colorchannelmixer=rr=0.92:gg=0.86:bb=0.72,eq=brightness=0.05:contrast=1.25,vignette=PI/6[mapwest];"
            "[bg][mapwest]overlay=0:0:shortest=1,"
            "drawbox=x=24:y=22:w=448:h=34:color=0x0E1319@0.90:t=fill,"
            "drawbox=x=24:y=22:w=448:h=34:color=0xB89352:t=1,"
            "drawbox=x=24:y=566:w=560:h=96:color=0x0E1319@0.92:t=fill,"
            "drawbox=x=24:y=566:w=560:h=96:color=0xB89352:t=1,"
            "drawbox=x=820:y=0:w=4:h=684:color=0xB89352:t=fill,"
            "drawbox=x=844:y=28:w=408:h=634:color=0x1A212B:t=fill,"
            "drawbox=x=844:y=28:w=408:h=634:color=0x4E5C6E:t=1,"
            "drawbox=x=864:y=92:w=368:h=2:color=0xB89352:t=fill",
        ),
        (
            "s04_base",
            [str(A02), str(A01)],
            "color=c=0xF4EFE4:s=1280x720:d=1[bg];"
            "[0:v]scale=388:202[plan56];"
            "[1:v]scale=388:244[fort54];"
            "[bg]drawbox=x=0:y=0:w=440:h=684:color=0x1B1917:t=fill,"
            "drawbox=x=440:y=0:w=4:h=684:color=0x8B6F47:t=fill,"
            "drawbox=x=24:y=68:w=392:h=206:color=0xD7CCB8:t=fill,"
            "drawbox=x=24:y=294:w=392:h=248:color=0xD7CCB8:t=fill,"
            "drawbox=x=476:y=136:w=768:h=2:color=0xC7B9A2:t=fill,"
            "drawbox=x=476:y=188:w=210:h=104:color=0x1F3A52:t=fill[base];"
            "[base][plan56]overlay=26:70:shortest=1[s1];"
            "[s1][fort54]overlay=26:296:shortest=1",
        ),
        (
            "s05_desk",
            [str(A04)],
            "color=c=0xE6DBC4:s=1280x720:d=1[bg];"
            "[0:v]crop=7200:4936:350:500,scale=716:490,format=rgb24,"
            "colorchannelmixer=rr=0.96:gg=0.93:bb=0.87,eq=contrast=1.12[map_overview];"
            "[bg]drawbox=x=46:y=56:w=740:h=530:color=0x2B2118@0.28:t=fill,"
            "drawbox=x=38:y=48:w=740:h=530:color=0xFAF5E8:t=fill,"
            "drawbox=x=38:y=48:w=740:h=530:color=0x8B6F47:t=2,"
            "drawbox=x=806:y=54:w=436:h=524:color=0x2B2118@0.22:t=fill,"
            "drawbox=x=800:y=48:w=436:h=524:color=0xF7F1E3:t=fill,"
            "drawbox=x=800:y=48:w=436:h=524:color=0x9C7E54:t=2,"
            "drawbox=x=824:y=98:w=388:h=2:color=0x8B4513:t=fill[desk];"
            "[desk][map_overview]overlay=50:58:shortest=1",
        ),
    ]

    for key, inputs, fc in jobs:
        out_png = PLATES_DIR / f"{key}.png"
        cmd = ["ffmpeg", "-n", "-v", "error"]
        for inp in inputs:
            cmd.extend(["-i", inp])
        cmd.extend(["-filter_complex", fc, "-frames:v", "1", str(out_png)])
        run_ffmpeg(cmd, out_png)
        plates[key] = out_png

    return plates, round(time.monotonic() - t0, 3)


def dt_line(
    name: str,
    text: str,
    font_key: str,
    size: int,
    color: str,
    x: str | int,
    y: int,
    enable: str | None = None,
) -> str:
    if "\n" in text or "\r" in text:
        raise ValueError(f"Single-line drawtext forbids newlines in {name!r}")
    p = TEXT_DIR / f"{name}.txt"
    if p.exists():
        raise FileExistsError(f"Refusing to overwrite text file: {p}")
    with p.open("w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    tf = str(p).replace("\\", "/").replace(":", r"\:")
    expr = f"drawtext=fontfile='{FONTS[font_key]}':textfile='{tf}':fontsize={size}:fontcolor={color}:x={x}:y={y}"
    if enable:
        expr += f":enable='{enable}'"
    return expr


def dt_center(
    name: str,
    text: str,
    font_key: str,
    size: int,
    color: str,
    box_x: int,
    box_w: int,
    y: int,
    enable: str | None = None,
) -> str:
    return dt_line(name, text, font_key, size, color, f"{box_x}+({box_w}-text_w)/2", y, enable=enable)


def build_padded_audio() -> tuple[float, dict]:
    if sha256_file(FROZEN_WAV) != EXPECTED_WAV_SHA256:
        raise RuntimeError("Frozen WAV SHA256 mismatch!")
    cmd = [
        "ffmpeg", "-n", "-v", "error", "-i", str(FROZEN_WAV),
        "-af", f"apad=whole_len={TARGET_AUDIO_SAMPLES}",
        "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", str(PADDED_WAV),
    ]
    dt_s = run_ffmpeg(cmd, PADDED_WAV)
    probe = json.loads(
        subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate,channels,duration_ts,duration", "-of", "json", str(PADDED_WAV)],
            capture_output=True, text=True, check=True,
        ).stdout
    )
    st = probe["streams"][0]
    if int(st["duration_ts"]) != TARGET_AUDIO_SAMPLES:
        raise RuntimeError(f"Expected {TARGET_AUDIO_SAMPLES} padded samples, got {st['duration_ts']}")
    return dt_s, st


def encode_fast_shot(inputs: list[pathlib.Path], fc: str, frame_count: int, out: pathlib.Path) -> float:
    dur = frame_count / FPS
    cmd = ["ffmpeg", "-n", "-v", "error"]
    for inp in inputs:
        cmd.extend(["-loop", "1", "-t", f"{dur:.6f}", "-i", str(inp)])
    cmd.extend([
        "-filter_complex", fc, "-map", "[vout]",
        "-r", str(FPS), "-frames:v", str(frame_count), "-fps_mode", "cfr",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        str(out),
    ])
    return run_ffmpeg(cmd, out)


def render_s01(frame_count: int, plates: dict[str, pathlib.Path]) -> tuple[pathlib.Path, float]:
    out = SHOTS_DIR / "S01_v0.mp4"
    texts = ",".join([
        dt_line("s01_kicker", "12 AUGUST 1765  |  DIWANI GRANT", "mono_b", 15, "0x8A1F1F", 824, 70),
        dt_line("s01_h1", "Imperial Tax Rights", "serif_b", 30, "0x1D1915", 824, 114),
        dt_line("s01_h2", "Granted to Traders", "serif_b", 30, "0x1D1915", 824, 154),
        dt_line("s01_b1", "Mughal Emperor Shah Alam II granted", "serif", 17, "0x2E2720", 824, 214),
        dt_line("s01_b2", "the East India Company the Diwani:", "serif", 17, "0x2E2720", 824, 244),
        dt_line("s01_b3", "revenue rights across Bengal, Bihar", "serif", 17, "0x2E2720", 824, 274),
        dt_line("s01_b4", "and Orissa.", "serif", 17, "0x2E2720", 824, 304),
        dt_line("s01_src1", "Painting: Benjamin West, c. 1818 (BL Foster 29, PD)", "sans", 14, "0x5A4A3A", 824, 362),
        dt_line("s01_src2", "Farman record: 12 Aug 1765 (NAI Home Pub. Cons.)", "sans", 14, "0x5A4A3A", 824, 388),
        dt_line("s01_hk", '"How did traders gain this power?"', "serif_i", 19, "0x7A1F1F", 824, 488, enable="gte(t,11.5)"),
        dt_line(
            "s01_bar",
            "LATER PAINTING (c. 1818, BENJAMIN WEST, PD) - NOT EYEWITNESS  |  DIWANI FARMAN: 12 AUG 1765  |  MAP REF: RENNELL (1776, PD)",
            "mono_b", 14, "0xEAE2D2", "(w-text_w)/2", 695,
        ),
    ])
    fc = (
        "[0:v]"
        "drawbox=x=824:y=462:w=388:h=2:color=0x9C7E54:t=fill:enable='gte(t,11.5)',"
        "drawbox=x=0:y=684:w=1280:h=36:color=0x11100E:t=fill,"
        f"{texts},format=yuv420p[vout]"
    )
    return out, encode_fast_shot([plates["s01_desk"]], fc, frame_count, out)


def render_s02(frame_count: int, plates: dict[str, pathlib.Path]) -> tuple[pathlib.Path, float]:
    out = SHOTS_DIR / "S02_v0.mp4"
    texts = ",".join([
        dt_line("s02_tag", "PRE-1756 JURISDICTION  |  BENGAL CORRIDOR", "mono_b", 14, "0xE2C17E", 38, 32),
        dt_line("s02_m1", "PERIOD CARTOGRAPHY REF: RENNELL (1776, PD)", "mono_b", 14, "0xE2C17E", 38, 580),
        dt_line("s02_m2", "Bengal & Hooghly River Corridor  |  No 1756 or modern borders", "mono_b", 14, "0xEAE3D2", 38, 606),
        dt_line("s02_m3", "Existing forts & courts predated the 1717 trading decree", "mono_b", 14, "0xD5CDB9", 38, 632),
        dt_line("s02_hdr", "BEFORE THE 1756 CLASH", "sans_b", 16, "0xE2C17E", 864, 326),
        dt_line("s02_b1", "- Company already operated forts and", "serif", 16, "0xF0EAD8", 864, 378),
        dt_line("s02_b2", "  courts in Bengal", "serif", 16, "0xF0EAD8", 864, 404),
        dt_line("s02_b3", "- 1717 Mughal decree granted trading", "serif", 16, "0xF0EAD8", 864, 444, enable="gte(t,4.0)"),
        dt_line("s02_b4", "  privileges within existing rule", "serif", 16, "0xF0EAD8", 864, 470, enable="gte(t,4.0)"),
        dt_line("s02_note1", "Customs privileges != sovereignty", "sans_b", 14, "0xE2C17E", 876, 526, enable="gte(t,7.0)"),
        dt_line("s02_in", "Inset: Fort William (1754, CC0 hand-colored)", "sans", 13, "0xC7D0DA", 864, 588),
        dt_line(
            "s02_bar",
            "FORT WILLIAM (1754 ENGRAVING, CC0)  |  PERIOD MAP REF: RENNELL (1776, PD) - NOT 1756 BORDERS",
            "mono_b", 14, "0xE5DEC9", "(w-text_w)/2", 695,
        ),
    ])
    fc = (
        "[0:v]"
        "drawbox=x=864:y=514:w=368:h=38:color=0x26313E:t=fill:enable='gte(t,7.0)',"
        "drawbox=x=0:y=684:w=1280:h=36:color=0x090C10:t=fill,"
        f"{texts},format=yuv420p[vout]"
    )
    return out, encode_fast_shot([plates["s02_stage"]], fc, frame_count, out)


def render_s03a(frame_count: int, plates: dict[str, pathlib.Path]) -> tuple[pathlib.Path, float]:
    out = SHOTS_DIR / "S03A_v0.mp4"
    texts = ",".join([
        dt_line("s03a_tag1", "1756 CRISIS  |  CALCUTTA FORTIFICATIONS", "mono_b", 14, "0xE2C17E", 38, 32, enable="lt(t,8.8)"),
        dt_line("s03a_tag2", "1757 PLASSEY  |  COALITION & MIR JAFAR", "mono_b", 14, "0xE2C17E", 38, 32, enable="gte(t,8.8)"),
        dt_line("s03a_m1a", "Calcutta Military Plan (John Call, 1756, PD)", "mono_b", 14, "0xEAE3D2", 38, 594, enable="lt(t,8.8)"),
        dt_line("s03a_m1b", "Dispute over defenses & customs privileges", "mono_b", 14, "0xD5CDB9", 38, 622, enable="lt(t,8.8)"),
        dt_line("s03a_m2a", "Central Bengal Axis: Plassey - Murshidabad", "mono_b", 14, "0xE2C17E", 38, 594, enable="gte(t,8.8)"),
        dt_line("s03a_m2b", "Period map ref: Rennell (1776, PD) - Not 1757 borders", "mono_b", 14, "0xEAE3D2", 38, 622, enable="gte(t,8.8)"),
        dt_line("s03a_h1", "1756-1757 TURNING POINT", "sans_b", 16, "0xE2C17E", 864, 58),
        dt_line("s03a_b1", "1756: NAWAB SIRAJ-UD-DAULAH", "sans_b", 15, "0xFFFFFF", 864, 118),
        dt_line("s03a_b2", "Clashed with Company over", "serif", 16, "0xE6E0D3", 864, 148),
        dt_line("s03a_b3", "fortifications and privileges.", "serif", 16, "0xE6E0D3", 864, 174),
        dt_line("s03a_c1", "1757: COALITION AT PLASSEY", "sans_b", 15, "0xE2C17E", 864, 246, enable="gte(t,8.8)"),
        dt_line("s03a_c2", "A regional coalition aligned", "serif", 16, "0xE6E0D3", 864, 278, enable="gte(t,8.8)"),
        dt_line("s03a_c3", "with Company forces to install", "serif", 16, "0xE6E0D3", 864, 304, enable="gte(t,8.8)"),
        dt_line("s03a_c4", "Mir Jafar as Nawab.", "serif", 16, "0xE6E0D3", 864, 330, enable="gte(t,8.8)"),
        dt_line("s03a_c5", "Political realignment, not lone", "sans", 14, "0xC7D0DA", 864, 392, enable="gte(t,8.8)"),
        dt_line("s03a_c6", "conquest from scratch.", "sans", 14, "0xC7D0DA", 864, 416, enable="gte(t,8.8)"),
        dt_line(
            "s03a_bar",
            "CALCUTTA PLAN (1756, JOHN CALL, PD)  |  PERIOD MAP REF: RENNELL (1776, PD) - NOT 1756 BORDERS",
            "mono_b", 14, "0xE5DEC9", "(w-text_w)/2", 695,
        ),
    ])
    fc = (
        "[0:v][1:v]overlay=0:0:shortest=1:enable='gte(t,8.8)',"
        "drawbox=x=0:y=684:w=1280:h=36:color=0x090C10:t=fill,"
        f"{texts},format=yuv420p[vout]"
    )
    return out, encode_fast_shot([plates["s03a_p1"], plates["s03a_p2"]], fc, frame_count, out)


def render_s03b(frame_count: int, plates: dict[str, pathlib.Path]) -> tuple[pathlib.Path, float]:
    out = SHOTS_DIR / "S03B_v0.mp4"
    texts = ",".join([
        dt_line("s03b_tag", "WESTERN CORRIDOR SHIFT  |  BIHAR & BUXAR", "mono_b", 14, "0xE2C17E", 38, 32),
        dt_line("s03b_m1", "UPSTREAM SHIFT: BIHAR - GANGA VALLEY (RENNELL 1776)", "mono_b", 14, "0xE2C17E", 38, 580),
        dt_line("s03b_m2", "Distinct from 1754-1756 Calcutta crisis", "mono_b", 14, "0xEAE3D2", 38, 606),
        dt_line("s03b_m3", "Period reference map only - not 1764 battle lines", "mono_b", 14, "0xD5CDB9", 38, 632),
        dt_line("s03b_hdr", "INLAND TRADE & WIDER WAR", "sans_b", 16, "0xE2C17E", 864, 58),
        dt_line("s03b_a1", "1763: NAWAB MIR QASIM", "sans_b", 15, "0xFFFFFF", 864, 118),
        dt_line("s03b_a2", "Challenged Company servants'", "serif", 16, "0xE6E0D3", 864, 150),
        dt_line("s03b_a3", "private inland trade exemptions", "serif", 16, "0xE6E0D3", 864, 176),
        dt_line("s03b_a4", "inside Bengal and Bihar.", "serif", 16, "0xE6E0D3", 864, 202),
        dt_line("s03b_b1", "1764: BATTLE OF BUXAR", "sans_b", 15, "0xE2C17E", 864, 290, enable="gte(t,6.8)"),
        dt_line("s03b_b2", "Company armies - mostly Indian", "serif", 16, "0xF0EAD8", 864, 324, enable="gte(t,6.8)"),
        dt_line("s03b_b3", "sepoys - defeated a wider regional", "serif", 16, "0xF0EAD8", 864, 350, enable="gte(t,6.8)"),
        dt_line("s03b_b4", "coalition (Mir Qasim, Awadh, Empire).", "serif", 16, "0xF0EAD8", 864, 376, enable="gte(t,6.8)"),
        dt_line("s03b_n1", "Set stage for 1765 Diwani talks", "sans", 14, "0xC7D0DA", 864, 444, enable="gte(t,10.5)"),
        dt_line(
            "s03b_bar",
            "1763 MIR QASIM INLAND-TRADE DISPUTE & 1764 BUXAR  |  PERIOD MAP REF: RENNELL (1776, PD)",
            "mono_b", 14, "0xE5DEC9", "(w-text_w)/2", 695,
        ),
    ])
    fc = (
        "[0:v]"
        "drawbox=x=864:y=264:w=368:h=2:color=0x8F2424:t=fill:enable='gte(t,6.8)',"
        "drawbox=x=0:y=684:w=1280:h=36:color=0x090C10:t=fill,"
        f"{texts},format=yuv420p[vout]"
    )
    return out, encode_fast_shot([plates["s03b_stage"]], fc, frame_count, out)


def render_s04(frame_count: int, plates: dict[str, pathlib.Path], overlays: dict[str, pathlib.Path]) -> tuple[pathlib.Path, float]:
    out = SHOTS_DIR / "S04_v0.mp4"
    texts = ",".join([
        dt_line("s04_ev_hdr", "TRADING-POST BASELINE  |  1754-1756", "mono_b", 14, "0xE2C17E", 26, 32),
        dt_line("s04_ec1", "Top: Calcutta Plan (1756, PD)", "sans", 15, "0xDDD5C5", 26, 562),
        dt_line("s04_ec2", "Bottom: Fort William (1754, CC0)", "sans", 15, "0xDDD5C5", 26, 588),
        dt_line("s04_ec3", "Earlier baseline vs post-1765 fiscal scale", "sans", 13, "0xB8AE9C", 26, 622),
        dt_line("s04_kicker", "FISCAL-MILITARY DYNAMICS  |  POST-1757 TO 1765+", "mono_b", 13, "0x8F2424", 476, 30),
        dt_line("s04_h1", "A CONTINGENT FISCAL-MILITARY CYCLE", "serif_b", 26, "0x1A1816", 476, 58),
        dt_line("s04_sub", "Military leverage opened revenue; revenue funded larger armies.", "serif", 17, "0x3F3830", 476, 98),
        dt_center("s04_n1a", "1. MILITARY", "sans_b", 18, "0xFFFFFF", 476, 210, 214),
        dt_center("s04_n1b", "LEVERAGE", "sans_b", 18, "0xFFFFFF", 476, 210, 246),
        dt_center("s04_n2a", "2. ACCESS TO", "sans_b", 18, "0xFFFFFF", 755, 210, 214, enable="gte(t,2.2)"),
        dt_center("s04_n2b", "REVENUE", "sans_b", 18, "0xFFFFFF", 755, 210, 246, enable="gte(t,2.2)"),
        dt_center("s04_n3a", "3. FUNDED", "sans_b", 18, "0xFFFFFF", 1034, 210, 214, enable="gte(t,4.2)"),
        dt_center("s04_n3b", "ARMIES", "sans_b", 18, "0xFFFFFF", 1034, 210, 246, enable="gte(t,4.2)"),
        dt_line("s04_st_h", "STRAINS COMPLICATING THIS CYCLE (NOT A CLOSED LOOP):", "mono_b", 14, "0x7A1F1F", 500, 346, enable="gte(t,6.4)"),
        dt_center("s04_st1", "DEBT & WAR COSTS", "sans_b", 16, "0xFFFFFF", 500, 348, 400, enable="gte(t,6.4)"),
        dt_center("s04_st2", "PRIVATE PROFITEERING", "sans_b", 16, "0xFFFFFF", 872, 348, 400, enable="gte(t,6.4)"),
        dt_center("s04_f1", "NO MASTER PLAN  |  CONTINGENT PRESSURES AT EVERY STEP", "mono_b", 15, "0x1D1915", 476, 768, 526, enable="gte(t,9.2)"),
        dt_center("s04_f2", "Inherited Indian officials treated strictly as institutional continuity (next beat).", "serif", 15, "0x4A4036", 476, 768, 568, enable="gte(t,9.2)"),
        dt_line(
            "s04_bar",
            "CONTINGENT CONCEPTUAL MODEL - NO MASTER PLAN  |  LEFT BASELINE: 1756 CALCUTTA PLAN (PD) & 1754 FORT WILLIAM (CC0)",
            "mono_b", 13, "0xEAE3D2", "(w-text_w)/2", 695,
        ),
    ])
    fc = (
        "[0:v]"
        "drawbox=x=755:y=188:w=210:h=104:color=0x8C5A1E:t=fill:enable='gte(t,2.2)',"
        "drawbox=x=1034:y=188:w=210:h=104:color=0x2E4D3B:t=fill:enable='gte(t,4.2)',"
        "drawbox=x=476:y=328:w=768:h=136:color=0xEAE1D1:t=fill:enable='gte(t,6.4)',"
        "drawbox=x=476:y=328:w=768:h=136:color=0x8F2424:t=2:enable='gte(t,6.4)',"
        "drawbox=x=500:y=380:w=348:h=60:color=0x8F2424:t=fill:enable='gte(t,6.4)',"
        "drawbox=x=872:y=380:w=348:h=60:color=0x8F2424:t=fill:enable='gte(t,6.4)',"
        "drawbox=x=476:y=494:w=768:h=132:color=0xFDFBF6:t=fill:enable='gte(t,9.2)',"
        "drawbox=x=476:y=494:w=768:h=132:color=0xB8A88E:t=1:enable='gte(t,9.2)',"
        "drawbox=x=0:y=684:w=1280:h=36:color=0x100F0E:t=fill[s0];"
        "[s0][1:v]overlay=0:0:shortest=1:enable='gte(t,2.2)'[s1];"
        "[s1][2:v]overlay=0:0:shortest=1:enable='gte(t,4.2)'[s2];"
        f"[s2][3:v]overlay=0:0:shortest=1:enable='gte(t,5.2)',{texts},format=yuv420p[vout]"
    )
    return out, encode_fast_shot(
        [plates["s04_base"], overlays["arr_12"], overlays["arr_23"], overlays["cycle_arc"]],
        fc, frame_count, out,
    )


def render_s05(frame_count: int, plates: dict[str, pathlib.Path]) -> tuple[pathlib.Path, float]:
    out = SHOTS_DIR / "S05_v0.mp4"
    fade_start_s = (frame_count - 6) / FPS  # 0.25s picture-only fade ([289, 295) of 295f)
    texts_no_bar = ",".join([
        dt_line("s05_kicker", "POST-1765 ADMINISTRATION  |  REVENUE REACH", "mono_b", 14, "0x8A1F1F", 824, 70),
        dt_line("s05_h1", "Corporate Reach", "serif_b", 30, "0x1D1915", 824, 114),
        dt_line("s05_h2", "Beyond Trade", "serif_b", 30, "0x1D1915", 824, 154),
        dt_line("s05_b1", "The Company administered Diwani", "serif", 17, "0x2E2720", 824, 214),
        dt_line("s05_b2", "revenue through existing Indian", "serif", 17, "0x2E2720", 824, 244),
        dt_line("s05_b3", "institutions and local officials.", "serif", 17, "0x2E2720", 824, 274),
        dt_line("s05_c1", "Still a chartered corporation -", "serif", 17, "0x2E2720", 824, 344, enable="gte(t,5.2)"),
        dt_line("s05_c2", "yet its fiscal and military power", "serif", 17, "0x2E2720", 824, 374, enable="gte(t,5.2)"),
        dt_line("s05_c3", "now reached far beyond trade.", "serif_b", 17, "0x7A1F1F", 824, 404, enable="gte(t,5.2)"),
        dt_line("s05_m1", "Bengal & Bihar Provinces (Rennell 1776 ref)", "sans_b", 13, "0x1D1915", 58, 548),
    ])
    bar_text = dt_line(
        "s05_bar_top",
        "MAP REF: RENNELL (1776, PD) - NO 1765 OR MODERN BORDERS  |  INTERNAL AUDIO-LOCKED TIMING ANIMATIC (v0)",
        "mono_b", 14, "0xEAE2D2", "(w-text_w)/2", 695,
    )
    fc = (
        "[0:v]"
        "drawbox=x=824:y=320:w=388:h=2:color=0x9C7E54:t=fill:enable='gte(t,5.2)',"
        f"{texts_no_bar},"
        f"fade=t=out:st={fade_start_s:.6f}:d=0.250000:color=black,"
        f"drawbox=x=0:y=684:w=1280:h=36:color=0x11100E:t=fill,{bar_text},format=yuv420p[vout]"
    )
    return out, encode_fast_shot([plates["s05_desk"]], fc, frame_count, out)


def concat_and_mux(shot_paths: list[pathlib.Path]) -> float:
    if CONCAT_LIST.exists():
        raise FileExistsError(f"Refusing to overwrite concat list: {CONCAT_LIST}")
    lines = [f"file '{p.as_posix()}'" for p in shot_paths]
    with CONCAT_LIST.open("w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    cmd = [
        "ffmpeg", "-n", "-v", "error",
        "-f", "concat", "-safe", "0", "-i", str(CONCAT_LIST),
        "-i", str(PADDED_WAV),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1",
        "-movflags", "+faststart", str(FINAL_MP4),
    ]
    return run_ffmpeg(cmd, FINAL_MP4)


def run_preflight_diagnostics() -> dict:
    probe = json.loads(
        subprocess.run(
            [
                "ffprobe", "-v", "error",
                "-show_entries", "format=duration,size:stream=index,codec_type,codec_name,width,height,pix_fmt,avg_frame_rate,r_frame_rate,nb_frames,sample_rate,channels,duration",
                "-of", "json", str(FINAL_MP4),
            ],
            capture_output=True, text=True, check=True,
        ).stdout
    )
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(FINAL_MP4), "-f", "null", "-"], check=True, capture_output=True, text=True)

    eb_res = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(FINAL_MP4), "-af", "ebur128=peak=true,silencedetect=noise=-45dB:d=0.35", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    log = eb_res.stderr
    m_i = re.findall(r"I:\s*(-?[0-9.]+)\s*LUFS", log)
    m_lra = re.findall(r"LRA:\s*(-?[0-9.]+)\s*LU", log)
    m_tp = re.findall(r"Peak:\s*(-?[0-9.]+)\s*dBFS", log)
    sil_blocks = re.findall(
        r"silence_start:\s*([0-9.]+).*?silence_end:\s*([0-9.]+)\s*\|\s*silence_duration:\s*([0-9.]+)",
        log, flags=re.S,
    )

    subprocess.run(
        [
            str(VENV_PY),
            "-B",
            str(QA_PERIODICITY_PY),
            "--media",
            str(PADDED_WAV),
            "--output",
            str(PERIODICITY_JSON),
            "--start",
            "0.0",
            "--end",
            f"{TOTAL_FRAMES / FPS:.3f}",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    per = json.loads(PERIODICITY_JSON.read_text(encoding="utf-8"))

    inspect_frames = [
        ("f0010_s01_open", 10),
        ("f0320_s01_hook", 320),
        ("f0424_s02_early", 424),
        ("f0620_s02_full", 620),
        ("f0750_s03a_1756", 750),
        ("f0960_s03a_1757", 960),
        ("f1150_s03b_1763", 1150),
        ("f1360_s03b_1764", 1360),
        ("f1520_s04_node1", 1520),
        ("f1760_s04_full", 1760),
        ("f1840_s05_open", 1840),
        ("f2020_s05_full", 2020),
        ("f2107_s05_prefade", 2107),
        ("f2110_s05_midfade", 2110),
        ("f2113_s05_endfade", 2113),
    ]
    extracted: list[dict] = []
    for label, idx in inspect_frames:
        png = QC_DIR / f"{label}.png"
        if png.exists():
            raise FileExistsError(f"Refusing to overwrite QC frame: {png}")
        t_s = idx / FPS
        subprocess.run(
            ["ffmpeg", "-n", "-v", "error", "-ss", f"{t_s:.6f}", "-i", str(FINAL_MP4), "-frames:v", "1", str(png)],
            check=True, capture_output=True, text=True,
        )
        extracted.append({"label": label, "frame": idx, "file": str(png.relative_to(REPO_ROOT)).replace("\\", "/"), "sha256": sha256_file(png)})

    return {
        "ffprobe": probe,
        "muxed_ebur128": {
            "integrated_lufs": float(m_i[-1]) if m_i else None,
            "lra_lu": float(m_lra[-1]) if m_lra else None,
            "true_peak_dbfs": float(m_tp[-1]) if m_tp else None,
            "silencedetect_events_ge_035s": [
                {"start_s": float(a), "end_s": float(b), "duration_s": float(c)} for a, b, c in sil_blocks
            ],
        },
        "periodicity": per,
        "qc_frames": extracted,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--preflight-only", action="store_true", help="Run preflight diagnostics and write manifest on existing v2 outputs without overwriting video.")
    args = parser.parse_args()

    if MANIFEST_PATH.exists():
        raise FileExistsError(f"Refusing to overwrite manifest: {MANIFEST_PATH}")
    for d in (PLATES_DIR, OVERLAY_DIR, TEXT_DIR, SHOTS_DIR, AUDIO_DIR, QC_DIR):
        d.mkdir(parents=True, exist_ok=True)

    plate_map = {"EIC-A01": A01, "EIC-A02": A02, "EIC-A04": A04, "EIC-A07": A07}
    for k, path in plate_map.items():
        if sha256_file(path) != EXPECTED_PLATE_SHA256[k]:
            raise RuntimeError(f"Source plate SHA256 mismatch on {k}")
    if sha256_file(FROZEN_WAV) != EXPECTED_WAV_SHA256:
        raise RuntimeError("Frozen WAV SHA256 mismatch!")

    edl = json.loads(EDL_PATH.read_text(encoding="utf-8"))
    shot_counts = {s["shot_id"]: int(s["frame_count"]) for s in edl["shots"]}
    if sum(shot_counts.values()) != TOTAL_FRAMES:
        raise RuntimeError(f"EDL frame count sum mismatch: {sum(shot_counts.values())} != {TOTAL_FRAMES}")

    shot_order = ["DIR05C-S01", "DIR05C-S02", "DIR05C-S03A", "DIR05C-S03B", "DIR05C-S04", "DIR05C-S05"]
    if args.preflight_only:
        shot_paths = [SHOTS_DIR / f"{sid.split('-')[1]}_v0.mp4" for sid in shot_order]
        wav_stream = json.loads(
            subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate,channels,duration_ts,duration", "-of", "json", str(PADDED_WAV)],
                capture_output=True, text=True, check=True,
            ).stdout
        )["streams"][0]
        # Measure actual filesystem wall interval from first plate creation to FINAL_MP4 completion
        t0_fs = (PLATES_DIR / "s01_desk.png").stat().st_mtime
        t1_fs = FINAL_MP4.stat().st_mtime
        attempt2_wall_s = round(max(1.0, t1_fs - t0_fs), 3)
        timings_s = {"measured_from_fs_mtime_span": attempt2_wall_s}
    else:
        t_all = time.monotonic()
        overlays = build_s04_vector_overlays()
        plates, t_prep = prepare_scaled_plates()
        t_pad, wav_stream = build_padded_audio()

        timings_s = {"prep_plates": t_prep, "audio_pad": round(t_pad, 3)}
        shot_paths = []
        for sid, fn in [
            ("DIR05C-S01", lambda fc: render_s01(fc, plates)),
            ("DIR05C-S02", lambda fc: render_s02(fc, plates)),
            ("DIR05C-S03A", lambda fc: render_s03a(fc, plates)),
            ("DIR05C-S03B", lambda fc: render_s03b(fc, plates)),
            ("DIR05C-S04", lambda fc: render_s04(fc, plates, overlays)),
            ("DIR05C-S05", lambda fc: render_s05(fc, plates)),
        ]:
            p, dt_s = fn(shot_counts[sid])
            timings_s[sid] = round(dt_s, 3)
            shot_paths.append(p)

        t_mux = concat_and_mux(shot_paths)
        timings_s["concat_mux"] = round(t_mux, 3)
        attempt2_wall_s = round(time.monotonic() - t_all, 3)

    cum_v0_wall_s = round(PRIOR_ATTEMPT_1_ABORTED_WALL_S + attempt2_wall_s, 3)
    if cum_v0_wall_s > V0_CUM_CAP_S:
        raise TimeoutError(f"Cumulative v0 render time {cum_v0_wall_s}s exceeded {V0_CUM_CAP_S}s")

    diag = run_preflight_diagnostics()
    v_stream = [s for s in diag["ffprobe"]["streams"] if s["codec_type"] == "video"][0]
    a_stream = [s for s in diag["ffprobe"]["streams"] if s["codec_type"] == "audio"][0]
    if int(v_stream["nb_frames"]) != TOTAL_FRAMES:
        raise RuntimeError(f"Video frame count mismatch: {v_stream['nb_frames']} != {TOTAL_FRAMES}")
    if float(a_stream["duration"]) < 88.052:
        raise RuntimeError(f"Audio stream truncated: {a_stream['duration']} < 88.052")

    manifest = {
        "task_id": "DIR-05C-VIDEO-STAGE",
        "step": "v0_audio_locked_animatic",
        "attempt": 2,
        "max_attempts_per_method": 3,
        "decision_basis": "DIR-D019",
        "spend_usd": 0.0,
        "ide_tokens": None,
        "creator_active_minutes": None,
        "creator_calibrated_human_listening": False,
        "continuous_24fps_human_playback": False,
        "prior_aborted_attempt_1_note": "Attempt 1 (pilot_dir05c_v0_animatic_v1.py) decoded 54MP EIC-A04 per frame; aborted at ~148s after S01_v0.mp4 to preserve 2100s stage budget. Parent outputs preserved untouched.",
        "prior_aborted_attempt_1_wall_seconds": PRIOR_ATTEMPT_1_ABORTED_WALL_S,
        "attempt_2_render_wall_seconds": attempt2_wall_s,
        "cumulative_v0_render_wall_seconds": cum_v0_wall_s,
        "remaining_stage_wall_budget_seconds": round(STAGE_WALL_CAP_S - cum_v0_wall_s, 3),
        "stage_wall_cap_seconds": STAGE_WALL_CAP_S,
        "edl_path": str(EDL_PATH.relative_to(REPO_ROOT)).replace("\\", "/"),
        "edl_sha256": sha256_file(EDL_PATH),
        "frozen_source_wav": str(FROZEN_WAV.relative_to(REPO_ROOT)).replace("\\", "/"),
        "frozen_source_wav_sha256": sha256_file(FROZEN_WAV),
        "padded_wav": str(PADDED_WAV.relative_to(REPO_ROOT)).replace("\\", "/"),
        "padded_wav_sha256": sha256_file(PADDED_WAV),
        "padded_wav_stream": wav_stream,
        "final_mp4": str(FINAL_MP4.relative_to(REPO_ROOT)).replace("\\", "/"),
        "final_mp4_sha256": sha256_file(FINAL_MP4),
        "final_mp4_bytes": FINAL_MP4.stat().st_size,
        "shot_mp4s": [
            {"file": str(p.relative_to(REPO_ROOT)).replace("\\", "/"), "sha256": sha256_file(p)} for p in shot_paths
        ],
        "step_timings_seconds": timings_s,
        "diagnostics": diag,
    }
    with MANIFEST_PATH.open("x", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"V0_ANIMATIC_V2_PASS: frames={v_stream['nb_frames']} dur={diag['ffprobe']['format']['duration']}s attempt2_wall={attempt2_wall_s}s cum_v0_wall={cum_v0_wall_s}s mp4_sha256={manifest['final_mp4_sha256']}")
    print(f"MANIFEST_SHA256: {sha256_file(MANIFEST_PATH)}")


if __name__ == "__main__":
    main()
