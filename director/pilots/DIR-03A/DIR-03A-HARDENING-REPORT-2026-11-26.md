# V0.3 Pilot `DIR-03A-HARDEN` — Bounded Correction Pass Report (2026-11-26)

- **Assignment:** `DIR-03A-HARDEN` (`main` @ `61e317f`, preserving frozen `DIR-03A` `c6c672b` / `b35eb0a`)
- **Role & Boundaries:** Film Director (`$0.00` spend, `0` new final/preview production renders, `0` paid calls, `0` edits to frozen `DIR-03A` originals, `V13`, `qa_*.py` detectors, or thresholds). Returned to **Independent Quality Supervisor** for bounded delta inspection and **MAIN** for V0.3 workflow disposition.

---

## 1. Hardened Derived Scene & Equivalence Verification

- **Hardening Script:** [pilot_dir03a_harden_v1.py](file:///d:/history-indian-subcontinent/production/scripts/blender/pilot_dir03a_harden_v1.py) (`5f0924d7d355181ef3541e698afb06247bc001de40f14e929569138032471f52`)
- **Equivalence Audit:** [equivalence_audit.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir03a_hardening_20261126/equivalence_audit.json)
- **Invocation (`--python-exit-code 2`):**
  `& 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe' --background --factory-startup --disable-autoexec --python-exit-code 2 -P production/scripts/blender/pilot_dir03a_harden_v1.py` → exit `0`
- **Two Exact Changes Applied to Isolated Derived `.blend`:**
  1. Confirmed `0` VSE strips and set `scene.render.use_sequencer = False` (`True -> False`).
  2. Confirmed `0` `TEX_IMAGE` / `UVMAP` shader nodes (`0` external images/libraries) and removed the unused `UVMap` layer from `pilot_cover_01`, `pilot_cover_02`, and `pilot_cover_03`.
- **Snapshot Equivalence Proven:** Pre/post evaluated snapshots match identically across all objects (`vertices`, `faces`, `geometry_sha256`, `topology_sha256`, `face_materials_sha256`, `matrix_world`, material nodes), `V5_visibility` F-curves, camera F-curves, lighting, and Cycles OptiX render settings.

| Artifact | Path | Verified Raw-Byte SHA256 |
|---|---|---|
| Frozen Source `.blend` (untouched) | [pilot_dir03a_cutaway_v1_20261126.blend](file:///d:/history-indian-subcontinent/production/generated/blender/pilot_dir03a_cutaway_v1_20261126.blend) | `bae22faf3210065278abd527d19ab5232e51dca324f1c47b23f6f7815c710f36` |
| Isolated Derived Hardened `.blend` | [pilot_dir03a_cutaway_v1_hardened_20261126.blend](file:///d:/history-indian-subcontinent/production/generated/blender/pilot_dir03a_cutaway_v1_hardened_20261126.blend) | `fa5322dd3e4848bd9e6b46359849f5fa6b70d47f3c7a4f83953e450c15c4720e` |
| Derivative P0-C Contract | [DIR-03A-PIXEL-REVEAL-HARDENED-CONTRACT.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-03A/DIR-03A-PIXEL-REVEAL-HARDENED-CONTRACT.json) | `bb45a525dbf41c991e2cab7de9c37ade7fa6a5db43c4472e3b3a6e631b83f620` |
| Frozen `DIR-03A` MP4 (untouched) | [DIR03A_schematic_cutaway_v1.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir03a_20261126/DIR03A_schematic_cutaway_v1.mp4) | `34a7ea1b3686a71e040afaadf7cd381fe69cd75a9b07b16acfb2684c8989d4da` |
| Frozen `V13` MP4 (untouched) | [PrototypeB_director_sequence_v13_review.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/prototypeB_director_v13_20261126/PrototypeB_director_sequence_v13_review.mp4) | `38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728` |

---

## 2. Repeat Preflight Raw-Byte SHA256 Verification (`--python-exit-code 2`)

Both unmodified canonical QA utilities executed twice against `pilot_dir03a_cutaway_v1_hardened_20261126.blend` (`--background --factory-startup --disable-autoexec --python-exit-code 2`):

| Tool & Contract | Exit Code | Raw-Byte SHA256 (`run1 == run2`) | LF-Normalized SHA256 | Verified Result |
|---|---:|---|---|---|
| `qa_scene.py` ([DIR-03A-QA-SCENE-CONTRACT.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-03A/DIR-03A-QA-SCENE-CONTRACT.json)) | `0` / `0` | **`565fb1ac7c866d3d142fd2b5d6f5aa39a4250e75422c606bab9102fdbcd3e3d9`** (`true`) | `4ac8bc96e13a4edf6186c8e2212de86dc1ff68c26b99cdb631f78edbac636740` | `count: 96`, `static_changes: []`, `surface_contact_candidates: []` (`UVMap` variance eliminated) |
| `qa_reveal.py` ([DIR-03A-QA-REVEAL-CONTRACT.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-03A/DIR-03A-QA-REVEAL-CONTRACT.json)) | `0` / `0` | **`368d8939a86146f5c09ab6eeb1dd1909fe57e31cedc7b048672e69f32af9bffd`** (`true`) | `5ac6378dd2285a526bf0951dedebc6b68f41374e6eadbf7e76a9326a39b87ca7` | `coverage_complete: true`, `96/96` × 6 targets, `0` unresolved, `0` candidates, `0` material findings |

- Updated [V03-PRODUCTION-EXECUTION-BRIEF.md](file:///d:/history-indian-subcontinent/director/V03-PRODUCTION-EXECUTION-BRIEF.md) with scene-builder hygiene (`use_sequencer=False`, omitting unused `UVMap` layers on `Bevel`-modified `TexCoord.Object` meshes), raw-byte SHA256 logging, and mandatory `--python-exit-code 2` invocation rules.

---

## 3. Bounded Matched P0-C Verification & Cap-Guarded Stop

Executed bounded Stage A of unmodified `qa_pixel_reveal.py` (`--python-exit-code 2`, `--covers pilot_cover_01 --replay-frames 25`) reusing frozen native frames `production/generated/validation/pilot_dir03a_20261126/frames` → [qa_p0c_c1/reveal_report.json](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir03a_hardening_20261126/qa_p0c_c1/reveal_report.json):

- **Pixel-Level Derivative Equivalence Verified (`f25` `--replay-frames 25`):** `pilot_cover_01_0025_native_replay.png` (`c537b747fcd618262fbb91ebc9ef6e5c1d75c825b327593e4e6853bed97f5959`) vs frozen `frames/0025.png` measured **`p99 = 0.0`**, **`max = 0.008119 <= 0.01`**, confirming pixel-exact equivalence between derived `.blend` (`fa5322dd...`) and frozen source `.blend` (`bae22faf...`).
- **Sequencer Fix Confirmed:** `Capture.__init__` (`qa_pixel_blender.py:174-176`) passed cleanly with `use_sequencer = False`.
- **`pilot_cover_01` P0-C Measurements (`f14..35`):**
  - `wall` (`pilot_wall_north_01`): **`coverage_complete: true`**, `22/22` `MEASURED` (`support_fraction = 1.0`, `anchor: VISIBLE`, `progress = 0.0` → `0.4689` @ `f24` → `1.0`), `findings: []`, `candidate_status: NO_CANDIDATES_IN_SAMPLES`.
  - `floor` (`pilot_floor_01`): `22/22` `PARTIAL_SURFACE_SUPPORT` (`visible_pixels = 29,885–31,089`, `support_fraction = 0.394–0.396 < 0.50` because front channel wall `pilot_wall_south_01` occludes ~60% of the recessed bed under default `target_interior` rather than `open_visible`), `findings: []`, empirically tracking `wall` smoothly (`0.0` → `0.4591` @ `f24` → `1.0`, **`max |wall - floor| = 0.0101`** `< 0.10`).
- **Overall P0-C Disposition (`exit 2`):** **`PARTIAL_COVERAGE_INCONCLUSIVE`** (`candidate_status: NO_CANDIDATES_IN_SAMPLES`).
  - **Honest Cap-Guarded Stop Before Stage B (`cover_02` / `cover_03`):** Stage A (`1` cover + `1` replay = `45` Cycles renders + masks) consumed **`168.117s`** (`166.138s` internal). Projecting Stage B (`2` remaining covers, `88` fresh renders at `~3.7s` = `~328s`) yields `~496s`, which exceeds the **`<= 480s` additional render cap** (cumulative would remain `< 900s`, but additional render time would breach `480s`). Per `MAIN 61e317f`, Stage B was intentionally **not** run, and `floor` under `target_interior` already reports `PARTIAL_SURFACE_SUPPORT`.

---

## 4. Telemetry, Costs & Limited-Delta Handoff

- **Runtimes & Spend:** Additional render/QA wall time **`168.117s`** P0-C Stage A (`<= 480s` cap; cumulative render `354.97s + 168.12s = 523.09s < 900s`), `0` additional production renders, cash spend **`$0.00`**, `ide_tokens: null`, `creator_active_minutes: null`.
- **Handoff:** Returned to **Independent Quality Supervisor** for bounded verification of the hardening delta, raw-byte hashes, repeat preflights, and P0-C `PARTIAL_COVERAGE_INCONCLUSIVE` disposition, and then to **MAIN** for scoped V0.3 acceptance (preserving unperformed 24fps continuous human playback boundary and `V13` / `A009` / `A010` / Notion statuses untouched).
