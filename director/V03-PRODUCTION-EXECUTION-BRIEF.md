# V0.3 Production Execution — Tool Registry & Shot-Execution Brief (Planning Only)

- **Status:** Planning brief only — **V0.3 execution NOT yet authorized** (`2026-11-26`, prepared under MAIN takeover [6156d4d](https://github.com/khoslasaurav07/history-indian-subcontinent/commit/6156d4decd2af932be27262b983e94408d53e5e0)).
- **Frozen V13 Baseline:** `PrototypeB_director_sequence_v13_review.mp4` (`38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728`, `20.500000s`, `492` frames @ `24fps`, bit-exact V12 audio copy). Technical/visual repairs `PASS`; milestone V0.2 remains **`ADJUST`** and `DIR-02F` remains open.
- **Guardrails:** `$0.00` spend, `0` new renders, `0` V14 changes, `0` branch merges (`qa/increment-2-4-pixel-validation` `074cdcc` remains unmerged pending MAIN integration review). `A009`/`A010` holds remain excluded; `PB-CINEMATIC-V9` (`Approved`) and `C004` (`Approved`) statuses preserved without inferring V13-specific AV or re-review sign-off.
- **Entry Prerequisites Before Any V0.3 Execution:**
  1. Creator & MAIN confirm exact frozen V13 24fps full playback and calibrated listening in the existing review queue, complete remaining applicable viewer/claim/rights/hold/narration/Hindi checks, and close `DIR-02F`.
  2. Creator & MAIN explicitly authorize a bounded V0.3 pilot shot and spend cap (`$0.00` default).

---

## 1. Existing Tool Capability Registry

Use only verified existing local tools/scripts. Verify exact inputs, rights, local environment, and displayed spend before invoking any execution tool.

| Tool / Script | Status on `main` | Verified Capability & Local Constraints | Mandatory Gates / Rules |
|---|---|---|---|
| **Blender `5.2.3 LTS`** (`C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`, [prototypeB_clean_cutaway_v13.py](../production/scripts/blender/prototypeB_clean_cutaway_v13.py)) | Canonical & verified | Cycles OptiX on local **Windows 11 / RTX 5060 8 GB VRAM** (`~3.2–3.5s`/frame @ `1280×720`, `24` samples, `OPENIMAGEDENOISE`, fixed seed); best for spatial cutaways, maps, and exact framing. | Preserve source `.blend` read-only; apply `v8_r2` single-surface fade (`V5_visibility * (1 - Backfacing)` linear keys) & clean ground plate rules; cheap motion preview before full render; `exist_ok=False` versioned outputs. |
| **FFmpeg / FFprobe** (`PATH`, [prototypeB_director_v13.py](../production/scripts/video/prototypeB_director_v13.py)) | Canonical & verified | Deterministic `24fps` assembly (`libx264 -crf 17 +faststart`), `-c:a copy` bit-exact audio freeze, `-v error` full decode, `ffprobe -count_frames`, `ebur128`, `silencedetect`, native stills & contact sheets. | Always pass `-n` (no overwrite); verify source SHA256 invariance before & after assembly. |
| **Python `.venv`** (`D:\history-indian-subcontinent\.venv\Scripts\python.exe`) | Canonical & verified | Houses `numpy` and `google-genai 3.6.1`; run with `-B` / `PYTHONDONTWRITEBYTECODE=1`. Stock Python `3.12` lacks `numpy`; `Pillow` is absent from `.venv`. | Do not install global/system packages or alter `requirements.txt` without authorization. |
| **Google Flow** (Creator account) | Available (gated) | Creator-preferred workflow for cinematic/motion/audio reference development and full-motion AI video when visually/historically verified (`strategy v2.5`). | **Paid/gated:** confirm selected ingredient (`L004`), displayed credit cost, rights/provenance, `A009`/`A010` exclusions, and full-clip motion/audio QA before acceptance. Zero spend without authorization. |
| **GPlates / pyGPlates** ([generate_plate_motion.py](../production/scripts/geology/generate_plate_motion.py)) | Existing script (geology shots) | Rigid plate-motion scripts for scientific geology sequences. | Re-verify runtime/environment inside repository root before scheduling a geology pilot shot. |
| **Canonical QA Suite (`Increment 2.2`)** ([qa_reveal.py](../production/scripts/blender/qa_reveal.py), [qa_scene.py](../production/scripts/blender/qa_scene.py), [qa_audio_periodicity.py](../production/scripts/director/qa_audio_periodicity.py), [qa_gemini_video.py](../production/scripts/director/qa_gemini_video.py)) | Canonical & verified | `qa_reveal.py` (`remaining-unblocked-v2`, `opaque-bvh-v1`, `required-frames-v1`), `qa_scene.py` (static invariants & contacts), FFT audio loop screening, guarded Gemini adapter (dry-run verified). | Do **not** infer live playback/listening from QA metrics; Gemini live calls require `--execute --authorization-ref "<decision>"` + explicit spend approval (`$0` / `0` calls unless authorized). |
| **Director Plan / Score CLIs** ([validate_plan.mjs](../production/scripts/director/validate_plan.mjs), [score_review.mjs](../production/scripts/director/score_review.mjs)) | Canonical (`Node 18+` required) | JSON shot-plan contract validator & 7-dimension weighted rubric scorer. | `node` is currently absent from local `PATH`; verify `node` availability or use verified Python parity without modifying rubric rules. |
| **Engineering Pixel QA (`qa/increment-2-4-pixel-validation` `074cdcc`)** | **Unmerged / engineering only** | Scoped P0-C (`148/148` V13 cover observations) and diagnostic P0-D (`overhang` vs `3D parallax`; `$0` clean holdout has `10.72–12.97%` V13 false-positive rate). | **Do not treat as canonical** until MAIN completes independent integration review and merges authorized components. |

---

## 2. Per-Shot Execution Brief Contract (Single-Ledger Rule)

Every authorized V0.3 shot must produce one JSON/markdown brief referencing canonical ledger IDs (never a parallel claim, asset, or review ledger), compatible with [AI-FILM-DIRECTOR.md](../production/templates/AI-FILM-DIRECTOR.md) and [validate_plan.mjs](../production/scripts/director/validate_plan.mjs):

1. **Identity, Scope & Holds:**
   - `shot_id`, `episode`, `source_commit`, `beat`, `start_s` / `end_s`, `evidence_class` (`evidence` | `reconstruction` | `atmosphere`), canonical `claims[]`, `assets[]`, explicit `held_assets_excluded[]` (`A009`, `A010`), and disclosure specification (`16px` Arial `#D8D8D8` @ `y=694` inside `36px` bottom letterbox bar; zero obstructive banners/scrims).
2. **Target, Method & Budget Before Execution:**
   - Separate source-grounded references vs cinematic references (`2–3` distinct cheap concepts when composition is not already approved; reuse approved targets without restarting Notion gates).
   - Chosen `method`, input paths + SHA256 hashes + rights status (`cleared` | `pending`), `authorized_new_spend_usd` (`0.00` default), `proposed_new_spend_usd`, and `attempt_count` (`<= 3` cheap attempts per method before mandatory `SWITCH METHOD`).
3. **Two-Stage QA Gate & Template Hygiene (No Self-Certification):**
   - **Scene-builder hygiene (`L008` / `DIR-03A-HARDEN`):** When initializing procedural scenes from `bpy.ops.wm.read_factory_settings(use_empty=True)`, explicitly set `scene.render.use_sequencer = False` (when `0` VSE strips exist) so `qa_pixel_blender.py` registration passes cleanly, and omit unused `UVMap` layers on `Bevel`-modified procedural meshes whose shaders use `TexCoord.Object` so evaluated `qa_scene.py` raw-byte digests remain deterministic.
   - **Pre-render & invocation hygiene:** Run a cheap consecutive-frame preview around motion/transparency/collision intervals plus `qa_scene.py` and `qa_reveal.py` preflight; always pass `--python-exit-code 2` on Blender QA invocations and record raw-byte SHA256 digests (`read_bytes()`) with any LF-normalized digests labeled separately.
   - **Post-render / post-encode:** `ffmpeg -v error` zero-error decode, `ffprobe -count_frames`, `ebur128`, `silencedetect`, `qa_audio_periodicity.py`, source SHA256 invariance verification, exact text-accurate `manifest.json` (preserving `QA-06b/c` & `r8` precision), and independent **Quality Supervisor** handoff (`ADJUST` / `STOP` / candidate `GO`).
4. **Telemetry & Provenance (No Fake Zeros):**
   - Log provider/model/prompt/input-rights/job_id (if AI), `render_seconds`, `encode_qa_seconds`, `cash_spend_usd`, `failed_attempts`, `accepted_seconds`, `rework_count`, `ide_tokens` (`null` if unavailable), `creator_active_minutes` (`null` if unavailable), and explicit `open_gates[]`.

---

## 3. Candidate Bounded V0.3 Pilot Options (For Future MAIN / Creator Authorization Only)

- **Option A (`$0.00`, Local Blender/FFmpeg — Recommended First V0.3 Contract Proof):** Execute one bounded, standalone single-shot pilot using existing cleared assets and local tools (`brief -> preflight -> cheap consecutive preview -> versioned render/encode -> manifest + SHA256 provenance -> independent Quality Supervisor QA`), leaving frozen V13 (`38aa0dc8...`) untouched.
- **Option B (Gated — Requires Explicit Flow Spend & Rights Approval):** Execute one bounded Google Flow-assisted shot task (for example, matched single-voice narration/audio or a newly authorized Episode 1 pilot shot after topic/rights approval), enforcing pre-generation ingredient verification (`L004`), credit cap check, provenance logging, and full-clip motion/audio inspection.
