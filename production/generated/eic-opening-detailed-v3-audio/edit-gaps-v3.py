import copy
import json
import runpy
from pathlib import Path

import numpy as np


out = Path(__file__).resolve().parent
builder = runpy.run_path(str(out / "build-guide-v1.py"))
rate = builder["MASTER_RATE"]
read_wav = builder["read_wav"]
write_wav = builder["write_wav"]
digest = builder["digest"]
prefix = builder["FILENAME_PREFIX"]
files = {label: out / f"{prefix}-{label}-v3.{suffix}" for label, suffix in (("dry", "wav"), ("river", "wav"), ("cues", "json"))}
if any(path.exists() for path in files.values()):
    raise FileExistsError("Gap edit requires fresh versioned outputs")

old_dry = out / f"{prefix}-dry-v2.wav"
old_river = out / f"{prefix}-river-v2.wav"
old_cues = out / f"{prefix}-cues-v2.json"
old = json.loads(old_cues.read_text(encoding="utf-8"))
dry = read_wav(old_dry)[1]
bed = read_wav(old_river)[1] - dry
edited = dry.copy()
info = copy.deepcopy(old)
info["pause_edits"] = []
# Exact quiet intervals measured on v2 with FFmpeg silencedetect at -42 dBFS.
# Keep a short, natural pause at each thought break. The time recovered moves
# to the following sentence break, where a scene can register.
quiet = [(1, 2.456500, 2.940750, 0.220), (3, 13.422771, 13.963729, 0.240), (4, 20.177771, 20.617542, 0.230)]
for sentence, quiet_start, quiet_end, target in quiet:
    delete_seconds = quiet_end - quiet_start - target
    first = round((quiet_start + target / 2) * rate)
    last = first + round(delete_seconds * rate)
    blend = round(0.004 * rate)
    fade = np.linspace(0, 1, blend)
    cues = [cue for cue in info["cues"] if cue["sentence"] == sentence]
    stop = round(cues[-1]["end_seconds"] * rate) + round(0.1 * rate)
    edited[first - blend:first] = dry[first - blend:first] * (1 - fade) + dry[last - blend:last] * fade
    edited[first:stop - (last - first)] = dry[last:stop]
    edited[stop - (last - first):stop] = 0
    for cue in cues:
        for edge in ("start_seconds", "end_seconds"):
            cue[edge] = round(cue[edge] - delete_seconds, 3) if cue[edge] > quiet_end - 0.045 else cue[edge]
    info["pause_edits"].append({"sentence": sentence, "original_quiet_start_seconds": quiet_start,
                                "original_quiet_end_seconds": quiet_end, "target_quiet_seconds": target})

mix = edited + bed
info["source_guide_cues_sha256"] = digest(old_cues)
info["generation"]["second_edit"] = "Shortened three synthesis pauses, extending the subsequent sentence breaks by the same amount. No new synthetic voice samples."
info["cue_method"] = "v2 acoustic cue estimates adjusted for three measured silence edits. Verify audible boundaries before fine cuts."
for label, signal in (("dry", edited), ("river", mix)):
    write_wav(files[label], signal)
    assert len(read_wav(files[label])[1]) == len(dry)
    info["files"][label] = {"filename": files[label].name, "sha256": digest(files[label]),
                            "sample_peak_dbfs": round(20 * np.log10(np.max(np.abs(signal))), 2)}
with files["cues"].open("x", encoding="utf-8") as output:
    json.dump(info, output, indent=2, ensure_ascii=False)
    output.write("\n")
