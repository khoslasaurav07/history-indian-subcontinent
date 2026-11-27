"""Bounded, hard-capped Gemini TTS narration execution script (v2) for DIR-05C-VOICE-EXEC.

Enforces DIR-D018 preconditions and hard caps BEFORE EVERY API CALL:
- Allow-listed models ONLY: gemini-2.5-pro-preview-tts (primary) | gemini-2.5-flash-preview-tts (fallback)
- Mandatory non-empty --paid-tier-confirmed-ref
- Conservative worst-case reservation BEFORE every call (including failures/retries):
  <= 15 calls, <= 45,000 reserved audio output tokens, <= $2.00 reserved USD
- Exclusive 'xb' WAV creation (zero overwrite, zero time-stretch) + append-only usage_ledger.jsonl
- Never exposes API keys.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import re
import subprocess
import wave

from google import genai
from google.genai import types

REPO_ROOT = pathlib.Path(r"D:\history-indian-subcontinent")
PREFLIGHT_JSON = REPO_ROOT / "director" / "pilots" / "DIR-05" / "DIR-05C-VOICE-PREFLIGHT-v3.json"
EXEC_DIR = REPO_ROOT / "production" / "generated" / "validation" / "pilot_dir05c_voice_exec_20261127"
TAKES_DIR = EXEC_DIR / "takes"
LEDGER_PATH = EXEC_DIR / "usage_ledger.jsonl"

ALLOWED_MODELS = {
    "gemini-2.5-pro-preview-tts": {"in_usd_per_1m": 1.00, "out_usd_per_1m": 20.00},
    "gemini-2.5-flash-preview-tts": {"in_usd_per_1m": 0.50, "out_usd_per_1m": 10.00},
}

MAX_CALLS = 15
MAX_AUDIO_OUTPUT_TOKENS = 45000
MAX_SPEND_USD = 2.00


def parse_sample_rate(mime_type: str | None) -> int:
    if not mime_type:
        return 24000
    m = re.search(r"rate=(\d+)", mime_type)
    return int(m.group(1)) if m else 24000


def worst_case_cost(model_id: str, input_tokens: int, max_output_tokens: int) -> float:
    r = ALLOWED_MODELS[model_id]
    return (input_tokens * r["in_usd_per_1m"] + max_output_tokens * r["out_usd_per_1m"]) / 1_000_000.0


def actual_est_cost(model_id: str, prompt_tokens: int | None, out_tokens: int | None) -> float | None:
    if prompt_tokens is None or out_tokens is None:
        return None
    r = ALLOWED_MODELS[model_id]
    return round((prompt_tokens * r["in_usd_per_1m"] + out_tokens * r["out_usd_per_1m"]) / 1_000_000.0, 6)


def load_ledger_totals() -> tuple[int, int, float]:
    if not LEDGER_PATH.exists():
        return 0, 0, 0.0
    calls = 0
    out_toks = 0
    cost = 0.0
    for line in LEDGER_PATH.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rec = json.loads(line)
            calls += 1
            out_toks += int(rec.get("reserved_max_output_tokens", 0))
            cost += float(rec.get("reserved_worst_cost_usd", 0.0))
    return calls, out_toks, cost


def write_pcm_to_wav_exclusive(pcm_bytes: bytes, out_wav: pathlib.Path, sample_rate: int) -> None:
    if out_wav.exists():
        raise FileExistsError(f"Refusing to overwrite existing WAV: {out_wav}")
    with out_wav.open("xb") as raw_f:
        with wave.open(raw_f, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sample_rate)
            wf.writeframes(pcm_bytes)


def ffprobe_wav(path: pathlib.Path) -> dict:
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


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["audition", "beat", "pickup"], required=True)
    p.add_argument("--shot", required=True)
    p.add_argument("--voice", required=True)
    p.add_argument("--tag", default="")
    p.add_argument("--note", default="")
    p.add_argument("--model", choices=sorted(ALLOWED_MODELS.keys()), default="gemini-2.5-pro-preview-tts")
    p.add_argument("--max-output-tokens", type=int, default=2200)
    p.add_argument("--paid-tier-confirmed-ref", required=True)
    args = p.parse_args()

    if len(args.paid_tier_confirmed_ref.strip()) < 10:
        raise RuntimeError("BLOCKED: Paid Tier confirmation reference required")
    api_key = os.environ.get("GEMINI_API_KEY", "")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY missing")

    preflight = json.loads(PREFLIGHT_JSON.read_text(encoding="utf-8"))
    shot_map = {s["shot_id"]: s for s in preflight["shots"]}
    if args.shot not in shot_map:
        raise KeyError(f"Unknown shot_id {args.shot!r}")
    text = shot_map[args.shot]["en_script"]

    # Conservative prompt input estimate (~2.5x words + direction header)
    est_in_tokens = max(80, int(len(text.split()) * 3) + 40)
    res_cost = worst_case_cost(args.model, est_in_tokens, args.max_output_tokens)

    EXEC_DIR.mkdir(parents=True, exist_ok=True)
    TAKES_DIR.mkdir(parents=True, exist_ok=True)

    prior_calls, prior_out_toks, prior_res_cost = load_ledger_totals()
    if prior_calls + 1 > MAX_CALLS:
        raise RuntimeError(f"STOP CAP: calls={prior_calls} reached MAX_CALLS={MAX_CALLS}")
    if prior_out_toks + args.max_output_tokens > MAX_AUDIO_OUTPUT_TOKENS:
        raise RuntimeError(
            f"STOP CAP: reserved out_tokens={prior_out_toks + args.max_output_tokens} > {MAX_AUDIO_OUTPUT_TOKENS}"
        )
    if prior_res_cost + res_cost > MAX_SPEND_USD:
        raise RuntimeError(f"STOP CAP: reserved cost=${prior_res_cost + res_cost:.4f} > ${MAX_SPEND_USD:.2f}")

    slot = prior_calls + 1
    suffix = f"_{args.tag}" if args.tag else ""
    label = f"{slot:02d}_{args.mode}_{args.shot}_{args.voice}{suffix}"
    out_wav = TAKES_DIR / f"{label}.wav"
    if out_wav.exists():
        raise FileExistsError(f"Refusing to overwrite {out_wav}")

    style_dir = (
        "Say the following in a calm, authoritative, measured documentary narrator tone"
        + (f" ({args.note})" if args.note else "")
        + ": "
    )
    prompt = style_dir + text

    client = genai.Client(api_key=api_key, http_options=types.HttpOptions(api_version="v1beta"))
    model_meta = client.models.get(model=args.model)
    if "generateContent" not in (getattr(model_meta, "supported_actions", []) or []):
        raise RuntimeError(f"Model {args.model} lacks generateContent")

    entry = {
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "slot": slot,
        "mode": args.mode,
        "shot_id": args.shot,
        "label": label,
        "model_id": args.model,
        "voice_name": args.voice,
        "style_direction": style_dir,
        "spoken_text_verbatim": text,
        "paid_tier_confirmed_ref": args.paid_tier_confirmed_ref,
        "est_input_tokens": est_in_tokens,
        "reserved_max_output_tokens": args.max_output_tokens,
        "reserved_worst_cost_usd": round(res_cost, 6),
    }

    try:
        resp = client.models.generate_content(
            model=args.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_modalities=["AUDIO"],
                max_output_tokens=args.max_output_tokens,
                speech_config=types.SpeechConfig(
                    voice_config=types.VoiceConfig(
                        prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=args.voice)
                    )
                ),
            ),
        )
        cand = resp.candidates[0]
        finish_reason = str(getattr(cand, "finish_reason", None))
        part = cand.content.parts[0]
        inline = part.inline_data
        mime_type = getattr(inline, "mime_type", None)
        pcm_bytes = inline.data
        sample_rate = parse_sample_rate(mime_type)
        write_pcm_to_wav_exclusive(pcm_bytes, out_wav, sample_rate=sample_rate)

        usage = getattr(resp, "usage_metadata", None)
        p_tok = getattr(usage, "prompt_token_count", None)
        c_tok = getattr(usage, "candidates_token_count", None)
        t_tok = getattr(usage, "total_token_count", None)
        probe = ffprobe_wav(out_wav)
        dur_s = float(probe["format"]["duration"])
        raw_sha = hashlib.sha256(out_wav.read_bytes()).hexdigest()

        entry.update(
            {
                "status": "OK",
                "finish_reason": finish_reason,
                "mime_type": mime_type,
                "sample_rate_hz": sample_rate,
                "wav_file": str(out_wav.relative_to(REPO_ROOT)).replace("\\", "/"),
                "bytes": out_wav.stat().st_size,
                "duration_s": round(dur_s, 4),
                "raw_sha256": raw_sha,
                "actual_prompt_tokens": p_tok,
                "actual_candidates_tokens": c_tok,
                "actual_total_tokens": t_tok,
                "actual_estimated_cost_usd": actual_est_cost(args.model, p_tok, c_tok),
            }
        )
        with LEDGER_PATH.open("a", encoding="utf-8") as lf:
            lf.write(json.dumps(entry) + "\n")

        print(
            f"CALL_{slot:02d}_OK: {entry['wav_file']} dur={dur_s:.3f}s rate={sample_rate} "
            f"tokens=({p_tok},{c_tok}) est_cost=${entry['actual_estimated_cost_usd']} "
            f"finish={finish_reason} sha256={raw_sha}"
        )
    except Exception as exc:
        entry.update({"status": f"FAILED: {type(exc).__name__}: {exc}"})
        with LEDGER_PATH.open("a", encoding="utf-8") as lf:
            lf.write(json.dumps(entry) + "\n")
        raise


if __name__ == "__main__":
    main()
