"""Reference-based rendered-pixel measurements; no Blender or file I/O.

Inputs must share frame, camera, renderer, color space, and pixel registration.
The supplied mask identifies the same target surface/region, excluding edges,
unrelated occluders and other intentional changes. Results are candidates,
not shader alpha, material identity or cinematic acceptance.
"""
import numpy as np


def measure(actual, covered, opened, mask, *, min_contrast, min_pixels,
            covered_cutoff, open_cutoff, max_residual):
    """Project RGB onto the covered-to-open reference axis, per pixel.

    The projection is an empirical appearance coordinate, not physical
    transmission. References must be independently validated.
    """
    a, c, o = (np.asarray(x, dtype=float) for x in (actual, covered, opened))
    mask = np.asarray(mask, dtype=bool)
    if a.ndim != 3 or a.shape[-1] != 3 or c.shape != a.shape or o.shape != a.shape or mask.shape != a.shape[:2]:
        raise ValueError("Expected aligned HxWx3 RGB and HxW mask")
    if not 0 < min_contrast or not 1 <= min_pixels or not 0 <= covered_cutoff < open_cutoff <= 1 or not 0 < max_residual:
        raise ValueError("Invalid reference measurement policy")
    if not all(np.isfinite(x).all() for x in (a[mask], c[mask], o[mask])):
        raise ValueError("Nonfinite RGB values in mask")
    axis = o - c
    contrast = np.linalg.norm(axis, axis=-1)
    valid = mask & (contrast >= min_contrast)
    n = int(valid.sum())
    report = {"mask_pixels": int(mask.sum()), "reference_pixels": n,
              "status": "INSUFFICIENT_REFERENCE_SUPPORT"}
    if n < min_pixels:
        return report
    delta = a[valid] - c[valid]
    v = axis[valid]
    p = np.sum(delta * v, axis=-1) / np.sum(v * v, axis=-1)
    residual = np.linalg.norm(delta - p[:, None] * v, axis=-1) / contrast[valid]
    # Near-reference classification rejects out-of-axis and extrapolated pixels.
    covered_like = (np.abs(p) <= covered_cutoff) & (residual <= max_residual)
    open_like = (np.abs(p - 1) <= 1 - open_cutoff) & (residual <= max_residual)
    mismatch = (residual > max_residual) | (p < -covered_cutoff) | (p > 2-open_cutoff)
    ys, xs = np.nonzero(valid)
    bbox = None
    if covered_like.any():
        bbox = [int(xs[covered_like].min()), int(ys[covered_like].min()),
                int(xs[covered_like].max()) + 1, int(ys[covered_like].max()) + 1]
    q = np.quantile(p, [0.1, 0.5, 0.9])
    return {**report, "status": "MEASURED", "progress_p10": float(q[0]),
            "progress": float(q[1]), "progress_p90": float(q[2]),
            "covered_like_fraction": float(covered_like.mean()),
            "open_like_fraction": float(open_like.mean()),
            "reference_mismatch_fraction": float(mismatch.mean()),
            "covered_like_bbox_xyxy": bbox}


def evaluate(rows, policy, *, max_jump, max_reversal,
             max_covered_fraction, max_mismatch_fraction):
    """Check matched per-frame measurements against explicit visual policy.

    policy maps required frame IDs to optional min/max progress, gradual
    transition flag, and open_expected flag. Choose broad empirical bounds;
    no assumption that RGB progress is linear in shader opacity.
    """
    if not policy or not all(0 <= x <= 1 for x in
            (max_jump, max_reversal, max_covered_fraction, max_mismatch_fraction)):
        raise ValueError("Invalid temporal policy")
    by_frame = {}
    for row in rows:
        f = row["frame"]
        if f in by_frame or f not in policy:
            raise ValueError("Duplicate or unexpected frame")
        by_frame[f] = row
    findings, missing = [], []
    prior = None
    for f in sorted(policy):
        row = by_frame.get(f)
        spec = policy[f]
        if row is None or row["status"] != "MEASURED":
            missing.append(f)
            prior = None
            continue
        p = row["progress"]
        def flag(kind, value):
            findings.append({"frame": f, "kind": kind, "value": float(value)})
        if "max_progress" in spec and p > spec["max_progress"]:
            flag("PREMATURE_REVEAL", p)
        if "min_progress" in spec and p < spec["min_progress"]:
            flag("DELAYED_REVEAL", p)
        if prior is not None and prior["frame"] == f-1 and spec.get("gradual"):
            change = p - prior["progress"]
            if change > max_jump:
                flag("ABRUPT_REVEAL", change)
            if change < -max_reversal:
                flag("REVEAL_REVERSAL", change)
        if spec.get("open_expected"):
            if row["covered_like_fraction"] > max_covered_fraction:
                flag("COVER_LIKE_RESIDUAL", row["covered_like_fraction"])
            if row["reference_mismatch_fraction"] > max_mismatch_fraction:
                flag("OPEN_REFERENCE_MISMATCH", row["reference_mismatch_fraction"])
        prior = row
    return {"status": "CANDIDATES" if findings else
            ("PARTIAL_COVERAGE_INCONCLUSIVE" if missing and len(missing)<len(policy)
             else "INCONCLUSIVE" if missing else "NO_CANDIDATES_IN_SAMPLES"),
            "coverage_complete": not missing, "required_frames": len(policy),
            "missing_or_insufficient_frames": missing, "findings": findings}
