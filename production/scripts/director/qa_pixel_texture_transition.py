"""Replay timed plate contamination on a registered, geometry-masked receiver.

The timing contract binds the expected open frame, receiver and legacy plate
digest. Attribution requires both an elapsed deadline and a signed RGB match to
the same-frame legacy-plate render, with the original policy's coherent-patch
rule. The finding describes a material transition.
"""
import argparse
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np

from qa_pixel_texture import (TexturePolicy, interior, measure_texture, repo_path,
                              sha_file, verified_source)


def assess(actual, clean, legacy, receiver, *, frame, due_frame, visible_legacy, policy):
    """Check the declared material signal across the valid receiver surface."""
    result = measure_texture(actual, clean, {"legacy_plate": legacy}, receiver,
                             {"legacy_plate": {"receiver": receiver}}, receiver, policy)
    reference_pixels = result["reference_support"]["legacy_plate/receiver"][
        "positive_injection_component_pixels"]
    supported = (result["coverage_complete"] and reference_pixels >= policy.min_component_pixels)
    findings = []
    if frame >= due_frame and visible_legacy:
        for finding in result["findings"]:
            if finding["kind"] == "RESIDUAL_COVER_PROJECTION":
                findings.append({"kind": "DELAYED_MATERIAL_TRANSITION",
                                 "components": finding["components"],
                                 "component_pixels": finding["component_pixels"]})
    return {"coverage_complete": supported, "visible_pixels": result["visible_pixels"],
            "required_visible_pixels": policy.min_visible_pixels,
            "reference_pixels": reference_pixels,
            "required_reference_pixels": policy.min_component_pixels,
            "visible_legacy_plate": visible_legacy, "findings": findings}


def registered_path(root, item, by_path, expected):
    path = verified_source(root, item)
    source = by_path.get(path)
    keys = ("frame", "camera_sha256", "settings_sha256")
    if (not source or source["sha256"] != item["sha256"] or
            tuple(source[key] for key in keys) != expected):
        raise ValueError(f"Capture registration mismatch: {path}")
    return path


def read_srgb(path, shape):
    result = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path),
                             "-frames:v", "1", "-pix_fmt", "rgb24", "-f", "rawvideo", "pipe:1"],
                            capture_output=True, check=True)
    srgb = np.frombuffer(result.stdout, dtype=np.uint8).reshape(*shape, 3).astype(np.float32) / 255
    return np.where(srgb <= .04045, srgb/12.92, ((srgb+.055)/1.055)**2.4)


def replay(root, report_path, expected_report_sha):
    start = perf_counter()
    report_path = verified_source(root, {"path": str(report_path), "sha256": expected_report_sha})
    report = json.loads(report_path.read_text(encoding="utf-8"))
    contract_path = verified_source(root, report["contract"])
    contract = json.loads(contract_path.read_text(encoding="utf-8"))
    fixture = contract["fixtures"][report["fixture"]]
    if report["source"] != fixture["blend"] or report["reference_plates"] != contract["plates"]:
        raise ValueError("Capture report does not match the source contract")
    verified_source(root, fixture["blend"])
    for source in contract["plates"].values():
        verified_source(root, source)
    if report["policy"] != contract["policy"]:
        raise ValueError("Capture report does not retain the declared policy")
    policy = TexturePolicy(**contract["policy"])
    due, scope_end = contract["required_frame_range"]
    target = contract["transition_target"]
    end = min(scope_end, contract.get("visibility_exempt_from", {}).get(target, scope_end))
    required = set(range(due, end))
    old_sha = contract["plates"]["covered_plate"]["sha256"]
    by_path = {repo_path(root, row["path"]): row for row in report["renders"]}
    rows = {}
    for frame_text, frame_capture in report["frames"].items():
        frame = int(frame_text)
        if frame not in required:
            continue
        source_state = report["material_timing"][frame_text]
        target_state = frame_capture["objects"][target]
        image_state = {row["packed_sha256"] for row in target_state["actual_sources"]}
        visible_legacy = old_sha in image_state and source_state["visibility_proxy"] > 1e-6
        if visible_legacy != source_state["visible_covered_plate"]:
            raise ValueError(f"Inconsistent legacy plate visibility at frame {frame}")
        mask_file = verified_source(root, frame_capture["mask"])
        with np.load(mask_file, allow_pickle=False) as masks:
            receiver = interior(masks["surface"] == frame_capture["surface_ids"][target])
        expected = frame, frame_capture["camera_sha256"], frame_capture["settings_sha256"]
        items = [frame_capture["actual"], frame_capture["references"]["clean"],
                 frame_capture["references"]["covered_plate"]]
        paths = [registered_path(root, item, by_path, expected) for item in items]
        actual, clean, legacy = (read_srgb(path, receiver.shape) for path in paths)
        result = assess(actual, clean, legacy, receiver, frame=frame, due_frame=due,
                        visible_legacy=visible_legacy, policy=policy)
        preserved = fixture["preserved_b1"].get(frame_text)
        comparison = frame_capture["preserved_b1_replay"]
        if preserved:
            path = verified_source(root, preserved)
            if (not comparison or Path(comparison["path"]).resolve() != path or
                    comparison["sha256"] != preserved["sha256"] or
                    not comparison["registration_verified"]):
                result["coverage_complete"] = False
            else:
                replay_rgb = read_srgb(path, receiver.shape)
                result["preserved_b1_control"] = assess(
                    replay_rgb, clean, legacy, receiver, frame=frame, due_frame=due,
                    visible_legacy=visible_legacy, policy=policy)
        rows[frame] = {**result, "target": target, "frame": frame,
                       "mask": frame_capture["mask"],
                       "renders": {k: item for k, item in zip(("actual", "clean", "legacy"), items)}}
    supported = {f for f, row in rows.items() if row["coverage_complete"]}
    missing = sorted(required - supported)
    findings = sum(len(row["findings"]) for row in rows.values())
    return {
        "fixture": report["fixture"], "target": target,
        "capture_report": {"path": str(report_path), "sha256": expected_report_sha},
        "contract": report["contract"], "due_frame": due, "policy": contract["policy"],
        "expected_target_frames": len(required), "sampled_frames": sorted(rows),
        "supported_frames": sorted(supported), "missing_or_incomplete_frames": missing,
        "status": ("PARTIAL_COVERAGE_INCONCLUSIVE" if rows else "INCONCLUSIVE") if missing
                  else ("CANDIDATES" if findings else "NO_CANDIDATES_IN_SAMPLES"),
        "candidate_count": findings, "frames": rows,
        "elapsed_s": round(perf_counter() - start, 3),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capture-report", required=True)
    parser.add_argument("--capture-report-sha256", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[3]
    report_path = repo_path(root, args.capture_report)
    output = repo_path(root, args.output)
    result = replay(root, report_path, args.capture_report_sha256)
    with output.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, allow_nan=False)
        handle.write("\n")
    print(f"{result['fixture']}: {result['status']}, {result['candidate_count']} timing findings")
    if result["missing_or_incomplete_frames"]:
        return 2
    return int(result["candidate_count"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
