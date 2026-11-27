# V0.3 Pilot `DIR-03A-HARDEN` — Independent Quality Supervisor Bounded Delta Review (2026-11-26)

- **Scope & Assignment:** Limited bounded delta verification of `DIR-03A-HARDEN` (`e9d13317bc50d36be38461973b214e469514b17b`, base `61e317f`) per `director/STATE.md` (`## MAIN — DIR-03A disposition and bounded hardening (2026-11-26)`). No repeat full audit, `$0.00` incremental spend, `0` new Blender renders, `0` paid API calls, `0` QA-library edits (`ide_tokens: null`, `creator_active_minutes: null`).
- **Disposition to MAIN:** **`PASS` on bounded `DIR-03A-HARDEN` delta — Ready for MAIN Scoped V0.3 Workflow Acceptance (`GO` for procedural template repeatability & bounded pilot contract discipline; continuous 24fps human playback & cinematic acceptance remain unperformed / `false`).**

---

## 1. Raw-Byte SHA256, Equivalence & Preserved Baselines

| Artifact | Verified Raw-Byte SHA256 | LF-Normalized SHA256 / Verification |
|---|---|---|
| [pilot_dir03a_harden_v1.py](file:///D:/history-indian-subcontinent/production/scripts/blender/pilot_dir03a_harden_v1.py) | `5f0924d7d355181ef3541e698afb06247bc001de40f14e929569138032471f52` | Matches report |
| [DIR-03A-PIXEL-REVEAL-HARDENED-CONTRACT.json](file:///D:/history-indian-subcontinent/director/pilots/DIR-03A/DIR-03A-PIXEL-REVEAL-HARDENED-CONTRACT.json) | `bb45a525dbf41c991e2cab7de9c37ade7fa6a5db43c4472e3b3a6e631b83f620` | Matches report & `reveal_report.json` |
| Derived hardened `.blend` ([pilot_dir03a_cutaway_v1_hardened_20261126.blend](file:///D:/history-indian-subcontinent/production/generated/blender/pilot_dir03a_cutaway_v1_hardened_20261126.blend)) | `fa5322dd3e4848bd9e6b46359849f5fa6b70d47f3c7a4f83953e450c15c4720e` | Identical before & after independent QA replays; `use_sequencer=False`, `0` VSE strips, `cover_uv_layers={}`, `0` images/libraries/`TEX_IMAGE`/`UVMAP` |
| Independent `qa_scene.py` (`1.969s`, `rc=0`) == Film Director `run1` == `run2` | **`565fb1ac7c866d3d142fd2b5d6f5aa39a4250e75422c606bab9102fdbcd3e3d9`** | **3-way raw-byte bit-exact** (LF: `4ac8bc96e13a4edf6186c8e2212de86dc1ff68c26b99cdb631f78edbac636740`); `96` frames, `0` static/contacts |
| Independent `qa_reveal.py` (`33.770s`, `rc=0`) == Film Director `run1` == `run2` | **`368d8939a86146f5c09ab6eeb1dd1909fe57e31cedc7b048672e69f32af9bffd`** | **3-way raw-byte bit-exact** (LF: `5ac6378dd2285a526bf0951dedebc6b68f41374e6eadbf7e76a9326a39b87ca7`); `96/96` × 6, `0` unres/cands/mat |
| `f25` native replay PNG (`pilot_cover_01_0025_native_replay.png`) | `c537b747fcd618262fbb91ebc9ef6e5c1d75c825b327593e4e6853bed97f5959` | Parity vs `frames/0025.png`: `p99 = 0.0`, `max = 0.008119 <= 0.01` |
| Frozen `DIR-03A` source `.blend` & MP4 (untouched) | `bae22faf...` / `34a7ea1b...` | Unchanged |
| Frozen `V13` MP4 (untouched) | `38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728` | Unchanged |

---

## 2. Independent Verification of P0-C Actual Disposition & Brief Delta

- **Brief Template Hygiene (`V03-PRODUCTION-EXECUTION-BRIEF.md`):** Verified commit `e9d1331` adds `use_sequencer = False`, unused `UVMap` removal on `TexCoord.Object` `Bevel` meshes, raw-byte SHA256 logging, and `--python-exit-code 2` cleanly without modifying QA libraries or thresholds.
- **P0-C Stage A (`qa_p0c_c1/reveal_report.json` & `pilot_cover_01_measurements.json`):**
  - `covers` present: `["pilot_cover_01"]` only; internal runtime `166.138s` (`168.117s` wall `<= 480s` cap); Stage B (`cover_02`/`cover_03`) intentionally omitted to avoid breaching the `480s` additional-render cap (`~496s` projected).
  - `wall` (`pilot_wall_north_01`, `f14..35`): `coverage_complete: true`, `22/22` `MEASURED`, `support_fraction = 1.0`, `progress = 0.0` (`f14`) → `0.4689` (`f24`) → `1.0` (`f35`), `findings: []`, `NO_CANDIDATES_IN_SAMPLES`.
  - `floor` (`pilot_floor_01`, `f14..35`): `22/22` `PARTIAL_SURFACE_SUPPORT` (`visible_pixels = 29,885–33,005`, `support_fraction = 0.3939–0.4005 < 0.50` threshold under default `target_interior` due to foreground `pilot_wall_south_01` physical occlusion — not a QA detector defect; no QA Head escalation needed), `findings: []`, empirically tracks `wall` (`0.0` → `0.4591` @ `f24` → `1.0`, `max |wall - floor| = 0.0101`).
  - **Honest Actual P0-C Status:** **`PARTIAL_COVERAGE_INCONCLUSIVE`** (`candidate_status: NO_CANDIDATES_IN_SAMPLES`).

---

## 3. Preserved Boundaries & Limitations

- Continuous 24fps human MP4 playback (`motion: false`), viewer comprehension (`UNKNOWN`), and audio/cinematic acceptance remain **unperformed and excluded** from this technical workflow acceptance.
- Frozen `DIR-03A` MP4 (`34a7ea1b...`), frozen `.blend` (`bae22faf...`), frozen V13 (`38aa0dc8...`), `PB-CINEMATIC-V9` (`Approved`), `C004` (`Approved`), and `A009`/`A010` holds remain untouched. No V0.4 execution authorized.
