"""Apply a Qwen settings draft to the verified local SDXL graph."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]


def read_patch(path, expected_seed):
    path = path.absolute()
    if not path.resolve().is_relative_to(ROOT) or any(
        p.is_symlink() or p.is_junction() for p in (path, *path.parents) if p.is_relative_to(ROOT)
    ):
        raise ValueError("Use an ordinary project file")
    patch = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(patch, dict) or set(patch) != {"positive", "negative", "seed", "steps", "cfg"}:
        raise ValueError("Expected only positive, negative, seed, steps and cfg")
    if not all(isinstance(patch[k], str) and 0 < len(patch[k].strip()) <= 2500
               for k in ("positive", "negative")):
        raise ValueError("Invalid prompt fields")
    if type(patch["seed"]) is not int or not 0 <= expected_seed < 2**64 or patch["seed"] != expected_seed:
        raise ValueError("Seed differs from the brief or is outside its valid range")
    if type(patch["steps"]) is not int or patch["steps"] != 30 or type(patch["cfg"]) not in (int, float) or patch["cfg"] != 5:
        raise ValueError("This pilot uses 30 steps and CFG 5")
    graph = json.loads((ROOT / "production/templates/comfyui-sdxl-storyboard-api-v1.json").read_text())
    settings = graph["5"]["inputs"]
    if any(settings[key] != patch[key] for key in ("steps", "cfg")):
        raise ValueError("Template settings have changed; revalidate")
    return patch


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("patch", type=Path)
    parser.add_argument("--expected-seed", type=int, required=True)
    parser.add_argument("--render", action="store_true", help="run after validation")
    args = parser.parse_args()
    data = read_patch(args.patch, args.expected_seed)
    if args.render:
        subprocess.run([sys.executable, "-B", str(ROOT / "production/scripts/director/run_local_storyboard.py"),
                        "--prompt=" + data["positive"], "--negative=" + data["negative"],
                        "--seed", str(data["seed"])], check=True)
    else:
        print("Valid SDXL settings patch.")
