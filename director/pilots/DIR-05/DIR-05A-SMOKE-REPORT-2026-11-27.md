# V0.5.1 `DIR-05A-SMOKE` — Read-Only Critique Triage Smoke Report (2026-11-27)

- **Task / Decision:** `DIR-05A-SMOKE` (`DIR-D015`, canonical `main` @ `4d77412c5ab92945f5037b59ee0fc5b2d073b21d`)
- **Role & Routing (`DIR-D013`):** Film Director (non-content triage report → **MAIN**). No self-certified candidate; no full V0.5 claim.
- **Target Baseline (Untouched):** [DIR04A_multishot_schematic_v2.mp4](file:///d:/history-indian-subcontinent/production/generated/validation/pilot_dir04a_20261127/assembly_v2/DIR04A_multishot_schematic_v2.mp4) (`328196f8612478fb7f7521bf15ad4feda268fb0b29413f3a69fc6518b40e2d68`, `240` frames, `10.000000s` @ `24fps`, Path A silent).
- **Evidence Reused (No Repeated QA):** [DIR-04A-INDEPENDENT-QA-REVIEW-2026-11-27.md](file:///d:/history-indian-subcontinent/director/pilots/DIR-04A/DIR-04A-INDEPENDENT-QA-REVIEW-2026-11-27.md) (`aa7766a`), [DIR-04A-EDL-PLAN-v4.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-04A/DIR-04A-EDL-PLAN-v4.json), and verified `DIR-04A` outputs (`assembly_v2/manifest.json`, `continuity_diagnostics.json`).
- **Scope, Cost & Limits:** Read-only (`<= 15 min` timebox, `$0.00` spend, `0` renders, `0` encodes, `0` paid calls, `0` frozen-file edits). `continuous_24fps_human_playback: false` (`UNKNOWN`), `audio_validated: false` (Path A silent), `ide_tokens: null`, `creator_active_minutes: null`.

---

## 1. Known-Control Classification (`KC-01..04` — Not Blind Discoveries)

All four items below were pre-identified in `DIR-04A-INDEPENDENT-QA-REVIEW-2026-11-27.md` (`aa7766a`) and `STATE.md` (`21e0f73`); they are treated strictly as **known controls**, not blind discoveries.

| Control ID | Documented Observation | Severity | Reproducibility / Viewer Impact | Disposition & Rationale |
|---|---|---|---|---|
| `KC-01` | [DIR-04A-EDL-PLAN-v4.json](file:///d:/history-indian-subcontinent/director/pilots/DIR-04A/DIR-04A-EDL-PLAN-v4.json) `shots[1]["source_frames_manifest"]` points to `pilot_dir04a_20261127/source_frames_sha256_manifest.json` (`EXISTS: False`) instead of `assembly_v2/source_frames_sha256_manifest.json` (`EXISTS: True`). | **Minor** *(Metadata / Pointer)* | **Viewer:** None. **Reproducibility:** Low (actual manifest exists in `assembly_v2/manifest.json`, `96/96` PNGs verified). | **STOP** on `DIR-04A` rework. Lesson `L010` already records pre-freeze pointer checking; patching `EDL v4` on a frozen 10s schematic adds churn without testing filmmaking craft. Enforce pointer-existence assertions in `DIR-05C` pre-handoff checks. |
| `KC-02` | `fade=t=out:st=9.75:d=0.25` leaves final frame `f240` (`t=9.9583s`) at active luma `0.0813` (`~1/6` of `f234`, standard `t=(N-1)/fps` FFmpeg fade). | **Minor** *(Cosmetic)* | **Viewer:** Negligible on a silent schematic tail (dark dim-out with steady `#D8D8D8` disclosure). **Reproducibility:** Deterministic. | **STOP** on `DIR-04A` rework. Re-encoding `DIR-04A` just to hit `0.0` at `f240` yields zero narrative/editorial learning. Adopt `nb_frames`-exact fade (`d=0.2083` or `n=239` black tail frame) in `DIR-05C`. |
| `KC-03` | `S02` inherits top-corner world-horizon misses (`f1`/`f48` `tl`/`tr`, `f96` `tl`) from frozen `DIR-03A` native frames (`0001..0096.png`). | **Minor** *(Cosmetic / Inherited)* | **Viewer:** Minimal sliver in top corners of `S02`. **Reproducibility:** Fixing requires rerendering `DIR-03A` (violates reuse-first & non-render rule). | **STOP** on `DIR-04A` rework. `S01` and `S03_v3` already prove the `4/4` opaque active-corner raycast check eliminates horizon slivers at scene-build time (`DIR-04A`). |
| `KC-04` | `node` is absent from local `PATH` (canonical `validate_plan.mjs` / `score_review.mjs` require Node 18+). | **Tooling / Env Friction** | **Viewer:** None. **Reproducibility:** Mitigated via `.venv` Python structural & rubric parity checks without editing canonical `.mjs` scripts. | **STOP / Carry Forward.** Documented environment constraint; keep Python parity checks until Node is intentionally added. |

---

## 2. Reasoned `STOP` Recommendation & Conditional Fallback

- **Smoke Verdict:** **`STOP` on `DIR-04A` corrective execution.**
  - **Why `STOP` is the right directorial judgment:** `DIR-04A` is a 10-second, nonhistorical, silent procedural geometry edit whose technical workflow is already `PASS` / `GO` under `DIR-D014`. Spending another cycle fixing a JSON path string (`KC-01`) or shaving `0.04s` off a fade-out ramp (`KC-02`) produces **zero filmmaking intelligence** (zero narrative, voice, sound, or audience comprehension gain) and risks mistaking clerical polishing for V0.5 critique capability.
  - **Scope Caveat:** This smoke report demonstrates bounded triage and disciplined **`STOP`** judgment on `DIR-04A` only; it does **not** establish V0.5 capability validation (which requires `DIR-05B-CRITIQUE` and `DIR-05C` historical AV testing under `DIR-D015`).
- **Conditional Fallback (Only If `MAIN` Explicitly Overrides `STOP`):**
  - *Option F1 (Metadata-only, `0` encodes, `$0.00`, `<= 5 min`):* Write `DIR-04A-EDL-PLAN-v5.json` fixing `shots[1]["source_frames_manifest"]` → `assembly_v2/source_frames_sha256_manifest.json`; verify `Path(ptr).is_file() == True` and unchanged `328196f8...` MP4 SHA256.
  - *Option F2 (Versioned Re-encode, `1` encode, `0` Blender renders, `$0.00`, `<= 10 min`):* Assemble `DIR04A_multishot_schematic_v3.mp4` (`fade=t=out:st=9.7083:d=0.25`) and verify `f240` active luma `<= 0.01` vs `0.0813`.
  - **Recommendation:** Do **not** authorize `F1`/`F2`; accept `STOP` and focus effort on `DIR-05B-CRITIQUE` and `DIR-05C-TESTBED-PLAN`.
