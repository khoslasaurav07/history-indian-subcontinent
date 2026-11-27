# V0.3 Pilot `DIR-03A` — Procedural Schematic Cutaway Execution Report (2026-11-26)

- **Pilot ID / Decision:** `DIR-03A` (`DIR-D010`, canonical `main` @ `f45023c34b46f58415613041360cdc58d298ab57`)
- **Role & Status:** Film Director execution complete — handed off to **Independent Quality Supervisor** and **MAIN** for V0.3 acceptance review. V0.3 acceptance is **not** self-certified.
- **Scope:** Standalone **4.000-second (`96` frames @ `24fps`, `1280×720`)** original procedural covered-channel schematic cutaway (`$0.00` incremental spend, `0` AI generations, `0` paid calls, `0` external textures/assets, `0` historical claims, `0` V13/A009/A010 touches).

---

## 1. Execution Contract, Scripts & Preserved Hashes

- **Execution Contract (authored pre-run):** [DIR-03A-EXECUTION-CONTRACT.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-03A/DIR-03A-EXECUTION-CONTRACT.json) (`cc51d27a974f6338f34ab2fc06ff6a44ecf4017779342789e26332084034ca3b`)
- **QA Contracts:** [DIR-03A-QA-SCENE-CONTRACT.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-03A/DIR-03A-QA-SCENE-CONTRACT.json), [DIR-03A-QA-REVEAL-CONTRACT.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-03A/DIR-03A-QA-REVEAL-CONTRACT.json), [DIR-03A-PIXEL-REVEAL-CONTRACT.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-03A/DIR-03A-PIXEL-REVEAL-CONTRACT.json)

| Artifact | Path | Verified SHA256 / Telemetry |
|---|---|---|
| Blender Builder & Renderer | [pilot_dir03a_cutaway.py](file:///d:/history-indian-subcontinent/production/scripts/blender/pilot_dir03a_cutaway.py) | `caf4b4aff5f892aea864fdeed5b75df842cfe2b5865613ace6a18c7394ea7b1e` |
| FFmpeg Assembler & Validator | [pilot_dir03a_assemble.py](file:///d:/history-indian-subcontinent/production/scripts/video/pilot_dir03a_assemble.py) | `133c3d650ec60b5f92415cc426ad4347d69162f431672b0cd72f83ba507a3a6b` |
| Procedural `.blend` | [pilot_dir03a_cutaway_v1_20261126.blend](file:///d:/history-indian-subcontinent/production/generated/blender/pilot_dir03a_cutaway_v1_20261126.blend) | `bae22faf3210065278abd527d19ab5232e51dca324f1c47b23f6f7815c710f36` (unchanged after render) |
| Final 96 Frames (`0001–0096`) | [frames/](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir03a_20261126/frames/) | `0001.png`: `0867fa79a86bf1a34dc212daba8d581b14ab23342f094df29ac7d9743573642e`<br>`0096.png`: `d2c3997830606f227fc05db38ae9981c8b923fabfacfc327264cf8b022428a3f` |
| Encoded Pilot MP4 | [DIR03A_schematic_cutaway_v1.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir03a_20261126/DIR03A_schematic_cutaway_v1.mp4) | `34a7ea1b3686a71e040afaadf7cd381fe69cd75a9b07b16acfb2684c8989d4da` (`646,083` bytes, `4.000000s`, `96` frames @ `24/1` fps, `1280×720`, `1` video stream / `0` audio streams) |
| Manifest & Metrics | [manifest.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir03a_20261126/manifest.json) | [preview_metrics.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir03a_20261126/preview_metrics.json) / [render_metrics.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir03a_20261126/render_metrics.json) |
| Preserved Frozen V13 MP4 | [PrototypeB_director_sequence_v13_review.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/PrototypeB_director_sequence_v13_review.mp4) | `38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728` (untouched) |

---

## 2. Exact Commands Run & Verification Results

1. **Build `.blend` (`--save-only`):**
   - `& 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe' --background --factory-startup --disable-autoexec --python-exit-code 2 -P production/scripts/blender/pilot_dir03a_cutaway.py -- --save-only` -> exit `0` (`NVIDIA GeForce RTX 5060` OptiX).
2. **Legacy Deterministic QA Preflight & Repeatability Check (unmodified `qa_scene.py` & `qa_reveal.py`):**
   - `qa_scene.py --inventory` -> exit `0`.
   - `qa_scene.py --contract director/pilots/DIR-03A/DIR-03A-QA-SCENE-CONTRACT.json` (`run1` & `run2`) -> both exit `0`: `96` frames sampled, `static_changes: []`, `surface_contact_candidates: []`; geometry, topology, face materials, world transforms, and `V5_visibility` F-curves match identically (`pilot_cover_01` Bevel `UVMap` hash varies per evaluation run; procedural `TexCoord.Object` shaders do not read UV).
   - `qa_reveal.py --contract director/pilots/DIR-03A/DIR-03A-QA-REVEAL-CONTRACT.json` (`run1` & `run2`) -> both exit `0`, **bit-exact identical outputs** (`SHA256: dda79a817bb669fb92ce3fdb48e7393ae23113410103f9becf79c0ad4595f33d`): `coverage_complete: true`, `96/96` measurable on all 6 targets (`pilot_wall_north_01..03`, `pilot_floor_01..03`), `0` unresolved, `0` visibility candidates, `0` material findings.
3. **Cheap Consecutive Preview (`31` frames: `f1, f14..40, f51, f67, f96`, Attempt `1/3`):**
   - `& $bl --background --factory-startup --disable-autoexec --python-exit-code 2 -P production/scripts/blender/pilot_dir03a_cutaway.py -- --preview` -> exit `0` in **`85.18s`** (`2.747s`/frame). Inspected `0001, 0014, 0020, 0025, 0030, 0035, 0051, 0067, 0096` visually: uniform single-surface fade across both wall & floor, zero ground artifacts, clean framing margin.
4. **Final 96-Frame Render (`0001..0096`) & Intentionally Silent Encode:**
   - `--full` -> exit `0` in **`269.79s`** (`2.810s`/frame). Total render wall time = **`354.97s` (`5.92 min` < `15 min` cap)**.
   - `.venv\Scripts\python.exe -B production/scripts/video/pilot_dir03a_assemble.py` -> exit `0` (`encode: 1.041s`, `probe: 0.508s`, `decode: 0.092s` with `0` errors, `96` frames @ `24/1` fps, `4.000000s`, `1` video stream / `0` audio streams intentionally silent). Inspected `dir03a_native_0.042..3.958.png`, `keyframes.png`, and `all_frames.png`: label `SCHEMATIC TEST — NOT A HISTORICAL RECONSTRUCTION` (`16px` Arial `#D8D8D8`) sits cleanly inside `36px` bottom bar clear of channel geometry.
5. **Pilot-Specific Pixel Checks (Documented Fail-Closed Status & Limitations):**
   - **P0-C (`qa_pixel_reveal.py`):** **NOT_ESTABLISHED / BLOCKED_BY_SCENE_FLAG (`exit 1`, `ValueError` at `qa_pixel_blender.py:176`)** — Blender 5.2 `read_factory_settings(use_empty=True)` leaves `render.use_sequencer = True` with an initialized empty `SequenceEditor` struct (zero strips), which trips `qa_pixel_blender.py`'s VSE registration guard (`render.use_sequencer and scene.sequence_editor is not None`). Preserved both the frozen `.blend` and unmodified QA detector cleanly (no second render, no detector edit). Actionable template improvement captured for V0.3: explicitly set `scene.render.use_sequencer = False` in procedural `.blend` builders.
   - **P0-D (`qa_pixel_texture.py`):** **N/A** (procedural shaders only; zero projected AI ground/cover plates).

---

## 3. Costs, Rework & Handoff

- **Telemetry:** `0` preview retries (`attempt 1/3`), `0` rework; render wall time **`354.97s`** (`85.18s` preview + `269.79s` full); encode/probe/decode/stills **`2.918s`**; cash spend **`$0.00`**; AI generations **`0`**; paid API calls **`0`**; `ide_tokens: null`; `creator_active_minutes: null`.
- **Handoff:** Returned to **Independent Quality Supervisor** (and **MAIN**) to review scope, hashes/manifest, actual outputs, legacy QA + P0-C/P0-D status, repeatability, and one-shot contract reproducibility (`GO` / `ADJUST` / `STOP`).
