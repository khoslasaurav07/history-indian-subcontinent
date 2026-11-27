"""Bounded, hard-capped Gemini TTS narration runner for DIR-05C-VOICE-EXEC.

Enforces DIR-D018 preconditions BEFORE any paid TTS generation call:
- Read-only v1beta model catalog verification ($0)
- Strict model allow-list: gemini-2.5-pro-preview-tts | gemini-2.5-flash-preview-tts
- Hard refusal unless --paid-tier-confirmed-ref is explicitly provided (zero silent Free-Tier calls)
- Conservative worst-case reservation BEFORE every call against:
  <= 15 calls, <= 45,000 audio output tokens, <= $2.00 USD
- Exclusive 'xb'/'x' creation (zero overwrite, zero time-stretch) + append-only usage_ledger.jsonl
- Supports --dry-run ($0, 0 TTS calls) for exact preflight & cap verification.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import struct
import subprocess
import time
import wave

from google import genai
from google.genai import types

REPO_ROOT = pathlib.Path(r"D:\history-indian-subcontinent")
PREFLIGHT_JSON = REPO_ROOT / "director" / "pilots" / "DIR-05" / "DIR-05C-VOICE-PREFLIGHT-v3.json"
DRYRUN_OUT = (
    REPO_ROOT
    / "production"
    / "generated"
    / "validation"
    / "pilot_dir05c_voice_preflight_20261127"
    / "dry_run_preflight_report.json"
)
EXEC_DIR = REPO_ROOT / "production" / "generated" / "validation" / "pilot_dir05c_voice_exec_20261127"

ALLOWED_MODELS = {
    "gemini-2.5-pro-preview-tts": {
        "in_usd_per_1m": 1.00,
        "out_usd_per_1m": 20.00,
        "free_tier_available": False,
    },
    "gemini-2.5-flash-preview-tts": {
        "in_usd_per_1m": 0.50,
        "out_usd_per_1m": 10.00,
        "free_tier_available": True,  # Free tier explicitly excluded by DIR-05C policy
    },
}

MAX_CALLS = 15
MAX_AUDIO_OUTPUT_TOKENS = 45000
MAX_SPEND_USD = 2.00


def verify_model_v1beta(client: genai.Client, model_id: str) -> dict:
    m = client.models.get(model=model_id)
    actions = list(getattr(m, "supported_actions", []) or [])
    if "generateContent" not in actions:
        raise RuntimeError(f"Model {model_id} missing generateContent action: {actions}")
    return {
        "name": getattr(m, "name", None),
        "display_name": getattr(m, "display_name", None),
        "input_token_limit": getattr(m, "input_token_limit", None),
        "output_token_limit": getattr(m, "output_token_limit", None),
        "supported_actions": actions,
    }


def worst_case_call_cost_usd(model_id: str, input_tokens: int, max_output_tokens: int) -> float:
    rates = ALLOWED_MODELS[model_id]
    return (input_tokens * rates["in_usd_per_1m"] + max_output_tokens * rates["out_usd_per_1m"]) / 1_000_000.0


def build_planned_schedule(model_id: str, shots: list[dict]) -> dict:
    # Reserve conservative worst-case bounds for 3 short auditions + 6 beat/full takes + 6 pickup reserve = 15 calls max.
    # Total output_token_cap across all 15 planned calls strictly <= 45,000.
    calls = []
    for idx, label in enumerate(("audition_hook_take1", "audition_names_s03a_take1", "audition_names_s03b_take1"), 1):
        calls.append({"slot": idx, "kind": "audition", "label": label, "est_input_tokens": 120, "max_output_tokens": 1600})
    for idx, s in enumerate(shots, 4):
        calls.append(
            {
                "slot": idx,
                "kind": "beat_take",
                "label": s["shot_id"],
                "est_input_tokens": 140,
                "max_output_tokens": 2200,
            }
        )
    for idx in range(10, 16):
        calls.append(
            {
                "slot": idx,
                "kind": "pickup_reserve",
                "label": f"pickup_slot_{idx}",
                "est_input_tokens": 140,
                "max_output_tokens": 4500,
            }
        )

    assert len(calls) == MAX_CALLS
    total_reserved_out = sum(c["max_output_tokens"] for c in calls)
    total_reserved_in = sum(c["est_input_tokens"] for c in calls)
    assert total_reserved_out <= MAX_AUDIO_OUTPUT_TOKENS
    worst_usd = worst_case_call_cost_usd(model_id, total_reserved_in, total_reserved_out)
    assert worst_usd <= MAX_SPEND_USD
    return {
        "planned_max_calls": len(calls),
        "total_reserved_input_tokens": total_reserved_in,
        "total_reserved_max_output_tokens": total_reserved_out,
        "worst_case_total_cost_usd": round(worst_usd, 6),
        "calls": calls,
    }


def write_pcm_to_wav_exclusive(pcm_bytes: bytes, out_wav: pathlib.Path, sample_rate: int = 24000) -> None:
    if out_wav.exists():
        raise FileExistsError(f"Refusing to overwrite WAV: {out_wav}")
    with out_wav.open("xb") as raw_f:
        with wave.open(raw_f, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sample_rate)
            wf.writeframes(pcm_bytes)


def measure_wav(wav_path: pathlib.Path) -> dict:
    probe_cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration,size:stream=codec_name,sample_rate,channels",
        "-of",
        "json",
        str(wav_path),
    ]
    probe = json.loads(subprocess.run(probe_cmd, capture_output=True, text=True, check=True).stdout)
    eb_cmd = [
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
    eb_res = subprocess.run(eb_cmd, capture_output=True, text=True, check=True)
    return {
        "ffprobe": probe,
        "ffmpeg_audio_log": eb_res.stderr,
        "raw_sha256": hashlib.sha256(wav_path.read_bytes()).hexdigest(),
    }


def run_dry_run(model_id: str) -> None:
    preflight = json.loads(PREFLIGHT_JSON.read_text(encoding="utf-8"))
    shots = preflight["shots"]
    assert len(shots) == 6
    api_key = os.environ.get("GEMINI_API_KEY", "")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY missing from environment")

    client = genai.Client(api_key=api_key, http_options=types.HttpOptions(api_version="v1beta"))
    model_meta = verify_model_v1beta(client, model_id)
    schedule = build_planned_schedule(model_id, shots)

    DRYRUN_OUT.parent.mkdir(parents=True, exist_ok=True)
    if DRYRUN_OUT.exists():
        raise FileExistsError(f"Refusing to overwrite dry-run report: {DRYRUN_OUT}")

    report = {
        "task_id": "DIR-05C-VOICE-EXEC",
        "mode": "DRY_RUN_ZERO_GENERATION",
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "model_id": model_id,
        "api_version": "v1beta",
        "read_only_model_metadata": model_meta,
        "pricing_rates_verified_ai_google_dev": ALLOWED_MODELS[model_id],
        "paid_tier_confirmed_evidence": None,
        "execution_status": "BLOCKED_PENDING_CREATOR_PAID_TIER_BILLING_CONFIRMATION",
        "script_v3_shot_count": len(shots),
        "script_v3_whitespace_words": preflight["sequence_spec_v3"]["en_total_whitespace_words"],
        "script_v3_split_tokens": preflight["sequence_spec_v3"]["en_total_hyphen_dash_split_tokens"],
        "tts_calls_executed": 0,
        "actual_spend_usd": 0.0,
        "hard_caps": {
            "max_calls": MAX_CALLS,
            "max_audio_output_tokens": MAX_AUDIO_OUTPUT_TOKENS,
            "max_spend_usd": MAX_SPEND_USD,
        },
        "reserved_schedule": schedule,
    }
    with DRYRUN_OUT.open("x", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(
        f"DRY_RUN_PASS: model={model_meta['name']} max_calls={schedule['planned_max_calls']} "
        f"reserved_out_tokens={schedule['total_reserved_max_output_tokens']} "
        f"worst_case_usd={schedule['worst_case_total_cost_usd']} tts_calls=0 spend=0.0"
    )
    print(f"DRY_RUN_REPORT={DRYRUN_OUT} sha256={hashlib.sha256(DRYRUN_OUT.read_bytes()).hexdigest()}")


def execute_live(model_id: str, paid_ref: str, voice_name: str, phase: str) -> None:
    if not paid_ref or len(paid_ref.strip()) < 8:
        raise RuntimeError(
            "BLOCKED: --paid-tier-confirmed-ref is mandatory before ANY paid Gemini TTS call "
            "(record Creator Paid-Tier console/Notion confirmation first)."
        )
    api_key = os.environ.get("GEMINI_API_KEY", "")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY missing from environment")

    preflight = json.loads(PREFLIGHT_JSON.read_text(encoding="utf-8"))
    shots = preflight["shots"]
    client = genai.Client(api_key=api_key, http_options=types.HttpOptions(api_version="v1beta"))
    model_meta = verify_model_v1beta(client, model_id)
    schedule = build_planned_schedule(model_id, shots)

    EXEC_DIR.mkdir(parents=True, exist_ok=True)
    ledger_path = EXEC_DIR / "usage_ledger.jsonl"
    prior_calls = 0
    prior_out_tokens = 0
    prior_cost = 0.0
    if ledger_path.exists():
        for line in ledger_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                prior_calls += 1
                prior_out_tokens += int(rec.get("reserved_max_output_tokens", 0))
                prior_cost += float(rec.get("reserved_worst_cost_usd", 0.0))

    items = (
        [
            ("audition_01_hook", shots[0]["en_script"], 1600),
            ("audition_02_plassey", shots[2]["en_script"], 1600),
            ("audition_03_buxar", shots[3]["en_script"], 1600),
        ]
        if phase == "auditions"
        else [(s["shot_id"], s["en_script"], 2200) for s in shots]
    )

    for label, text, max_out in items:
        in_tok_est = max(64, int(len(text.split()) * 2.5))
        res_cost = worst_case_call_cost_usd(model_id, in_tok_est, max_out)
        if prior_calls + 1 > MAX_CALLS:
            raise RuntimeError("STOP: Call cap 15 reached")
        if prior_out_tokens + max_out > MAX_AUDIO_OUTPUT_TOKENS:
            raise RuntimeError("STOP: Reserved audio output token cap 45,000 reached")
        if prior_cost + res_cost > MAX_SPEND_USD:
            raise RuntimeError("STOP: Reserved $2.00 spend cap reached")

        prior_calls += 1
        prior_out_tokens += max_out
        prior_cost += res_cost
        entry = {
            "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "slot": prior_calls,
            "label": label,
            "model_id": model_id,
            "voice_name": voice_name,
            "paid_tier_confirmed_ref": paid_ref,
            "reserved_max_output_tokens": max_out,
            "reserved_worst_cost_usd": round(res_cost, 6),
        }
        try:
            prompt = (
                "Speak with calm, clear, authoritative documentary pacing and crisp enunciation "
                "for South Asian historical terms:\n" + text
            )
            resp = client.models.generate_content(
                model=model_id,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_modalities=["AUDIO"],
                    max_output_tokens=max_out,
                    speech_config=types.SpeechConfig(
                        voice_config=types.VoiceConfig(
                            prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voice_name)
                        )
                    ),
                ),
            )
            part = resp.candidates[0].content.parts[0]
            pcm_data = part.inline_data.data
            out_wav = EXEC_DIR / f"{prior_calls:02d}_{label}_{voice_name}.wav"
            write_pcm_to_wav_exclusive(pcm_data, out_wav, sample_rate=24000)
            usage = getattr(resp, "usage_metadata", None)
            entry["status"] = "OK"
            entry["wav_file"] = str(out_wav.relative_to(REPO_ROOT)).replace("\\", "/")
            entry["wav_sha256"] = hashlib.sha256(out_wav.read_bytes()).hexdigest()
            entry["actual_usage_metadata"] = {
                "prompt_token_count": getattr(usage, "prompt_token_count", None),
                "candidates_token_count": getattr(usage, "candidates_token_count", None),
                "total_token_count": getattr(usage, "total_token_count", None),
            }
        except Exception as exc:
            entry["status"] = f"FAILED: {type(exc).__name__}: {exc}"
            with ledger_path.open("a", encoding="utf-8") as lf:
                lf.write(json.dumps(entry) + "\n")
            raise
        with ledger_path.open("a", encoding="utf-8") as lf:
            lf.write(json.dumps(entry) + "\n")
        print(f"GENERATED {entry['wav_file']} sha256={entry['wav_sha256']}")

    print(f"COMPLETED {phase} with model={model_meta['name']} calls={prior_calls}/{MAX_CALLS}")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--model", choices=sorted(ALLOWED_MODELS.keys()), default="gemini-2.5-pro-preview-tts")
    p.add_argument("--voice", default="Charon")
    p.add_argument("--phase", choices=["auditions", "beats"], default="auditions")
    p.add_argument("--paid-tier-confirmed-ref", default="")
    args = p.parse_args()

    if args.dry_run:
        run_dry_run(args.model)
    else:
        execute_live(args.model, args.paid_tier_confirmed_ref, args.voice, args.phase)


if __name__ == "__main__":
    main()
