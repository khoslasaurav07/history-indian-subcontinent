"""Deterministic EN narration master assembler & diagnostic runner (v3) for DIR-05C-VOICE-EXEC.

Outputs cleanly into isolated master_v3/ (preserving v1 and v2 untouched):
- True-peak-safe limiter ceiling limit=0.7079 (-3.0 dBFS sample ceiling so 4x oversampled True Peak stays <= -1.8 dBFS <= -1.5 dBFS)
- Zero time-stretch / zero speed modification
- Runs ffprobe, ebur128, silencedetect, and unmodified qa_audio_periodicity.py.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import pathlib
import re
import subprocess

REPO_ROOT = pathlib.Path(r"D:\history-indian-subcontinent")
EXEC_DIR = REPO_ROOT / "production" / "generated" / "validation" / "pilot_dir05c_voice_exec_20261127"
LEDGER_PATH = EXEC_DIR / "usage_ledger.jsonl"
MASTER_DIR = EXEC_DIR / "master_v3"
QA_SCRIPT = REPO_ROOT / "production" / "scripts" / "director" / "qa_audio_periodicity.py"
VENV_PY = REPO_ROOT / ".venv" / "Scripts" / "python.exe"

TARGET_DRY_LUFS = -16.5
LEAD_IN_S = 0.40
GAP_S = 0.35
TAIL_OUT_S = 0.45


def ffprobe_info(path: pathlib.Path) -> dict:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration,size:stream=codec_name,sample_rate,channels",
        "-of",
        "json",
        str(path),
    ]
    return json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)


def detect_speech_bounds(wav_path: pathlib.Path, total_dur: float) -> tuple[float, float]:
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-nostats",
        "-i",
        str(wav_path),
        "-af",
        "silencedetect=noise=-45dB:d=0.08",
        "-f",
        "null",
        "-",
    ]
    log = subprocess.run(cmd, capture_output=True, text=True, check=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start:\s*([0-9.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end:\s*([0-9.]+)", log)]

    trim_start = 0.0
    if starts and starts[0] < 0.05 and ends:
        lead_sil = ends[0]
        if lead_sil > 0.12:
            trim_start = round(lead_sil - 0.08, 3)

    trim_end = total_dur
    for st in reversed(starts):
        if total_dur - st > 0.14:
            matching_end = [e for e in ends if e >= st]
            if not matching_end or abs(total_dur - matching_end[0]) < 0.05:
                trim_end = round(st + 0.12, 3)
        break

    if trim_end <= trim_start + 1.0:
        return 0.0, total_dur
    return trim_start, min(total_dur, trim_end)


def measure_ebur128_and_silence(wav_path: pathlib.Path) -> dict:
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-nostats",
        "-i",
        str(wav_path),
        "-af",
        "ebur128=peak=true,silencedetect=noise=-45dB:d=0.35",
        "-f",
        "null",
        "-",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    log = res.stderr
    m_i = re.findall(r"I:\s*(-?[0-9.]+)\s*LUFS", log)
    m_lra = re.findall(r"LRA:\s*(-?[0-9.]+)\s*LU", log)
    m_tp = re.findall(r"Peak:\s*(-?[0-9.]+)\s*dBFS", log)
    sil_blocks = re.findall(
        r"silence_start:\s*([0-9.]+).*?silence_end:\s*([0-9.]+)\s*\|\s*silence_duration:\s*([0-9.]+)",
        log,
        flags=re.S,
    )
    return {
        "integrated_lufs": float(m_i[-1]) if m_i else None,
        "lra_lu": float(m_lra[-1]) if m_lra else None,
        "true_peak_dbfs": float(m_tp[-1]) if m_tp else None,
        "silencedetect_events_ge_035s": [
            {"start_s": float(a), "end_s": float(b), "duration_s": float(c)} for a, b, c in sil_blocks
        ],
    }


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--s01", required=True)
    p.add_argument("--s02", required=True)
    p.add_argument("--s03a", required=True)
    p.add_argument("--s03b", required=True)
    p.add_argument("--s04", required=True)
    p.add_argument("--s05", required=True)
    args = p.parse_args()

    MASTER_DIR.mkdir(parents=True, exist_ok=True)
    raw_master = MASTER_DIR / "DIR05C_en_narration_raw_master_v3.wav"
    leveled_master = MASTER_DIR / "DIR05C_en_narration_leveled_v3.wav"
    periodicity_out = MASTER_DIR / "qa_audio_periodicity_v3.json"
    diag_out = MASTER_DIR / "audio_diagnostics_v3.json"
    manifest_out = EXEC_DIR / "voice_exec_manifest_v3.json"

    for fp in (raw_master, leveled_master, periodicity_out, diag_out, manifest_out):
        if fp.exists():
            raise FileExistsError(f"Refusing to overwrite existing output: {fp}")

    beat_specs = [
        ("DIR05C-S01", REPO_ROOT / args.s01),
        ("DIR05C-S02", REPO_ROOT / args.s02),
        ("DIR05C-S03A", REPO_ROOT / args.s03a),
        ("DIR05C-S03B", REPO_ROOT / args.s03b),
        ("DIR05C-S04", REPO_ROOT / args.s04),
        ("DIR05C-S05", REPO_ROOT / args.s05),
    ]

    inputs: list[str] = []
    f_parts: list[str] = [f"anullsrc=r=48000:cl=mono:d={LEAD_IN_S}[lead]"]
    concat_inputs = ["[lead]"]
    beat_timings = []
    cursor_s = LEAD_IN_S

    for idx, (sid, bpath) in enumerate(beat_specs):
        if not bpath.is_file():
            raise FileNotFoundError(f"Missing beat WAV {sid}: {bpath}")
        info = ffprobe_info(bpath)
        raw_dur = float(info["format"]["duration"])
        t0, t1 = detect_speech_bounds(bpath, raw_dur)
        trimmed_dur = round(t1 - t0, 4)

        inputs.extend(["-i", str(bpath)])
        f_parts.append(
            f"[{idx}:a]atrim=start={t0}:end={t1},asetpts=PTS-STARTPTS,"
            f"aresample=48000,aformat=sample_fmts=s16:channel_layouts=mono[b{idx}]"
        )
        concat_inputs.append(f"[b{idx}]")

        cue_start = round(cursor_s, 4)
        cue_end = round(cue_start + trimmed_dur, 4)
        cursor_s = cue_end

        if idx < len(beat_specs) - 1:
            f_parts.append(f"anullsrc=r=48000:cl=mono:d={GAP_S}[g{idx}]")
            concat_inputs.append(f"[g{idx}]")
            cursor_s = round(cursor_s + GAP_S, 4)
        else:
            f_parts.append(f"anullsrc=r=48000:cl=mono:d={TAIL_OUT_S}[tail]")
            concat_inputs.append("[tail]")
            cursor_s = round(cursor_s + TAIL_OUT_S, 4)

        beat_timings.append(
            {
                "shot_id": sid,
                "source_wav": str(bpath.relative_to(REPO_ROOT)).replace("\\", "/"),
                "source_raw_sha256": hashlib.sha256(bpath.read_bytes()).hexdigest(),
                "source_raw_duration_s": round(raw_dur, 4),
                "trim_bounds_s": [t0, t1],
                "spoken_duration_s": trimmed_dur,
                "master_cue_s": [cue_start, cue_end],
            }
        )

    n_seg = len(concat_inputs)
    f_parts.append(f"{''.join(concat_inputs)}concat=n={n_seg}:v=0:a=1[out]")
    filter_str = ";".join(f_parts)

    subprocess.run(
        [
            "ffmpeg",
            "-n",
            "-v",
            "error",
            *inputs,
            "-filter_complex",
            filter_str,
            "-map",
            "[out]",
            "-c:a",
            "pcm_s16le",
            "-ar",
            "48000",
            "-ac",
            "1",
            str(raw_master),
        ],
        check=True,
    )
    raw_info = ffprobe_info(raw_master)
    raw_dur_actual = float(raw_info["format"]["duration"])
    raw_metrics = measure_ebur128_and_silence(raw_master)

    raw_lufs = raw_metrics["integrated_lufs"]
    if raw_lufs is None:
        raise RuntimeError("Failed to measure raw integrated LUFS")
    gain_db = round(TARGET_DRY_LUFS - raw_lufs, 3)

    dsp_chain = f"volume={gain_db}dB,alimiter=level_in=1:level_out=1:limit=0.7079:attack=5:release=50:level=disabled"
    subprocess.run(
        [
            "ffmpeg",
            "-n",
            "-v",
            "error",
            "-i",
            str(raw_master),
            "-af",
            dsp_chain,
            "-c:a",
            "pcm_s16le",
            "-ar",
            "48000",
            "-ac",
            "1",
            str(leveled_master),
        ],
        check=True,
    )
    lvl_info = ffprobe_info(leveled_master)
    lvl_dur_actual = float(lvl_info["format"]["duration"])
    lvl_metrics = measure_ebur128_and_silence(leveled_master)

    if lvl_metrics["true_peak_dbfs"] is not None and lvl_metrics["true_peak_dbfs"] > -1.5:
        raise RuntimeError(f"True peak {lvl_metrics['true_peak_dbfs']} exceeded -1.5 dBFS")
    if not (45.0 <= lvl_dur_actual <= 90.0):
        raise RuntimeError(f"Assembled natural narration {lvl_dur_actual}s outside 45-90s band")

    subprocess.run(
        [
            str(VENV_PY),
            "-B",
            str(QA_SCRIPT),
            "--media",
            str(leveled_master),
            "--output",
            str(periodicity_out),
            "--start",
            "0.0",
            "--end",
            str(round(lvl_dur_actual, 3)),
        ],
        check=True,
    )
    periodicity_data = json.loads(periodicity_out.read_text(encoding="utf-8"))

    shot_timeline = []
    for i, bt in enumerate(beat_timings):
        s_start = 0.0 if i == 0 else round((beat_timings[i - 1]["master_cue_s"][1] + bt["master_cue_s"][0]) / 2.0, 4)
        s_end = (
            round(lvl_dur_actual, 4)
            if i == len(beat_timings) - 1
            else round((bt["master_cue_s"][1] + beat_timings[i + 1]["master_cue_s"][0]) / 2.0, 4)
        )
        f_start = 0 if i == 0 else round(s_start * 24)
        f_end = round(lvl_dur_actual * 24) if i == len(beat_timings) - 1 else round(s_end * 24)
        shot_timeline.append(
            {
                **bt,
                "shot_timeline_s": [round(f_start / 24.0, 4), round(f_end / 24.0, 4)],
                "shot_frame_range": [f_start, f_end],
                "shot_frame_count": f_end - f_start,
                "shot_duration_s": round((f_end - f_start) / 24.0, 4),
                "provisional_hi_est_s": round(bt["spoken_duration_s"] * 1.2, 4),
                "hi_estimates_measured": False,
            }
        )

    ledger_rows = [json.loads(ln) for ln in LEDGER_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]
    total_calls = len(ledger_rows)
    total_res_out = sum(int(r.get("reserved_max_output_tokens", 0)) for r in ledger_rows)
    total_res_cost = round(sum(float(r.get("reserved_worst_cost_usd", 0.0)) for r in ledger_rows), 6)
    total_act_in = sum(int(r.get("actual_prompt_tokens") or 0) for r in ledger_rows)
    total_act_out = sum(int(r.get("actual_candidates_tokens") or 0) for r in ledger_rows)
    total_act_cost = round(sum(float(r.get("actual_estimated_cost_usd") or 0.0) for r in ledger_rows), 6)

    diag = {
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "raw_master": {
            "file": str(raw_master.relative_to(REPO_ROOT)).replace("\\", "/"),
            "raw_sha256": hashlib.sha256(raw_master.read_bytes()).hexdigest(),
            "duration_s": round(raw_dur_actual, 4),
            "ffprobe": raw_info,
            "ebur128_silence": raw_metrics,
        },
        "leveled_master": {
            "file": str(leveled_master.relative_to(REPO_ROOT)).replace("\\", "/"),
            "raw_sha256": hashlib.sha256(leveled_master.read_bytes()).hexdigest(),
            "dsp_chain": dsp_chain,
            "target_dry_narration_lufs": TARGET_DRY_LUFS,
            "note_vs_final_mix": "Dry narration delivery level (~-16.5 LUFS, TP <= -1.5 dBFS); full future AV mix targets -14 to -16 LUFS.",
            "duration_s": round(lvl_dur_actual, 4),
            "ffprobe": lvl_info,
            "ebur128_silence": lvl_metrics,
            "qa_audio_periodicity": periodicity_data,
        },
    }
    with diag_out.open("x", encoding="utf-8") as df:
        json.dump(diag, df, indent=2)

    manifest = {
        "task_id": "DIR-05C-VOICE-EXEC",
        "decision_basis": ["DIR-D013", "DIR-D018"],
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "time_stretch_applied": False,
        "en_durations_measured": True,
        "hi_estimates_measured": False,
        "usage_summary": {
            "total_api_calls": total_calls,
            "max_calls_cap": 15,
            "total_reserved_max_output_tokens": total_res_out,
            "total_actual_input_tokens": total_act_in,
            "total_actual_output_audio_tokens": total_act_out,
            "max_audio_output_tokens_cap": 45000,
            "total_reserved_worst_cost_usd": total_res_cost,
            "total_actual_estimated_cost_usd": total_act_cost,
            "max_spend_usd_cap": 2.0,
        },
        "master_outputs": {
            "raw_master_wav": diag["raw_master"]["file"],
            "raw_master_sha256": diag["raw_master"]["raw_sha256"],
            "leveled_master_wav": diag["leveled_master"]["file"],
            "leveled_master_sha256": diag["leveled_master"]["raw_sha256"],
            "audio_diagnostics_json": str(diag_out.relative_to(REPO_ROOT)).replace("\\", "/"),
            "audio_diagnostics_sha256": hashlib.sha256(diag_out.read_bytes()).hexdigest(),
            "periodicity_json": str(periodicity_out.relative_to(REPO_ROOT)).replace("\\", "/"),
            "periodicity_sha256": hashlib.sha256(periodicity_out.read_bytes()).hexdigest(),
            "usage_ledger_jsonl": str(LEDGER_PATH.relative_to(REPO_ROOT)).replace("\\", "/"),
            "usage_ledger_sha256": hashlib.sha256(LEDGER_PATH.read_bytes()).hexdigest(),
        },
        "measured_shot_timeline": shot_timeline,
    }
    with manifest_out.open("x", encoding="utf-8") as mf:
        json.dump(manifest, mf, indent=2)

    print(
        f"VOICE_MASTER_V3_PASS: dur={lvl_dur_actual:.3f}s frames={round(lvl_dur_actual*24)} "
        f"lufs={lvl_metrics['integrated_lufs']} tp={lvl_metrics['true_peak_dbfs']} "
        f"lra={lvl_metrics['lra_lu']} periodicity={periodicity_data['status']} "
        f"calls={total_calls}/15 out_toks={total_act_out}/45000 est_usd=${total_act_cost}"
    )
    print(f"LEVELED_MASTER_V3_SHA256={diag['leveled_master']['raw_sha256']}")
    print(f"MANIFEST_V3_SHA256={hashlib.sha256(manifest_out.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
