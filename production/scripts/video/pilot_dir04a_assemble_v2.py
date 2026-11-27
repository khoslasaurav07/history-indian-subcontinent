"""DIR-04A-EXEC Assembly Pass 2/2: Assemble 10.000s (240f @ 24fps) 3-shot silent edit, export EN/HI SRTs & diagnostics.

Preserves assembly pass 1 outputs untouched (zero overwrites/deletes) and writes isolated
pass-2 outputs under pilot_dir04a_20261127/assembly_v2/. Uses FFmpeg 9 `-fps_mode passthrough`.
"""
import hashlib
import json
import subprocess
import time
from pathlib import Path

import numpy as np

R = Path("D:/history-indian-subcontinent").resolve()
OUT_ROOT = R / "production/generated/validation/pilot_dir04a_20261127"
ASM_DIR = OUT_ROOT / "assembly_v2"

EDL_JSON = R / "director/pilots/DIR-04A/DIR-04A-EDL-PLAN-v4.json"
S01_BLEND = R / "production/generated/blender/pilot_dir04a_s01_establishing_v1_20261127.blend"
S03_BLEND = R / "production/generated/blender/pilot_dir04a_s03_detail_v3_20261127.blend"
SHOTS_SCRIPT = R / "production/scripts/blender/pilot_dir04a_shots_v3.py"
ASSEMBLE_SCRIPT = Path(__file__).resolve()

SRC_ORIG_BLEND = R / "production/generated/blender/pilot_dir03a_cutaway_v1_20261126.blend"
SRC_HARD_BLEND = R / "production/generated/blender/pilot_dir03a_cutaway_v1_hardened_20261126.blend"
SRC_DIR03A_MP4 = R / "production/generated/validation/pilot_dir03a_20261126/DIR03A_schematic_cutaway_v1.mp4"
SRC_V13_MP4 = R / "production/generated/validation/prototypeB_director_v13_20261126/PrototypeB_director_sequence_v13_review.mp4"

S01_DIR = OUT_ROOT / "s01_frames"
S02_DIR = R / "production/generated/validation/pilot_dir03a_20261126/frames"
S03_DIR = OUT_ROOT / "s03_frames"

PREVIEW_METRICS = OUT_ROOT / "preview_metrics.json"
S01_METRICS = OUT_ROOT / "s01_render_metrics.json"
S03_METRICS = OUT_ROOT / "s03_render_metrics.json"

SRC_MANIFEST = ASM_DIR / "source_frames_sha256_manifest.json"
EN_SRT = ASM_DIR / "en_timing.srt"
HI_SRT = ASM_DIR / "hi_timing.srt"
MOVIE = ASM_DIR / "DIR04A_multishot_schematic_v2.mp4"
DIAG_JSON = ASM_DIR / "continuity_diagnostics.json"
MANIFEST = ASM_DIR / "manifest.json"

EXPECTED_BASE = {
    "orig_dir03a_blend": (SRC_ORIG_BLEND, "bae22faf3210065278abd527d19ab5232e51dca324f1c47b23f6f7815c710f36"),
    "hardened_dir03a_blend": (SRC_HARD_BLEND, "fa5322dd3e4848bd9e6b46359849f5fa6b70d47f3c7a4f83953e450c15c4720e"),
    "frozen_dir03a_mp4": (SRC_DIR03A_MP4, "34a7ea1b3686a71e040afaadf7cd381fe69cd75a9b07b16acfb2684c8989d4da"),
    "frozen_v13_mp4": (SRC_V13_MP4, "38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728"),
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def srt_time(sec: float) -> str:
    ms_total = int(round(sec * 1000.0))
    h = ms_total // 3600000
    m = (ms_total % 3600000) // 60000
    s = (ms_total % 60000) // 1000
    ms = ms_total % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def run_cmd(name: str, args, step_metrics: list):
    t = time.perf_counter()
    res = subprocess.run(args, capture_output=True)
    dt = round(time.perf_counter() - t, 3)
    step_metrics.append({"step": name, "seconds": dt, "returncode": res.returncode})
    log_p = ASM_DIR / f"asm_{name}.log"
    assert not log_p.exists(), f"Refusing overwrite: {log_p}"
    log_p.write_bytes(res.stderr)
    if res.returncode != 0:
        raise RuntimeError(f"Step {name} failed (rc={res.returncode}): {res.stderr.decode('utf-8', errors='replace')[-2000:]}")
    return res.stdout


def decode_png_matched(png_path: Path) -> np.ndarray:
    res = subprocess.run(
        [
            "ffmpeg", "-v", "error", "-i", str(png_path),
            "-vf", "format=yuv420p,eq=saturation=0.96:contrast=1.02,format=rgb24",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
        ],
        capture_output=True,
    )
    assert res.returncode == 0, f"FFmpeg PNG decode failed for {png_path}"
    arr = np.frombuffer(res.stdout, dtype=np.uint8)
    assert arr.size == 720 * 1280 * 3
    return arr.reshape((720, 1280, 3)).astype(np.float32) / 255.0


def main():
    for p in [OUT_ROOT, ASM_DIR, EDL_JSON, S01_BLEND, S03_BLEND, SHOTS_SCRIPT, ASSEMBLE_SCRIPT, S01_DIR, S02_DIR, S03_DIR]:
        assert p.resolve().is_relative_to(R), f"Path escapes root: {p}"
    for p in [EDL_JSON, S01_BLEND, S03_BLEND, SHOTS_SCRIPT, PREVIEW_METRICS, S01_METRICS, S03_METRICS]:
        assert p.is_file(), f"Missing required file: {p}"
    assert not ASM_DIR.exists(), f"Refusing overwrite of existing assembly dir: {ASM_DIR}"
    ASM_DIR.mkdir(parents=True, exist_ok=False)

    s01_pngs = [S01_DIR / f"{i:04d}.png" for i in range(1, 73)]
    s02_pngs = [S02_DIR / f"{i:04d}.png" for i in range(1, 97)]
    s03_pngs = [S03_DIR / f"{i:04d}.png" for i in range(1, 73)]
    assert len(list(S01_DIR.glob("*.png"))) == 72 and all(p.is_file() for p in s01_pngs), "Incomplete S01 frames"
    assert len(list(S02_DIR.glob("*.png"))) == 96 and all(p.is_file() for p in s02_pngs), "Incomplete DIR-03A S02 frames"
    assert len(list(S03_DIR.glob("*.png"))) == 72 and all(p.is_file() for p in s03_pngs), "Incomplete S03 frames"

    for label, (path, exp) in EXPECTED_BASE.items():
        got = sha256_file(path)
        assert got == exp, f"Baseline hash mismatch for {label}: {got} != {exp}"

    s02_hashes_before = {p.name: sha256_file(p) for p in s02_pngs}
    other_hashes_before = {
        "edl_v4": sha256_file(EDL_JSON),
        "s01_blend": sha256_file(S01_BLEND),
        "s03_blend": sha256_file(S03_BLEND),
        "shots_script": sha256_file(SHOTS_SCRIPT),
        "assemble_script": sha256_file(ASSEMBLE_SCRIPT),
        "s01_0001": sha256_file(s01_pngs[0]),
        "s01_0072": sha256_file(s01_pngs[-1]),
        "s03_0001": sha256_file(s03_pngs[0]),
        "s03_0072": sha256_file(s03_pngs[-1]),
    }

    edl = json.loads(EDL_JSON.read_text(encoding="utf-8"))
    assert edl["sequence_spec"]["total_frames"] == 240 and edl["sequence_spec"]["duration_s"] == 10.0

    # Export EN and HI timing SRT specs (never burned in)
    en_lines, hi_lines = [], []
    for idx, cue in enumerate(edl["en_hi_timing"]["cues"], start=1):
        w0, w1 = cue["window_s"]
        assert 0.0 <= w0 < w1 <= 10.0
        assert cue["en_est_s"] <= (w1 - w0) and cue["hi_est_s"] <= (w1 - w0)
        ts = f"{srt_time(w0)} --> {srt_time(w1)}"
        en_lines.extend([str(idx), ts, cue["en_draft_text"], ""])
        hi_lines.extend([str(idx), ts, cue["hi_draft_text"], ""])
    with EN_SRT.open("x", encoding="utf-8") as fh:
        fh.write("\n".join(en_lines))
    with HI_SRT.open("x", encoding="utf-8") as fh:
        fh.write("\n".join(hi_lines))

    step_metrics = []
    font = "fontfile='C\\:/Windows/Fonts/arial.ttf'"
    label = "SCHEMATIC TEST \u2014 NOT A HISTORICAL RECONSTRUCTION"
    fc = (
        "[0:v][1:v][2:v]concat=n=3:v=1:a=0,"
        "fps=24,setsar=1,settb=1/24,setpts=PTS-STARTPTS,format=yuv420p,"
        "eq=saturation=0.96:contrast=1.02,"
        "fade=t=in:st=0.0:d=0.25,fade=t=out:st=9.75:d=0.25,"
        "drawbox=x=0:y=0:w=iw:h=36:color=black:t=fill,"
        "drawbox=x=0:y=684:w=iw:h=36:color=black:t=fill,"
        f"drawtext={font}:text='{label}':fontsize=16:fontcolor=#D8D8D8:"
        "shadowcolor=black@0.0:shadowx=0:shadowy=0:x=48:y=694:enable='between(t,0.0,10.0)'[v]"
    )

    run_cmd(
        "encode",
        [
            "ffmpeg", "-hide_banner", "-n",
            "-framerate", "24", "-start_number", "1", "-i", str(S01_DIR / "%04d.png"),
            "-framerate", "24", "-start_number", "1", "-i", str(S02_DIR / "%04d.png"),
            "-framerate", "24", "-start_number", "1", "-i", str(S03_DIR / "%04d.png"),
            "-filter_complex", fc,
            "-map", "[v]",
            "-an",
            "-c:v", "libx264", "-crf", "17",
            "-movflags", "+faststart",
            str(MOVIE),
        ],
        step_metrics,
    )

    probe = json.loads(
        run_cmd(
            "probe",
            ["ffprobe", "-v", "error", "-count_frames", "-show_streams", "-show_format", "-of", "json", str(MOVIE)],
            step_metrics,
        ).decode("utf-8")
    )
    run_cmd("decode", ["ffmpeg", "-v", "error", "-i", str(MOVIE), "-f", "null", "-"], step_metrics)

    # Diagnostic strips & stills (all -n, -fps_mode passthrough, zero overwrites)
    run_cmd("all_frames", ["ffmpeg", "-v", "error", "-n", "-i", str(MOVIE), "-vf", "scale=160:90,tile=20x12:nb_frames=240", "-frames:v", "1", str(ASM_DIR / "all_frames_240.png")], step_metrics)
    run_cmd("keyframes", ["ffmpeg", "-v", "error", "-n", "-i", str(MOVIE), "-vf", "select='eq(n,0)+eq(n,35)+eq(n,71)+eq(n,72)+eq(n,119)+eq(n,167)+eq(n,168)+eq(n,203)+eq(n,239)',scale=426:240,tile=3x3", "-fps_mode", "passthrough", "-frames:v", "1", str(ASM_DIR / "keyframes_9.png")], step_metrics)
    run_cmd("cut1_strip", ["ffmpeg", "-v", "error", "-n", "-i", str(MOVIE), "-vf", "select='between(n,69,74)',scale=426:240,tile=3x2", "-fps_mode", "passthrough", "-frames:v", "1", str(ASM_DIR / "cut1_boundary_f70_75.png")], step_metrics)
    run_cmd("cut2_strip", ["ffmpeg", "-v", "error", "-n", "-i", str(MOVIE), "-vf", "select='between(n,165,170)',scale=426:240,tile=3x2", "-fps_mode", "passthrough", "-frames:v", "1", str(ASM_DIR / "cut2_boundary_f166_171.png")], step_metrics)

    for fn in (1, 72, 73, 168, 169, 240):
        out_s = ASM_DIR / f"dir04a_native_f{fn:03d}.png"
        run_cmd(f"still_f{fn:03d}", ["ffmpeg", "-v", "error", "-n", "-i", str(MOVIE), "-vf", f"select='eq(n,{fn - 1})'", "-fps_mode", "passthrough", "-frames:v", "1", str(out_s)], step_metrics)

    # Full 240-frame NumPy raw RGB audit
    raw_bytes = run_cmd("raw_rgb", ["ffmpeg", "-v", "error", "-i", str(MOVIE), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], step_metrics)
    arr = np.frombuffer(raw_bytes, dtype=np.uint8)
    assert arr.size == 240 * 720 * 1280 * 3, f"Unexpected decoded size: {arr.size}"
    frames = arr.reshape((240, 720, 1280, 3)).astype(np.float32) / 255.0

    active = frames[:, 36:684, :, :]
    maes = [float(np.mean(np.abs(active[i + 1] - active[i]))) for i in range(239)]
    cut1_mae = maes[71]
    cut2_mae = maes[167]
    intra_s01 = maes[6:71]
    intra_s02 = maes[72:167]
    intra_s03 = maes[168:234]
    active_lumas = [float(np.mean(active[i])) for i in range(240)]
    min_inner_luma = min(active_lumas[6:234])

    # 1:1 EDL-to-MP4 active-crop parity at f10, f72, f73, f168, f169, f230
    edl_map = [
        (10, s01_pngs[9], "S01_0010"),
        (72, s01_pngs[71], "S01_0072"),
        (73, s02_pngs[0], "S02_0001"),
        (168, s02_pngs[95], "S02_0096"),
        (169, s03_pngs[0], "S03_0001"),
        (230, s03_pngs[61], "S03_0062"),
    ]
    edl_parity = []
    for tl_f, src_p, src_tag in edl_map:
        src_rgb = decode_png_matched(src_p)[36:684, :, :]
        mp4_rgb = active[tl_f - 1]
        mae = float(np.mean(np.abs(mp4_rgb - src_rgb)))
        edl_parity.append({"timeline_frame": tl_f, "source": src_tag, "active_mae": round(mae, 6)})
        assert mae < 0.015, f"EDL parity mismatch at f{tl_f} ({src_tag}): MAE={mae}"

    def stats(idx):
        crop = active[idx]
        return {
            "luma_mean": round(float(np.mean(0.2126 * crop[:, :, 0] + 0.7152 * crop[:, :, 1] + 0.0722 * crop[:, :, 2])), 5),
            "rgb_mean": [round(float(np.mean(crop[:, :, c])), 5) for c in range(3)],
            "rgb_std": [round(float(np.std(crop[:, :, c])), 5) for c in range(3)],
        }

    ref_bar = frames[71, 684:720, :, :]
    bar_maes = {f"f{fn:03d}_vs_f072": round(float(np.mean(np.abs(frames[fn - 1, 684:720, :, :] - ref_bar))), 6) for fn in (1, 73, 168, 169, 240)}
    assert max(bar_maes.values()) < (1.0 / 255.0), f"Disclosure bar varied unexpectedly: {bar_maes}"

    # Post-assembly hash invariance across ALL 96 reused DIR-03A PNGs + baselines
    s02_hashes_after = {p.name: sha256_file(p) for p in s02_pngs}
    assert s02_hashes_before == s02_hashes_after, "Reused DIR-03A PNGs mutated unexpectedly!"
    for label_k, (path, exp) in EXPECTED_BASE.items():
        assert sha256_file(path) == exp, f"Baseline {label_k} mutated!"

    src_manifest_obj = {
        "pilot_id": "DIR-04A",
        "assembly_pass": 2,
        "s02_reused_dir": str(S02_DIR),
        "s02_originating_blend": str(SRC_ORIG_BLEND),
        "s02_originating_blend_sha256": EXPECTED_BASE["orig_dir03a_blend"][1],
        "s02_frame_count": len(s02_hashes_after),
        "s02_all_96_match_before_and_after": True,
        "s02_frames_sha256": s02_hashes_after,
        "hardened_base_blend": str(SRC_HARD_BLEND),
        "hardened_base_blend_sha256": EXPECTED_BASE["hardened_dir03a_blend"][1],
        "s01_blend_sha256": other_hashes_before["s01_blend"],
        "s03_blend_sha256": other_hashes_before["s03_blend"],
        "s01_boundary_frames": {"0001.png": other_hashes_before["s01_0001"], "0072.png": other_hashes_before["s01_0072"]},
        "s03_boundary_frames": {"0001.png": other_hashes_before["s03_0001"], "0072.png": other_hashes_before["s03_0072"]},
    }
    with SRC_MANIFEST.open("x", encoding="utf-8") as fh:
        json.dump(src_manifest_obj, fh, indent=2)

    diag_obj = {
        "total_frames_decoded": 240,
        "cut1_f72_to_f73_mae": round(cut1_mae, 6),
        "cut2_f168_to_f169_mae": round(cut2_mae, 6),
        "intra_shot_max_1f_mae": {
            "s01_f7_to_f72": round(max(intra_s01), 6),
            "s02_f73_to_f168": round(max(intra_s02), 6),
            "s03_f169_to_f234": round(max(intra_s03), 6),
        },
        "min_inner_active_luma_f7_to_f234": round(min_inner_luma, 5),
        "zero_black_flashes_f7_to_f234": min_inner_luma > 0.05,
        "zero_duplicate_cut_boundary_frames": (cut1_mae > 0.05 and cut2_mae > 0.05),
        "edl_to_mp4_text_free_parity": edl_parity,
        "cut_boundary_stats": {
            "f072_s01_end": stats(71),
            "f073_s02_start": stats(72),
            "f168_s02_end": stats(167),
            "f169_s03_start": stats(168),
        },
        "disclosure_bar_stability_mae": bar_maes,
    }
    with DIAG_JSON.open("x", encoding="utf-8") as fh:
        json.dump(diag_obj, fh, indent=2)

    streams = probe.get("streams", [])
    assert len(streams) == 1 and streams[0]["codec_type"] == "video"
    assert streams[0].get("nb_read_frames") == "240"

    prev_m = json.loads(PREVIEW_METRICS.read_text(encoding="utf-8"))
    s01_m = json.loads(S01_METRICS.read_text(encoding="utf-8"))
    s03_m = json.loads(S03_METRICS.read_text(encoding="utf-8"))
    total_render_s = round(prev_m["total_preview_seconds"] + s01_m["total_seconds"] + s03_m["total_seconds"], 2)
    assert total_render_s <= 720.0

    manifest_obj = {
        "pilot_id": "DIR-04A",
        "task_id": "DIR-04A-EXEC",
        "decision_ref": "DIR-D012",
        "hierarchy_ref": "DIR-D013",
        "assembly_pass": 2,
        "max_assembly_passes": 2,
        "status": "PRODUCED_CANDIDATE_ROUTED_TO_INDEPENDENT_QA_SUPERVISOR_AND_QA_HEAD",
        "nonhistorical": True,
        "audio_policy": "Path A intentionally silent video-only master (-an, 0 audio streams) + unmeasured EN/HI timing SRTs; audio mix/loudness/listening deferred",
        "duration_s": 10.0,
        "fps": 24,
        "frame_count": 240,
        "new_final_frames_rendered": 144,
        "reused_dir03a_frames": 96,
        "render_wall_seconds": {
            "preview_18f": prev_m["total_preview_seconds"],
            "s01_72f": s01_m["total_seconds"],
            "s03_72f": s03_m["total_seconds"],
            "total": total_render_s,
            "cap": 720.0,
        },
        "encode_and_diag_steps": step_metrics,
        "probe": probe,
        "output_mp4": str(MOVIE),
        "output_mp4_sha256": sha256_file(MOVIE),
        "en_srt_sha256": sha256_file(EN_SRT),
        "hi_srt_sha256": sha256_file(HI_SRT),
        "source_manifest_sha256": sha256_file(SRC_MANIFEST),
        "diagnostics_sha256": sha256_file(DIAG_JSON),
        "new_provider_spend_usd": 0.0,
        "new_ai_generations": 0,
        "ide_tokens": None,
        "creator_active_minutes": None,
    }
    with MANIFEST.open("x", encoding="utf-8") as fh:
        json.dump(manifest_obj, fh, indent=2)

    print(json.dumps({
        "output_mp4": str(MOVIE),
        "output_mp4_sha256": manifest_obj["output_mp4_sha256"],
        "en_srt_sha256": manifest_obj["en_srt_sha256"],
        "hi_srt_sha256": manifest_obj["hi_srt_sha256"],
        "source_manifest_sha256": manifest_obj["source_manifest_sha256"],
        "diagnostics_sha256": manifest_obj["diagnostics_sha256"],
        "manifest_sha256": sha256_file(MANIFEST),
        "frames": streams[0].get("nb_read_frames"),
        "duration": probe["format"].get("duration"),
        "total_render_s": total_render_s,
        "cut1_mae": diag_obj["cut1_f72_to_f73_mae"],
        "cut2_mae": diag_obj["cut2_f168_to_f169_mae"],
        "max_edl_parity_mae": max(x["active_mae"] for x in edl_parity),
        "max_bar_mae": max(bar_maes.values()),
    }, indent=2))


if __name__ == "__main__":
    main()
