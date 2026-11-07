# Prototype B — Indus / Harappan Asset Ledger

**Ledger version:** 0.2  
**Reconnaissance date:** 2026-10-31  
**Human review recorded:** 2026-11-01  
**Status:** Checkpoint 01 asset review complete for A001–A010. No paid asset has been purchased.  
**Scope:** Prototype B, 90 sec–3 min Indus / Harappan historical mini-documentary.

## Status vocabulary

- **APPROVED** — creator approved use within the stated caveats.
- **APPROVED-CONDITIONAL** — creator approved the asset/candidate only under the stated condition; it is not mandatory to use.
- **CANDIDATE** — potentially useful; more validation is required before integration.
- **REFERENCE-ONLY** — useful as archaeological/visual evidence but not cleared as a production asset.
- **HOLD / DO NOT USE** — creator confirmed that the asset should not be integrated into the current production unless it is explicitly reopened later.
- **HOLD / REJECT** — not worth integrating unless later evidence changes the assessment; not yet separately reviewed by the creator.

## Ledger

| ID | Asset / identifier | Source / creator | License / retained evidence | Commercial use / modification | Intended use | Technical burden | Historical confidence | Modifications / caveats | Clearance / human review |
|---|---|---|---|---|---|---|---|---|---|
| A001 | Natural Earth vector/raster map data | Natural Earth / NACIS — https://www.naturalearthdata.com/ | Public domain. Terms: https://www.naturalearthdata.com/about/terms-of-use/ | Yes / Yes; attribution not required | Base coastlines / physical map for opening locator graphic | Low; use 1:10m or 1:50m vectors and simplify before Blender | **High for modern physical base**, not historical political boundaries | Do not display modern political borders as ancient boundaries. Add only evidence-backed site markers. | **APPROVED — 2026-11-01** |
| A002 | *Seal with Two-Horned Bull and Inscription*, c. 2000 BCE, accession 1973.160 | Cleveland Museum of Art — https://www.clevelandart.org/art/1973.160 | CC0 / CMA Open Access: https://www.clevelandart.org/open-access | Yes / Yes; attribution optional | Hero seal close-up and undeciphered-script beat | Very low as 2D; optional shallow displacement only if useful | **High**: museum object, Indus Valley civilization, steatite, c. 2000 BCE | Do not invent missing signs or “complete” the inscription. Prefer the actual image over a speculative full 3D reconstruction. | **APPROVED — 2026-11-01** |
| A003 | Clay Plaster PBR texture | Poly Haven / Amal Kumar — https://polyhaven.com/a/clay_plaster | CC0; site-wide license: https://polyhaven.com/license | Yes / Yes; no attribution required | Generic clay/mud plaster base on reconstructed walls | Moderate only if using full 16K; down-res to 2K/4K for 8 GB VRAM | **Medium as generic material**, not archaeological evidence | Recolor/roughness-match to evidence; material cannot establish wall finish by itself. | **APPROVED — 2026-11-01** |
| A004 | Sand 01 PBR texture | Poly Haven / Rob Tuytel — https://polyhaven.com/a/sand_01 | CC0; https://polyhaven.com/license | Yes / Yes | Street/ground base | Low–moderate; 8K source should be down-resed | **Medium as generic ground material** | Remove obvious modern-looking footprints if visible; do not imply exact ancient surface treatment. | **APPROVED — 2026-11-01** |
| A005 | Goegap HDRI | Poly Haven / Greg Zaal — https://polyhaven.com/a/goegap | CC0; https://polyhaven.com/license | Yes / Yes | Lighting/reflection environment for dry high-contrast daylight | Low at 2K/4K; 16K unnecessary | **Low as location evidence; High as lighting tool** | Use for illumination only. Do not show the South African landscape as Mohenjo-daro background. | **APPROVED — 2026-11-01** |
| A006 | Mixamo biped animations / auto-rig | Adobe Mixamo — https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html | Adobe FAQ: free with Adobe ID; characters/animations royalty-free for personal, commercial, nonprofit films | Yes / Yes inside project; do not redistribute raw content as an asset product | Motion source for one distant/obscured walking figure | Low; one rigged figure, no crowd simulation | **Low for costume/appearance; High for generic human motion** | Render figure distant, partial or silhouetted. Use animation only; do not present Mixamo clothing/body as a historically reconstructed Harappan person. | **APPROVED — 2026-11-01** |
| A007 | “Water - Pouring on the ground, in a jar” | Freesound / Vrymaa — https://freesound.org/people/Vrymaa/sounds/770039/ | Creative Commons 0 | Yes / Yes | Well/water Foley | Very low; 25.6 s WAV, stereo, 44.1 kHz | **Medium** as generic water/ceramic Foley | Modern recording on concrete/stone; mix under scene, not as archaeological evidence. | **APPROVED — 2026-11-01** |
| A008 | “urbanmarket2” crowd ambience | Freesound / kayaker25 — https://freesound.org/people/kayaker25/sounds/849935/ | Creative Commons 0 | Yes / Yes | Optional very low-level human-presence ambience | Low; 4:06 mono WAV, 48 kHz/24-bit | **Low as historical sound; useful as texture only** | Modern crowd. Default to omission unless the scene feels unnaturally empty. If used, keep speech unintelligible, filter/EQ heavily, and avoid implying authentic Harappan language or marketplace sound. | **APPROVED-CONDITIONAL — 2026-11-01** |
| A009 | “Mohenjo-Daro Indus Valley Civilization” 3D model | Sketchfab / Chenzoss — Sketchfab model surfaced in audit | CC Attribution; downloadable; crawl reported ~40k tris / ~20k verts | Likely commercial with attribution under CC BY; modifications allowed subject to license | Possible distant blockout/reference environment | Technically light | **Low–Medium**: title/appearance are not archaeological validation | No credible reconstruction bibliography was identified in the model metadata during this pass. | **HOLD / DO NOT USE — creator confirmed 2026-11-01** |
| A010 | “Entrance City of Mohenjo Daro” 3D model | Sketchfab / Aplis — model surfaced in audit | CC Attribution; downloadable; crawl reported ~377k tris / ~283k verts | Likely commercial with attribution under CC BY; modifications allowed subject to license | Possible entrance/background kitbash or geometry reference | Moderate; needs decimation/material cleanup | **Low–Medium**: no source bibliography captured | Validation cost likely exceeds rebuilding the small geometry actually visible. | **HOLD / DO NOT USE — creator confirmed 2026-11-01** |
| A011 | Harappa in 3D / archaeological reconstruction material | Harappa Archaeological Research Project / Wayne R. Belcher, A. Keith Turner, Jonathan Mark Kenoyer — https://www.harappa.com/ | Rights for production reuse not established in this pass | Not cleared | Reconstruction reference for street widths, drains, built form and confidence boundaries | N/A | **High as research/reference** | Use to validate our custom/reused geometry; do not copy imagery/models into production without explicit rights verification. | **REFERENCE-ONLY** |
| A012 | Mohenjo-daro UNESCO documentation | UNESCO World Heritage Centre — https://whc.unesco.org/en/list/138 | Page description states CC-BY-SA IGO 3.0; photos may have separate rights | Text can be reused under stated terms; individual media requires separate check | Historical/architectural validation: planning, baked brick, streets, wells, drainage | N/A | **High** | Source, not a production texture/model by default. | **REFERENCE-ONLY** |
| A013 | Harappan pot #1 | Sketchfab / Mikhail Antonov — https://sketchfab.com/models/e49e3b59481749eabea1d4063df8e489/embed | Download page found, but the crawl did not expose a license in this pass | **Unverified** | Potential pottery prop | Unknown from current metadata | **Unverified** | Do not integrate until license and archaeological basis are captured. | **HOLD / REJECT** |
| A014 | Penn Museum Harappan figurine photogrammetry | Penn Museum Sketchfab organization, model surfaced in audit | Model provenance looks institutional, but download/reuse license was not captured in this pass | **Unverified** | Artifact reference; possibly a later insert | Heavy model (~1M tris reported in crawl) | **High provenance; rights unverified** | Better as evidence/reference unless a clear permissive license is confirmed. | **REFERENCE-ONLY / HOLD** |
| A015 | OpenHeritage3D repository | Cultural Heritage Engineering Initiative — https://openheritage3d.org/ | Open-access repository; dataset-specific terms still need checking | Dataset-specific | Search location for archaeological scans | Dataset-specific | N/A | No clearly suitable Mohenjo-daro/Harappa production dataset was identified in the first reconnaissance pass. Recheck only if the shot list creates a need. | **REFERENCE / SEARCH EXHAUSTED FOR NOW** |

## Reuse / adapt / custom-build decision after Checkpoint 01

### Reuse directly

- Natural Earth physical vectors for the locator map.
- Cleveland Museum of Art CC0 seal image for the inscription close-up.
- Poly Haven CC0 clay plaster, sand/ground and HDRI assets as **generic production materials/lighting**, never as archaeological authority.
- Mixamo for **motion only**, with the visible human representation deliberately obscured/minimal.
- CC0 water Foley.
- A008 crowd bed only if the mix needs it; omission remains the default.

### Adapt / kitbash

- Build a small number of modular brick/wall pieces from evidence-backed proportions, then apply generic CC0 material bases.
- Use a lightweight custom human shell/silhouette over reused motion rather than accepting a marketplace “ancient” character at face value.
- Construct simple cuboid weight and bead props procedurally from published archaeological typologies rather than spending time validating decorative marketplace models.

### Custom-build only the gap

The creator approved the bounded custom-geometry approach. **A009 and A010 are explicitly held / not to be used.** For the 90-sec–3-min prototype, build only a street module, well/drain module, a few simple craft props and one camera-controlled human silhouette.

## Cash estimate after Checkpoint 01

- Approved assets above: **$0**.
- Expected paid asset requirement for the current provisional shot list: **$0**.
- Preserve the full **$100–150** Prototype B cap as contingency for a later hero asset, narration, music, or cloud generation only after a specific need is demonstrated and separately approved.

## Next audit gaps

1. Archive license evidence locally when approved assets are actually acquired; this ledger records live evidence links but does not claim local downloads have occurred.
2. Select one neutral music option only after narration rhythm exists; avoid Content-ID-friction candidates when an equivalent clean option exists.
3. Re-open A013–A015 only if a concrete shot need justifies the validation time.

## CP02.5 acquisition — 2026-11-01

A003 Clay Plaster and A004 Sand 01 acquired as six 2K JPGs (diffuse, roughness, normal) under `production/generated/assets/prototypeB_v5/`. CC0 asset license verified at https://polyhaven.com/license; source API metadata retained locally, file hashes in `CP025-V5-ASSET-MANIFEST.json`. Used in S02/S04 v5 as muted generic provisional surface materials, never archaeological finish evidence. Six images packed in saved blend. Total asset cash $0. Original creators remain as listed above. A005/A006 not integrated in this still pass; A009/A010 remain Hold / Do Not Use. Canonical greybox helpers reused; custom work limited to approved facade/drain gaps. See `CP025-VISUAL-BLOCKOUT-V5-2026-11-01.md` for adaptation and technical limitations.

## CP02.5 shared-world v3 adaptation — 2026-11-07

Creator requested a substantial coordinated S02/S04 redesign with visible motion, and explicitly allowed Blender for S02. Reused the real S04 v7 well/platform/drain/sump geometry as a shared street environment; did not restart the frozen S02 procedural v8 branch. Added bounded facade bays, recesses, distant continuation, ground details and procedural worn-brick/plaster/earth materials. These are original generic interpretation, not measured archaeological finishes or exact-site reconstruction. No external asset acquisitions, AI-native video, new license commitments, held A009/A010 assets or identifiable historical characters. Existing packed CC0 textures remain in the inherited scene; new visible surface treatments are procedural. Source v7 preserved. See CP025-SHARED-WORLD-V3-2026-11-07.md and manifest for provenance, outputs and limitations.

## CP02.5 hybrid projection v4 — 2026-11-07

Three built-in image_gen edits produced cinematic street, covered-detail and exposed-detail appearance plates, projected onto the existing shared-world Blender geometry. Source geometry and approved golden-lane style reference retained; no external asset acquisition or held model use. Specific Codex generated-image outputs were copied into repository assets with creator authorization for that temporary location and originals preserved. Model/billing not exposed; no zero-cost generation claim. These synthetic finishes are illustrative and not archaeology evidence or publication-cleared by this technical checkpoint. Exact prompts, input roles, output identifiers and caveats: CP025-PROJECTION-V4-PROMPTS-2026-11-07.md and CP025-PROJECTION-V4-2026-11-07.md. SHA-256 provenance and actual output paths in companion manifest. No native AI-video generation; Blender provides spatial parallax and explanatory cutaway animation.

## CP02.5 lived-in hybrid v5 — 2026-11-07

Two new built-in image_gen edits replace worn house-wall appearance with maintained warm plaster in street and covered-detail plates; v4 open-drain appearance reused. Inputs, output identifiers, exact specifications and rights caveats in CP025-LIVED-IN-V5-2026-11-07.md; hashes in companion manifest. User-authorized generated-image location used with originals preserved. No native AI video or external acquisition. New Blender animation lifts/fades existing slabs and fades the earth slice. One original anonymous procedural walking mannequin provides a distant motion/scale test under G006/C007, not a finished period character; no Mixamo motion or A009/A010 used. All older assets and approvals retained. Purchases $0; image generation billing unknown. Editorial/publication clearance unchanged.

## CP03 complete story rough cut v6 — 2026-11-07

A002 acquired from Cleveland Museum of Art: `https://openaccess-cdn.clevelandart.org/1973.160/1973.160_print.jpg`. API object 147416 / accession 1973.160 confirms CC0; open-access terms and metadata archived in `production/generated/validation/prototypeB_story_v6_20261107/`. Museum photograph is scaled/framed with a restrained push; inscription not retouched, completed or translated. Source: https://www.clevelandart.org/art/1973.160 ; terms: https://www.clevelandart.org/open-access . Credit retained on screen. SHA-256 in CP03-STORY-V6-MANIFEST-2026-11-07.json. No Harappa or UNESCO reference photograph copied into production.

Original explanatory brick/weight graphics and synthetic pink-noise/tonal placeholder sound bed created with FFmpeg. Existing v5 AI/Blender frames reused, slowed and held; no new AI or Blender media rendered. Microsoft Zira Desktop generated temporary English timing narration locally; this is not a final licensed/quality-approved public voice. No authentic historical voice/sound claim. A006/A007/A008 not acquired in this pass; held A009/A010 unused. Exact draft script, claims, sources, timings and limits in CP03 records. External purchases and new paid generation calls $0; full historical/editorial, final voice/rights and publication gates remain.
