# V0.3 Pilot `DIR-03A` — Independent Quality Supervisor Review (2026-11-26)

- **Pilot / Decision:** `DIR-03A` (`DIR-D010`, canonical base `c6c672ba2e971e4920ffd4c5b5977a9641b82e3b`)
- **Role & Independence:** Independent Quality Supervisor (no edits to `.blend`, production scripts, rendered PNGs, MP4, manifests, or `qa_*.py` libraries)
- **Overall Recommendation to MAIN:** **`ADJUST`** *(Visual execution, isolation, legacy QA & budget/cap discipline **PASS** with **no rerender of `DIR-03A` needed**; hold unconditional V0.3 `GO` pending MAIN disposition on fail-closed P0-C `use_sequencer=False` template gap, `qa_scene.py` Bevel `UVMap` hash variance, and unperformed continuous 24fps human playback.)*
- **Direct Incremental Review Cost:** `$0.00` spend | `0` new Blender renders | `0` paid API calls | `0` edits to existing assets or QA detectors (`ide_tokens: null`, `creator_active_minutes: null`).

---

## 1. Scope, Exclusions & Preserved Baselines

- **Scope Verified:** Standalone `4.000s` (`96` frames @ `24fps`, `1280×720`) intentionally silent video-only MP4 (`-an`, `0` audio streams), labeled `SCHEMATIC TEST — NOT A HISTORICAL RECONSTRUCTION` (`16px` Arial `#D8D8D8` in `36px` bottom bar), `claims: []`, `nonhistorical: true`.
- **Rights & Isolation Verified in Saved `.blend`:** Read-only Blender introspection confirmed `bpy.data.images == 0`, `bpy.data.libraries == 0`, `tex_image_nodes == []` — strictly original procedural geometry/shaders with zero `A009`/`A010`, zero `A003`/`A004`, zero Codex `image_gen` plates, zero Google Flow assets, and zero V13 media.
- **Preserved Frozen V13 MP4:** SHA256 independently re-verified unchanged (`38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728`); `PB-CINEMATIC-V9` (`Approved`), `C004` (`Approved`), and `A009`/`A010` holds untouched.

---

## 2. Independent Integrity & Hash Verification

| Artifact | Verified SHA256 | Match Status |
|---|---|---|
| [DIR-03A-EXECUTION-CONTRACT.json](file:///D:/history-indian-subcontinent/director/pilots/DIR-03A/DIR-03A-EXECUTION-CONTRACT.json) | `cc51d27a974f6338f34ab2fc06ff6a44ecf4017779342789e26332084034ca3b` | Exact match |
| [pilot_dir03a_cutaway.py](file:///D:/history-indian-subcontinent/production/scripts/blender/pilot_dir03a_cutaway.py) | `caf4b4aff5f892aea864fdeed5b75df842cfe2b5865613ace6a18c7394ea7b1e` | Exact match |
| [pilot_dir03a_assemble.py](file:///D:/history-indian-subcontinent/production/scripts/video/pilot_dir03a_assemble.py) | `133c3d650ec60b5f92415cc426ad4347d69162f431672b0cd72f83ba507a3a6b` | Exact match |
| [pilot_dir03a_cutaway_v1_20261126.blend](file:///D:/history-indian-subcontinent/production/generated/blender/pilot_dir03a_cutaway_v1_20261126.blend) | `bae22faf3210065278abd527d19ab5232e51dca324f1c47b23f6f7815c710f36` | Exact match before & after all QA replays |
| `frames/0001.png` (`96/96` PNGs verified) | `0867fa79a86bf1a34dc212daba8d581b14ab23342f094df29ac7d9743573642e` | Exact match |
| `frames/0096.png` | `d2c3997830606f227fc05db38ae9981c8b923fabfacfc327264cf8b022428a3f` | Exact match |
| [DIR03A_schematic_cutaway_v1.mp4](file:///D:/history-indian-subcontinent/production/generated/validation/pilot_dir03a_20261126/DIR03A_schematic_cutaway_v1.mp4) | `34a7ea1b3686a71e040afaadf7cd381fe69cd75a9b07b16acfb2684c8989d4da` | Exact match (`646,083` bytes) |
| `dir03a_qa_reveal_run1.json` == `run2.json` == independent `dir03a_ind_qa_reveal.json` | Raw CRLF: `ab0c1d74f928bf6213ccecc6460dfb47627916c62a80cedafea856adc7471dc`<br>LF-normalized: `dda79a817bb669fb92ce3fdb48e7393ae23113410103f9becf79c0ad4595f33d` | **Bit-exact 3-way match** *(Pilot report cited the LF-normalized digest of the CRLF file; bytes are identical.)* |
| Frozen V13 MP4 (`PrototypeB_director_sequence_v13_review.mp4`) | `38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728` | Preserved untouched |

---

## 3. Independent Tool Replays, Motion & Progressive Reveal Evidence

Evidence directory: `production/generated/validation/pilot_dir03a_independent_qa_20261126/`.

1. **FFprobe & Zero-Error Decode:** `1` video stream (`h264` High `yuv420p`, `1280×720`, `24/1` fps, `96` frames, `4.000000s`, `1,288,156` bps video), `0` audio streams (intentionally silent), `0` FFmpeg decode errors (`rc=0`).
2. **Preview-vs-Full Parity (`31` overlapping frames):** `max_mae = 0.000062` (`mean_mae = 0.000051`), `max_abs_pixel_diff = 1/255` — preview accurately predicted final Cycles OptiX output.
3. **Consecutive Motion Smoothness (`95` transitions, `frames/0001..0096`):** `min_mae = 0.000116` (`f1->2`), `max_mae = 0.007573` (`f34->35`), `post_reveal_max_mae (f68..96) = 0.002493` — zero stalls, flashes, or temporal discontinuities.
4. **Unmodified `qa_reveal.py` Replay (`34.278s`, `rc=0`):** `coverage_complete = true`, `96/96` measurable across all `6` targets (`pilot_wall_north_01..03`, `pilot_floor_01..03`), `0` unresolved rays, `0` visibility candidates, `0` material findings; output bytes identical (`ab0c1d74...`) to Film Director `run1`/`run2`.
5. **Unmodified `qa_scene.py` Replay (`2.108s`, `rc=0`):** `96` frames, `static_changes = 0`, `surface_contact_candidates = 0`. Diff vs `dir03a_qa_scene_run1.json` shows `96` diffs confined solely to `pilot_cover_01` Bevel `UVMap` hashes per evaluation run (unused by procedural `TexCoord.Object` shaders); transforms, topology, materials, and `V5_visibility` F-curves match identically.
6. **Independent Camera-Projected Wall-vs-Floor Rendered Reveal Curves (`frames/0001..0096`):**
   - `pilot_cover_01` (`f15..35`): `f16` wall `0.0391` / floor `0.0385`, mid wall `0.4154` / floor `0.4130`, **`max |wall - floor| = 0.0039`**, `0` reversals.
   - `pilot_cover_02` (`f31..51`): `f32` wall `0.0389` / floor `0.0399`, mid wall `0.4147` / floor `0.4201`, **`max |wall - floor| = 0.0121`**, `0` reversals.
   - `pilot_cover_03` (`f47..67`): `f48` wall `0.0485` / floor `0.0743`, mid wall `0.4319` / floor `0.4743`, **`max |wall - floor| = 0.0796`** (`< 0.10` P0-C tolerance; slightly higher due to oblique sun shadow angle across bay 03 floor), `0` reversals.
   - Visual inspection of [dir03a_independent_reveal_strip.png](file:///D:/history-indian-subcontinent/production/generated/validation/pilot_dir03a_independent_qa_20261126/dir03a_independent_reveal_strip.png) (`f15,20,25,30,35,41,51,57,67`) confirms uniform single-surface fades, zero early brick pop-through, zero backface ghosting, and zero ground/cover remnants post-reveal.
7. **P0-C (`qa_pixel_reveal.py`) Fail-Closed Reproduction (`2.008s`) & P0-D (`N/A`):**
   - Reproduced `ValueError` at `qa_pixel_blender.py:176` (`use_sequencer=True`, `sequence_editor is not None`, `strip_count=0` from `read_factory_settings(use_empty=True)` in Blender 5.2). Also observed that omitting `--python-exit-code 2` leaves Blender's OS exit code as `0` even when Python raises an uncaught exception.
   - **P0-C status:** `NOT_ESTABLISHED` (fail-closed correctly). **P0-D status:** `N/A` (procedural shaders only).

---

## 4. Contract Reproducibility Assessment, Minor Observations & Limitations

- **One-Shot Contract Reproducibility:** **Partially Proven (`ADJUST`, strong core):** Deterministic scene generation, `$0` cost discipline (`1/3` attempt), `354.97s` runtime (`< 15 min` cap), `31`-frame cheap preview parity, silent FFmpeg encode, and bit-exact `qa_reveal.py` determinism are all proven and repeatable without guesswork. Three small V0.3 template gaps prevented an unconditional `GO`:
  1. **P0-C scene-flag gap:** Procedural `.blend` builders starting from `read_factory_settings(use_empty=True)` must explicitly set `scene.render.use_sequencer = False` so `qa_pixel_reveal.py` can execute end-to-end.
  2. **`qa_scene` repeatability gap:** `pilot_cover_01` Bevel `UVMap` digest varies per Blender depsgraph evaluation, breaking raw-file SHA256 repeatability for `qa_scene.py`.
  3. **Hash-mode & CLI-flag hygiene:** Always log raw-byte SHA256 (note CRLF vs LF if normalizing) and pass `--python-exit-code 2` on `qa_pixel_reveal.py` / `qa_pixel_texture.py`.
- **Minor Non-Blocking Visual Notes:** (a) `2 cm` inter-bay channel seams show thin ground hairlines; (b) `f1..f50` top-left corner shows a sliver of warm world horizon beyond the `9m × 7m` ground slab; (c) FFmpeg `fade=t=out:st=3.75:d=0.25` after `drawtext` dims the bottom disclosure bar during the final `0.25s` ([dir03a_native_3.958.png](file:///D:/history-indian-subcontinent/production/generated/validation/pilot_dir03a_20261126/dir03a_native_3.958.png)).
- **Explicit Limitations:** `continuous_24fps_human_playback: false` (stills/strip + per-frame numpy/Blender projection audit only; no human 24fps MP4 playback performed); `P0-C: NOT_ESTABLISHED`; `P0-D: N/A`; intentionally silent audio; `ide_tokens: null`; `creator_active_minutes: null`.
