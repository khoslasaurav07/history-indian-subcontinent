"""Run the project's SDXL graph on its portable ComfyUI, with a fresh output directory."""
import argparse
import hashlib
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import socket
import subprocess
import time
from urllib.error import URLError
from urllib.request import Request, urlopen
from uuid import uuid4


ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "production/generated/comfyui-local-v1"
PORTABLE = BASE / "portable-v0.47.0/ComfyUI_windows_portable"
GRAPH = ROOT / "production/templates/comfyui-sdxl-storyboard-api-v1.json"


def checked(path):
    if not path.resolve().is_relative_to(ROOT) or any(
        parent.is_junction() or parent.is_symlink()
        for parent in (path, *path.parents) if parent.is_relative_to(ROOT)
    ):
        raise ValueError(f"Outside project or linked path: {path}")
    return path


def save(path, value):
    with checked(path).open("x", encoding="utf-8") as dest:
        json.dump(value, dest, indent=2, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt", help="replace the default internal composition study")
    parser.add_argument("--negative", help="negative conditioning for the existing SDXL graph")
    parser.add_argument("--seed", type=int, default=50602026)
    parser.add_argument("--reference", type=Path, help="project-local PNG, 1216 x 832")
    parser.add_argument("--denoise", type=float, help="image-to-image strength, default 0.36")
    parser.add_argument("--ui", action="store_true", help="serve a local editor until Ctrl+C")
    args = parser.parse_args()
    if args.denoise is not None and (args.reference is None or not 0 < args.denoise <= 1):
        parser.error("--denoise requires a reference and a value in (0, 1]")
    python = checked(PORTABLE / "python_embeded/python.exe")
    main_py = checked(PORTABLE / "ComfyUI/main.py")
    graph = json.loads(checked(GRAPH).read_text(encoding="utf-8"))
    model = checked(BASE / "models/checkpoints" / graph["1"]["inputs"]["ckpt_name"])
    for required in (python, main_py, model):
        if not required.is_file():
            raise SystemExit(f"Missing setup file: {required}")
    if args.prompt:
        graph["2"]["inputs"]["text"] = args.prompt
    if args.negative is not None:
        graph["3"]["inputs"]["text"] = args.negative
    graph["5"]["inputs"]["seed"] = args.seed
    reference = None
    if args.reference:
        source = checked(args.reference.absolute())
        reference = source.read_bytes()
        if reference[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" or reference[16:24] != bytes.fromhex("000004c000000340"):
            parser.error("reference must be a 1216 x 832 PNG")
        graph["4"] = {"class_type": "LoadImage", "inputs": {"image": "reference.png"}}
        graph["8"] = {"class_type": "VAEEncode", "inputs": {"pixels": ["4", 0], "vae": ["1", 2]}}
        graph["5"]["inputs"].update(latent_image=["8", 0], denoise=args.denoise or 0.36)
    run = checked(BASE / "runs" / (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ-") + uuid4().hex[:8]))
    run.mkdir(parents=True, exist_ok=False)
    scratch = checked(BASE / "scratch" / run.name)
    scratch.mkdir(parents=True, exist_ok=False)
    if reference is not None:
        input_dir = checked(run / "input")
        input_dir.mkdir()
        with checked(input_dir / "reference.png").open("xb") as dest:
            dest.write(reference)
        save(run / "reference.json", {"source": str(source.relative_to(ROOT)),
             "sha256": hashlib.sha256(reference).hexdigest(), "denoise": graph["5"]["inputs"]["denoise"]})
    env = os.environ.copy()
    for var in ("TEMP", "TMP", "TMPDIR", "LOCALAPPDATA", "APPDATA", "USERPROFILE", "XDG_CACHE_HOME",
                "HF_HOME", "TORCH_HOME", "TORCHINDUCTOR_CACHE_DIR", "TRITON_CACHE_DIR",
                "CUDA_CACHE_PATH", "MPLCONFIGDIR", "NUMBA_CACHE_DIR"):
        folder = checked(scratch / var)
        folder.mkdir()
        env[var] = str(folder)
    env.update(PYTHONDONTWRITEBYTECODE="1", HF_HUB_OFFLINE="1", HF_HUB_DISABLE_TELEMETRY="1",
               TRANSFORMERS_OFFLINE="1", CUDA_CACHE_DISABLE="1")
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    url = f"http://127.0.0.1:{port}"
    def api(route, body=None):
        req = Request(url + route, data=json.dumps(body).encode() if body is not None else None,
                      headers={"Content-Type": "application/json"})
        with urlopen(req, timeout=15) as response:
            return json.load(response)
    command = [str(python), "-B", "-s", str(main_py), "--listen", "127.0.0.1", "--port", str(port),
               "--base-directory", str(scratch), "--models-directory", str(BASE / "models"),
               "--output-directory", str(run), "--offline", "--disable-auto-launch",
               "--disable-all-custom-nodes", "--disable-assets", "--database-url", "sqlite:///:memory:"]
    save(run / "prompt-api.json", graph)
    if reference is not None:
        command.extend(["--input-directory", str(input_dir)])
    print(f"Run: {run}", flush=True)
    start = time.monotonic()
    with (run / "server.log").open("xb") as log, subprocess.Popen(
        command, cwd=PORTABLE, env=env, stdout=log, stderr=subprocess.STDOUT,
        creationflags=subprocess.CREATE_NO_WINDOW
    ) as process:
        try:
            deadline = start + 180
            while True:
                if process.poll() is not None or time.monotonic() > deadline:
                    raise RuntimeError(f"Startup failed. See {run / 'server.log'}")
                try:
                    stats = api("/system_stats")
                    break
                except (URLError, TimeoutError):
                    time.sleep(1)
            if args.ui:
                print(f"ComfyUI editor: {url} (Ctrl+C to stop)", flush=True)
                process.wait()
                return
            if not any(device.get("type") == "cuda" for device in stats.get("devices", [])):
                raise RuntimeError("GPU unavailable. See server.log")
            submitted = time.monotonic()
            result = api("/prompt", {"prompt": graph, "client_id": uuid4().hex})
            job = result["prompt_id"]
            while process.poll() is None and time.monotonic() - submitted < 900:
                item = api("/history/" + job).get(job)
                if item:
                    save(run / "history.json", item)
                    if item["status"]["status_str"] != "success":
                        raise RuntimeError(f"Render failed. See {run / 'history.json'}")
                    images = item["outputs"]["7"]["images"]
                    for image in images:
                        png = checked(run / image["subfolder"] / image["filename"])
                        if not png.is_relative_to(run) or not png.is_file():
                            raise RuntimeError("Missing output")
                        print(png, flush=True)
                    save(run / "metrics.json", {"device": stats["devices"], "server": stats["system"],
                         "startup_seconds": submitted - start, "render_seconds": time.monotonic() - submitted,
                         "model": model.name, "seed": args.seed, "prompt_id": job})
                    return
                time.sleep(1)
            raise RuntimeError(f"Render did not finish. See {run / 'server.log'}")
        finally:
            if process.poll() is None:
                process.terminate()
                process.wait(timeout=30)


if __name__ == "__main__":
    main()
