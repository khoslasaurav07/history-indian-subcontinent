"""Prototype B: 20.5-second director edit V13 from verified v8_r2 full render, frozen V12 audio, exclusive writes."""
import hashlib
import json
import subprocess
import time
from pathlib import Path

import numpy as np

R = Path("D:/history-indian-subcontinent").resolve()
O = R / "production/generated/validation/prototypeB_director_v13_20261126"
V = R / "production/generated/validation/prototypeB_flow_v7_20261107"
A = R / "production/generated/validation/prototypeB_flow_edit_v8_20261125/Flow_narrated_test_original.mp4"
V12_MP4 = R / "production/generated/validation/prototypeB_director_v12_20261126/PrototypeB_director_sequence_v12_review.mp4"
V8R2_BLEND = R / "production/generated/blender/prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend"
OPEN_PLATE_R8 = R / "production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/detail_open_ground_clean_v8_r8.png"
F_DIR = R / "production/generated/validation/prototypeB_clean_cutaway_v13_20261126/frames"
F_PAT = F_DIR / "%04d.png"
RENDER_METRICS = R / "production/generated/validation/prototypeB_clean_cutaway_v13_20261126/render_metrics.json"

EXPECTED_V12_SHA256 = "77396ddf04017ede2904358c54cea15546f1a36908efe4985f32569e049850b2"
EXPECTED_BLEND_SHA256 = "3c5c533b915d0740c30f85ae8d96525f7ad2d3cc525b647738ea7c5340be528a"
EXPECTED_PLATE_SHA256 = "3d95e1c9ed4d265e8d195ef1a4251f73d96bdaec34d02cc6968af267c5b83ef4"

preserved_sources = [
    V / "S02_flow_omni12_take01_original.mp4",
    V / "S04_flow_omni12_take01_original.mp4",
    A,
    V12_MP4,
    V8R2_BLEND,
    OPEN_PLATE_R8,
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


for p in preserved_sources + [O, F_DIR, RENDER_METRICS]:
    assert p.resolve().is_relative_to(R), f"Path outside root: {p}"
for p in preserved_sources + [RENDER_METRICS]:
    assert p.is_file(), f"Missing required input: {p}"

assert not O.exists(), f"Refusing overwrite of existing output dir: {O}"
O.mkdir(parents=True, exist_ok=False)
movie = O / "PrototypeB_director_sequence_v13_review.mp4"
assert not movie.exists(), f"Refusing overwrite: {movie}"

hashes_before = {str(p): sha256_file(p) for p in preserved_sources}
assert hashes_before[str(V12_MP4)] == EXPECTED_V12_SHA256, "V12 MP4 hash mismatch"
assert hashes_before[str(V8R2_BLEND)] == EXPECTED_BLEND_SHA256, "v8_r2 blend hash mismatch"
assert hashes_before[str(OPEN_PLATE_R8)] == EXPECTED_PLATE_SHA256, "open plate r8 hash mismatch"

blender_frames = [F_DIR / f"{i:04d}.png" for i in range(1, 205)]
missing_frames = [p.name for p in blender_frames if not p.is_file()]
assert not missing_frames, f"Missing Blender V13 frames: {missing_frames[:10]}"
assert len(list(F_DIR.glob("*.png"))) == 204, "Expected exactly 204 Blender V13 PNGs"

render_metrics = json.loads(RENDER_METRICS.read_text(encoding="utf-8"))
assert render_metrics.get("rendered_count") == 204

metrics = []


def run(name, args):
    t = time.perf_counter()
    q = subprocess.run(args, capture_output=True, text=True)
    metrics.append(dict(step=name, seconds=round(time.perf_counter() - t, 3), returncode=q.returncode))
    with (O / f"{name}.log").open("x", encoding="utf-8") as fh:
        fh.write(q.stderr)
    if q.returncode:
        raise RuntimeError(f"Step {name} failed (rc={q.returncode}): {q.stderr[-3000:]}")
    return q.stdout


def decode_audio_f32le(path: Path) -> np.ndarray:
    res = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:a:0", "-vn", "-ac", "2", "-ar", "48000", "-f", "f32le", "pipe:1"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return np.frombuffer(res.stdout, dtype="<f4")


font = "fontfile='C\\:/Windows/Fonts/arial.ttf'"


def text(s, x, y, size, start, end, color="#D8D8D8", shadow_a="0.0"):
    return (
        f"drawtext={font}:text='{s}':fontsize={size}:fontcolor={color}:"
        f"shadowcolor=black@{shadow_a}:shadowx=1:shadowy=2:x={x}:y={y}:enable='between(t,{start},{end})'"
    )


norm = "fps=24,setsar=1,settb=1/24,setpts=PTS-STARTPTS,format=yuv420p"

# Preserve v12 color/letterbox/transitions, remove BENEATH THE SURFACE + all 4 explanatory captions + lower-third scrim,
# and place small unobtrusive 16px disclosures inside the 36px bottom black letterbox bar.
fc = (
    f"[0:v]trim=duration=6.0,{norm},fade=t=out:st=5.70:d=0.30[street];"
    f"[1:v]trim=duration=6.0,{norm},fade=t=in:st=0.0:d=0.30[well];"
    f"[3:v]{norm}[reveal];"
    f"[street][well][reveal]concat=n=3:v=1:a=0,"
    f"eq=saturation=0.94:contrast=1.025:brightness=-0.006,"
    f"drawbox=x=0:y=0:w=iw:h=36:color=black:t=fill,"
    f"drawbox=x=0:y=684:w=iw:h=36:color=black:t=fill,"
    + text("ILLUSTRATIVE RECONSTRUCTION", 48, 694, 16, 0.0, 11.99)
    + ","
    + text("REPRESENTATIVE CUTAWAY / NOT ONE EXCAVATED SYSTEM", 48, 694, 16, 12.0, 20.5)
    + ",fade=t=out:st=20.1:d=0.4[v]"
)

# Input map:
# [0] S02 Flow MP4
# [1] S04 Flow MP4
# [2] Preserved V12 MP4 (exact frozen V12 AAC audio copied verbatim)
# [3] Full 204-frame V13 Blender PNG sequence @ 24fps
run(
    "encode",
    [
        "ffmpeg", "-hide_banner", "-n",
        "-i", str(preserved_sources[0]),
        "-i", str(preserved_sources[1]),
        "-i", str(V12_MP4),
        "-framerate", "24", "-start_number", "1", "-i", str(F_PAT),
        "-filter_complex", fc,
        "-map", "[v]", "-map", "2:a",
        "-c:v", "libx264", "-crf", "17",
        "-c:a", "copy",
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

native_ts = ["3.0", "5.958", "6.5", "11.958", "12.0", "13.4", "14.833", "15.0", "15.333", "15.8", "18.5", "19.2"]
for ts in native_ts:
    out_png = O / f"v13_native_{ts}.png"
    assert not out_png.exists(), f"Refusing overwrite: {out_png}"
    run(f"native_{ts}", ["ffmpeg", "-v", "error", "-n", "-ss", ts, "-i", str(movie), "-frames:v", "1", str(out_png)])

# Verify bit-exact frozen audio parity against preserved V12 MP4
pcm_v12 = decode_audio_f32le(V12_MP4)
pcm_v13 = decode_audio_f32le(movie)
assert pcm_v12.shape == pcm_v13.shape, f"Audio sample shape mismatch: V12 {pcm_v12.shape} vs V13 {pcm_v13.shape}"
max_abs_diff = float(np.max(np.abs(pcm_v12 - pcm_v13)))
diff_rms = float(np.sqrt(np.mean((pcm_v12 - pcm_v13) ** 2)))
assert max_abs_diff == 0.0, f"Expected bit-exact frozen V12 audio copy (max_abs_diff={max_abs_diff})"

hashes_after = {str(p): sha256_file(p) for p in preserved_sources}
assert hashes_before == hashes_after, "Preserved source hash changed!"

v_stream = next(s for s in probe["streams"] if s["codec_type"] == "video")
a_stream = next(s for s in probe["streams"] if s["codec_type"] == "audio")
assert v_stream.get("nb_read_frames") == "492", f"Expected 492 video frames, got {v_stream.get('nb_read_frames')}"

record = dict(
    candidate="Prototype B Director V13 (Full 204-frame candidate from independently verified v8_r2)",
    status="REVIEW CANDIDATE; pending independent DIR-02E QA (not final cinematic or publication acceptance)",
    duration=20.5,
    source_hashes=hashes_after,
    blender_v13_frames=dict(
        count=render_metrics["rendered_count"],
        first_0001_sha256=render_metrics["first_0001_sha256"],
        last_0204_sha256=render_metrics["last_0204_sha256"],
        total_render_seconds=render_metrics["total_seconds"],
        avg_frame_seconds=render_metrics["avg_frame_seconds"],
    ),
    originals_unchanged=True,
    presentation_constraints=dict(
        beneath_the_surface_banner="removed",
        large_explanatory_captions="removed",
        obstructive_lower_third_scrim="removed",
        disclosure_0_11_99="ILLUSTRATIVE RECONSTRUCTION (16px Arial #D8D8D8 @ x=48, y=694 inside 36px bottom letterbox)",
        disclosure_12_20_5="REPRESENTATIVE CUTAWAY / NOT ONE EXCAVATED SYSTEM (16px Arial #D8D8D8 @ x=48, y=694 inside 36px bottom letterbox)",
    ),
    frozen_audio_parity=dict(
        source=str(V12_MP4),
        source_sha256=EXPECTED_V12_SHA256,
        stream_copy=True,
        pcm_samples_stereo_f32=int(len(pcm_v13)),
        max_abs_diff=max_abs_diff,
        diff_rms=diff_rms,
        audio_duration=a_stream.get("duration"),
    ),
    documentation_correction=(
        "Corrects minor 'r6' -> 'r8' text discrepancy present in audited v8_r2 preview docstring/manifest_r2.json; "
        "active verified open plate packed in v8_r2 and rendered in V13 is detail_open_ground_clean_v8_r8.png."
    ),
    metrics=metrics,
    probe=probe,
    output_sha256=sha256_file(movie),
    new_generations=0,
    new_provider_credits=0,
    new_purchases=0,
    unknown_costs=["IDE/provider token usage", "electricity", "creator active time"],
    notion_review_reconciled=dict(
        item="PB-CINEMATIC-V9",
        review_status="Changes Requested",
        discussions_captured=3,
    ),
    speech_provenance=dict(
        rating=5,
        scale=5,
        scope="naturalness and clarity",
        source="creator response in chat + PB-CINEMATIC-V9 inline confirmation 2026-11-26T02:29:41Z",
        exact_words="What made this street work? The answer lies beneath its surface.",
        final_mix_listening="pending independent QA and creator playback",
    ),
    edit=[
        {"start": 0.0, "end": 6.0, "shot": "S02_flow_omni12_take01_original.mp4; frozen V12 Flow voice hook; 0.3s fade-to-dark bridge; 16px bottom-letterbox disclosure"},
        {"start": 6.0, "end": 12.0, "shot": "S04_flow_omni12_take01_original.mp4; 0.3s fade-from-dark; zero obstructive captions/scrim; frozen V12 non-repeating S04->S02 ambience"},
        {"start": 12.0, "end": 20.5, "shot": "prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend Cycles OptiX full 204 frames @ 24fps; pure in-place single-surface linear cover fades (QA-07b); expanded cover_04/05 Y clearance; all-ground clean open plate detail_open_ground_clean_v8_r8.png (QA-08b); zero obstructive captions/scrim; 16px bottom-letterbox disclosure; 0.4s fade-out"},
    ],
    open_gates=[
        "Independent DIR-02E full-V13 204-frame / 20.5s QA inspection",
        "Continuous 24fps human AV playback & calibrated listening signoff",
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
    frames=v_stream.get("nb_read_frames"),
    duration=probe["format"].get("duration"),
    pcm_max_abs_diff=max_abs_diff,
), indent=2))
