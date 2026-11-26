# QA Increment 2.3 — bounded rendered-pixel core checkpoint (2026-11-26)

**Disposition:** CORE_IMPLEMENTED_SYNTHETIC_PASS / NATIVE_REPLAY_BLOCKED. No production acceptance, merge or V13 authorization. P0-A/B remains accepted; P0-C/D is not yet a validated production capability.

## G02 reconciliation

Canonical main verified at `f1af14830f23342edfde457052ed04c1bdff3e60`. Experimental `qa/increment-2-2` at `5d6bb0ae20f77a796562afae43353764e81a5846` is diverged (5 branch-only / 4 main-only commits; common ancestor `df4e50b09e1f241b9e656ae3ffe905b32a958323`). Created independent `qa/increment-2-3-pixel-validation` from exact main SHA. Adapted the experimental qa_render_reference.py and its synthetic fixtures; did not import the older experimental qa_reveal.py, test_qa_reveal.py or verify_v11_qa_benchmark.py changes. Accepted ba4aca2 geometric traversal, fail-safe coverage, V11 benchmark, all main production commits and original experimental branch remain intact. No merge or force push. Shared STATE/HANDOFF on main left unchanged to avoid concurrent work and unauthorized integration.

Read current CONTEXT, STATE, independent [v8_r2 report](https://github.com/khoslasaurav07/history-indian-subcontinent/blob/f1af14830f23342edfde457052ed04c1bdff3e60/episodes/prototypes/prototype-b-indus/DIRECTOR-V02-DIR02E-V8R2-PREVIEW-QA-REPORT-2026-11-26.md), and prior localized investigation and repair evidence already reconciled. Notion Director task confirms independent preview PASS conditional on full V13. Local Work handoff was declined. Windows repository, local git state, installed executables, PNGs, blends, diagnostic masks and raw reference arrays were not accessed or rehashed in this session. Remote branch comparison is not proof of local synchronization.

## Implemented core

New qa_render_reference.py, version matched-render-pixels-v1:
- Same-frame camera/render-settings/target-geometry/surface/color-space registration required for actual, covered, opened, target mask and valid mask. Metadata SHA256 formatting/identity checks are not raw file hashing or proof of registration.
- Pixel-center probe_mask rejects out-of-frame (including incomplete radius), unrelated occlusion supplied by upstream visibility proof and nonfinite points; never clamps. Explicit counts. Per-pixel target/visibility masks must still be established independently; do not infer visibility from coordinate validity.
- Per-pixel projection on covered-to-open linear RGB axis; quantiles and residual distance, not shader alpha. Explicit contrast, pixel count and fractional support requirements. Report coverage independently of candidates.
- P0-C: evaluate per-frame min/max progress, consecutive-step jump/reversal, off-axis mismatch; evaluate_pair detects split-rate progress on different matched surfaces. No interpolation across missing frames or implicit continuity for sparse texture checks.
- P0-D: cover-like fraction and bounding box, off-axis mismatch, deviation from independently justified clean reference (including valid pixels outside the contrast-supported subset).
- Incomplete required frames take precedence over candidate status; preserve candidates. measurable_frames counts frames with any numerical evidence, including partial-support measurements; missing_or_incomplete_frames and coverage_complete determine sufficiency.
- No prototype coordinates, automatic threshold selection, production policy defaults or changes to accepted P0-A/B thresholds. Synthetic cutoffs are fixture-only, not production acceptance criteria.

## Executed synthetic validation

In-memory isolated Python 3.13.5 / NumPy 2.3.5, not the Windows Blender environment. No project files were read/written in the local workstation. Compiled both source strings and ran unittest: 13/13 pass, 0 failures, measured runner wall time 0.030705719 s (excludes source preparation, imports and supplemental inspection). Verified the exact Git blob hashes on remote branch:
- qa_render_reference.py: b4678dadfae5b2ac77b4cff50ccfb644fbfd5376; SHA256 7aeeb5cd6366032bfe3a80e1417e779f07ca0a20549ba75ed2c17259fd51238d
- test_qa_render_reference.py: 9ec8e35a0684e00ffe10549363c347fb5037abb8; SHA256 99d3b9eaf692eaf3b3c2b62622a4e7f58f03115c06754f9b34e562082677a338

Synthetic supplemental inspection (same source):
| Control | Actual |
|---|---|
| Smooth fade | NO_CANDIDATES_IN_SAMPLES |
| Abrupt reveal | PREMATURE_REVEAL f2/f3/f4 + ABRUPT_REVEAL f2, step 1.0 |
| Split-rate pair | SPLIT_RATE_REVEAL f2/f3/f4, gaps 0.1875/0.25/0.1875 |
| Coordinated pair | NO_CANDIDATES_IN_SAMPLES |
| Residual patch | COVER_LIKE_RESIDUAL and OPEN_REFERENCE_DEVIATION f5, each 0.12; bbox [0,0,4,3] |
| Wrong color | OPEN_REFERENCE_MISMATCH detected |
| Missing f3–5 and premature f2 | PARTIAL_COVERAGE_INCONCLUSIVE, 2/5 measurable, candidate_status CANDIDATES, two findings retained |
| Offscreen / occluded / nonfinite | 1 valid, 1 offscreen, 1 occluded, 1 nonfinite of 4; incomplete |
| Partial mask | PARTIAL_SURFACE_SUPPORT, support 0.5 |
| Low contrast / no samples | insufficient support / INCONCLUSIVE |
| Mismatched camera, sparse gradual policy, mixed surface IDs | rejected |

These are synthetic controls, not estimates of production sensitivity or specificity. No native V12/v8_r2 detector replay was performed; actual detections, misses, false positives and runtime on those media remain unknown. V11 11/11 known-bad benchmark and prior independent v8_r2 P0-A/B checks remain previously verified; no redundant rerun or new claim. New branch comparison shows only added QA files.

## Native replay handoff (required before readiness)

Independent QA identified border-clamped offscreen sump_105_top and unrelated occluder on c0_dw_18_4_0: do not reuse those samples. The reported cover_01 gap increases 0.0588 to 0.1166 (grazing floor shadow, sparse end-2 coverage); cover_05 has no paired floor series in the report. Do not waive, reinterpret or tune thresholds to make these pass. Preserve the independent report's bounded visual verdict, not a universal detector pass.

1. Verify actual local Git/terminal/Python/Blender/FFmpeg access and local source hashes against independent reports. Reconcile without reset/clean/force or production changes. Run python -B production/scripts/director/test_qa_render_reference.py from authorized root using existing NumPy environment, after safe branch acquisition.
2. Inspect local independent diagnostic scripts and raw JSON (taskA_metrics.json, taskB_metrics.json, v8_r2_progression_and_b1.json, v8_r2_indep_forensics.json) and relevant original PNGs. Reuse only hash-verified data with actual camera-matched references and justified masks. Build a bounded local adapter/contract for Blender projection/occlusion and reference acquisition if needed; that adapter, CLI, raw-hash computation and matched reference acquisition are not implemented or validated in this core checkpoint.
3. For P0-C: retain explicit per-cover fade windows 18–44, 32–54, 42–64, 52–74, 62–84, 72–94 as shot-specific contracts. Generate matched same-frame cover-on/off reference renders only where necessary, in-memory on source scenes with unchanged camera, target geometry, render settings, color management, lighting and deterministic noise controls. Project actual target world/surface samples with camera transforms; use independent visibility proof for non-cover occluders and per-pixel target masks (exclude unrelated edges/shadows only by predeclared justified policy). Use consistent normalized linear RGB conversion. Never use different-frame endpoints as if matched or clamp offscreen probes. Predeclare sampling/contrast/support and temporal rules, retain full coverage counts and invalid probe reasons. Compare actual V12 and v8_r2 on common scope. Only 49/204 candidate frames exist, 35 consecutive f62–96; full early fade continuity cannot be certified from sparse samples. Distinguish consecutive-window rules from declared sparse spot checks.
4. For P0-D: inspect all relevant visible ground targets, including ground_2_4 f94–151 and continuation halos / other ground tiles; use B1 f96/152/204 cover-hidden controls, but verify independent clean and cover-contaminated appearance references for the same camera and target geometry. Hiding 3D covers alone does not remove baked texture, and comparing a candidate to itself is not independent validation. Use geometry/visibility masks and documented intervention-localized regions, not fixed screenshot coordinates or a universal pale-color cutoff. Use separate contamination and clean-reference integrity evidence. Include legitimate stone/earth textures as negative controls and holdouts.
5. Freeze evaluation policies before replay. Record real detections/misses, ambiguous shadows, unknowns, actual mask support, offscreen/occlusion reasons, output hashes, per-stage runtime and measured resource consumption. No adjustment to force v8_r2 pass. Reuse V11 hash-matched prior benchmark where unaffected; targeted V11 regression if shared tooling changes. P0-A/B existing accepted source and benchmark contract remain unchanged.
6. Return versioned evidence and results to QA Head, MAIN and creator. Local native replay and reviewed reference adapter are prerequisites to recommending detector readiness; independent corrected-preview acceptance remains limited to preview scope. No full V13 render, production repair, automatic merge, V0.3, audio redesign, rights/holds/approval changes or provider expenditure. Render Performance Benchmark stays queued, non-blocking.

**Remaining limitation:** This library is an array-level detector, not a Blender reference-generation or native media validation pipeline. It does not authenticate the input hashes, visibility or reference correctness; those are upstream evidence obligations. Off-axis mismatch and color/lighting variation require adjudication. No production tolerance or general false-positive rate has been established.
