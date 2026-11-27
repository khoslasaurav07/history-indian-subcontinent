"""Render ONLY 3 distinct 1280x720 flat-2D visual shortlist mockups for DIR-05C-VOICE-SHORTLIST.

Strictly enforces:
- <= 3 output frames (no speculative retries inside script)
- <= 180s wall-clock cap
- $0.00 spend, 0 full 3D procedural geometry, 0 AI generation
- ffprobe decode verification + raw-byte SHA256 manifest written via exclusive 'x' mode
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import time

REPO_ROOT = pathlib.Path(r"D:\history-indian-subcontinent")
ASSETS_DIR = REPO_ROOT / "production" / "generated" / "assets" / "eic_shortlist_20261127"
OUT_DIR = REPO_ROOT / "production" / "generated" / "validation" / "pilot_dir05c_shortlist_20261127"
TEXT_DIR = OUT_DIR / "text_blocks"
MANIFEST_PATH = OUT_DIR / "shortlist_manifest.json"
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


def write_txt(name: str, content: str) -> str:
    p = TEXT_DIR / f"{name}.txt"
    if p.exists():
        raise FileExistsError(f"Refusing to overwrite text file: {p}")
    p.write_text(content, encoding="utf-8")
    # Escape drive colon and backslashes for FFmpeg filtergraph textfile=
    return str(p).replace("\\", "/").replace(":", r"\:")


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
    parsed = json.loads(res.stdout)
    streams = parsed.get("streams") or []
    if not streams:
        raise RuntimeError(f"ffprobe found no streams in {path}")
    st = streams[0]
    if st["width"] != 1280 or st["height"] != 720:
        raise RuntimeError(f"Unexpected dimensions on {path.name}: {st['width']}x{st['height']}")
    return st


def build_option_a(t_start: float) -> dict:
    out_png = OUT_DIR / "DIR05C_shortlist_optA_archival_desk_v1.png"
    tf_tag = write_txt("optA_tag", "OPTION A  |  ARCHIVAL DESK & CARTOGRAPHY  (SHOT S01)")
    tf_date = write_txt("optA_date", "12 AUGUST 1765  |  DIWANI GRANT")
    tf_title = write_txt("optA_title", "Imperial Tax Rights\nGranted to Traders")
    tf_body = write_txt(
        "optA_body",
        "Mughal Emperor Shah Alam II granted\n"
        "the East India Company the Diwani:\n"
        "revenue rights across Bengal, Bihar\n"
        "and Orissa.\n\n"
        "Provenance: BL Foster 29 / NAI Claims C10, C15",
    )
    tf_hook = write_txt("optA_hook", '"How did traders gain this power?"')
    tf_bar = write_txt(
        "optA_bar",
        "LATER PAINTING (c. 1818, BENJAMIN WEST, PD) - NOT EYEWITNESS  |  DIWANI FARMAN: 12 AUG 1765  |  MAP REF: RENNELL (1776, PD)",
    )

    # Active zone y=0..684 over warm parchment #E6DBC4; subtle 15% map texture; framed West c.1818 painting (716x506 exact aspect fit)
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
        "drawbox=x=824:y=496:w=388:h=2:color=0x9C7E54:t=fill,"
        "drawbox=x=0:y=684:w=1280:h=36:color=0x11100E:t=fill[base];"
        "[base][west]overlay=50:60:shortest=1,"
        f"drawtext=fontfile='{FONTS['sans_b']}':textfile='{tf_tag}':fontsize=13:fontcolor=0x7A4419:x=824:y=66,"
        f"drawtext=fontfile='{FONTS['mono_b']}':textfile='{tf_date}':fontsize=15:fontcolor=0x8A1F1F:x=824:y=114,"
        f"drawtext=fontfile='{FONTS['serif_b']}':textfile='{tf_title}':fontsize=30:fontcolor=0x1D1915:line_spacing=8:x=824:y=148,"
        f"drawtext=fontfile='{FONTS['serif']}':textfile='{tf_body}':fontsize=17:fontcolor=0x2E2720:line_spacing=7:x=824:y=252,"
        f"drawtext=fontfile='{FONTS['serif_i']}':textfile='{tf_hook}':fontsize=19:fontcolor=0x7A1F1F:x=824:y=516,"
        f"drawtext=fontfile='{FONTS['mono_b']}':textfile='{tf_bar}':fontsize=14:fontcolor=0xEAE2D2:x=(w-text_w)/2:y=695"
    )
    cmd = [
        "ffmpeg",
        "-n",
        "-v",
        "error",
        "-i",
        str(A04),
        "-i",
        str(A07),
        "-filter_complex",
        filter_complex,
        "-frames:v",
        "1",
        str(out_png),
    ]
    if time.monotonic() - t_start > WALL_CAP_S:
        raise TimeoutError("Exceeded 180s shortlist wall cap before Option A")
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


def build_option_b(t_start: float) -> dict:
    out_png = OUT_DIR / "DIR05C_shortlist_optB_map_table_v1.png"
    tf_tag = write_txt("optB_tag", "OPTION B  |  DARK SLATE MAP TABLE  (SHOT S02-S03B)")
    tf_mapkey = write_txt(
        "optB_mapkey",
        "PERIOD CARTOGRAPHY REF: RENNELL (1776, PD)\n"
        "Bengal-Bihar River Corridor  |  No modern borders\n"
        "Thresholds: 1717 Farman -> 1757 Plassey -> 1764 Buxar",
    )
    tf_hdr = write_txt("optB_hdr", "PRE-1757 JURISDICTION & TURNING POINTS")
    tf_body = write_txt(
        "optB_body",
        "- 1717 Decree: trading privileges inside\n"
        "  Bengal's existing political order\n"
        "- Active forts & Company courts already\n"
        "  operating before 1756 clash\n"
        "- 1757 Plassey coalition; 1764 Buxar\n"
        "  Company armies (mostly Indian sepoys)\n\n"
        "Inset: Fort William (1754, Rijksmuseum CC0)\n"
        "Claims: C01, C02, C04, C06, C09",
    )
    tf_bar = write_txt(
        "optB_bar",
        "FORT WILLIAM (1754 ENGRAVING, CC0)  |  PERIOD MAP REF: RENNELL (1776, PD) - NOT 1756 BORDERS",
    )

    # Dark slate #13181F; crop central Bengal/Bihar region from A04 (9106x6000) -> 6000x5004 aspect-matched to 820x684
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
        "drawbox=x=24:y=580:w=520:h=82:color=0x0E1319@0.90:t=fill,"
        "drawbox=x=24:y=580:w=520:h=82:color=0xB89352:t=1,"
        "drawbox=x=820:y=0:w=4:h=684:color=0xB89352:t=fill,"
        "drawbox=x=844:y=28:w=408:h=261:color=0x1D252F:t=fill,"
        "drawbox=x=844:y=28:w=408:h=261:color=0xB89352:t=2,"
        "drawbox=x=844:y=308:w=408:h=354:color=0x1A212B:t=fill,"
        "drawbox=x=844:y=308:w=408:h=354:color=0x4E5C6E:t=1,"
        "drawbox=x=864:y=356:w=368:h=2:color=0xB89352:t=fill,"
        "drawbox=x=0:y=684:w=1280:h=36:color=0x090C10:t=fill[panels];"
        "[panels][inset]overlay=860:40:shortest=1,"
        f"drawtext=fontfile='{FONTS['sans_b']}':textfile='{tf_tag}':fontsize=13:fontcolor=0xE2C17E:x=38:y=32,"
        f"drawtext=fontfile='{FONTS['mono_b']}':textfile='{tf_mapkey}':fontsize=14:fontcolor=0xEAE3D2:line_spacing=6:x=38:y=594,"
        f"drawtext=fontfile='{FONTS['sans_b']}':textfile='{tf_hdr}':fontsize=15:fontcolor=0xE2C17E:x=864:y=326,"
        f"drawtext=fontfile='{FONTS['serif']}':textfile='{tf_body}':fontsize=16:fontcolor=0xE6E0D3:line_spacing=7:x=864:y=374,"
        f"drawtext=fontfile='{FONTS['mono_b']}':textfile='{tf_bar}':fontsize=14:fontcolor=0xE5DEC9:x=(w-text_w)/2:y=695"
    )
    cmd = [
        "ffmpeg",
        "-n",
        "-v",
        "error",
        "-i",
        str(A04),
        "-i",
        str(A01),
        "-filter_complex",
        filter_complex,
        "-frames:v",
        "1",
        str(out_png),
    ]
    if time.monotonic() - t_start > WALL_CAP_S:
        raise TimeoutError("Exceeded 180s shortlist wall cap before Option B")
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


def build_option_c(t_start: float) -> dict:
    out_png = OUT_DIR / "DIR05C_shortlist_optC_editorial_graphic_v1.png"
    tf_ev_hdr = write_txt("optC_ev_hdr", "ARCHIVAL EVIDENCE  |  1754 - 1756")
    tf_ev_cap = write_txt(
        "optC_ev_cap",
        "Top: Calcutta Operations Plan (1756, PD)\n"
        "Bottom: Fort William, Bengal (1754, CC0)\n"
        "Not a closed conquest plan from 1600",
    )
    tf_tag = write_txt("optC_tag", "OPTION C  |  GRAPHIC EDITORIAL SPLIT  (SHOT S04 - S05)")
    tf_h1 = write_txt("optC_h1", "A CONTINGENT FISCAL-MILITARY CYCLE")
    tf_sub = write_txt("optC_sub", "No master plan: coercion opened revenue; revenue funded larger armies.")

    tf_n1 = write_txt("optC_n1", "1. MILITARY\n   LEVERAGE")
    tf_n2 = write_txt("optC_n2", "2. ACCESS TO\n   REVENUE")
    tf_n3 = write_txt("optC_n3", "3. LARGER\n   ARMIES")
    tf_arr = write_txt("optC_arr", "->")

    tf_st_hdr = write_txt("optC_st_hdr", "DOCUMENTED STRAINS COMPLICATING THE CYCLE (NOT A CLOSED LOOP):")
    tf_st1 = write_txt("optC_st1", "STRAIN: COMPANY & STATE DEBT")
    tf_st2 = write_txt("optC_st2", "STRAIN: PRIVATE PROFITEERING")

    tf_foot = write_txt(
        "optC_foot",
        "Post-1765 administration relied on existing Indian institutions & officials (C13).\n"
        "Still a corporation - yet fiscal and military power now reached far beyond trade (C15).",
    )
    tf_bar = write_txt(
        "optC_bar",
        "CONCEPTUAL MODEL (C11-C14) - NOT A MASTER PLAN  |  CALCUTTA PLAN (1756, PD) & FORT WILLIAM (1754, CC0)",
    )

    # Left charcoal evidence rail x=0..440, Right warm cream graphic x=440..1280 (width=840)
    filter_complex = (
        "color=c=0xF4EFE4:s=1280x720:d=1[bg];"
        "[0:v]scale=388:202[plan56];"
        "[1:v]scale=388:244[fort54];"
        "[bg]"
        "drawbox=x=0:y=0:w=440:h=684:color=0x1B1917:t=fill,"
        "drawbox=x=440:y=0:w=4:h=684:color=0x8B6F47:t=fill,"
        "drawbox=x=24:y=68:w=392:h=206:color=0xD7CCB8:t=fill,"
        "drawbox=x=24:y=294:w=392:h=248:color=0xD7CCB8:t=fill,"
        # Right diagram boxes (inside x=476..1244, center y ~200..310)
        "drawbox=x=476:y=142:w=768:h=2:color=0xC7B9A2:t=fill,"
        "drawbox=x=476:y=188:w=210:h=104:color=0x1F3A52:t=fill,"
        "drawbox=x=755:y=188:w=210:h=104:color=0x8C5A1E:t=fill,"
        "drawbox=x=1034:y=188:w=210:h=104:color=0x2E4D3B:t=fill,"
        # Strain callout bars (ONLY Debt & Private Profiteering per DIR-05C-SCRIPT)
        "drawbox=x=476:y=328:w=768:h=136:color=0xEAE1D1:t=fill,"
        "drawbox=x=476:y=328:w=768:h=136:color=0x8F2424:t=2,"
        "drawbox=x=500:y=380:w=348:h=60:color=0x8F2424:t=fill,"
        "drawbox=x=872:y=380:w=348:h=60:color=0x8F2424:t=fill,"
        # Footer institutional note box
        "drawbox=x=476:y=492:w=768:h=142:color=0xFDFBF6:t=fill,"
        "drawbox=x=476:y=492:w=768:h=142:color=0xB8A88E:t=1,"
        "drawbox=x=0:y=684:w=1280:h=36:color=0x100F0E:t=fill[base];"
        "[base][plan56]overlay=26:70:shortest=1[s1];"
        "[s1][fort54]overlay=26:296:shortest=1,"
        f"drawtext=fontfile='{FONTS['mono_b']}':textfile='{tf_ev_hdr}':fontsize=14:fontcolor=0xE2C17E:x=26:y=32,"
        f"drawtext=fontfile='{FONTS['sans']}':textfile='{tf_ev_cap}':fontsize=15:fontcolor=0xDDD5C5:line_spacing=6:x=26:y=564,"
        f"drawtext=fontfile='{FONTS['sans_b']}':textfile='{tf_tag}':fontsize=13:fontcolor=0x8F2424:x=476:y=32,"
        f"drawtext=fontfile='{FONTS['serif_b']}':textfile='{tf_h1}':fontsize=26:fontcolor=0x1A1816:x=476:y=64,"
        f"drawtext=fontfile='{FONTS['serif']}':textfile='{tf_sub}':fontsize=17:fontcolor=0x3F3830:x=476:y=106,"
        f"drawtext=fontfile='{FONTS['sans_b']}':textfile='{tf_n1}':fontsize=18:fontcolor=0xFFFFFF:line_spacing=6:x=506:y=216,"
        f"drawtext=fontfile='{FONTS['sans_b']}':textfile='{tf_arr}':fontsize=28:fontcolor=0x4A4036:x=706:y=224,"
        f"drawtext=fontfile='{FONTS['sans_b']}':textfile='{tf_n2}':fontsize=18:fontcolor=0xFFFFFF:line_spacing=6:x=786:y=216,"
        f"drawtext=fontfile='{FONTS['sans_b']}':textfile='{tf_arr}':fontsize=28:fontcolor=0x4A4036:x=985:y=224,"
        f"drawtext=fontfile='{FONTS['sans_b']}':textfile='{tf_n3}':fontsize=18:fontcolor=0xFFFFFF:line_spacing=6:x=1070:y=216,"
        f"drawtext=fontfile='{FONTS['mono_b']}':textfile='{tf_st_hdr}':fontsize=14:fontcolor=0x7A1F1F:x=500:y=346,"
        f"drawtext=fontfile='{FONTS['sans_b']}':textfile='{tf_st1}':fontsize=16:fontcolor=0xFFFFFF:x=538:y=402,"
        f"drawtext=fontfile='{FONTS['sans_b']}':textfile='{tf_st2}':fontsize=16:fontcolor=0xFFFFFF:x=916:y=402,"
        f"drawtext=fontfile='{FONTS['serif']}':textfile='{tf_foot}':fontsize=17:fontcolor=0x26211B:line_spacing=8:x=500:y=532,"
        f"drawtext=fontfile='{FONTS['mono_b']}':textfile='{tf_bar}':fontsize=14:fontcolor=0xEAE3D2:x=(w-text_w)/2:y=695"
    )
    cmd = [
        "ffmpeg",
        "-n",
        "-v",
        "error",
        "-i",
        str(A02),
        "-i",
        str(A01),
        "-filter_complex",
        filter_complex,
        "-frames:v",
        "1",
        str(out_png),
    ]
    if time.monotonic() - t_start > WALL_CAP_S:
        raise TimeoutError("Exceeded 180s shortlist wall cap before Option C")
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
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    if MANIFEST_PATH.exists():
        raise FileExistsError(f"Refusing to overwrite shortlist manifest: {MANIFEST_PATH}")

    t_start = time.monotonic()
    outputs = [
        build_option_a(t_start),
        build_option_b(t_start),
        build_option_c(t_start),
    ]
    total_wall = round(time.monotonic() - t_start, 3)
    if total_wall > WALL_CAP_S:
        raise TimeoutError(f"Total render time {total_wall}s exceeded {WALL_CAP_S}s cap")

    manifest = {
        "task_id": "DIR-05C-VOICE-SHORTLIST",
        "decision_basis": "DIR-D017",
        "method": "ffmpeg_flat_2d_layout_stills",
        "spend_usd": 0.0,
        "output_frame_count": len(outputs),
        "max_frame_cap": 3,
        "total_render_wall_seconds": total_wall,
        "max_render_wall_seconds": WALL_CAP_S,
        "outputs": outputs,
    }
    with MANIFEST_PATH.open("x", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"SHORTLIST_RENDER_PASS: frames={len(outputs)} wall_s={total_wall} <= {WALL_CAP_S}")
    for o in outputs:
        print(f"  {o['option_id']}: {o['file']} ({o['render_seconds']}s) sha256={o['raw_sha256']}")
    print(f"  manifest_sha256={hashlib.sha256(MANIFEST_PATH.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
