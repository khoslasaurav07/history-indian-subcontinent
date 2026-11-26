# QA-24-POST-INTEGRATION — Local Post-Integration Verification Report

- **Verdict:** **`PASS`**
- **Date:** `2026-11-26` (local)
- **Synced Canonical `main` Audited:** `88b846c85033aa2843a798ff3d33bbb4e7b0604d` (`git merge --ff-only origin/main` from `5c3dab6`)
- **Accepted Integration Ancestor:** `47417ee471888efa031fd8533c16b4c63c3717aa` (`git merge-base --is-ancestor` verified `True`)
- **Preserved Engineering & Review Branches:** `qa/increment-2-4-pixel-validation` (`074cdcc`), `qa/increment-2-4-reconciled-main` (`00cf200`), `qa/increment-2-4-integration-review` (`47417ee`) — untouched
- **Unrelated Local Tree:** Pre-existing `M requirements.txt` and 10 untracked greybox/utility files preserved untouched; `0` blockers

## Verified Checks & Actual Results

1. **Local/Remote Sync & Ancestry:** Fast-forwarded local `main` to `88b846c85033aa2843a798ff3d33bbb4e7b0604d` (`21 files changed, 4156 insertions(+)`); all 19 QA code, contract, report, evidence, and integration-review blobs match `47417ee` (`19/19`).
2. **33-Test Regression Suite (`0.049s`, exit `0`):**
   - Command: `.\.venv\Scripts\python.exe -B -m unittest discover -s production/scripts/director -p test_qa_*.py -v`
   - Result: `Ran 33 tests in 0.049s` — **`OK` (`33/33` passing)**.
3. **Non-Rendering Live Fail-Closed Assertions (`0.096s` combined script):**
   - Imported live `qa_render_reference.measure`, `qa_render_reference.evaluate`, and `qa_pixel_texture.texture_summary` on synced `main`; incomplete frame policies returned `status = "PARTIAL_COVERAGE_INCONCLUSIVE"` and `coverage_complete = False`.
4. **Rehashed Preserved Evidence vs [QA-INCREMENT-2-4-INTEGRATION-REVIEW-2026-11-26.json](QA-INCREMENT-2-4-INTEGRATION-REVIEW-2026-11-26.json):**
   - **V11 Known-Bad (`11/11` detections):** `v11_known_bad.json` SHA256 `398a380d7ff655af2c2657b9967db55a415e23facd84198a5b3b5e0ee9153794` (`KNOWN_BAD_DETECTED`, `11/11` checks `true`); `v11_geometric.json` SHA256 `a5db819b786ef9d6d4bd3d54731b5dae1fe99c19f8512a9435312b1d3bed23f9` (`visibility_candidates = 19`, `material_findings = 318`, `coverage_complete = True`).
   - **V13 P0-C (`148/148` contractual observations):** `reveal_v13_all6_v3/reveal_report.json` SHA256 `47feead4082beff5368c158bed2d940d641fde46079fe250d44cd13ed18af62f` (`148/148` observations across 6 covers, `NO_CANDIDATES_IN_SAMPLES`, `coverage_complete = True`).
   - **V12 P0-C Positive Control:** `reveal_v12_v2_ctrl/reveal_report.json` SHA256 `e48c54361f6f8349649a527423c287f4e17b906faede5f5c279f545138e509ae` (`PARTIAL_COVERAGE_INCONCLUSIVE`, `candidate_status = CANDIDATES`).
   - **P0-D Reports (`108/111` unsampled fail-closed):** `texture_v12_v2` (`fb9f223df241b8c68743f5470f6f4a485818c444f6977cfbf1bdf53ef3f0f4d1`, `cand=331`), `texture_v13_v3` (`a2947fe10ace7574534ad02e6eb7d2fb364588481e8c0e74ca9c70d1ffce09ec`, `cand=0`), `texture_v12_holdout` (`5ec43832be0ecd2267c6141853aef9c9370ea8974d14ab145442c86f6d9fdf99`, `cand=448`), `texture_v13_holdout` (`34b910a4e9945d6c2ad8ee9db9c402ebe5c4162393696c9fc566a0d83ec0cd63`, `cand=326`).
5. **Frozen V13 MP4:** `production/generated/validation/prototypeB_director_v13_20261126/PrototypeB_director_sequence_v13_review.mp4` SHA256 verified **`38aa0dc80c71b7551fbdfd71c71a5c6c85c38bb09150a0d458bee03acc511728`**.
6. **Legacy QA Scripts & Restrictions:** `qa_reveal.py` (`8aa9f2483c87`), `qa_scene.py` (`a98c82f34353`), and `qa_audio_periodicity.py` (`0788d00a3333`) remain byte-identical to `5c3dab6`/`47417ee`; `PROTOTYPE-B-PIXEL-REVEAL.json` frozen thresholds match `PROTOTYPE-B-PIXEL-REVEAL-V2.json`; P0-C acceptance stays restricted to validated contractual cover fade windows; P0-D remains diagnostic screening only.
