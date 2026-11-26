# QA Library Increment 2.2 — coplanar traversal and fail-safe coverage

2026-11-26. QA Head technical validation, parent local/remote main df4e50b09e1f241b9e656ae3ffe905b32a958323. **P0-A/B implemented and tested; cinematic disposition remains ADJUST.** V12 is a mixed control, never globally clean.

## Authority and reconciliation

Read Pasted text(9).txt in full from the referenced chat attachment, AGENTS/G02 context, STATE, HANDOFF, active DIR-02E assignment, QA runbooks, Quality Supervisor role, latest V12 report/review JSON and actual supplementary opaque-only diagnostic. Latest creator instructions supersede the older QA-07/08 closure: premature brick exposure during fades and cover-shaped ground remnants remain reopened. Audio is frozen; captions/remnant repair belongs to Film Director. No production scripts, scenes, media, shared STATE/HANDOFF, human review statuses or holds edited. No V13 authorization, V0.3 advancement, provider calls, purchases or new rendering.

Windows PowerShell, Python 3.12.10, Blender 5.2.3 LTS (e13b728c6880), FFmpeg 9.0.2 executed successfully. Initial restricted Git access failed; authorized elevated execution succeeded. D:/history-indian-subcontinent is a real directory, not a link. Existing requirements.txt changes and untracked files preserved. Remote main was checked with git ls-remote.

Notion director task read In progress; review PB-CINEMATIC-V9 remains Changes Requested, Blocking Yes, Human Comments blank. All three review discussions retrieved; no approval inferred. Director-task discussion endpoint returned only upgrade_required, so completeness is unknown. No newer localization or corrected-preview report was supplied or found in the inspected evidence directories/task checkpoint.

## Changes

- qa_reveal.py builds a frame/threshold-local world-space BVH from evaluated opaque mesh geometry, including evaluated instances. Faded/hidden geometry is excluded before intersection. No epsilon reduction, ray-origin stepping, viewport hiding, source saving or rendering. Named opacity controls remain a binary geometric approximation, not shader transmittance.
- Coverage tracks every required frame, missing frames, unresolved rays, insufficient samples, unexpected offscreen frames, and explicit expected_offscreen_frames. Exemptions only apply when measured geometry is actually offscreen; subpixel/near-plane or mismatching frames remain inconclusive. Incomplete coverage takes precedence over candidate status while preserving candidates separately.
- JSON and stdout include completeness, required/measurable counts, reason counts and candidate status. CLI writes evidence then exits 2 on incomplete coverage or a rule with no required samples. Zero findings never overrides incomplete coverage.
- Traversal version opaque-bvh-v1; coverage version required-frames-v1. Decision thresholds and remaining-unblocked-v2 decision version unchanged.
- Added test_qa_reveal_increment22.py and a separate V12-QA-COVERAGE.json (sump f48–108, all six covers). Original V11 contract untouched.

## Executed results

| Check | Actual result | Wall seconds |
|---|---|---:|
| New synthetic fixture | PASS: 45 ray cases (exact/near coplanar, three scene scales, faded and opaque controls), coverage edge cases and offscreen integration | 1.725 |
| Existing reveal fixture | PASS, including saturation/negative controls | 1.747 |
| Existing scene fixture | PASS | 2.095 |
| V11 original contract | 19 candidates, 318 forbidden dependencies; all five targets 49/49, zero unresolved | 8.395 |
| V12 original contract | all five targets 49/49, zero unresolved, zero geometric candidates, zero forbidden dependencies | 8.547 |
| V12 sump f48–108 | 61/61, zero unresolved/candidates | 9.796 |
| V12 expanded historical contract | expected exit 2; sump 61/91, 27 unexpected offscreen + 3 insufficient-sample frames; other four targets 91/91; zero unresolved throughout | 22.085 |

Final fixtures and scene replays total **54.390 seconds measured subprocess wall time**, excluding initialization, editing, earlier fixture attempts, verifier, Git/Notion and reporting. No estimate is presented as total session time; creator time and token telemetry unknown. New provider spend $0.

Unchanged V11 verifier: **KNOWN_BAD_DETECTED, 11/11** including bottom brick near f81. Reused hash-matched prior audio evidence (4.2s, r=0.999861), no new audio development. Actual V11/V12 MP4 hashes checked against preserved values; actual scene hashes recorded in evidence. V11 19 candidate count and material detections preserved without threshold changes. No claim of newly established false-positive rate.

The expanded contract is intentionally left strict: no retroactive exemption or threshold change to force a pass. The old f56 wall unresolved ray is also recovered. Earlier sump f18–47 samples are not evidence of a traversal failure: 27 are geometrically offscreen and 3 lack sufficient pixel samples. Restricting the separate named coverage benchmark to independently documented f48–108 does not certify the earlier window.

## Evidence and reproduction

Compact durable results, source/output hashes, candidate details and timings: [QA-INCREMENT-2-2-EVIDENCE-2026-11-26.json](QA-INCREMENT-2-2-EVIDENCE-2026-11-26.json).
Full new logs/reports and preserved original library: production/generated/validation/qa_inc22_20261126_1115/. Existing artifacts were not overwritten.

Use the existing Blender executable with --background --disable-autoexec, source blend, --python-exit-code 2 --python production/scripts/blender/qa_reveal.py -- --contract <contract> --output <new unique JSON>. Fixtures use --factory-startup instead of a source blend. Set PYTHONDONTWRITEBYTECODE=1. V11 uses original director/benchmarks/V11-QA-REGRESSION.json; the focused V12 check uses director/benchmarks/V12-QA-COVERAGE.json. Expanded replay used the preserved independent-QA v12_qa_reveal_expanded_contract.json. No cleanup or installation required.

## Remaining P0-C/D and acceptance limits

**QA-07 and QA-08 reopened, unresolved.** Binary opacity proxy and material dependency success cannot prove gradual rendered exposure or absence of projection remnants. The old independent report's visual closure is superseded by creator observations. No new visual score or clean production control is claimed.

Pending independent localization must supply source hash, exact native-frame interval, affected object/surface region and explanation of how the region tracks with camera movement. Use matched camera/frame cover-on/off diagnostic references and localized surface masks for eventual rendered comparisons. Evaluate premature exposure, abrupt temporal changes and residual cover-shaped contributions with unchanged exposure/color management; do not demand exact linear brightness. A continuous opacity curve can be auxiliary evidence only. Do not hardcode one screenshot coordinate as a universal detector or tune thresholds to label V12 passing. Finalize production-specific P0-C/D contracts only after that evidence is reconciled. Independent corrected-preview verification remains pending a supplied, independently supported corrected Film Director preview.

Geometric BVH retains mesh/view-layer/render-modifier and unknown-shader limitations; coincident opaque surfaces are not a reliable rendered ordering oracle. Current fixtures validate transparent coplanar exclusion, not arbitrary layered materials. No full-motion acceptance, final historical/rights approval or A009/A010 release. MAIN owns reconciliation into shared STATE/HANDOFF.
