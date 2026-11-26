# QA Increment 2.3 P0-C/D engineering report

2026-11-26. For the QA Head and MAIN. Source control and engineering evidence only.

**Readiness: `NATIVE_REGRESSION_PARTIAL`.** Keep the branch in engineering review. The measured controls distinguish the V12 brick/floor split and several ground defects from v8_r2. Native continuity, per-object reference support and projector-parallax attribution remain incomplete.

## Reconciliation

The local Windows checkout and GitHub initially agreed at `f1af14830f23342edfde457052ed04c1bdff3e60`. Concurrent sessions advanced main to the V13 build at `1890b23022e8451675cabf15b145cba5f98bfaa8` and its independent review at `4977205ca33ae5d6ed0c4134f5fde931ec4f34a6`. The latest main is included as a parent of the engineering checkpoint. The engineering campaign used only the preserved V12 and v8_r2 scenes and their original evidence. Accepted Increment 2.2 is `ba4aca24e2cf79b593521a86296628e5ff2236f7`.

Experimental `qa/increment-2-2` at `5d6bb0ae20f77a796562afae43353764e81a5846` diverged before the accepted Increment 2.2. The bounded rendered-pixel core had already been ported to the engineering branch. The branch checkpoint `5262744565ec56e747925cd2c18944d29cdefe0d` added the handoff report only. The local copies of the original two core files independently matched their published SHA256 values before testing. This engineering work preserves the accepted geometry traversal, contracts and known-bad V11 benchmark.

Local Git branch switching returned `index.lock: Permission denied`. Direct GitHub access also failed DNS resolution, while the GitHub connection could read and update the engineering ref. The engineering files were prepared at their repository paths with the local checkout in place. The GitHub checkpoint integrates the current canonical main only into the engineering branch to preserve the concurrent Film Director work. Versioned diagnostic outputs live at `production/generated/validation/qa_increment_2_3_engineering_20261126/`. The [evidence index](QA-INCREMENT-2-3-PIXEL-EVIDENCE-2026-11-26.json) records source and artifact identities.

## Implementation and frozen policies

| Capability | Implementation | Contract |
|---|---|---|
| Shared native acquisition | `production/scripts/director/qa_pixel_blender.py` | Evaluated camera/frame/settings registration, pinned OptiX device, exact source and output SHA256, float display-linear RGB decoded from native sRGB PNGs |
| P0-C reveal | `production/scripts/director/qa_pixel_reveal.py`, `qa_render_reference.py` | `director/benchmarks/PROTOTYPE-B-PIXEL-REVEAL.json` |
| P0-D texture | `production/scripts/director/qa_pixel_texture.py` | Texture contract beside this report |

P0-C renders opaque and transparent references at the same frame, changing only a declared cover opacity control in memory. An evaluated-mesh BVH determines the intended region and an independent full-scene BVH verifies the open target against intervening geometry. Object-local anchors reproject under the moving camera and prove the tracked point and surrounding patch still lie on the intended surface. The per-pixel masks are evaluated before reading appearance. Same-frame display-linear RGB progress is an appearance measurement. The predeclared split threshold is 0.10, abrupt step 0.20, reversal 0.12, endpoint guard 0.10, minimum reference contrast 0.025, minimum supported interior 24 pixels and 50% of the intended mask. A complete fade requires the immediately preceding frame through the final frame.

P0-D holds geometry, camera, lighting and shader routing fixed while substituting previously hashed clean and contamination source plates in memory. It uses native and cover-hidden camera masks, slab geometry projected through the original projector, an independent clean plate from the bounded repair, and legitimate stone/earth controls. Its frozen linear RGB difference/contrast floors are 0.06 and its minimum spatial signal is eight four-connected pixels. The historical material timing audit is auxiliary evidence. A cover-hidden B1 sample protects against mistaking physical cover meshes for a ground projection. Native-exposed and projector-footprint support is required for a parallax candidate.

The original 13 core tests were rerun with local Python 3.12.10 / NumPy 2.5.4 and passed. Core audit found that a malformed row claiming complete coverage while omitting progress could yield a false coverage disposition. The new validation rejects that row. Fifteen tests now pass, including a separate reversal test that requires adjacent measured frames. The production-control replay uses the frozen policies.

## Reproduction

Run from the project root with the existing Python environment and Blender 5.2.3 LTS. Use fresh output directories and keep caches in the repository. Commands below use PowerShell.

```powershell
& .\.venv\Scripts\python.exe -B -m unittest discover -s production/scripts/director -p 'test_qa_render_reference.py' -v
& .\.venv\Scripts\python.exe -B -m unittest discover -s production/scripts/director -p 'test_qa_pixel_texture.py' -v
$blender = 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
$ev = Join-Path $PWD 'production/generated/validation/qa_increment_2_3_replay_02'
New-Item -ItemType Directory -Path $ev -ErrorAction Stop | Out-Null
$env:TEMP = (New-Item -ItemType Directory -Path (Join-Path $ev 'tmp')).FullName
$env:TMP = $env:TEMP
$env:BLENDER_USER_RESOURCES = (New-Item -ItemType Directory -Path (Join-Path $ev 'blender_user')).FullName
$env:OPTIX_CACHE_PATH = (New-Item -ItemType Directory -Path (Join-Path $ev 'optix')).FullName
$env:CUDA_CACHE_DISABLE = '1'
$env:PYTHONDONTWRITEBYTECODE = '1'
$v12 = 'production/generated/blender/prototypeB_clean_cutaway_v7_detail_v5_20261126.blend'
$v8 = 'production/generated/blender/prototypeB_clean_cutaway_v8_r2_repair_preview_20261126.blend'
$v12raw = 'production/generated/validation/prototypeB_clean_cutaway_v7_20261126/frames'
$v8raw = 'production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/frames_preview_r2'
$contract = 'director/benchmarks/PROTOTYPE-B-PIXEL-REVEAL.json'
$covers = 'V7_explanatory_cover_01,V7_explanatory_cover_04'
& $blender --background --disable-autoexec $v12 --python-exit-code 3 --python production/scripts/director/qa_pixel_reveal.py -- --contract $contract --source $v12raw --output (Join-Path $ev 'reveal_v12') --covers $covers --frames 31-32,37,44,52,54,61-84 --replay-frames 44,70
& $blender --background --disable-autoexec $v8 --python-exit-code 3 --python production/scripts/director/qa_pixel_reveal.py -- --contract $contract --source $v8raw --output (Join-Path $ev 'reveal_v8r2') --covers $covers --frames 31-32,37,44,52,54,61-84 --replay-frames 44,70
$texture = 'episodes/prototypes/prototype-b-indus/QA-INCREMENT-2-3-P0D-CONTRACT-2026-11-26.json'
& $blender --background --disable-autoexec $v12 --python-exit-code 3 --python production/scripts/director/qa_pixel_texture.py -- --contract $texture --fixture V12 --output (Join-Path $ev 'texture_v12') --frames 96 152 204
& $blender --background --disable-autoexec $v8 --python-exit-code 3 --python production/scripts/director/qa_pixel_texture.py -- --contract $texture --fixture v8_r2 --output (Join-Path $ev 'texture_v8r2') --frames 96 152 204
```

The whole-shot requirements stay in the contracts when acquisition is scoped. The tested reveal run holds all six cover policies and acquires two of them. Their result records preserve each render, mask, per-frame registration, source hash and reason for missing or inconclusive coverage.

## Native evidence

The preserved scene SHA256 values were recomputed locally.

| Scene | SHA256 |
|---|---|
| V12 | `36dfe236e498bd2d900aa2944c802dadffa1c6f6b4eaab178ea85fe111baf933` |
| v8_r2 | `3c5c533b915d0740c30f85ae8d96525f7ad2d3cc525b647738ea7c5340be528a` |
| V11 | `6e421445303173317405a7b53fecb4296732329ba10fad8bea0005d53393e9b7` |

Both scenes reproduce the invalid legacy probes. At f18, f25, f31, f37 and f44 `c0_dw_18_4_0` hits `small_curb_-1.26_7` before the declared brick. At f62, f66, f70, f74 and f76 `sump_105_top` projects beyond the lower edge of the 720 px raster. v8_r2 projected y ranges from 736.87 to 723.59. These probes are excluded from scoring. Evidence is in `probe_controls_v12.json` and `probe_controls_v8r2.json` under the engineering evidence directory.

| V12 rendered-reveal sample | Required / acquired | Findings |
|---|---|---|
| `cover_01`, `drain_wall_-1.16_-7_4_22` and `street_drain_floor` | 24 required, 6 acquired. Brick 6 fully supported, floor 0 fully supported. | Positive split-rate candidates at f37 (+0.1156) and f44 (+0.2464), with partial floor coverage. |
| `cover_04`, `drain_wall_-1.16_-7_4_28` and `sump_side_-1.91_7_0` versus `street_drain_floor` | 24/24 acquired and fully supported for each surface and pair at f61–84. | Two split-rate series flagged f67–79, 13 findings per pair. Peak gap +0.2516 at f73. No premature, abrupt or reversal candidate on the selected surfaces. |

The same `cover_04` surfaces in v8_r2 supplied 23/24 fully supported frames at f62–84, missing only the required f61 pre-fade frame. There were zero candidates, with max wall/floor gap 0.000805 at f66, max sump/floor gap 0.000605 at f72 and max adjacent appearance step 0.04590. The common frames in both scenes have identical camera and render-settings registrations. The full reveal contract requires 148 cover-frame observations across six covers. The V12 run captured 30 and the v8_r2 run captured 27 across two covers. Early spots cannot supply fade continuity. Premature, abrupt and reversal logic have synthetic controls. The bounded paired replay establishes native split-rate sensitivity on the measured V12 surfaces.

V12 native sentinels at f44 and f70 reproduced original PNGs with 99th-percentile display-linear RGB distance 0 and maximum 0.008713 and 0.008621 respectively. A separate v8_r2 f96 smoke replay reproduced p99 0 and maximum 0.008621. FFmpeg independently decoded the preserved f96 center pixel to the same inverse-sRGB value as Blender within 0.000001 per channel.

For v8_r2 `cover_01`, the four preserved samples at f31, f37, f44 and f52 have dense matched gaps no larger than 0.00034, compared with 0.24642 in V12. Both native series have only about 27% intended floor support. The sparse v8_r2 series remains inconclusive. The diagnostic independently reproduced the earlier f37 gap of 0.11657 using the original sRGB patches, pixel indexing and f31/f52 endpoints. Changing only the endpoint acquisition to same-frame reduced it to 0.00450. At f44 the same change reduced 0.09653 to 0.01459. The dense same-frame f37 gap was about 0.00007. The old 0.1778 value is the floor color delta between legacy endpoints. The floor is emissive and the repaired slab has shadow visibility disabled. Evidence is in `cover01_endpoint_registration_v8r2.json` and `cover01_shadow_inventory_v8r2.log`.

A separate geometry and raster audit reused the hashed `cover_04` references for `sump_side_-1.05_7_0`. The legacy `sump_105_side` point also falls offscreen throughout f61–84 on V12 (projected y=740.95 at f70). The new, valid object patch had 113–848 geometry pixels and complete anchor/surface support on 24/24 V12 frames. It recovered a split-rate signal on f67–79, peaking at 0.25232 on f73. The v8_r2 patch had 135–975 geometry pixels and complete surface support on 23/24 frames, zero candidates and a maximum split gap of 0.00081. The V12 mask did not recover an absolute early or abrupt leak. This scope leaves the historically reported protruding curbs and seams outside the specified slabs unscored. See `sump_105_side_v12/sump_side_audit.json` and `sump_105_side_v8r2/sump_side_audit.json`.

### P0-D V12 decoded B1 results

All three fresh B1 actuals reproduce the preserved inputs within maximum display-linear RGB distance 0.00872 (p99=0). The same classification runs on preserved and replayed inputs. The 178 finding records include overlapping historic plate hypotheses and generic deviations, so the total is a report-record count.

| Frame(s) | Exact ground objects | Rendered result |
|---|---|---|
| f96, f152, f204 | `ground_0_2`, `ground_1_1`, `ground_1_3`, `ground_3_1` | Matched residual cover projection and contamination candidates |
| f152, f204 | `ground_0_1` | Matching residual projection and contamination. Insufficient visible interior for this tile at f96. |
| f96, f152, f204 | `ground_1_0`, `ground_3_0` | Clean-reference deviation found. Projector footprint attribution remains unsupported. |
| f96 | `ground_2_4` | Generic texture deviation (380 pixels). A separate packed-image hash and visibility trace corroborates the late covered plate over f94–151. The stricter rendered delayed-transition classification missed this control. |

The strict projector silhouette did not cover enough of the reported exposed halos to produce a rendered parallax candidate. Generic deviations are candidates for review and can include legitimate texture differences between plate versions. The three sampled frames remain inconclusive because targeted references lack support on some required objects. The other 108/111 required frames were unmeasured. Detailed per-object masks, component bounds and reference paths are in `texture_v12_r2/texture_report.json`.

### v8_r2 B1 comparison

At f96, f152 and f204 there were zero rendered findings on measurable v8_r2 ground and stone masks. Both native scenes supplied 9/20 ground objects at f96 and 12/20 at f152 and f204 with the minimum 32 interior pixels. Legitimate masonry supplied 53,057, 43,706 and 41,605 pixels at those frames, respectively, with zero findings in either scene. Full required coverage remains 0/111 and acquired scope is 3/111 for each scene. Each sampled result is incomplete due to missing per-object visibility or positive-reference support. The v8_r2 B1 match against preserved output was p99=0 and maximum 0.008806.

The independent preview audit fixes the r8 plate as a known reference for V12. The clean reference and v8_r2 share that r8 plate, so agreement establishes baseline fidelity and cannot expose a defect shared by both. Historic covered/open plates remain distinct positive hypotheses and their limited support is reported. The original covered plate was found on V12's `ground_2_4` through f151 and was absent from the v8_r2 timing control throughout f94–204.

### Supplemental delayed-material attribution

`qa_pixel_texture_transition.py` replays the existing hashed B1 frames, ground mask and same-frame clean/covered references against the declared ground-release deadline. It uses the frozen signed-RGB and component policy, object-only geometry support, and verified packed plate timing. It makes a material-timing attribution independently from the exact cover-shape and projector-parallax classifications.

The supplemental replay recovered V12 `ground_2_4` f96 on both the preserved and fresh B1 actual. The finding covers 380 of 502 valid pixels in half-open bounding box `[523,699,559,719)`. The material timing trace identifies the full 58-frame f94–151 interval. The rendered timing replay covers only 1/58 of those frames and stays inconclusive. v8_r2 had zero late-material detections. Its full rendered timing interval is also inconclusive.

```powershell
& .\.venv\Scripts\python.exe -B production/scripts/director/qa_pixel_texture_transition.py --capture-report <texture_report.json> --capture-report-sha256 <capture-report-sha256> --output <new-output>
```

V12 ground deviations on `ground_0_0`, `ground_0_3`, `ground_0_4` and `ground_1_4` are unconfirmed. Historic covered and baked-open hypotheses can overlap. Use the active packed image hash to corroborate attribution. The strict geometry model supplies less than 0.75 px exposed displacement on the measured footprints while the earlier forensic QA reported about 11 px for a baked texture edge. The current projector branch misses that failure mode.

| Evidence under the engineering evidence directory | SHA256 |
|---|---|
| `reveal_v12_v1/reveal_report.json` | `81998ebc694c3963d0b697443d53aca44a689e07c180da6a1bc3b0c145c5319a` |
| `reveal_v8r2_v1/reveal_report.json` | `a53aba13208b8dabcb97a15a1bc861581edc4c163a8a5fa9dac671a288fe55a1` |
| `texture_v12_r2/texture_report.json` | `a26f150afde0cf4fc3584b54f2cea61754b5e6c0f143d3783eddec2a7bc16e8e` |
| `texture_v8r2_r2/texture_report.json` | `d7e8f9794d37364bc7714a49e0aa476be05449c1e9b35667c0ae5e4414b595ac` |
| `texture_v12_r2/transition_report.json` | `70c62d7e982ca1aa2ab44f4951febeb543101bccc3712da194f0de083a73a8b1` |
| `texture_v8r2_r2/transition_report.json` | `d83b15210accb1102e8e012dd214e0636c8a3cdfba4c3e37e5d1a9951b9bf942` |

The texture contract SHA256 is `c4bd6dee021f6db5dca5bfdd93ac361785c5015c4106c27259f56491fed46504`. The native reveal contract SHA256 is `1730cc256b0a00b3a1099dc949d18ac74d15edc851a04d4f3a7a31eb59aebe8e`. An exact evaluated object name was corrected during the pre-render geometry check. Frozen numeric policies remain unchanged.

Representative outputs under the evidence directory are `reveal_v12_v1/V7_explanatory_cover_04_0073_{covered,opened}.png` and `reveal_v8r2_v1/V7_explanatory_cover_04_0073_{covered,opened}.png`. Each variant includes the corresponding `V7_explanatory_cover_04_0073_masks.npz`. The texture comparison includes `texture_v12_r2/0096_b1_{actual,clean,covered_plate}.png`, the matching v8_r2 files under `texture_v8r2_r2/` and the corresponding `0096_texture_masks.npz` files. All per-frame hashes are in the native reports.

## Runtime and resources

| Replayed work package | Render outputs | Measured elapsed |
|---|---:|---:|
| P0-C V12 | 60 references and two actual sentinels | 232.28 seconds, including 206.51 seconds acquiring/decoding reference and sentinel outputs |
| P0-C v8_r2 | 54 references and two actual sentinels | 240.47 seconds, including 208.88 seconds acquiring/decoding reference and sentinel outputs |
| P0-D V12 | 12 | 106.55 seconds, 41.07 seconds in render operations |
| P0-D v8_r2 | 12 | 105.31 seconds, 41.56 seconds in render operations |
| Shared f96 smoke replay | 1 | 4.14 seconds in the render operation |

The four native acquisition runs took 684.61 seconds as measured inside the runners. All 143 new images were diagnostic 1280×720 PNGs. Across the four primary result folders and the smoke folder, the outputs, masks and JSON occupy 200,957,223 bytes. GPU work was serialized after an initialization-only overlap between the first P0-C and aborted preliminary P0-D launches. OptiX used an RTX 5060 with 8,151 MiB reported device memory. The 420 samples in `qa_gpu_telemetry.csv` recorded whole-device peaks of 2,726 MiB, 78% utilization and 39 °C. Windows process sampling did not expose Blender CPU or working-set measurements in this execution context. Creator time and agent token totals are unavailable. Paid calls and provider spend were both zero.

## Independent regression

The independent agent reran 23 synthetic tests, with 15 core and eight texture tests passing. The accepted geometric implementation and V11 verifier match the Git blobs at `ba4aca2`. Targeted CPU replay of V11 covered 49/49 frames on all five targets, produced 19 visibility candidates and 318 material findings, and returned `KNOWN_BAD_DETECTED` with 11/11 checks. This includes the bottom-brick check near f81 and frozen audio evidence. The accepted focused V12 and v8_r2 geometric contracts both measured 61/61 with zero geometric candidates and exited 0. Native geometric subprocess wall times were 12.544, 13.208 and 12.913 seconds respectively.

An independent FFmpeg and NumPy pass rehashed 275 artifacts and replayed the saved pixel arrays and masks in 68.253 seconds. Independently computed reveal progress agreed within 0.000000314. It reproduced the native split-rate outcomes and incomplete status, the `cover_01` endpoint discrepancy, all 135 V12 residual labels, 14 contamination and 29 unclassified deviation records, and the supplemental delayed-transition result. Zero v8_r2 texture candidates were reproduced. Evidence is `independent_regression/independent_replay.json`, SHA256 `f59d55888309e634716b39beb8028564cb3f3cf074efe09b7dc99cae3516f063`.

```powershell
$v11 = 'production/generated/blender/prototypeB_clean_cutaway_v6_detail_v2_20261125.blend'
$qa = 'production/scripts/blender/qa_reveal.py'
$v11report = Join-Path $ev 'v11_geometric.json'
& $blender --background --disable-autoexec $v11 --python-exit-code 3 --python $qa -- --contract director/benchmarks/V11-QA-REGRESSION.json --output $v11report
& $blender --background --disable-autoexec $v12 --python-exit-code 3 --python $qa -- --contract director/benchmarks/V12-QA-COVERAGE.json --output (Join-Path $ev 'v12_geometric.json')
& $blender --background --disable-autoexec $v8 --python-exit-code 3 --python $qa -- --contract director/benchmarks/V12-QA-COVERAGE.json --output (Join-Path $ev 'v8r2_geometric.json')
& .\.venv\Scripts\python.exe -B production/scripts/director/verify_v11_qa_benchmark.py --scene $v11report --audio production/generated/validation/prototypeB_qa_inc2_benchmark_20261126/v11_qa_audio_periodicity.json --output (Join-Path $ev 'v11_known_bad.json')
```

Independent result JSONs and logs are under `independent_regression/` in the evidence directory.

The independent no-render Blender probe replay reproduced both legacy probe failures against both source blends. It confirmed the active f37 floor-output shader is directly emissive and the slab shadow flag disabled. See `independent_regression/probe_v12.json` and `independent_regression/probe_v8r2.json`.

## Acceptance limits

- The P0-C sample supports native split-rate regression on the measured pairs. Four cover schedules, the v8_r2 f61 pre-fade frame, roughly three quarters of the intended `cover_01` floor and out-of-envelope curbs and seams lack a complete rendered validation. Additional fully covered native controls are needed for premature, abrupt and reversal sensitivity.
- The P0-D sample supports several texture and delayed-material detections. It still lacks a registered projector-space mask for the historical baked parallax fringe, full post-reveal coverage and an independent clean holdout. The unexpected ground deviations require separate visual adjudication.
- The Blender mesh-ray visibility model is a geometric proxy. Complex transparency, render-only modifiers, some occlusion edge cases and changes shared by actual and reference inputs require additional proof. Reusable thresholds in these contracts lack a general production calibration.
