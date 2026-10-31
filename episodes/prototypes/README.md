# Prototypes

Prototype work is separated from public episode numbering.

## Prototype A

20–30 second GPlates → Blender geological smoke test based on “Before India Existed.”

### Intermediate checkpoint — 2026-10-31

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
