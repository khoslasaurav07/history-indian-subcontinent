"""Render 3 clean 1280x720 flat-2D visual shortlist mockups (Pass 2/3) for DIR-05C-VOICE-SHORTLIST.

Fixes Pass 1 Windows CRLF multi-line drawtext spacing issue by rendering EVERY line via an explicit
single-line textfile with fixed y-coordinate (zero embedded newlines).

Strictly enforces:
- <= 3 output frames in v2/ (preserving v1/ untouched)
- Cumulative Pass 1 + Pass 2 <= 180s wall cap
- $0.00 spend, 0 full 3D geometry, 0 AI generation
- Exclusive 'x' file creation and ffprobe verification
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import time

REPO_ROOT = pathlib.Path(r"D:\history-indian-subcontinent")
ASSETS_DIR = REPO_ROOT / "production" / "generated" / "assets" / "eic_shortlist_20261127"
BASE_OUT_DIR = REPO_ROOT / "production" / "generated" / "validation" / "pilot_dir05c_shortlist_20261127"
V1_MANIFEST_PATH = BASE_OUT_DIR / "shortlist_manifest.json"
V2_DIR = BASE_OUT_DIR / "v2"
TEXT_DIR = V2_DIR / "text_blocks"
V2_MANIFEST_PATH = V2_DIR / "shortlist_manifest_v2.json"
WALL_CAP_S = 180.0

FONTS = {
    "serif": r"C\:/Windows/Fonts/georgia.ttf",
    "serif_b": r"C\:/Windows/Fonts/georgiab.ttf",
    "serif_i": r"C\:/Windows/Fonts/georgiai.ttf",
    "sans": r"C\:/Windows/Fonts/segoeui.ttf",
    "sans_b": r"C\:/Windows/Fonts/segoeuib.ttf",
    "mono_b": r"C\:/Windows/Fonts/consolab.ttf",
}

A01 = ASSETS_DIR / "EIC-A01_fort_william_1754_rijksmuseum_cc0.jpg"
A02 = ASSETS_DIR / "EIC-A02_calcutta_plan_1756_pd.png"
A04 = ASSETS_DIR / "EIC-A04_rennell_dury_bihar_bengal_1776_pd.jpg"
A07 = ASSETS_DIR / "EIC-A07_west_diwani_c1818_pd.jpg"


def dt_line(name: str, text: str, font_key: str, size: int, color: str, x: str | int, y: int) -> str:
    if "\n" in text or "\r" in text:
        raise ValueError(f"Single-line drawtext forbids newlines in {name!r}")
    p = TEXT_DIR / f"{name}.txt"
    if p.exists():
        raise FileExistsError(f"Refusing to overwrite text file: {p}")
    with p.open("w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    tf = str(p).replace("\\", "/").replace(":", r"\:")
    return f"drawtext=fontfile='{FONTS[font_key]}':textfile='{tf}':fontsize={size}:fontcolor={color}:x={x}:y={y}"


def run_ffmpeg_single_frame(cmd: list[str], out_path: pathlib.Path) -> float:
    if out_path.exists():
        raise FileExistsError(f"Refusing to overwrite rendered PNG: {out_path}")
    t0 = time.monotonic()
    res = subprocess.run(cmd, capture_output=True, text=True)
    dt = time.monotonic() - t0
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed for {out_path.name}:\n{res.stderr}")
    return dt


def ffprobe_frame(path: pathlib.Path) -> dict:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "stream=codec_name,width,height,pix_fmt",
        "-of",
        "json",
        str(path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    streams = (json.loads(res.stdout)).get("streams") or []
    if not streams:
        raise RuntimeError(f"ffprobe found 0 streams in {path}")
    st = streams[0]
    if st["width"] != 1280 or st["height"] != 720:
        raise RuntimeError(f"Unexpected dimensions on {path.name}: {st['width']}x{st['height']}")
    return st


def build_option_a(t_start: float, prior_s: float) -> dict:
    out_png = V2_DIR / "DIR05C_shortlist_optA_archival_desk_v2.png"
    texts = ",".join(
        [
            dt_line("a_tag", "OPTION A  |  ARCHIVAL DESK & CARTOGRAPHY  (SHOT S01)", "sans_b", 13, "0x7A4419", 824, 66),
            dt_line("a_date", "12 AUGUST 1765  |  DIWANI GRANT", "mono_b", 15, "0x8A1F1F", 824, 112),
            dt_line("a_h1", "Imperial Tax Rights", "serif_b", 30, "0x1D1915", 824, 148),
            dt_line("a_h2", "Granted to Traders", "serif_b", 30, "0x1D1915", 824, 188),
            dt_line("a_b1", "Mughal Emperor Shah Alam II granted", "serif", 17, "0x2E2720", 824, 246),
            dt_line("a_b2", "the East India Company the Diwani:", "serif", 17, "0x2E2720", 824, 276),
            dt_line("a_b3", "revenue rights across Bengal, Bihar", "serif", 17, "0x2E2720", 824, 306),
            dt_line("a_b4", "and Orissa.", "serif", 17, "0x2E2720", 824, 336),
            dt_line("a_p1", "Provenance: BL Foster 29 / NAI", "sans", 15, "0x5A4A3A", 824, 390),
            dt_line("a_p2", "Claims: C10, C15", "sans", 15, "0x5A4A3A", 824, 414),
            dt_line("a_hk", '"How did traders gain this power?"', "serif_i", 19, "0x7A1F1F", 824, 496),
            dt_line(
                "a_bar",
                "LATER PAINTING (c. 1818, BENJAMIN WEST, PD) - NOT EYEWITNESS  |  DIWANI FARMAN: 12 AUG 1765  |  MAP REF: RENNELL (1776, PD)",
                "mono_b",
                14,
                "0xEAE2D2",
                "(w-text_w)/2",
                695,
            ),
        ]
    )

    filter_complex = (
        "color=c=0xE6DBC4:s=1280x720:d=1[bg];"
        "[0:v]scale=1380:-1,crop=1280:684:50:80,format=rgba,"
        "colorchannelmixer=rr=0.85:gg=0.80:bb=0.72:aa=0.14[mapbg];"
        "[bg][mapbg]overlay=0:0:shortest=1[desk];"
        "[1:v]scale=716:506[west];"
        "[desk]"
        "drawbox=x=46:y=56:w=740:h=530:color=0x2B2118@0.28:t=fill,"
        "drawbox=x=38:y=48:w=740:h=530:color=0xFAF5E8:t=fill,"
        "drawbox=x=38:y=48:w=740:h=530:color=0x8B6F47:t=2,"
        "drawbox=x=806:y=54:w=436:h=524:color=0x2B2118@0.22:t=fill,"
        "drawbox=x=800:y=48:w=436:h=524:color=0xF7F1E3:t=fill,"
        "drawbox=x=800:y=48:w=436:h=524:color=0x9C7E54:t=2,"
        "drawbox=x=824:y=92:w=388:h=2:color=0x8B4513:t=fill,"
        "drawbox=x=824:y=468:w=388:h=2:color=0x9C7E54:t=fill,"
        "drawbox=x=0:y=684:w=1280:h=36:color=0x11100E:t=fill[base];"
        f"[base][west]overlay=50:60:shortest=1,{texts}"
    )
    cmd = ["ffmpeg", "-n", "-v", "error", "-i", str(A04), "-i", str(A07), "-filter_complex", filter_complex, "-frames:v", "1", str(out_png)]
    if prior_s + (time.monotonic() - t_start) > WALL_CAP_S:
        raise TimeoutError("Exceeded 180s cumulative shortlist wall cap")
    dt = run_ffmpeg_single_frame(cmd, out_png)
    probe = ffprobe_frame(out_png)
    return {
        "option_id": "OPTION_A_ARCHIVAL_DESK",
        "file": str(out_png.relative_to(REPO_ROOT)).replace("\\", "/"),
        "render_seconds": round(dt, 3),
        "raw_sha256": hashlib.sha256(out_png.read_bytes()).hexdigest(),
        "bytes": out_png.stat().st_size,
        "ffprobe": probe,
        "assets_used": ["EIC-A07", "EIC-A04"],
        "claims": ["C10", "C15"],
    }


def build_option_b(t_start: float, prior_s: float) -> dict:
    out_png = V2_DIR / "DIR05C_shortlist_optB_map_table_v2.png"
    texts = ",".join(
        [
            dt_line("b_tag", "OPTION B  |  DARK SLATE MAP TABLE  (SHOT S02-S03B)", "sans_b", 13, "0xE2C17E", 38, 32),
            dt_line("b_m1", "PERIOD CARTOGRAPHY REF: RENNELL (1776, PD)", "mono_b", 14, "0xE2C17E", 38, 580),
            dt_line("b_m2", "Bengal-Bihar River Corridor  |  No modern borders", "mono_b", 14, "0xEAE3D2", 38, 606),
            dt_line("b_m3", "Thresholds: 1717 Farman -> 1757 Plassey -> 1764 Buxar", "mono_b", 14, "0xEAE3D2", 38, 632),
            dt_line("b_hdr", "PRE-1757 JURISDICTION & TURNING POINTS", "sans_b", 15, "0xE2C17E", 864, 326),
            dt_line("b_p1", "- 1717 Decree: trading privileges inside", "serif", 16, "0xE6E0D3", 864, 374),
            dt_line("b_p2", "  Bengal's existing political order", "serif", 16, "0xE6E0D3", 864, 398),
            dt_line("b_p3", "- Active forts & Company courts already", "serif", 16, "0xE6E0D3", 864, 432),
            dt_line("b_p4", "  operating before 1756 clash", "serif", 16, "0xE6E0D3", 864, 456),
            dt_line("b_p5", "- 1757 Plassey coalition; 1764 Buxar", "serif", 16, "0xE6E0D3", 864, 490),
            dt_line("b_p6", "  Company armies (mostly Indian sepoys)", "serif", 16, "0xE6E0D3", 864, 514),
            dt_line("b_p7", "Inset: Fort William (1754, Rijksmuseum CC0)", "sans", 14, "0xB9C2CD", 864, 566),
            dt_line("b_p8", "Claims: C01, C02, C04, C06, C09", "sans", 14, "0xB9C2CD", 864, 592),
            dt_line(
                "b_bar",
                "FORT WILLIAM (1754 ENGRAVING, CC0)  |  PERIOD MAP REF: RENNELL (1776, PD) - NOT 1756 BORDERS",
                "mono_b",
                14,
                "0xE5DEC9",
                "(w-text_w)/2",
                695,
            ),
        ]
    )

    filter_complex = (
        "color=c=0x13181F:s=1280x720:d=1[bg];"
        "[0:v]crop=6000:5004:1550:480,scale=820:684,format=rgb24,"
        "colorchannelmixer=rr=0.82:gg=0.74:bb=0.58,eq=brightness=-0.12:contrast=1.18,"
        "vignette=PI/4[mapview];"
        "[1:v]scale=376:237,format=rgb24,"
        "colorchannelmixer=rr=0.86:gg=0.79:bb=0.66,eq=contrast=1.12[inset];"
        "[bg][mapview]overlay=0:0:shortest=1[stage];"
        "[stage]"
        "drawbox=x=24:y=22:w=474:h=34:color=0x0E1319@0.88:t=fill,"
        "drawbox=x=24:y=22:w=474:h=34:color=0xB89352:t=1,"
        "drawbox=x=24:y=566:w=548:h=96:color=0x0E1319@0.92:t=fill,"
        "drawbox=x=24:y=566:w=548:h=96:color=0xB89352:t=1,"
        "drawbox=x=820:y=0:w=4:h=684:color=0xB89352:t=fill,"
        "drawbox=x=844:y=28:w=408:h=261:color=0x1D252F:t=fill,"
        "drawbox=x=844:y=28:w=408:h=261:color=0xB89352:t=2,"
        "drawbox=x=844:y=308:w=408:h=354:color=0x1A212B:t=fill,"
        "drawbox=x=844:y=308:w=408:h=354:color=0x4E5C6E:t=1,"
        "drawbox=x=864:y=356:w=368:h=2:color=0xB89352:t=fill,"
        "drawbox=x=0:y=684:w=1280:h=36:color=0x090C10:t=fill[panels];"
        f"[panels][inset]overlay=860:40:shortest=1,{texts}"
    )
    cmd = ["ffmpeg", "-n", "-v", "error", "-i", str(A04), "-i", str(A01), "-filter_complex", filter_complex, "-frames:v", "1", str(out_png)]
    if prior_s + (time.monotonic() - t_start) > WALL_CAP_S:
        raise TimeoutError("Exceeded 180s cumulative shortlist wall cap")
    dt = run_ffmpeg_single_frame(cmd, out_png)
    probe = ffprobe_frame(out_png)
    return {
        "option_id": "OPTION_B_MAP_TABLE",
        "file": str(out_png.relative_to(REPO_ROOT)).replace("\\", "/"),
        "render_seconds": round(dt, 3),
        "raw_sha256": hashlib.sha256(out_png.read_bytes()).hexdigest(),
        "bytes": out_png.stat().st_size,
        "ffprobe": probe,
        "assets_used": ["EIC-A04", "EIC-A01"],
        "claims": ["C01", "C02", "C04", "C06", "C09"],
    }


def build_option_c(t_start: float, prior_s: float) -> dict:
    out_png = V2_DIR / "DIR05C_shortlist_optC_editorial_graphic_v2.png"
    texts = ",".join(
        [
            dt_line("c_ev_hdr", "ARCHIVAL EVIDENCE  |  1754 - 1756", "mono_b", 14, "0xE2C17E", 26, 32),
            dt_line("c_ec1", "Top: Calcutta Operations Plan (1756, PD)", "sans", 15, "0xDDD5C5", 26, 566),
            dt_line("c_ec2", "Bottom: Fort William, Bengal (1754, CC0)", "sans", 15, "0xDDD5C5", 26, 594),
            dt_line("c_ec3", "Not a closed conquest plan from 1600", "sans", 14, "0xB8AE9C", 26, 626),
            dt_line("c_tag", "OPTION C  |  GRAPHIC EDITORIAL SPLIT  (SHOT S04 - S05)", "sans_b", 13, "0x8F2424", 476, 32),
            dt_line("c_h1", "A CONTINGENT FISCAL-MILITARY CYCLE", "serif_b", 26, "0x1A1816", 476, 64),
            dt_line("c_sub", "No master plan: coercion opened revenue; revenue funded larger armies.", "serif", 17, "0x3F3830", 476, 106),
            # 3 Cycle nodes centered inside y=188..292
            dt_line("c_n1a", "1. MILITARY", "sans_b", 18, "0xFFFFFF", 506, 214),
            dt_line("c_n1b", "LEVERAGE", "sans_b", 18, "0xFFFFFF", 522, 246),
            dt_line("c_arr1", "->", "sans_b", 28, "0x4A4036", 706, 224),
            dt_line("c_n2a", "2. ACCESS TO", "sans_b", 18, "0xFFFFFF", 786, 214),
            dt_line("c_n2b", "REVENUE", "sans_b", 18, "0xFFFFFF", 806, 246),
            dt_line("c_arr2", "->", "sans_b", 28, "0x4A4036", 985, 224),
            dt_line("c_n3a", "3. LARGER", "sans_b", 18, "0xFFFFFF", 1076, 214),
            dt_line("c_n3b", "ARMIES", "sans_b", 18, "0xFFFFFF", 1088, 246),
            # Strain callouts (ONLY Debt & Private Profiteering per DIR-05C-SCRIPT)
            dt_line("c_st_h", "DOCUMENTED STRAINS COMPLICATING THE CYCLE (NOT A CLOSED LOOP):", "mono_b", 14, "0x7A1F1F", 500, 346),
            dt_line("c_st1", "STRAIN: COMPANY & STATE DEBT", "sans_b", 16, "0xFFFFFF", 538, 400),
            dt_line("c_st2", "STRAIN: PRIVATE PROFITEERING", "sans_b", 16, "0xFFFFFF", 916, 400),
            # Footer institutional continuity lines inside y=492..634
            dt_line("c_f1", "Post-1765 administration relied on existing Indian institutions & officials (C13).", "serif", 17, "0x26211B", 500, 528),
            dt_line("c_f2", "Still a corporation - yet fiscal and military power reached far beyond trade (C15).", "serif", 17, "0x26211B", 500, 566),
            dt_line(
                "c_bar",
                "CONCEPTUAL MODEL (C11-C14) - NOT A MASTER PLAN  |  CALCUTTA PLAN (1756, PD) & FORT WILLIAM (1754, CC0)",
                "mono_b",
                14,
                "0xEAE3D2",
                "(w-text_w)/2",
                695,
            ),
        ]
    )

    filter_complex = (
        "color=c=0xF4EFE4:s=1280x720:d=1[bg];"
        "[0:v]scale=388:202[plan56];"
        "[1:v]scale=388:244[fort54];"
        "[bg]"
        "drawbox=x=0:y=0:w=440:h=684:color=0x1B1917:t=fill,"
        "drawbox=x=440:y=0:w=4:h=684:color=0x8B6F47:t=fill,"
        "drawbox=x=24:y=68:w=392:h=206:color=0xD7CCB8:t=fill,"
        "drawbox=x=24:y=294:w=392:h=248:color=0xD7CCB8:t=fill,"
        "drawbox=x=476:y=142:w=768:h=2:color=0xC7B9A2:t=fill,"
        "drawbox=x=476:y=188:w=210:h=104:color=0x1F3A52:t=fill,"
        "drawbox=x=755:y=188:w=210:h=104:color=0x8C5A1E:t=fill,"
        "drawbox=x=1034:y=188:w=210:h=104:color=0x2E4D3B:t=fill,"
        "drawbox=x=476:y=328:w=768:h=136:color=0xEAE1D1:t=fill,"
        "drawbox=x=476:y=328:w=768:h=136:color=0x8F2424:t=2,"
        "drawbox=x=500:y=380:w=348:h=60:color=0x8F2424:t=fill,"
        "drawbox=x=872:y=380:w=348:h=60:color=0x8F2424:t=fill,"
        "drawbox=x=476:y=492:w=768:h=142:color=0xFDFBF6:t=fill,"
        "drawbox=x=476:y=492:w=768:h=142:color=0xB8A88E:t=1,"
        "drawbox=x=0:y=684:w=1280:h=36:color=0x100F0E:t=fill[base];"
        "[base][plan56]overlay=26:70:shortest=1[s1];"
        f"[s1][fort54]overlay=26:296:shortest=1,{texts}"
    )
    cmd = ["ffmpeg", "-n", "-v", "error", "-i", str(A02), "-i", str(A01), "-filter_complex", filter_complex, "-frames:v", "1", str(out_png)]
    if prior_s + (time.monotonic() - t_start) > WALL_CAP_S:
        raise TimeoutError("Exceeded 180s cumulative shortlist wall cap")
    dt = run_ffmpeg_single_frame(cmd, out_png)
    probe = ffprobe_frame(out_png)
    return {
        "option_id": "OPTION_C_GRAPHIC_EDITORIAL",
        "file": str(out_png.relative_to(REPO_ROOT)).replace("\\", "/"),
        "render_seconds": round(dt, 3),
        "raw_sha256": hashlib.sha256(out_png.read_bytes()).hexdigest(),
        "bytes": out_png.stat().st_size,
        "ffprobe": probe,
        "assets_used": ["EIC-A02", "EIC-A01"],
        "claims": ["C03", "C11", "C12", "C13", "C14", "C15"],
    }


def main() -> None:
    V2_DIR.mkdir(parents=True, exist_ok=True)
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    if V2_MANIFEST_PATH.exists():
        raise FileExistsError(f"Refusing to overwrite v2 manifest: {V2_MANIFEST_PATH}")

    v1_manifest = json.loads(V1_MANIFEST_PATH.read_text(encoding="utf-8"))
    prior_s = float(v1_manifest["total_render_wall_seconds"])

    t_start = time.monotonic()
    outputs = [
        build_option_a(t_start, prior_s),
        build_option_b(t_start, prior_s),
        build_option_c(t_start, prior_s),
    ]
    v2_wall = round(time.monotonic() - t_start, 3)
    cum_wall = round(prior_s + v2_wall, 3)
    if cum_wall > WALL_CAP_S:
        raise TimeoutError(f"Cumulative render time {cum_wall}s exceeded {WALL_CAP_S}s cap")

    manifest = {
        "task_id": "DIR-05C-VOICE-SHORTLIST",
        "decision_basis": "DIR-D017",
        "attempt": 2,
        "max_attempts_per_method": 3,
        "method": "ffmpeg_flat_2d_single_line_drawtext",
        "spend_usd": 0.0,
        "candidate_output_frame_count": len(outputs),
        "prior_v1_preserved_discarded_frames": v1_manifest["outputs"],
        "prior_v1_wall_seconds": prior_s,
        "v2_render_wall_seconds": v2_wall,
        "cumulative_render_wall_seconds": cum_wall,
        "max_render_wall_seconds": WALL_CAP_S,
        "outputs": outputs,
    }
    with V2_MANIFEST_PATH.open("x", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"SHORTLIST_V2_PASS: frames={len(outputs)} v2_wall_s={v2_wall} cum_wall_s={cum_wall} <= {WALL_CAP_S}")
    for o in outputs:
        print(f"  {o['option_id']}: {o['file']} ({o['render_seconds']}s) sha256={o['raw_sha256']}")
    print(f"  v2_manifest_sha256={hashlib.sha256(V2_MANIFEST_PATH.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
