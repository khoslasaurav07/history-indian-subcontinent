# Prototypes

Prototype work is separated from public episode numbering.

## Prototype A

20–30 second GPlates → Blender geological smoke test based on “Before India Existed.”

### Final closeout — 2026-10-31

**Status: Complete — GO for reuse of the technical method, with interruption recovery explicitly deferred by the creator.** This supersedes the intermediate checkpoint below. The 25-second output meets the smoke-test duration and accepted visual-quality target. Recovery is an authorized, non-blocking exception to the Prototype A validation list in strategy v2.2; it was skipped, not passed. The approved strategy is unchanged.

Validated outcomes and final observations:

- GPlates/pyGPlates data path and coordinate conversion validated; manual/pyGPlates equivalence at 100 Ma (1,567 features) and 60 Ma (1,628 features), plus rigid Plate 501 animation, established the baseline.
- Full-world context imported; the final all-plates build animates all 243 represented plate IDs over 100–0 Ma across 600 frames at 24 fps, with India highlighted. This extends the earlier Plate 501 100–60 Ma test.
- A complete Eevee 1080p, 600-frame sequence succeeded in approximately 2–3 minutes: about 935 MB of PNGs, approximately 3.8/8 GB dedicated GPU memory, and about 52 °C. The assembled 25-second MP4 was reviewed and accepted by the creator; the completed batch satisfies the unattended-render smoke-test outcome.
- The separate lightweight Cycles/OptiX benchmark was approximately 5.47 s/frame. These are observations from the tested scenes, not predictions for full-production shots or a new benchmark of the final lit all-plates build. Continue Eevee by default and selective Cycles/OptiX.
- The all-plates black/half-lit render issue is resolved: the builder now creates its World and readable camera-facing lighting automatically. The creator confirms rendering works. Commit `3f42ed9` includes the all-plates/world-context/lighting implementation, documented three-frame lighting regression checks, and rebuild instructions in `production/scripts/blender/README.md`.
- Closeout recheck: Blender 5.2.3 LTS structural validation passed on the current checkout, including 1,903 static-context splines / 57,947 points, separate Plate 501 geometry, sampled motion, camera fit, and repeat builds. This checks the baseline builder; it does not independently repeat the final all-plates render or MP4 review.

**Evidence boundary:** Performance and final visual acceptance above are creator-reported working-session evidence (conversation `6ae587a6-3800-83ea-a43d-0e3cd4728c03` and the closeout request). The Git implementation and baseline structural validation were rechecked at closeout. Local pending source files matched the already-pushed `3f42ed9` apart from line endings, so no duplicate implementation commit was needed. Generated renders, `.blend` files, GeoJSON/motion outputs, caches, environments, and local datasets are excluded from closeout commits.

**Deferred, non-blocking:** Interruption/resume recovery remains untested; exercise it before relying on long unattended production jobs. Full-production visual polish and representative scene-complexity benchmarks remain future work. Scientific/editorial review must account for rigid transport of the existing 100 Ma coastline snapshot: evolving topology, feature birth/death, deformation, and final India/Greater India feature selection are not validated by this technical smoke test. Creator-hour/cash totals were not supplied and are not inferred from render time.

“Before India Existed” remains a technical prototype / possible later prologue. This closeout does not assign public Episode 1 or approve publication. Prototype B remains the separate representative historical production test.

### Intermediate checkpoint — 2026-10-31 (historical)

**Status:** In progress. PC capability pilot passed so far for the lightweight scene; this is not final Prototype A acceptance or a full-production benchmark.

Validated findings reported from the Prototype A working session:

- **Data path:** GPlates GUI → GeoJSON → Blender validated at 100 Ma and 60 Ma. pyGPlates 1.0.0 runs on Python 3.12.10; its outputs matched the manual exports at 100 Ma (1,567 features) and 60 Ma (1,628 features).
- **Motion:** Rigid Plate 501 motion architecture validated visually. The 600-frame, 100 → 60 Ma motion JSON and Blender quaternion animation work smoothly.
- **Reusable setup:** A clean scene-builder was created for the globe, graticule, animated Plate 501, and debug reference.
- **Eevee baseline:** 1080p, 64 samples; warmed rendering approximately 0.18–0.41 s/frame. A 48-frame PNG batch totaled 61.4 MB.
- **Cycles + OptiX baseline:** 64 samples; warmed rendering 5.47 s/frame. Observed total GPU memory was approximately 3.1 GB of 8.15 GB, and GPU utilization reached 89%. These observations describe the tested lightweight scene, not a guaranteed budget for richer shots.

**Interim operating decision:** Use Eevee by default and Cycles/OptiX selectively where the visual gain justifies the cost, consistent with the approved strategy. Revisit the performance assessment after adding representative scene complexity.

**Next step:** Add surrounding reconstructed geography—Africa/Madagascar, India, the Asia/Eurasian margin, and surrounding coastlines—then rerun one Eevee and one Cycles frame. Keep this stage lightweight, without terrain, atmosphere, clouds, or elaborate textures. Full Prototype A acceptance, including unattended rendering and interruption recovery, remains open.

This checkpoint records the creator-reported results from “Prototype A: GPlates + Blender” (conversation `6ae587a6-3800-83ea-a43d-0e3cd4728c03`); it does not add or independently re-test the local scripts, scene files, or renders. “Before India Existed” remains a technical prototype / possible later prologue; public Episode 1 and launch order remain undecided under the existing strategy.

## Prototype B

90-second to 3-minute representative historical mini-documentary based on a strong launch candidate. It should test Class B/C visuals, narration, sound, research discipline, and English/Hindi timing.
