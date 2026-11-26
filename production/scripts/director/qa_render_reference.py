"""Increment 2.3 pixel QA core, adapted from experimental 5d6bb0a.

No Blender or file I/O. Inputs are normalized linear RGB and independently
registered per-frame reference arrays/masks. Appearance progress is not
shader alpha. This module cannot establish reference or mask provenance.
"""
import numpy as np

VERSION = "matched-render-pixels-v1"
_REG = ("frame", "camera_sha256", "settings_sha256", "color_space")
_INPUTS = ("actual", "covered", "opened", "target_mask", "valid_mask")


def _sha(value):
    return (isinstance(value, str) and len(value) == 64
            and all(c in "0123456789abcdef" for c in value))


def _registration(metadata):
    if set(metadata) != set(_INPUTS):
        raise ValueError("Require metadata for every image and mask")
    first = metadata["actual"]
    for name in _INPUTS:
        m = metadata[name]
        if any(m.get(k) != first.get(k) for k in (*_REG, "surface_id", "target_geometry_sha256")):
            raise ValueError("Unmatched camera/frame/settings/surface registration")
        if not all(_sha(m.get(k)) for k in ("camera_sha256", "settings_sha256",
                                             "target_geometry_sha256", "source_sha256")):
            raise ValueError("Missing source/registration SHA256")
    if (type(first.get("frame")) is not int or first["frame"] < 1
            or first.get("color_space") != "linear_rgb"
            or not isinstance(first.get("surface_id"), str) or not first["surface_id"]):
        raise ValueError("Invalid frame, surface or color space")
    return {k: first[k] for k in (*_REG, "surface_id", "target_geometry_sha256")}


def probe_mask(points_xy, visible, shape, radius=0):
    """Pixel-center coordinates, top-left origin; never clamp offscreen points.

    Visibility must be determined independently for the intended surface.
    The returned patch still needs intersection with per-pixel surface masks.
    """
    h, w = shape
    pts = np.asarray(points_xy, dtype=float)
    vis = np.asarray(visible)
    if (pts.ndim != 2 or pts.shape[1] != 2 or vis.shape != (len(pts),)
            or vis.dtype != np.bool_ or type(radius) is not int or radius < 0
            or h < 1 or w < 1):
        raise ValueError("Invalid probe inputs")
    mask = np.zeros((h, w), dtype=bool)
    counts = dict(required=len(pts), valid=0, offscreen=0, occluded=0, nonfinite=0)
    for (x, y), v in zip(pts, vis):
        if not np.isfinite([x, y]).all():
            counts["nonfinite"] += 1
            continue
        ix, iy = int(np.floor(x + .5)), int(np.floor(y + .5))
        if (not (0 <= x < w and 0 <= y < h)
                or ix-radius < 0 or iy-radius < 0 or ix+radius >= w or iy+radius >= h):
            counts["offscreen"] += 1
            continue
        if not v:
            counts["occluded"] += 1
            continue
        counts["valid"] += 1
        mask[iy-radius:iy+radius+1, ix-radius:ix+radius+1] = True
    return mask, counts


def measure(actual, covered, opened, target_mask, valid_mask, metadata, *,
            min_contrast, min_pixels, min_support_fraction,
            covered_cutoff, open_cutoff, max_residual, max_open_distance,
            probe_counts=None, support_domain="target_interior",
            min_visible_fraction=None, expected_occluded=False):
    """Measure empirical RGB progress and clean-reference residuals.

    valid_mask must exclude pixels not on the target in every relevant
    reference (other occluders, unsafe edges, etc.). target_mask is the
    intended region, not a mask chosen after looking at the measured result.
    """
    registration = _registration(metadata)
    a, c, o = (np.asarray(x, dtype=float) for x in (actual, covered, opened))
    m, v = np.asarray(target_mask), np.asarray(valid_mask)
    if (a.ndim != 3 or a.shape[-1] != 3 or c.shape != a.shape or o.shape != a.shape
            or m.shape != a.shape[:2] or v.shape != m.shape
            or m.dtype != np.bool_ or v.dtype != np.bool_):
        raise ValueError("Expected aligned HxWx3 RGB and boolean masks")
    if support_domain not in {"target_interior", "open_visible"}:
        raise ValueError(f"Unsupported support_domain: {support_domain}")
    if min_visible_fraction is not None:
        if not np.isfinite(min_visible_fraction) or not 0 < min_visible_fraction <= 1:
            raise ValueError("Invalid min_visible_fraction policy")
    values = (min_contrast, min_support_fraction, covered_cutoff, open_cutoff,
              max_residual, max_open_distance)
    if (not np.isfinite(values).all() or min_contrast <= 0 or
            type(min_pixels) is not int or min_pixels < 1 or
            not 0 < min_support_fraction <= 1 or not 0 <= covered_cutoff < open_cutoff <= 1
            or max_residual <= 0 or max_open_distance <= 0):
        raise ValueError("Invalid measurement policy")
    valid = m & v
    if not all(np.isfinite(x[valid]).all() and
               ((0 <= x[valid]) & (x[valid] <= 1)).all() for x in (a, c, o)):
        raise ValueError("Expected finite normalized linear RGB in valid mask")
    axis = o[valid] - c[valid]
    contrast = np.linalg.norm(axis, axis=-1)
    supported = contrast >= min_contrast
    n, total, visible = int(supported.sum()), int(m.sum()), int(valid.sum())
    visible_fraction = visible / total if total else 0.0
    domain_total = visible if support_domain == "open_visible" else total
    support_fraction = n / domain_total if domain_total else 0.0
    probe_ok = True
    if probe_counts is not None:
        keys = ("required", "valid", "offscreen", "occluded", "nonfinite")
        if (any(type(probe_counts.get(k)) is not int or probe_counts[k] < 0 for k in keys)
                or probe_counts["required"] != sum(probe_counts[k] for k in keys[1:])):
            raise ValueError("Invalid probe coverage accounting")
        probe_ok = probe_counts["required"] > 0 and probe_counts["valid"] == probe_counts["required"]
    if support_domain == "open_visible":
        vis_ok = bool(total and visible >= min_pixels and
                      (min_visible_fraction is None or visible_fraction >= min_visible_fraction))
        geometrically_occluded = bool(expected_occluded and visible < min_pixels)
        complete = bool((not geometrically_occluded) and vis_ok and n >= min_pixels and
                        support_fraction >= min_support_fraction and probe_ok)
        insufficient_status = (
            "EXPECTED_GEOMETRICALLY_OCCLUDED" if geometrically_occluded
            else ("INSUFFICIENT_VISIBLE_SURFACE" if not vis_ok else "INSUFFICIENT_REFERENCE_SUPPORT")
        )
    else:
        vis_ok = True
        geometrically_occluded = False
        complete = bool(total and n >= min_pixels and n/total >= min_support_fraction and probe_ok)
        insufficient_status = "INSUFFICIENT_REFERENCE_SUPPORT"
    report = dict(version=VERSION, **registration,
                  source_sha256={k: metadata[k]["source_sha256"] for k in _INPUTS},
                  mask_pixels=total, visible_pixels=visible, reference_pixels=n,
                  support_fraction=support_fraction, probe_counts=probe_counts,
                  coverage_complete=complete, status=insufficient_status)
    if support_domain == "open_visible":
        report["support_domain"] = support_domain
        report["visible_fraction"] = float(visible_fraction)
        if min_visible_fraction is not None:
            report["min_visible_fraction"] = float(min_visible_fraction)
        if expected_occluded:
            report["expected_occluded"] = True
    if geometrically_occluded:
        return report
    if visible >= min_pixels:
        distance = np.linalg.norm(a[valid]-o[valid], axis=-1)
        report["open_deviation_fraction"] = float((distance > max_open_distance).mean())
    if n < min_pixels:
        return report
    delta = (a[valid] - c[valid])[supported]
    axis = axis[supported]
    p = np.sum(delta*axis, axis=-1)/np.sum(axis*axis, axis=-1)
    residual = np.linalg.norm(delta-p[:, None]*axis, axis=-1)/contrast[supported]
    cover_like = (np.abs(p) <= covered_cutoff) & (residual <= max_residual)
    open_like = (np.abs(p-1) <= 1-open_cutoff) & (residual <= max_residual)
    mismatch = (residual > max_residual) | (p < -covered_cutoff) | (p > 2-open_cutoff)
    ys, xs = np.nonzero(valid)
    xs, ys = xs[supported][cover_like], ys[supported][cover_like]
    q = np.quantile(p, [.1, .5, .9])
    measured_status = "MEASURED" if complete else (
        "INSUFFICIENT_VISIBLE_SURFACE" if not vis_ok else "PARTIAL_SURFACE_SUPPORT")
    return {**report, "status": measured_status,
            "progress_p10": float(q[0]), "progress": float(q[1]), "progress_p90": float(q[2]),
            "covered_like_fraction": float(cover_like.mean()),
            "open_like_fraction": float(open_like.mean()),
            "reference_mismatch_fraction": float(mismatch.mean()),
            "covered_like_bbox_xyxy": [int(xs.min()), int(ys.min()), int(xs.max())+1,
                                       int(ys.max())+1] if len(xs) else None}


def _rows(rows, required):
    by = {}
    for row in rows:
        f = row["frame"]
        if type(f) is not int or f in by or f not in required:
            raise ValueError("Duplicate or unexpected frame")
        if row.get("version") != VERSION:
            raise ValueError("Unsupported measurement version")
        if row.get("coverage_complete") and not np.isfinite(row.get("progress", np.nan)):
            raise ValueError("A complete measurement requires finite rendered progress")
        by[f] = row
    if len({(r["surface_id"], r["settings_sha256"], r["color_space"])
            for r in by.values()}) > 1:
        raise ValueError("Mixed surface or render settings in one measurement series")
    return by


def _summary(required, incomplete, measured, findings, *, occluded=()):
    complete = not incomplete and measured > 0
    candidate = "CANDIDATES" if findings else "NO_CANDIDATES_IN_SAMPLES"
    out = dict(version=VERSION, coverage_complete=complete,
               status=candidate if complete else
               ("PARTIAL_COVERAGE_INCONCLUSIVE" if measured else "INCONCLUSIVE"),
               candidate_status=candidate if measured or findings else "NOT_MEASURED",
               required_frames=len(required), measurable_frames=measured,
               missing_or_incomplete_frames=incomplete, findings=findings)
    if occluded:
        out["expected_occluded_frames"] = list(occluded)
    return out


def _limits(*values):
    if not all(np.isfinite(x) and 0 <= x <= 1 for x in values):
        raise ValueError("Invalid fraction policy")


def evaluate(rows, policy, *, max_jump, max_reversal,
             max_covered_fraction, max_mismatch_fraction, max_open_deviation_fraction,
             expected_occluded_frames=None):
    """Policy includes every required frame, not just available samples.

    Set gradual=True on each noninitial frame of a consecutive fade window.
    Sparse spot-check policies may test texture only; never infer continuity.
    """
    _limits(max_jump, max_reversal, max_covered_fraction,
            max_mismatch_fraction, max_open_deviation_fraction)
    if not policy or any(type(f) is not int or f < 1 for f in policy):
        raise ValueError("Require explicit nonempty frame policy")
    frames = sorted(policy)
    occluded_allowed = set(expected_occluded_frames or ())
    for f in frames:
        spec = policy[f]
        if spec.get("gradual") and f-1 not in policy:
            raise ValueError("Gradual rule requires the preceding frame in policy")
        for key in ("min_progress", "max_progress"):
            if key in spec and not np.isfinite(spec[key]):
                raise ValueError("Nonfinite progress policy")
        if spec.get("min_progress", -np.inf) > spec.get("max_progress", np.inf):
            raise ValueError("Reversed progress bounds")
    by = _rows(rows, policy)
    findings, incomplete, occluded = [], [], []
    measured = 0
    for f in frames:
        row, spec = by.get(f), policy[f]
        is_expected_occluded = (
            row is not None and f in occluded_allowed and
            row.get("status") == "EXPECTED_GEOMETRICALLY_OCCLUDED"
        )
        if is_expected_occluded:
            occluded.append(f)
        elif row is None or not row.get("coverage_complete"):
            incomplete.append(f)
        if row is None:
            continue
        p = row.get("progress")
        if p is not None or row.get("open_deviation_fraction") is not None:
            measured += 1
        def flag(kind, value):
            findings.append(dict(frame=f, kind=kind, value=float(value)))
        if p is not None:
            if p > spec.get("max_progress", np.inf):
                flag("PREMATURE_REVEAL", p)
            if p < spec.get("min_progress", -np.inf):
                flag("DELAYED_REVEAL", p)
            prior = by.get(f-1, {})
            if (spec.get("gradual") and row.get("coverage_complete") and
                    prior.get("coverage_complete") and "progress" in prior):
                change = p-prior["progress"]
                if change > max_jump:
                    flag("ABRUPT_REVEAL", change)
                if change < -max_reversal:
                    flag("REVEAL_REVERSAL", change)
        if spec.get("gradual") and row.get("reference_mismatch_fraction", 0) > max_mismatch_fraction:
            flag("REVEAL_REFERENCE_MISMATCH", row["reference_mismatch_fraction"])
        if spec.get("open_expected"):
            for field, limit, kind in (
                ("covered_like_fraction", max_covered_fraction, "COVER_LIKE_RESIDUAL"),
                ("reference_mismatch_fraction", max_mismatch_fraction, "OPEN_REFERENCE_MISMATCH"),
                ("open_deviation_fraction", max_open_deviation_fraction, "OPEN_REFERENCE_DEVIATION")):
                if field in row and row[field] > limit:
                    flag(kind, row[field])
    return _summary(frames, incomplete, measured, findings, occluded=occluded)


def evaluate_pair(brick_rows, floor_rows, required_frames, *, max_gap,
                  expected_occluded_frames=None):
    """Compare matched per-frame appearance progress across two surfaces."""
    _limits(max_gap)
    required = list(required_frames)
    if (not required or any(type(f) is not int or f < 1 for f in required)
            or len(set(required)) != len(required)):
        raise ValueError("Invalid required frames")
    b, d = _rows(brick_rows, required), _rows(floor_rows, required)
    occluded_allowed = set(expected_occluded_frames or ())
    incomplete, findings, occluded = [], [], []
    measured = 0
    for f in sorted(required):
        r, s = b.get(f), d.get(f)
        floor_occluded = (
            s is not None and f in occluded_allowed and
            s.get("status") == "EXPECTED_GEOMETRICALLY_OCCLUDED" and
            r is not None and r.get("coverage_complete")
        )
        if floor_occluded:
            occluded.append(f)
            continue
        if r is None or s is None or not r.get("coverage_complete") or not s.get("coverage_complete"):
            incomplete.append(f)
        if r is None or s is None or "progress" not in r or "progress" not in s:
            continue
        if r["surface_id"] == s["surface_id"] or any(r[k] != s[k] for k in _REG):
            if f not in incomplete:
                incomplete.append(f)
            continue
        measured += 1
        gap = r["progress"]-s["progress"]
        if abs(gap) > max_gap:
            findings.append(dict(frame=f, kind="SPLIT_RATE_REVEAL", value=float(gap),
                                 brick_surface=r["surface_id"], floor_surface=s["surface_id"]))
    return _summary(required, incomplete, measured, findings, occluded=occluded)
