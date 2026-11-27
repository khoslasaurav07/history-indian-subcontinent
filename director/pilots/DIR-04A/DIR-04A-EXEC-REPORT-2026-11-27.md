# V0.4 Pilot `DIR-04A-EXEC` — Bounded Multi-Shot Editing Execution Report (2026-11-27)

- **Task / Decision:** `DIR-04A-EXEC` (`DIR-D012` authorized Path A silent edit; `DIR-D013` reporting/clearance hierarchy; canonical `main` @ `6d5e7bb1d53e3cb67c2b12d3a8978dbf17eb06b4`)
- **Role & Routing (`DIR-D013`, No Self-Certification):** Film Director execution complete — **candidate media & evidence routed first to Independent QA Supervisor**, who independently inspects and returns evidence/verdict to **QA Head (`DIR-04A-QA`)** for formal clearance to **MAIN** (NOT routed directly to `MAIN`).
- **Scope & Spend:** Standalone **`10.000s` (`240` frames @ `24fps`, `1280×720`)** nonhistorical 3-shot procedural schematic edit (`$0.00` incremental provider spend, `0` paid API calls, `0` AI generations, `0` QA-library edits, `144` new final frames rendered + `96` original frozen `DIR-03A` native PNGs reused, `ide_tokens: null`, `creator_active_minutes: null`).

---

## 1. Pre-Execution Contract Correction, Provenance Distinction & Preserved Baselines

- **Corrected EDL Contract:** [DIR-04A-EDL-PLAN-v4.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-04A/DIR-04A-EDL-PLAN-v4.json) (`16715ec760272e44996e8e61e0809920617ba6f13860ccc3862801d963c9050a`, `supersedes` preserved [DIR-04A-EDL-PLAN-v1.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-04A/DIR-04A-EDL-PLAN-v1.json); local pre-render camera drafts `v2`/`v3` used `0` GPU renders).
- **Python Structural Check (`node` absent on local `PATH`; `validate_plan.mjs` requires non-empty `claims[]`):** [edl_v4_structural_check.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/edl_v4_structural_check.json) (`PASS_NONHISTORICAL_PYTHON_CHECK`, `0` edits to `validate_plan.mjs`, `claims: []`, `nonhistorical: true`).
- **Original vs Hardened Source Provenance & P0-C Non-Transfer:**
  - `S02` (`96` reused PNGs `0001..0096.png`, all `96/96` SHA256-verified before and after assembly in [source_frames_sha256_manifest.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/source_frames_sha256_manifest.json)) originated from **original frozen `DIR-03A` `.blend`** (`pilot_dir03a_cutaway_v1_20261126.blend`, `bae22faf3210065278abd527d19ab5232e51dca324f1c47b23f6f7815c710f36`), which also produced frozen `DIR-03A` MP4 (`34a7ea1b...`).
  - `S01` and `S03_v3` were derived read-only from **hardened derivative `DIR-03A-HARDEN` `.blend`** (`pilot_dir03a_cutaway_v1_hardened_20261126.blend`, `fa5322dd3e4848bd9e6b46359849f5fa6b70d47f3c7a4f83953e450c15c4720e`), which holds `L008`/`L009` fixes (`use_sequencer=False`, unused `UVMap` removed on `pilot_cover_01..03`) and derivative QA (`565fb1ac...`, `368d8939...`, `f25` parity `p99=0.0, max=0.008119`).
  - **P0-C Certification Non-Transfer:** `DIR-03A-HARDEN` P0-C remains **`PARTIAL_COVERAGE_INCONCLUSIVE`** and is **not** transferred to `DIR-04A`. P0-D is `N/A` (100% procedural shaders, zero projected AI plates).

| Artifact | Path | Verified Raw-Byte SHA256 |
|---|---|---|
| EDL Contract v4 | [DIR-04A-EDL-PLAN-v4.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-04A/DIR-04A-EDL-PLAN-v4.json) | `16715ec760272e44996e8e61e0809920617ba6f13860ccc3862801d963c9050a` |
| `S01` / `S03` `qa_scene` Contracts | [S01](file:///d:/history-indian-subcontinent/director/pilots/DIR-04A/DIR-04A-S01-QA-SCENE-CONTRACT.json) \| [S03](file:///d:/history-indian-subcontinent/director/pilots/DIR-04A/DIR-04A-S03-QA-SCENE-CONTRACT.json) | `6c057990448b204e579071deda67e51e7f70fa2830fd2188be6cc79e1d20fec5` (both) |
| Blender Builder/Renderer v3 | [pilot_dir04a_shots_v3.py](file:///d:/history-indian-subcontinent/production/scripts/blender/pilot_dir04a_shots_v3.py) | `8aa5a822c2e436fe485c005febe6f0406eedb51c2f972b157e8fd2c8c29ce6db` |
| FFmpeg Assembler v2 | [pilot_dir04a_assemble_v2.py](file:///d:/history-indian-subcontinent/production/scripts/video/pilot_dir04a_assemble_v2.py) | `a2f83e6ba8fee44935358eb070c9242afaf53d1ee9ed297e64d0bab3b3cfc71c` |
| `S01` Establishing `.blend` (unchanged post-render) | [pilot_dir04a_s01_establishing_v1_20261127.blend](file:///d:/history-indian-subcontinent/production/generated/blender/pilot_dir04a_s01_establishing_v1_20261127.blend) | `93751450b77739e5683a410ceaf9429a1a66cae3ef44c1992368d7be42a8b35a` |
| `S03_v3` Detail `.blend` (unchanged post-render) | [pilot_dir04a_s03_detail_v3_20261127.blend](file:///d:/history-indian-subcontinent/production/generated/blender/pilot_dir04a_s03_detail_v3_20261127.blend) | `815a301fe271a40412e134e58d547c1a71e947f9aeb58530ad6e46315183b6f8` |
| `S01` Boundary PNGs (`0001` / `0072`) | `s01_frames/0001.png` \| `0072.png` | `24b33ae8...` \| `84f69257...` |
| `S03` Boundary PNGs (`0001` / `0072`) | `s03_frames/0001.png` \| `0072.png` | `c405c606...` \| `457aa566...` |
| **Candidate Multi-Shot MP4 (Pass 2/2)** | [DIR04A_multishot_schematic_v2.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/DIR04A_multishot_schematic_v2.mp4) | `328196f8612478fb7f7521bf15ad4feda268fb0b29413f3a69fc6518b40e2d68` (`1,538,443` bytes, `240` frames @ `24/1` fps, `10.000000s`, `0` audio streams) |
| EN / HI Timing SRT Specs | [en_timing.srt](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/en_timing.srt) \| [hi_timing.srt](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/hi_timing.srt) | `6fe96222...` \| `891271cf...` |
| Source Manifest, Diagnostics, Manifest | [source_frames_sha256_manifest.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/source_frames_sha256_manifest.json) \| [continuity_diagnostics.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/continuity_diagnostics.json) \| [manifest.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/manifest.json) | `eed45c8f...` \| `8c5718a0...` \| `18d69c86...` |
| Frozen Baselines (verified untouched) | `V13` MP4 \| `DIR-03A` `.blend` \| `DIR-03A` MP4 \| `HARDEN` `.blend` | `38aa0dc8...` \| `bae22faf...` \| `34a7ea1b...` \| `fa5322dd...` |

---

## 2. Camera Projection, 2-Run Preflight Repeatability & Bounded Render Telemetry

1. **Projected Landmarks & Screen Direction ([camera_continuity_projection_v3.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/camera_continuity_projection_v3.json)):**
   - `S01` (`f1/f72`): `Bay 01..03` `screen_x` = `(0.2406, 0.5000, 0.7753)` → `(0.2063, 0.5000, 0.8027)` (`4/4` active-picture corners hit ground mesh; `cover_01..03 vis = 1.0`).
   - `S02` (`f1/f96`, frozen `DIR-03A`): `Bay 01..03` `screen_x` = `(0.2097, 0.5000, 0.7231)` → `(0.1428, 0.5000, 0.7769)` (`vis = 1.0 → 0.0`).
   - `S03_v3` (`f1/f72`): `Bay 01..03` `screen_x` = `(0.1247, 0.4403, 0.8866)` → `(0.0559, 0.4299, 0.9488)` (`4/4` active corners hit opaque ground/wall mesh when stepping past transparent covers; `cover_01..03 vis = 0.0`).
   - **Cut Azimuth Separation:** Cut 1 (`S01 f72 -> S02 f1`) = **`35.08° > 30°`**; Cut 2 (`S02 f96 -> S03 f1`) = **`56.788° > 30°`**.
2. **Unmodified `qa_scene.py` (`--python-exit-code 2`) 2-Run Raw-Byte Repeatability:**
   - `S01` (`run1 == run2`): **`370ea936c28d19481ea25fe64669f36b6582085a0d6300ae2147b9ed41fe94d1`** (`count: 72`, `static_changes: []`, `surface_contact_candidates: []`).
   - `S03_v3` (`run1 == run2`): **`20d966b6e85cd18883ecf123ff966180503bcdb8a3a1f25bcc5133a6c71084e0`** (`count: 72`, `static_changes: []`, `surface_contact_candidates: []`).
   - `S02` preserves `DIR-03A-HARDEN` `qa_scene.py` (`565fb1ac...`) & `qa_reveal.py` (`368d8939...`) on `fa5322dd...`; `qa_reveal.py` and P0-C are `N/A` on static-cover `S01`/`S03_v3`.
3. **Render Wall Time (`456.64s` / `7.61 min <= 720s` Cap) & Visual Previews:**
   - `18`-frame cheap preview (`attempt 1/3`, `--preview-both`): **`52.33s`** (`s01` `2.794s/f`, `s03` `3.019s/f`); inspected `s01_preview/0001, 0072` & `s03_preview/0001, 0072`.
   - `72`-frame `S01` (`--full-s01`): **`197.35s`**; `72`-frame `S03_v3` (`--full-s03`): **`206.96s`**. Total render wall time = **`456.64s`** (`< 720.0s` cap).

---

## 3. Assembly Pass 2/2, Cut/Continuity Diagnostics & EN/HI Cue Bounds

- **Note on Assembly Passes (`2/2 <= 2` cap):** Pass 1 (`pilot_dir04a_assemble.py`) encoded `DIR04A_multishot_schematic_v1.mp4` (`decode` 0 errors) before failing on FFmpeg 9.0.2's removed `-vsync 0` option during `keyframes_9.png` extraction. Preserved Pass 1 files untouched and executed clean Pass 2 (`pilot_dir04a_assemble_v2.py` using `-fps_mode passthrough`) into isolated `assembly_v2/`.
- **FFprobe & Decode:** `1` video stream (`h264` High `yuv420p`, `1280×720`, `24/1` fps, `240` frames, `10.000000s`, `0` audio streams), `0` FFmpeg decode errors.
- **240-Frame NumPy Continuity & EDL Parity ([continuity_diagnostics.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/continuity_diagnostics.json)):**
  - **Cut Jumps vs Smooth Motion:** Cut 1 (`f72->f73`) `MAE = 0.092301`, Cut 2 (`f168->f169`) `MAE = 0.090516` (`zero_duplicate_cut_boundary_frames: true`); intra-shot max 1-frame active MAE = `0.003666` (`S01`), `0.009200` (`S02`), `0.003631` (`S03`); `min_inner_active_luma_f7_to_f234 = 0.49262` (`zero_black_flashes_f7_to_f234: true`).
  - **1:1 EDL-to-MP4 Text-Free Active-Crop Parity (`f10, f72, f73, f168, f169, f230`):** `MAE = 0.002132–0.003452` (`< 1/255`).
  - **Disclosure Bar Stability (`y=684..720`):** Picture-only `0.25s` fade-in (`f1..6`) and fade-out (`f235..240`) applied before `drawbox`/`drawtext` keep `SCHEMATIC TEST — NOT A HISTORICAL RECONSTRUCTION` steady (`max bar MAE vs f72 = 0.000771`, visually confirmed in `cut1_boundary_f70_75.png`, `cut2_boundary_f166_171.png`, `keyframes_9.png`, `dir04a_native_f240.png`).
- **EN/HI Draft Cue Timing (Unmeasured Estimates, No Audio Produced):**
  - `S01` (`0.35–2.65s`, `2.30s` window): EN `1.75s` / HI `2.10s` (`0.20s` margin); `S02` (`3.30–6.70s`, `3.40s` window): EN `2.55s` / HI `3.05s` (`0.35s` margin); `S03` (`7.25–9.55s`, `2.30s` window): EN `1.75s` / HI `2.10s` (`0.20s` margin).

---

## 4. Explicit Limitations & Mandatory `DIR-D013` Handoff Summary

- **Explicit Limitations:** `continuous_24fps_human_playback: false`; `audio_validated: false` (Path A intentionally silent `-an`; `ebur128`, `silencedetect`, `qa_audio_periodicity.py`, real voice timing, and calibrated human listening are **deferred / NOT_VALIDATED**); `viewer_comprehension: UNKNOWN`; `ide_tokens: null`; `creator_active_minutes: null`; `node` unavailable on `PATH` (Python nonhistorical structural check used).
- **Handoff Summary (`DIR-D013`):**
  - **Task ID:** `DIR-04A-EXEC`
  - **Owner:** Film Director (execution complete; **no self-certification**)
  - **Deliverables:** [DIR-04A-EDL-PLAN-v4.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-04A/DIR-04A-EDL-PLAN-v4.json), `S01`/`S03` `qa_scene` contracts & 2-run reports, [pilot_dir04a_shots_v3.py](file:///d:/history-indian-subcontinent/production/scripts/blender/pilot_dir04a_shots_v3.py), [pilot_dir04a_assemble_v2.py](file:///d:/history-indian-subcontinent/production/scripts/video/pilot_dir04a_assemble_v2.py), `S01` (`93751450...`) & `S03_v3` (`815a301f...`) `.blend`s + `144` PNGs, [DIR04A_multishot_schematic_v2.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/DIR04A_multishot_schematic_v2.mp4) (`328196f8...`), EN/HI SRTs, [source_frames_sha256_manifest.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/source_frames_sha256_manifest.json), [continuity_diagnostics.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/continuity_diagnostics.json), [manifest.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/manifest.json), and this report.
  - **Status:** Produced candidate ready for independent inspection (**not QA-cleared**).
  - **Next Recipient:** **Independent QA Supervisor** (read-only inspection) → **QA Head (`DIR-04A-QA`)** (formal clearance/disposition) → **MAIN**.
  - **Blockers / Open Gates:** Pending Independent QA Supervisor inspection & QA Head clearance; human 24fps playback and real EN/HI audio remain deferred per `DIR-D012`.
