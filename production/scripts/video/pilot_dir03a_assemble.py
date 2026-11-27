"""DIR-03A V0.3 Option A Pilot: assemble 4.0s (96-frame) intentionally silent MP4 and validate."""
import hashlib
import json
import subprocess
import time
from pathlib import Path

R = Path("D:/history-indian-subcontinent").resolve()
OUT_ROOT = R / "production/generated/validation/pilot_dir03a_20261126"
F_DIR = OUT_ROOT / "frames"
F_PAT = F_DIR / "%04d.png"
SRC_BLEND = R / "production/generated/blender/pilot_dir03a_cutaway_v1_20261126.blend"
BLEND_SCRIPT = R / "production/scripts/blender/pilot_dir03a_cutaway.py"
ASSEMBLE_SCRIPT = Path(__file__).resolve()
RENDER_METRICS = OUT_ROOT / "render_metrics.json"
CONTRACT_JSON = R / "director/pilots/DIR-03A/DIR-03A-EXECUTION-CONTRACT.json"

MOVIE = OUT_ROOT / "DIR03A_schematic_cutaway_v1.mp4"
MANIFEST = OUT_ROOT / "manifest.json"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


for p in [OUT_ROOT, F_DIR, SRC_BLEND, BLEND_SCRIPT, ASSEMBLE_SCRIPT, RENDER_METRICS, CONTRACT_JSON, MOVIE, MANIFEST]:
    assert p.resolve().is_relative_to(R), f"Path escapes root: {p}"
for p in [SRC_BLEND, BLEND_SCRIPT, RENDER_METRICS, CONTRACT_JSON]:
    assert p.is_file(), f"Missing required input: {p}"

assert not MOVIE.exists(), f"Refusing overwrite of existing MP4: {MOVIE}"
assert not MANIFEST.exists(), f"Refusing overwrite of existing manifest: {MANIFEST}"

frames = [F_DIR / f"{i:04d}.png" for i in range(1, 97)]
missing = [p.name for p in frames if not p.is_file()]
assert not missing, f"Missing DIR-03A PNGs: {missing[:10]}"
assert len(list(F_DIR.glob("*.png"))) == 96, "Expected exactly 96 PNG frames"

hashes_before = {
    "blend": sha256_file(SRC_BLEND),
    "blender_script": sha256_file(BLEND_SCRIPT),
    "assemble_script": sha256_file(ASSEMBLE_SCRIPT),
    "contract_json": sha256_file(CONTRACT_JSON),
    "frame_0001": sha256_file(frames[0]),
    "frame_0096": sha256_file(frames[-1]),
}

render_metrics = json.loads(RENDER_METRICS.read_text(encoding="utf-8"))
assert render_metrics.get("rendered_count") == 96
assert render_metrics.get("blend_sha256") == hashes_before["blend"]

step_metrics = []


def run(name, args):
    t = time.perf_counter()
    res = subprocess.run(args, capture_output=True, text=True)
    step_metrics.append({"step": name, "seconds": round(time.perf_counter() - t, 3), "returncode": res.returncode})
    with (OUT_ROOT / f"{name}.log").open("x", encoding="utf-8") as fh:
        fh.write(res.stderr)
    if res.returncode:
        raise RuntimeError(f"Step {name} failed (rc={res.returncode}): {res.stderr[-2500:]}")
    return res.stdout


font = "fontfile='C\\:/Windows/Fonts/arial.ttf'"
label = "SCHEMATIC TEST \u2014 NOT A HISTORICAL RECONSTRUCTION"

vf = (
    "fps=24,setsar=1,settb=1/24,setpts=PTS-STARTPTS,format=yuv420p,"
    "eq=saturation=0.96:contrast=1.02,"
    "drawbox=x=0:y=0:w=iw:h=36:color=black:t=fill,"
    "drawbox=x=0:y=684:w=iw:h=36:color=black:t=fill,"
    f"drawtext={font}:text='{label}':fontsize=16:fontcolor=#D8D8D8:"
    "shadowcolor=black@0.0:shadowx=0:shadowy=0:x=48:y=694:enable='between(t,0.0,4.0)',"
    "fade=t=out:st=3.75:d=0.25"
)

run(
    "encode",
    [
        "ffmpeg", "-hide_banner", "-n",
        "-framerate", "24", "-start_number", "1", "-i", str(F_PAT),
        "-vf", vf,
        "-an",
        "-c:v", "libx264", "-crf", "17",
        "-movflags", "+faststart",
        str(MOVIE),
    ],
)

probe = json.loads(
    run(
        "probe",
        ["ffprobe", "-v", "error", "-count_frames", "-show_streams", "-show_format", "-of", "json", str(MOVIE)],
    )
)
run("decode", ["ffmpeg", "-v", "error", "-i", str(MOVIE), "-f", "null", "-"])
run("all_frames", ["ffmpeg", "-v", "error", "-n", "-i", str(MOVIE), "-vf", "scale=160:90,tile=12x8:nb_frames=96", "-frames:v", "1", str(OUT_ROOT / "all_frames.png")])
run("keyframes", ["ffmpeg", "-v", "error", "-n", "-i", str(MOVIE), "-vf", "fps=2,scale=640:360,tile=4x2:nb_frames=8", "-frames:v", "1", str(OUT_ROOT / "keyframes.png")])

native_ts = ["0.042", "0.625", "1.042", "1.458", "2.125", "2.792", "3.500", "3.958"]
for ts in native_ts:
    out_png = OUT_ROOT / f"dir03a_native_{ts}.png"
    assert not out_png.exists(), f"Refusing overwrite: {out_png}"
    run(f"native_{ts}", ["ffmpeg", "-v", "error", "-n", "-ss", ts, "-i", str(MOVIE), "-frames:v", "1", str(out_png)])

hashes_after = {
    "blend": sha256_file(SRC_BLEND),
    "blender_script": sha256_file(BLEND_SCRIPT),
    "assemble_script": sha256_file(ASSEMBLE_SCRIPT),
    "contract_json": sha256_file(CONTRACT_JSON),
    "frame_0001": sha256_file(frames[0]),
    "frame_0096": sha256_file(frames[-1]),
}
assert hashes_before == hashes_after, "Input artifact hash changed unexpectedly!"

streams = probe.get("streams", [])
assert len(streams) == 1 and streams[0]["codec_type"] == "video", f"Expected single intentionally silent video stream, got {streams}"
assert streams[0].get("nb_read_frames") == "96", f"Expected 96 frames, got {streams[0].get('nb_read_frames')}"

manifest = {
    "pilot_id": "DIR-03A",
    "decision_ref": "DIR-D010",
    "status": "PILOT REVIEW CANDIDATE; pending Independent Quality Supervisor & MAIN review (not V0.3 acceptance)",
    "nonhistorical": True,
    "disclosure_label": "SCHEMATIC TEST — NOT A HISTORICAL RECONSTRUCTION (16px Arial #D8D8D8 @ x=48, y=694 inside 36px bottom letterbox)",
    "audio_policy": "Intentionally silent video-only MP4 (-an, 0 audio streams); not a failed narration check",
    "duration_s": 4.0,
    "fps": 24,
    "frame_count": 96,
    "input_hashes": hashes_after,
    "originals_unchanged": True,
    "blender_render_metrics_summary": {
        "engine": render_metrics["engine"],
        "samples": render_metrics["samples"],
        "denoiser": render_metrics["denoiser"],
        "seed": render_metrics["seed"],
        "total_seconds": render_metrics["total_seconds"],
        "avg_frame_seconds": render_metrics["avg_frame_seconds"],
    },
    "encode_validation_metrics": step_metrics,
    "probe": probe,
    "output_mp4": str(MOVIE),
    "output_sha256": sha256_file(MOVIE),
    "new_provider_spend_usd": 0.0,
    "new_ai_generations": 0,
    "new_purchases": 0,
    "unknown_costs": ["IDE/provider token usage", "electricity", "creator active time"],
}

with MANIFEST.open("x", encoding="utf-8") as fh:
    json.dump(manifest, fh, indent=2)

print(json.dumps({
    "output": str(MOVIE),
    "output_sha256": manifest["output_sha256"],
    "frames": streams[0].get("nb_read_frames"),
    "streams": len(streams),
    "duration": probe["format"].get("duration"),
}, indent=2))
