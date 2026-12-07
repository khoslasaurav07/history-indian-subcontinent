import hashlib
import io
import json
import math
import subprocess
import wave
from pathlib import Path

import numpy as np


OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
assert ROOT == Path(r"D:\history-indian-subcontinent").resolve(strict=True)
SOURCE = OUT.parent / "eic-river-voice-20261206-v1"
PIPER = SOURCE / "piper" / "piper.exe"
MODEL = SOURCE / "en_US-ljspeech-high.onnx"
FFMPEG = OUT.parent / "validation/qa_dir05c_slice_v3_20261129_v1/ffmpeg-portable.exe"
CUT = ROOT / "episodes/east-india-company/OPENING-RIVER-v4-2026-12-06.mp4"
STORY = ROOT / "episodes/east-india-company/STORY-AND-PICTURE-v4-2026-12-06.md"
OLD_DRY = SOURCE / "story-narration-73w-picture-v5.wav"
OLD_MIX = ROOT / "episodes/east-india-company/OPENING-RIVER-NARRATED-30S-v6-2026-12-06.mp4"
RATE = 22050
MASTER_RATE = 48000
HOP = 221
FILENAME_PREFIX = "eic-detailed-opening-v3-guide"
TAKE_VERSION = 1
LENGTH_SCALE = 1.04
HEAD_LEAD = 0.58

# Generate each continuous sentence in one pass. Short versions serve only as
# alignment references and never contribute samples to the delivered voice.
SENTENCES = [
    ("From the river at Calcutta, you can see the ships and, just beyond them, the walls of a fort.",
     "From the river at Calcutta, you can see the ships and just beyond them the walls of a fort.",
     ["From the river at Calcutta", "you can see the ships", "and just beyond them", "the walls of a fort"], 0.67),
    ("What does a trading company need a fort for?",
     "What does a trading company need a fort for?",
     ["What does a trading company need a fort for?"], 0.93),
    ("In a few years the merchants inside will have a claim on taxes from much of Bengal.",
     "In a few years the merchants inside will have a claim on taxes from much of Bengal.",
     ["In a few years", "the merchants inside", "will have a claim on taxes", "from much of Bengal"], 0.67),
    ("First, though, they’re going to lose the fort.",
     "First though, they're going to lose the fort.",
     ["First though", "they're going to lose the fort"], 0.74),
    ("The merchants worked for the East India Company.",
     "The merchants worked for the East India Company.",
     ["The merchants worked for", "the East India Company"], 0.49),
    ("They had permission from the Mughal emperor to trade on favorable terms.",
     "They had permission from the Mughal emperor to trade on favorable terms.",
     ["They had permission from", "the Mughal emperor", "to trade on favorable terms"], 0.80),
]


def repository_path(path):
    resolved = path.resolve(strict=True)
    if not resolved.is_relative_to(ROOT):
        raise RuntimeError(f"Path outside project: {path}")
    return resolved


def read_wav(path):
    with wave.open(str(path), "rb") as wav:
        assert wav.getnchannels() == 1 and wav.getsampwidth() == 2
        return wav.getframerate(), np.frombuffer(wav.readframes(wav.getnframes()), "<i2").astype(float) / 32768


def write_wav(path, signal):
    assert path.parent == OUT and np.max(np.abs(signal)) < 1
    with path.open("xb") as output, wave.open(output, "wb") as wav:
        wav.setparams((1, 2, MASTER_RATE, 0, "NONE", "not compressed"))
        wav.writeframes(np.rint(signal * 32767).astype("<i2").tobytes())


def render_takes(texts):
    data = "\n".join(json.dumps({"text": sentence}) for sentence in texts).encode()
    command = [PIPER, "--model", MODEL, "--output_raw", "--json-input", "--sentence_silence", "0",
               "--noise_scale", "0.5", "--noise_w", "0.25", "--length_scale", str(LENGTH_SCALE)]
    # The raw mode has no sentence framing. Each separate process gives an
    # unambiguous boundary while leaving each sentence internally connected.
    assert len(texts) == 1
    result = subprocess.run(command, cwd=OUT, input=data + b"\n", capture_output=True, check=True)
    return np.frombuffer(result.stdout, "<i2").astype(float) / 32768


def trim_take(signal):
    sections = np.pad(signal, (0, -len(signal) % HOP)).reshape(-1, HOP)
    rms = np.sqrt(np.mean(sections * sections, axis=1))
    active = np.flatnonzero(rms >= 0.003)
    first = max(0, active[0] * HOP - 441)
    last = min(len(signal), (active[-1] + 1) * HOP + 661)
    trimmed = signal[first:last].copy()
    fade = np.linspace(0, 1, 110)
    trimmed[:110] *= fade
    trimmed[-110:] *= fade[::-1]
    return trimmed


def acoustic_features(signal):
    frame = 661
    steps = len(signal) // HOP
    padded = np.pad(signal, (frame // 2, frame))
    windows = np.lib.stride_tricks.sliding_window_view(padded, frame)[::HOP][:steps]
    power = abs(np.fft.rfft(windows * np.hanning(frame), 1024)) ** 2
    bands = np.unique(np.rint(np.geomspace(4, 410, 27)).astype(int))
    energy = np.stack([power[:, left:right].mean(axis=1) for left, right in zip(bands[:-1], bands[1:])], axis=1)
    log = np.log(energy + 0.001)
    shape = log - log.mean(axis=1, keepdims=True)
    return np.column_stack([shape / 4, 0.6 * np.log(power.mean(axis=1) + 0.001)])


def align_phrases(sentence, phrases):
    if len(phrases) == 1:
        return [0, len(sentence)]
    reference = [acoustic_features(trim_take(render_takes([phrase]))) for phrase in phrases]
    boundaries = np.cumsum([len(phrase) for phrase in reference])[:-1]
    target = acoustic_features(sentence)
    reference = np.concatenate(reference)
    distance = np.mean((reference[:, None, :] - target[None, :, :]) ** 2, axis=2)
    nr, nt = distance.shape
    score = np.full((nr + 1, nt + 1), np.inf)
    step = np.zeros((nr + 1, nt + 1), dtype=np.int8)
    score[0, 0] = 0
    for i in range(1, nr + 1):
        for j in range(1, nt + 1):
            choices = score[i - 1, j - 1], score[i - 1, j] + 0.15, score[i, j - 1] + 0.15
            best = min(range(3), key=choices.__getitem__)
            score[i, j] = distance[i - 1, j - 1] + choices[best]
            step[i, j] = best
    mapping = [[] for _ in range(nr)]
    i, j = nr, nt
    while i and j:
        mapping[i - 1].append(j - 1)
        action = step[i, j]
        i -= action != 2
        j -= action != 1
    return [0, *(int(np.median(mapping[b])) * HOP for b in boundaries), len(sentence)]


def ffmpeg_audio(args, data=None):
    command = [FFMPEG, "-hide_banner", "-loglevel", "error", *args, "-ac", "1", "-ar", str(MASTER_RATE), "-f", "f32le", "pipe:1"]
    result = subprocess.run(command, cwd=OUT, input=data, capture_output=True, check=True)
    return np.frombuffer(result.stdout, "<f4").astype(float)


def make_river_bed(length):
    water = ffmpeg_audio(["-i", CUT, "-map", "0:a:0", "-af", "highpass=f=75,lowpass=f=2600"])
    # Loop the middle of the existing original sound sketch, avoiding its
    # opening and closing fades. Smooth each join with a 0.8-second crossfade.
    water = water[MASTER_RATE:8 * MASTER_RATE]
    crossfade = round(0.8 * MASTER_RATE)
    fade_in = np.sin(np.linspace(0, math.pi / 2, crossfade))
    fade_out = np.cos(np.linspace(0, math.pi / 2, crossfade))
    bed = water.copy()
    while len(bed) < length:
        bed = np.concatenate([bed[:-crossfade], bed[-crossfade:] * fade_out + water[:crossfade] * fade_in, water[crossfade:]])
    bed = bed[:length]
    bed *= 0.010 / np.sqrt(np.mean(bed**2))
    bed[:round(0.16 * MASTER_RATE)] *= np.linspace(0, 1, round(0.16 * MASTER_RATE))
    bed[-round(0.60 * MASTER_RATE):] *= np.linspace(1, 0, round(0.60 * MASTER_RATE))
    return bed


def digest(path):
    with repository_path(path).open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def main():
    for path in (PIPER, MODEL, FFMPEG, CUT, STORY, OLD_DRY, OLD_MIX):
        repository_path(path)
    versioned = {key: OUT / f"{FILENAME_PREFIX}-{key}-v{TAKE_VERSION}.{ext}" for key, ext in (("dry", "wav"), ("river", "wav"), ("cues", "json"))}
    if any(path.exists() for path in versioned.values()):
        raise FileExistsError("Render uses new versioned outputs only")
    narration = " ".join(sentence for sentence, *_ in SENTENCES)
    assert narration in " ".join(STORY.read_text(encoding="utf-8").split())
    chunks = [np.zeros(round(HEAD_LEAD * RATE))]
    cursor = len(chunks[0])
    cue_sheet = []
    for number, (source_text, spoken_text, phrases, pause) in enumerate(SENTENCES, 1):
        take = trim_take(render_takes([spoken_text]))
        motion_cues = align_phrases(take, phrases)
        for index, phrase in enumerate(phrases):
            cue_sheet.append({"sentence": number, "text": phrase,
                              "start_seconds": round((cursor + motion_cues[index]) / RATE, 3),
                              "end_seconds": round((cursor + motion_cues[index + 1]) / RATE, 3),
                              "boundary": "acoustic estimate" if index else "trimmed sentence edge"})
        print(number, source_text, cue_sheet[-len(phrases):], flush=True)
        gap = np.zeros(round(pause * RATE))
        chunks.extend((take, gap))
        cursor += len(take) + len(gap)
    dry = np.concatenate(chunks)
    final_frames = math.ceil(len(dry) / RATE * 24)
    dry = ffmpeg_audio(["-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", "pipe:0", "-af", "highpass=f=65"], dry.astype("<f4").tobytes())
    dry = np.pad(dry, (0, final_frames * (MASTER_RATE // 24) - len(dry)))
    dry *= 0.68 / np.max(np.abs(dry))
    bed = make_river_bed(len(dry))
    mix = dry + bed
    write_wav(versioned["dry"], dry)
    write_wav(versioned["river"], mix)
    for key in ("dry", "river"):
        read_rate, readback = read_wav(versioned[key])
        assert read_rate == MASTER_RATE and len(readback) == len(dry)
    info = {
        "source_path": STORY.relative_to(ROOT).as_posix(), "source_sha256": digest(STORY), "narration": narration,
        "generation": {"model": MODEL.relative_to(ROOT).as_posix(), "model_sha256": digest(MODEL), "length_scale": LENGTH_SCALE, "noise_scale": 0.5, "noise_w": 0.25, "engine": "local Piper", "synthetic_guide": True, "model_words_changed": False, "input_punctuation_smoothed": True, "lead_seconds": HEAD_LEAD, "sentence_gap_and_tail_seconds": [sentence[-1] for sentence in SENTENCES]},
        "old_v6_sha256": digest(OLD_MIX), "previous_dry_sha256": digest(OLD_DRY),
        "river_source": CUT.relative_to(ROOT).as_posix(), "river_source_sha256": digest(CUT),
        "duration_seconds": len(dry) / MASTER_RATE, "fps": 24, "frames": final_frames,
        "sample_rate_hz": MASTER_RATE, "channels": 1, "sample_bits": 16,
        "wpm_over_preview": round(len(narration.split()) / (len(dry) / MASTER_RATE) * 60, 1),
        "words": len(narration.split()), "cue_method": "Measured sentence placement with acoustically aligned within-sentence estimates. Verify against audible playback before fine cuts.",
        "cues": cue_sheet,
        "files": {key: {"filename": versioned[key].name, "sha256": digest(versioned[key]), "sample_peak_dbfs": round(20 * np.log10(np.max(np.abs(signal))), 2)} for key, signal in (("dry", dry), ("river", mix))},
        "provider_spend_usd": 0, "creator_listening": None, "independent_listening": None,
    }
    with versioned["cues"].open("x", encoding="utf-8") as output:
        json.dump(info, output, indent=2, ensure_ascii=False)
        output.write("\n")
    print(f"{len(dry) / MASTER_RATE:.3f}s / {final_frames} frames", flush=True)


if __name__ == "__main__":
    main()
