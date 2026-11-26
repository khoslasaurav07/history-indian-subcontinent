# QA Head Increment 2 — Camera-space visibility, material integrity, audio periodicity
Status: Increment 2 smoke tests passed; first actual V11 replay returned 8/9 checks with a bottom-brick miss. Saturation correction implemented; fresh replay pending. Creator approved parallel QA engineering while Film Director repairs V11. No scene changes, no provider calls, no approval changes, no new milestone. QA Head owns tools, local Quality Supervisor executes benchmark; Film Director consumes checks before expensive production render.

## Evidence and boundaries
Baseline: [DIR-02E V11 report](../episodes/prototypes/prototype-b-indus/DIRECTOR-V02-DIR02E-V11-QA-REPORT-2026-11-26.md), commit 1d953da. Increment 1 passed fixture/SDK dry-run and evaluated 204 frames but missed QA-07 and QA-08; audio periodicity not checked. New tools do not certify images or audio quality. Known V11 issues:
- QA-07: cover_03/04 opaque sweep re-occludes named bricks in f69–96, bottom edge at f81. Visibility contracts sample only explicitly named targets/blockers with expected continuous reveal windows. Report camera-space ray evidence, not physical intersection. Approximate opacity recognizes named visibility Value controls, not arbitrary shaders; compare with rendered native frames.
- QA-08: six named ground tiles use covered AI plate after f152. Explicit forbidden image dependency rules catch static wrong assignments. Conservative upstream node/group inventory may flag dormant branches in legitimate crossfades; require evidence of active rendered source or a reviewed alternate contract, never silently relax rules. Intended downstream covered continuation excluded. Do not force a particular new texture filename if another approved solution works.
- QA-09: repeated S04 audio lag 4.2s, r=0.9999, window 6.5–19s. FFT correlation uses overlap-centered normalization; flag candidate, not audible annoyance. Intentional music/loops need separate policy. Near silence/too-short windows inconclusive.
- QA-06b: existing hash check remains; fix stale report by Film Director. Collision filtering and scoring-runtime parity deferred; do not install Node or system software. Existing physical contact diagnostics remain separate from camera occlusion.

## Local execution (existing repository environment, no paid calls)
Check main/local work safely. Use a unique output directory inside the repository (no overwrite/delete). Run previous smoke tests and these new fixtures from root, with PYTHONDONTWRITEBYTECODE=1. Use existing Python environment with NumPy, FFmpeg, Blender. Do not upgrade/install without approval.
```powershell
python -B production/scripts/director/test_qa_gemini_video.py
.\.venv\Scripts\python.exe -B production/scripts/director/test_qa_audio_periodicity.py
& $blender --background --factory-startup --disable-autoexec --python-exit-code 2 --python production/scripts/blender/test_qa_reveal.py
```
Expected: 3 Gemini offline tests, 3 audio tests, QA_REVEAL_FIXTURE_PASS. The previous test_qa_scene.py must still pass. If a fixture fails return full concise trace to QA Head; do not patch tools or media as independent QA.

### Actual V11 regression replay
Use preserved V11 blend and MP4 with source SHA verified, and committed [benchmark contract](benchmarks/V11-QA-REGRESSION.json). Do not substitute a corrected scene for the known-bad control.
```powershell
$blend = "production/generated/blender/prototypeB_clean_cutaway_v6_detail_v2_20261125.blend"
$video = "production/generated/validation/prototypeB_director_v11_20261125/PrototypeB_director_sequence_v11_review.mp4"
$contract = "director/benchmarks/V11-QA-REGRESSION.json"
# Set $sceneReport, $audioReport, $benchmarkReport to new unique JSON paths within authorized root.
& $blender --background --disable-autoexec $blend --python-exit-code 2 --python production/scripts/blender/qa_reveal.py -- --contract $contract --output $sceneReport
.\.venv\Scripts\python.exe -B production/scripts/director/qa_audio_periodicity.py --media $video --start 6.5 --end 19 --output $audioReport
python -B production/scripts/director/verify_v11_qa_benchmark.py --scene $sceneReport --audio $audioReport --output $benchmarkReport
```
Report expected detections, actual detections and misses separately. A known-bad replay is successful only when detectors flag expected failures with adequate coverage; no-candidate on V11 is a detector failure, not a clean shot. Record elapsed time, object count, ray coverage, peak lag/correlation and source hashes. Native f69–96, f152 and f204 remain reference evidence; sample grid may differ from original 2px probe. The benchmark requires a named re-occlusion at f69–96 and bottom brick near f81 (±3 frames), all six forbidden dependencies throughout f152–204 and an audio peak near 4.2s. If not reproduced report actual evidence, not a claimed pass.

### Repair preflight
Film Director may run reusable checks on the versioned repaired blend/preview before full render. Copy the V11 contract into a new versioned shot contract if frame schedule, object IDs or expected behavior changed; explain changes and map to original defects. Do not silently remove failing targets. Review camera-space candidate findings, material dependencies, and actual rendered pixels; check clean controls. If scene rules have incomplete coverage or known-bad replay misses, keep corresponding QA gate unresolved. For audio, use the actual ambience-only window/stem if narration now overlaps. Keep prior QA-01–06 regressions and independent review, rights, historical and human gates. No new V12 generation authorized by this document.

## Gemini offsets and compatibility
Adapter adds optional paired --start/--end in seconds, range-sensitive cache and prompt identity. Dry-run is free; live offset behavior unverified and requires --experimental-offsets plus --execute and actual creator authorization reference. Example: add --start 14.5 --end 16.5 to existing dry-run command. Confirm SDK duration representation and actual clip bounds before any authorized call; verify timestamps and coverage on returned response. No paid calls authorized. Whole-file inline upload still occurs even with offsets; 12 MB cap retained. Blender legacy use_nodes read replaced with node_tree presence; verify 5.2/6.0 separately.

## Handoff
QA Head reviews actual regression evidence and maintains tooling. Film Director owns scene/audio fixes. MAIN owns milestone and architecture. Use existing Notion director task and G02 handoff; no duplicate review. Do not claim automated QA readiness until real positive/negative controls and repaired candidate evidence are recorded. No acceptance from technical checks alone.

## Increment 2.1 — saturation correction (2026-11-26)
[Independent benchmark report](../episodes/prototypes/prototype-b-indus/QA-INCREMENT-2-V11-BENCHMARK-2026-11-26.md) at 8ff0ffb: tool runtime 31.465s; 13 QA-07 candidates, 318/318 QA-08 hits, QA-09 r=0.999861 at 4.2s, audio negative control clean. Bottom target f76 visible 10/198, blocked 188/198; f81 visible 3/260, blocked 257/260. Old additive gain required 109.95% obstruction. Now blocker_gain is a fraction of the remaining unblocked portion at the prior visible peak: default 0.15 means 15% of that portion, not 15 percentage points of the object. Relative visibility-loss threshold and min_hits are unchanged. Output records prior/current blocked fractions and normalized gain; detector version remaining-unblocked-v2. Added reported-count regression and negative controls. Original contract and first report preserved; new result must use fresh paths. Re-run test_qa_reveal.py, qa_reveal.py on original V11 and verifier; reuse existing hash-matched audio report (no need to decode again). Record added candidates, especially outside f69–96; those require evidence review, not automatic false-positive labels. Do not assume all five targets detected or general sensitivity measured. Verifier now also checks exact preserved blend SHA and full measurable coverage; legacy reports cannot certify updated detector version. No production render or live API call needed. Film Director may use new preflight once local replay passes; keep manual bottom-edge review and existing human/AV gates.

## Increment 2.2 — coplanar traversal and required coverage (2026-11-26)

P0-A/B implemented and locally validated. [Execution report](../episodes/prototypes/prototype-b-indus/QA-INCREMENT-2-2-REPORT-2026-11-26.md) and [machine-readable evidence](../episodes/prototypes/prototype-b-indus/QA-INCREMENT-2-2-EVIDENCE-2026-11-26.json). Run test_qa_reveal_increment22.py in factory-startup Blender along with existing reveal/scene fixtures. All passed. Evaluated opaque-only BVH removes faded surfaces before ray intersection; no ray step-past epsilon. Traversal opaque-bvh-v1 and coverage required-frames-v1; decision thresholds unchanged.

V11 replay retains 19 candidates, 318 forbidden dependencies, full coverage and 11/11 verifier checks. V12 recovers all five 49/49 targets and focused sump 61/61 with zero unresolved rays. Use separate [V12 geometric coverage contract](benchmarks/V12-QA-COVERAGE.json); V12 is a mixed control, not globally clean. Latest creator feedback REOPENS QA-07 gradual-reveal and QA-08 projection-remnant defects despite older report closures. Freeze audio work.

Consumers must inspect coverage_complete, per-rule status, required_frames/measurable_frames, coverage_counts and unresolved_rays, not only candidate counts. Incomplete required coverage emits PARTIAL_COVERAGE_INCONCLUSIVE and CLI exit 2 after saving output. Candidates remain available in candidates/candidate_status even on partial coverage. Optional expected_offscreen_frames is an explicit list of rule-frame integers: only actual offscreen frames satisfy it; insufficient/subpixel samples do not. No-required-sample rules are inconclusive. Expanded V12 f18–108 correctly fails coverage: sump 61/91, 27 offscreen and 3 insufficient; no exemptions added to manufacture a pass.

P0-C/D rendered-pixel detectors and corrected-preview validation await localized independent evidence and Film Director preview. Require source/frame/object localization and camera-compensated on/off references; opacity and source-image identities alone cannot certify pixels. Preserve holds, V0.2 ADJUST, no V13 authorization, no shared STATE/HANDOFF edits. Fresh output paths only; $0 provider spend.
