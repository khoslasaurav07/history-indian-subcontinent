"""Prototype B: 20.5-second director edit (V11, Concept B), preserved sources, exclusive writes."""
from pathlib import Path
import hashlib
import json
import subprocess
import time

R = Path("D:/history-indian-subcontinent").resolve()
O = R / "production/generated/validation/prototypeB_director_v11_20261125"
V = R / "production/generated/validation/prototypeB_flow_v7_20261107"
A = R / "production/generated/validation/prototypeB_flow_edit_v8_20261125/Flow_narrated_test_original.mp4"
F_DIR = R / "production/generated/validation/prototypeB_clean_cutaway_v6_20261125/frames_v2"
F_PAT = F_DIR / "%04d.png"

sources = [
    V / "S02_flow_omni12_take01_original.mp4",
    V / "S04_flow_omni12_take01_original.mp4",
    A,
]

for p in sources + [O, F_DIR]:
    assert p.resolve().is_relative_to(R), f"Path outside root: {p}"

O.mkdir(parents=True, exist_ok=True)
movie = O / "PrototypeB_director_sequence_v11_review.mp4"
assert not movie.exists(), f"Refusing overwrite: {movie}"

hashes = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}
blender_frames = sorted(F_DIR.glob("*.png"))
assert len(blender_frames) == 204, f"Expected 204 Blender v6 frames, found {len(blender_frames)}"
blender_frames_sha_sample = {
    "count": len(blender_frames),
    "first_0001_sha256": hashlib.sha256(blender_frames[0].read_bytes()).hexdigest(),
    "last_0204_sha256": hashlib.sha256(blender_frames[-1].read_bytes()).hexdigest(),
}

metrics = []


def run(name, args):
    t = time.perf_counter()
    q = subprocess.run(args, capture_output=True, text=True)
    metrics.append(dict(step=name, seconds=round(time.perf_counter() - t, 3), returncode=q.returncode))
    with (O / f"{name}.log").open("x", encoding="utf-8") as fh:
        fh.write(q.stderr)
    if q.returncode:
        raise RuntimeError(q.stderr[-3000:])
    return q.stdout


font = "fontfile='C\\:/Windows/Fonts/arial.ttf'"


def text(s, x, y, size, start, end, color="white", shadow_a="0.85"):
    return (
        f"drawtext={font}:text='{s}':fontsize={size}:fontcolor={color}:"
        f"shadowcolor=black@{shadow_a}:shadowx=1:shadowy=2:x={x}:y={y}:enable='between(t,{start},{end})'"
    )


norm = "fps=24,setsar=1,settb=1/24,setpts=PTS-STARTPTS,format=yuv420p"

fc = (
    f"[0:v]trim=duration=6.0,{norm},fade=t=out:st=5.70:d=0.30[street];"
    f"[1:v]trim=duration=6.0,{norm},fade=t=in:st=0.0:d=0.30[well];"
    f"[3:v]{norm}[reveal];"
    f"[street][well][reveal]concat=n=3:v=1:a=0,"
    f"eq=saturation=0.94:contrast=1.025:brightness=-0.006,"
    # Letterbox bars: top 36px, bottom 36px (y=684..720 holds persistent disclosures cleanly)
    f"drawbox=x=0:y=0:w=iw:h=36:color=black:t=fill,"
    f"drawbox=x=0:y=684:w=iw:h=36:color=black:t=fill,"
    # Top-left analytical cue scrim strictly aligned after 6.0s bridge
    f"drawbox=x=40:y=46:w=320:h=38:color=black@0.62:t=fill:enable='between(t,6.3,14.5)',"
    # Lower-third caption dark backing band clear of letterbox and shifted-up drain/sump
    f"drawbox=x=0:y=616:w=1280:h=60:color=black@0.62:t=fill:enable='between(t,6.4,11.8)+between(t,12.3,19.8)',"
    + text("BENEATH THE SURFACE", 52, 55, 22, 6.3, 14.5)
    + ","
    + text("Wells supplied water.", 48, 633, 26, 6.4, 8.8)
    + ","
    + text("Bathing platforms could drain towards street channels.", 48, 633, 26, 9.0, 11.8)
    + ","
    + text("Many street channels were normally covered.", 48, 633, 26, 12.3, 15.4)
    + ","
    + text("Covers lifted here only to explain the arrangement.", 48, 633, 26, 15.6, 19.8)
    + ","
    + text("ILLUSTRATIVE RECONSTRUCTION", 48, 692, 20, 0.0, 11.99, color="#EAEAEA", shadow_a="0.0")
    + ","
    + text("REPRESENTATIVE CUTAWAY / NOT ONE EXCAVATED SYSTEM", 48, 692, 20, 12.0, 20.5, color="#EAEAEA", shadow_a="0.0")
    + ",fade=t=out:st=20.1:d=0.4[v];"
    # Voice hook (creator-confirmed verbatim; 5/5 naturalness/clarity) with smooth tail fade
    + "[2:a]atrim=duration=6.0,asetpts=PTS-STARTPTS,highpass=f=70,loudnorm=I=-18:TP=-2:LRA=7,"
    + "afade=t=in:d=0.04,afade=t=out:st=5.35:d=0.65,apad=whole_dur=20.5[voice];"
    # Native Google Flow outdoor courtyard ambience from S04 (no synthetic pink noise, no -inf vacuum)
    + "[1:a]atrim=start=0.5:duration=5.0,asetpts=PTS-STARTPTS[a0];"
    + "[1:a]atrim=start=0.5:duration=5.0,asetpts=PTS-STARTPTS[a1];"
    + "[1:a]atrim=start=0.5:duration=5.0,asetpts=PTS-STARTPTS[a2];"
    + "[1:a]atrim=start=0.5:duration=5.0,asetpts=PTS-STARTPTS[a3];"
    + "[a0][a1]acrossfade=d=0.8:c1=tri:c2=tri[ab1];"
    + "[ab1][a2]acrossfade=d=0.8:c1=tri:c2=tri[ab2];"
    + "[ab2][a3]acrossfade=d=0.8:c1=tri:c2=tri,atrim=duration=15.5,asetpts=PTS-STARTPTS,"
    + "highpass=f=80,lowpass=f=3200,volume=8dB,afade=t=in:d=1.2,afade=t=out:st=14.3:d=1.2,"
    + "adelay=5000|5000,apad=whole_dur=20.5[amb];"
    + "[voice][amb]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.794:level=false[a]"
)

run(
    "encode",
    [
        "ffmpeg", "-hide_banner", "-n",
        "-i", str(sources[0]),
        "-i", str(sources[1]),
        "-i", str(A),
        "-framerate", "24", "-start_number", "1", "-i", str(F_PAT),
        "-filter_complex", fc,
        "-map", "[v]", "-map", "[a]",
        "-t", "20.5",
        "-c:v", "libx264", "-crf", "17",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart",
        str(movie),
    ],
)

probe = json.loads(
    run(
        "probe",
        ["ffprobe", "-v", "error", "-count_frames", "-show_streams", "-show_format", "-of", "json", str(movie)],
    )
)
run("decode", ["ffmpeg", "-v", "error", "-i", str(movie), "-f", "null", "-"])
run("audio_metrics", ["ffmpeg", "-hide_banner", "-i", str(movie), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"])
run("silencedetect", ["ffmpeg", "-hide_banner", "-i", str(movie), "-vn", "-af", "silencedetect=n=-55dB:d=0.5", "-f", "null", "-"])
run("all_frames", ["ffmpeg", "-v", "error", "-n", "-i", str(movie), "-vf", "scale=160:90,tile=12x12:nb_frames=144", "-fps_mode", "vfr", str(O / "all_frames_%02d.png")])
run("keyframes", ["ffmpeg", "-v", "error", "-n", "-i", str(movie), "-vf", "fps=1,scale=640:360,tile=4x6:nb_frames=24", "-frames:v", "1", str(O / "keyframes.png")])

native_ts = ["3.0", "5.958", "6.5", "11.958", "12.0", "13.4", "15.8", "18.5"]
for ts in native_ts:
    out_png = O / f"v11_native_{ts}.png"
    assert not out_png.exists(), f"Refusing overwrite: {out_png}"
    run(f"native_{ts}", ["ffmpeg", "-v", "error", "-n", "-ss", ts, "-i", str(movie), "-frames:v", "1", str(out_png)])

assert hashes == {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}

record = dict(
    candidate="Prototype B Director V11 (Concept B)",
    status="REVIEW CANDIDATE; pending independent DIR-02E QA (not cinematic or publication acceptance)",
    duration=20.5,
    source_hashes=hashes,
    blender_v6_frames=blender_frames_sha_sample,
    originals_unchanged=True,
    metrics=metrics,
    probe=probe,
    output_sha256=hashlib.sha256(movie.read_bytes()).hexdigest(),
    new_generations=0,
    new_provider_credits=0,
    new_purchases=0,
    unknown_costs=["agent billing", "electricity", "creator active time"],
    notion_review_reconciled={
        "item": "PB-CINEMATIC-V9",
        "review_status": "Changes Requested",
        "discussions_captured": 3,
    },
    speech_provenance={
        "rating": 5,
        "scale": 5,
        "scope": "naturalness and clarity",
        "source": "creator response in chat + PB-CINEMATIC-V9 inline confirmation 2026-11-26T02:29:41Z",
        "exact_words": "What made this street work? The answer lies beneath its surface.",
        "final_mix_listening": "pending independent QA and creator playback",
    },
    edit=[
        {"start": 0.0, "end": 6.0, "shot": "S02_flow_omni12_take01_original.mp4; Flow voice hook; 0.3s fade-to-dark analytical transition; bottom letterbox disclosure"},
        {"start": 6.0, "end": 12.0, "shot": "S04_flow_omni12_take01_original.mp4; 0.3s fade-from-dark; 6.3s top-left analytical cue; scrim-backed captions; native courtyard ambience bed"},
        {"start": 12.0, "end": 20.5, "shot": "prototypeB_clean_cutaway_v6_20261125 Cycles OptiX reveal (204 frames @ 24fps); matched start scale -> pullback; chute clearance fix; scrim-backed captions; 0.4s fade-out"},
    ],
    open_gates=[
        "Independent DIR-02E QA comparison (V9 vs V11)",
        "Continuous 24fps human AV playback & listening signoff",
        "Independent viewer comprehension check",
        "Flow AI video/voice rights & provenance clearance; C004 creator re-review",
        "Matched single-voice narration for 6.0-20.5s (post-V0.2)",
        "Hindi narration timing",
    ],
)

with (O / "manifest.json").open("x", encoding="utf-8") as fh:
    json.dump(record, fh, indent=2)

print(json.dumps(dict(
    output=str(movie),
    output_sha256=record["output_sha256"],
    frames=probe["streams"][0].get("nb_read_frames"),
    duration=probe["format"].get("duration"),
), indent=2))
