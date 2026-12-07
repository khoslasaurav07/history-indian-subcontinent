"""Keep the first four beats of v1 and replace its return with a tabletop insert."""

import argparse
import hashlib
from pathlib import Path
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "render.py"))
OUTPUT = BASE["EPISODE"] / "OPENING-RIVER-DETAILED-v2.mp4"
V1 = BASE["OUTPUT"]
FIRST_FRAMES = BASE["RETURN_CUT"]
FINAL_FRAME = BASE["FRAMES"] - 1
W, H, FPS = (BASE[name] for name in ("W", "H", "FPS"))
local = BASE["local"]
ffmpeg = BASE["ffmpeg"]
Camera = BASE["Camera"]


class OpeningWithInsert(BASE["Opening"]):
    def frame(self, index):
        if index < FIRST_FRAMES:
            return super().frame(index)
        seconds = (index - FIRST_FRAMES) / FPS
        u = BASE["smooth"](BASE["fraction"](seconds, .40, 7.30))
        camera = Camera(2.15, .145, .775).between(Camera(2.15, .95, .846), u)
        return self.landing.view(camera, index / FPS, strength=.47)


def framehash(movie, video_frames=None):
    if video_frames is None:
        tracks = ("-map", "0:a:0", "-c:a", "copy")
    else:
        tracks = ("-map", "0:v:0", "-frames:v", video_frames)
    return subprocess.check_output(ffmpeg(
        "-v", "error", "-xerror", "-i", local(movie), *tracks, "-f", "framehash",
        "-hash", "sha256", "pipe:1",
    ))


def render_insert(opening, output):
    args = ffmpeg(
        "-n", "-loglevel", "warning", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", FPS, "-i", "pipe:0", "-an", "-c:v", "libx264",
        "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", output,
    )
    with subprocess.Popen(args, stdin=subprocess.PIPE) as encoder:
        for index in range(FIRST_FRAMES, FINAL_FRAME + 1):
            encoder.stdin.write(opening.frame(index).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg could not encode the return to the landing.")


def render(opening):
    prelude = local(HERE / "v2-preserved-picture.mp4")
    closing = local(HERE / "v2-trade-insert.mp4")
    concat = local(HERE / "segments-v2.txt")
    output = local(OUTPUT)
    for path in (prelude, closing, concat, output):
        if path.exists():
            raise FileExistsError(path)

    subprocess.run(ffmpeg(
        "-n", "-v", "error", "-i", local(V1), "-map", "0:v:0",
        "-frames:v", FIRST_FRAMES, "-c:v", "copy", prelude,
    ), check=True)
    prefix_hashes = framehash(V1, FIRST_FRAMES)
    if framehash(prelude, FIRST_FRAMES) != prefix_hashes:
        raise ValueError("Extracted opening differs from v1 at the picture splice.")
    render_insert(opening, closing)

    with concat.open("x", encoding="utf-8") as file:
        file.write(f"file '{prelude.name}'\nduration {FIRST_FRAMES / FPS:.6f}\nfile '{closing.name}'\n")

    subprocess.run(ffmpeg(
        "-n", "-v", "error", "-f", "concat", "-safe", "1", "-i", concat,
        "-i", local(BASE["GUIDE"]), "-map", "0:v:0", "-map", "1:a:0",
        "-c", "copy", "-map_metadata", "-1", "-movflags", "+faststart", output,
    ), check=True)


def verify(evidence):
    v1_picture = framehash(V1, FIRST_FRAMES)
    v2_picture = framehash(OUTPUT, FIRST_FRAMES)
    guide_audio = framehash(BASE["GUIDE"])
    v2_audio = framehash(OUTPUT)
    if v1_picture != v2_picture or guide_audio != v2_audio:
        raise ValueError("Early decoded picture or AAC packet timestamps and content differ.")
    if len([line for line in v2_picture.splitlines() if not line.startswith(b"#")]) != FIRST_FRAMES:
        raise ValueError("Early picture checksum has the wrong frame count.")
    BASE["verify"](OUTPUT, evidence)
    proof = BASE["json"].loads(evidence.with_suffix(".json").read_text(encoding="utf-8"))
    proof["preceding_picture_parity_with_v1"] = {
        "frames_verified": FIRST_FRAMES,
        "duration_seconds": FIRST_FRAMES / FPS,
        "matching_decoded_frame_and_timestamp_sha256": hashlib.sha256(v1_picture).hexdigest(),
    }
    proof["shared_guide_and_v2_aac_packet_timestamp_sha256"] = hashlib.sha256(guide_audio).hexdigest()
    with evidence.with_name(evidence.name + "-splice.json").open("x", encoding="utf-8") as file:
        BASE["json"].dump(proof, file, indent=2)
        file.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--preview", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify:
        verify(local(args.verify))
        return
    opening = OpeningWithInsert()
    if args.preview:
        BASE["make_sheet"](local(args.preview), (opening.frame(index) for index in BASE["SAMPLES"]))
        return
    render(opening)


if __name__ == "__main__":
    main()
