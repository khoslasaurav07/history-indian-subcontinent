import json
import math
import runpy
from pathlib import Path

import numpy as np
from scipy import signal


OUT = Path(__file__).resolve().parent
ROOT = Path(r"D:\history-indian-subcontinent").resolve(strict=True)
GENERATED = ROOT / "production/generated"
assert OUT == GENERATED / "eic-bale-intro-30-v1/audio"
GUIDE_PATH = (GENERATED / "eic-opening-detailed-v3-audio/build-guide-v1.py").resolve(strict=True)
assert GUIDE_PATH.is_relative_to(ROOT)
GUIDE = runpy.run_path(str(GUIDE_PATH))
GUIDE["render_takes"].__globals__.update(OUT=OUT, LENGTH_SCALE=1.43)
RATE = GUIDE["MASTER_RATE"]
NATIVE_RATE = GUIDE["RATE"]
DURATION = 34
LEAD = 0.68
TAIL = 0.64
GAPS = [0.76, 0.48, 0.86, 0.91, 1.12]
LINES = [
    ("From the river at Calcutta, you can see the ships and the walls of a fort.",
     ["From the river at Calcutta", "you can see the", "ships", "and the", "walls of a fort"]),
    ("Follow that cloth bale.", ["Follow that", "cloth bale"]),
    ("A porter lifts it from the boat and carries it through the gate.",
     ["A porter", "lifts it", "from the boat", "and", "carries it", "through the gate"]),
    ("Inside, a clerk records it for the East India Company.",
     ["Inside", "a clerk", "records it", "for the", "East India Company"]),
    ("The Mughal emperor had given the Company favorable terms for trade.",
     ["The", "Mughal emperor", "had given the Company", "favorable terms for trade"]),
    ("But who had given these merchants permission to strengthen the walls?",
     ["But who had given these merchants", "permission", "to", "strengthen the walls"]),
]


def position(samples):
    return round(samples / RATE, 3)


def rms(audio):
    return float(np.sqrt(np.mean(np.square(audio))))


def normalize_bed(audio, target):
    return audio * target / rms(audio)


def resample_for_edit(take, tempo):
    filters = "highpass=f=68,lowpass=f=10200"
    if abs(tempo - 1) > 0.005:
        filters += f",atempo={tempo:.6f}"
    return GUIDE["ffmpeg_audio"](
        ["-f", "f32le", "-ar", str(NATIVE_RATE), "-ac", "1", "-i", "pipe:0", "-af", filters],
        take.astype("<f4").tobytes(),
    )


def add_ambience(dry, interior_seconds, gate_seconds):
    scene_time = np.arange(len(dry)) / RATE
    river = GUIDE["make_river_bed"](len(dry))
    room = np.random.default_rng(20261206).normal(size=len(dry))
    room = signal.sosfilt(signal.butter(2, [110, 760], btype="bandpass", fs=RATE, output="sos"), room)
    room = normalize_bed(room, 0.0017)
    muffled = signal.sosfilt(signal.butter(2, 470, fs=RATE, output="sos"), river)
    muffled = normalize_bed(muffled, 0.0021)
    open_water = river * np.interp(scene_time, [0, LEAD, gate_seconds - 0.3, interior_seconds + 0.3],
                                   [1.18, 0.87, 0.78, 0.0])
    room_fade = np.interp(scene_time, [gate_seconds - 0.25, interior_seconds + 0.38, DURATION - 0.65, DURATION],
                          [0, 1, 1, 0])
    return dry + open_water + room_fade * (muffled + room)


def render():
    files = {label: OUT / f"bale-intro-34-{label}-v2.{extension}"
             for label, extension in (("dry", "wav"), ("mix", "wav"), ("cues", "json"))}
    if any(path.exists() for path in files.values()):
        raise FileExistsError("Choose a fresh version before rendering to preserve all existing outputs.")
    for key in ("PIPER", "MODEL", "FFMPEG", "CUT"):
        GUIDE["repository_path"](GUIDE[key])

    takes = [GUIDE["trim_take"](GUIDE["render_takes"]([line])) for line, _ in LINES]
    speech_duration = sum(len(take) for take in takes) / NATIVE_RATE
    speech_budget = DURATION - LEAD - TAIL - sum(GAPS)
    tempo = 1.0
    print(f"Native speech {speech_duration:.3f}s; global tempo {tempo:.4f}", flush=True)
    edited = [resample_for_edit(take, tempo) for take in takes]
    last_sample = round((DURATION - TAIL) * RATE)
    gap_samples = np.rint(np.array(GAPS) * RATE).astype(int)
    slack = last_sample - round(LEAD * RATE) - sum(map(len, edited)) - sum(gap_samples)
    gap_samples += slack // len(GAPS)
    if min(gap_samples) < round(0.20 * RATE):
        raise ValueError("Speech fit would leave less than 200ms at a sentence break.")

    dry = np.zeros(DURATION * RATE)
    lines = []
    cursor = round(LEAD * RATE)
    for index, ((line, phrases), take, rendered) in enumerate(zip(LINES, takes, edited, strict=True)):
        end = cursor + len(rendered)
        dry[cursor:end] = rendered
        offsets = GUIDE["align_phrases"](take, phrases)
        aligned = [cursor + round(offset * len(rendered) / len(take)) for offset in offsets]
        cues = [{"text": phrase, "start_seconds": position(begin), "end_seconds": position(stop)}
                for phrase, begin, stop in zip(phrases, aligned[:-1], aligned[1:], strict=True)]
        lines.append({"line": index + 1, "text": line, "start_seconds": position(cursor),
                      "end_seconds": position(end), "action_cues": cues})
        print(index + 1, position(cursor), position(end), [(cue["text"], cue["start_seconds"]) for cue in cues], flush=True)
        if index < len(gap_samples):
            cursor = end + int(gap_samples[index])

    dry *= 0.72 / np.max(np.abs(dry))
    gate = lines[2]["action_cues"][-1]["start_seconds"]
    interior = lines[3]["start_seconds"]
    mixed = add_ambience(dry, interior, gate)
    for label, audio in (("dry", dry), ("mix", mixed)):
        GUIDE["write_wav"](files[label], audio)
        rate, readback = GUIDE["read_wav"](files[label])
        assert rate == RATE and len(readback) == DURATION * RATE

    provenance = {
        "duration_seconds": DURATION, "sample_rate_hz": RATE, "samples": DURATION * RATE,
        "channels": 1, "sample_bits": 16,
        "voice": "Local Piper en_US-ljspeech-high, synthetic English scratch narration. Each full sentence was synthesized as one take. The supplied sentence punctuation was preserved. Slower pacing comes from synthesis and thought breaks.",
        "voice_model": GUIDE["MODEL"].relative_to(ROOT).as_posix(),
        "voice_model_sha256": GUIDE["digest"](GUIDE["MODEL"]),
        "river_source": GUIDE["CUT"].relative_to(ROOT).as_posix(),
        "river_source_sha256": GUIDE["digest"](GUIDE["CUT"]),
        "ambience": "Reused locally produced river sketch, filtered and crossfaded into quieter filtered water and deterministic synthesized room tone across the gate and counting room.",
        "gate_transition_seconds": [gate, interior],
        "provider_spend_usd": 0,
        "voice_settings": {"length_scale": 1.43, "noise_scale": 0.5, "noise_w": 0.25,
                           "post_tempo": round(tempo, 5)},
        "cue_method": "Sentence placement is sample-derived. Word groups use acoustic alignment; use these onset estimates to spot cuts, then verify tight sync by listening.",
        "independent_listening": "pending",
        "lines": lines,
        "files": {key: {"name": files[key].name, "sha256": GUIDE["digest"](files[key]),
                        "sample_peak_dbfs": round(20 * math.log10(np.max(np.abs(data))), 2)}
                  for key, data in (("dry", dry), ("mix", mixed))},
    }
    with files["cues"].open("x", encoding="utf-8") as output:
        json.dump(provenance, output, indent=2)
        output.write("\n")


if __name__ == "__main__":
    render()
