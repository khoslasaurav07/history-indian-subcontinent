# Prototype B — Indus / Harappan Asset Ledger

**Ledger version:** 0.1  
**Reconnaissance date:** 2026-10-31  
**Status:** Initial reuse-first audit; no paid asset is approved or purchased.  
**Scope:** Prototype B, 90 sec–3 min Indus / Harappan historical mini-documentary.

## Status vocabulary

- **SELECTED-PENDING-HUMAN-REVIEW** — rights are suitable and the asset is technically useful, but the historical/editorial use still needs the required human checkpoint.
- **CANDIDATE** — potentially useful; more validation is required before integration.
- **REFERENCE-ONLY** — useful as archaeological/visual evidence but not cleared as a production asset.
- **HOLD / REJECT** — not worth integrating unless later evidence changes the assessment.

## Ledger

| ID | Asset / identifier | Source / creator | License / retained evidence | Commercial use / modification | Intended use | Technical burden | Historical confidence | Modifications / caveats | Clearance / human review |
|---|---|---|---|---|---|---|---|---|---|
| A001 | Natural Earth vector/raster map data | Natural Earth / NACIS — https://www.naturalearthdata.com/ | Public domain. Terms: https://www.naturalearthdata.com/about/terms-of-use/ | Yes / Yes; attribution not required | Base coastlines / physical map for opening locator graphic | Low; use 1:10m or 1:50m vectors and simplify before Blender | **High for modern physical base**, not historical political boundaries | Do not display modern political borders as ancient boundaries. Add only evidence-backed site markers. | **SELECTED-PENDING-HUMAN-REVIEW** |
| A002 | *Seal with Two-Horned Bull and Inscription*, c. 2000 BCE, accession 1973.160 | Cleveland Museum of Art — https://www.clevelandart.org/art/1973.160 | CC0 / CMA Open Access: https://www.clevelandart.org/open-access | Yes / Yes; attribution optional | Hero seal close-up and undeciphered-script beat | Very low as 2D; optional shallow displacement only if useful | **High**: museum object, Indus Valley civilization, steatite, c. 2000 BCE | Do not invent missing signs or “complete” the inscription. Prefer the actual image over a speculative full 3D reconstruction. | **SELECTED-PENDING-HUMAN-REVIEW** |
| A003 | Clay Plaster PBR texture | Poly Haven / Amal Kumar — https://polyhaven.com/a/clay_plaster | CC0; site-wide license: https://polyhaven.com/license | Yes / Yes; no attribution required | Generic clay/mud plaster base on reconstructed walls | Moderate only if using full 16K; down-res to 2K/4K for 8 GB VRAM | **Medium as generic material**, not archaeological evidence | Recolor/roughness-match to evidence; material cannot establish wall finish by itself. | **SELECTED-PENDING-HUMAN-REVIEW** |
| A004 | Sand 01 PBR texture | Poly Haven / Rob Tuytel — https://polyhaven.com/a/sand_01 | CC0; https://polyhaven.com/license | Yes / Yes | Street/ground base | Low–moderate; 8K source should be down-resed | **Medium as generic ground material** | Remove obvious modern-looking footprints if visible; do not imply exact ancient surface treatment. | **SELECTED-PENDING-HUMAN-REVIEW** |
| A005 | Goegap HDRI | Poly Haven / Greg Zaal — https://polyhaven.com/a/goegap | CC0; https://polyhaven.com/license | Yes / Yes | Lighting/reflection environment for dry high-contrast daylight | Low at 2K/4K; 16K unnecessary | **Low as location evidence; High as lighting tool** | Use for illumination only. Do not show the South African landscape as Mohenjo-daro background. | **SELECTED-PENDING-HUMAN-REVIEW** |
| A006 | Mixamo biped animations / auto-rig | Adobe Mixamo — https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html | Adobe FAQ: free with Adobe ID; characters/animations royalty-free for personal, commercial, nonprofit films | Yes / Yes inside project; do not redistribute raw content as an asset product | Motion source for one distant/obscured walking figure | Low; one rigged figure, no crowd simulation | **Low for costume/appearance; High for generic human motion** | Render figure distant, partial or silhouetted. Use animation only; do not present Mixamo clothing/body as a historically reconstructed Harappan person. | **SELECTED-PENDING-HUMAN-REVIEW** |
| A007 | “Water - Pouring on the ground, in a jar” | Freesound / Vrymaa — https://freesound.org/people/Vrymaa/sounds/770039/ | Creative Commons 0 | Yes / Yes | Well/water Foley | Very low; 25.6 s WAV, stereo, 44.1 kHz | **Medium** as generic water/ceramic Foley | Modern recording on concrete/stone; mix under scene, not as archaeological evidence. | **SELECTED-PENDING-HUMAN-REVIEW** |
| A008 | “urbanmarket2” crowd ambience | Freesound / kayaker25 — https://freesound.org/people/kayaker25/sounds/849935/ | Creative Commons 0 | Yes / Yes | Very low-level human-presence ambience | Low; 4:06 mono WAV, 48 kHz/24-bit | **Low as historical sound; useful as texture only** | Modern crowd. Keep speech unintelligible, filter/EQ, and avoid implying authentic Harappan language or marketplace sound. | **CANDIDATE** |
| A009 | “Mohenjo-Daro Indus Valley Civilization” 3D model | Sketchfab / Chenzoss — Sketchfab model surfaced in audit | CC Attribution; downloadable; crawl reported ~40k tris / ~20k verts | Likely commercial with attribution under CC BY; modifications allowed subject to license | Possible distant blockout/reference environment | Technically light | **Low–Medium**: title/appearance are not archaeological validation | No credible reconstruction bibliography was identified in the model metadata during this pass. Do not use as factual foreground unless independently validated shot-by-shot. | **HOLD** |
| A010 | “Entrance City of Mohenjo Daro” 3D model | Sketchfab / Aplis — model surfaced in audit | CC Attribution; downloadable; crawl reported ~377k tris / ~283k verts | Likely commercial with attribution under CC BY; modifications allowed subject to license | Possible entrance/background kitbash or geometry reference | Moderate; needs decimation/material cleanup | **Low–Medium**: no source bibliography captured | Validation cost may exceed rebuilding the small geometry actually visible. | **HOLD** |
| A011 | Harappa in 3D / archaeological reconstruction material | Harappa Archaeological Research Project / Wayne R. Belcher, A. Keith Turner, Jonathan Mark Kenoyer — https://www.harappa.com/ | Rights for production reuse not established in this pass | Not cleared | Reconstruction reference for street widths, drains, built form and confidence boundaries | N/A | **High as research/reference** | Use to validate our custom/reused geometry; do not copy imagery/models into production without explicit rights verification. | **REFERENCE-ONLY** |
| A012 | Mohenjo-daro UNESCO documentation | UNESCO World Heritage Centre — https://whc.unesco.org/en/list/138 | Page description states CC-BY-SA IGO 3.0; photos may have separate rights | Text can be reused under stated terms; individual media requires separate check | Historical/architectural validation: planning, baked brick, streets, wells, drainage | N/A | **High** | Source, not a production texture/model by default. | **REFERENCE-ONLY** |
| A013 | Harappan pot #1 | Sketchfab / Mikhail Antonov — https://sketchfab.com/models/e49e3b59481749eabea1d4063df8e489/embed | Download page found, but the crawl did not expose a license in this pass | **Unverified** | Potential pottery prop | Unknown from current metadata | **Unverified** | Do not integrate until license and archaeological basis are captured. | **HOLD** |
| A014 | Penn Museum Harappan figurine photogrammetry | Penn Museum Sketchfab organization, model surfaced in audit | Model provenance looks institutional, but download/reuse license was not captured in this pass | **Unverified** | Artifact reference; possibly a later insert | Heavy model (~1M tris reported in crawl) | **High provenance; rights unverified** | Better as evidence/reference unless a clear permissive license is confirmed. | **REFERENCE-ONLY / HOLD** |
| A015 | OpenHeritage3D repository | Cultural Heritage Engineering Initiative — https://openheritage3d.org/ | Open-access repository; dataset-specific terms still need checking | Dataset-specific | Search location for archaeological scans | Dataset-specific | N/A | No clearly suitable Mohenjo-daro/Harappa production dataset was identified in the first reconnaissance pass. Recheck only if the shot list creates a need. | **REFERENCE / SEARCH EXHAUSTED FOR NOW** |

## Reuse / adapt / custom-build decision after first reconnaissance

### Reuse directly after human checkpoint

- Natural Earth physical vectors for the locator map.
- Cleveland Museum of Art CC0 seal image for the inscription close-up.
- Poly Haven CC0 clay plaster, sand/ground and HDRI assets as **generic production materials/lighting**, never as archaeological authority.
- Mixamo for **motion only**, with the visible human representation deliberately obscured/minimal.
- CC0 water Foley; optional filtered CC0 crowd bed.

### Adapt / kitbash

- Build a small number of modular brick/wall pieces from evidence-backed dimensions/proportions, then apply generic CC0 material bases.
- Use a lightweight custom human shell/silhouette over reused motion rather than accepting a marketplace “ancient” character at face value.
- Construct simple cubical weight and bead props procedurally from published archaeological dimensions/typologies rather than spending time validating decorative marketplace models.

### Custom-build only the gap

The current best production hypothesis is **not** to import an entire “Mohenjo-daro city” model. Existing downloadable city models found in this pass are technically usable but weakly sourced. For the 90-sec–3-min prototype, a bounded custom street module, well/drain module, a few simple craft props and one camera-controlled human silhouette are likely cheaper to validate than adapting a full speculative city.

## Cash estimate at checkpoint 01

- Selected assets above: **$0**.
- Expected paid asset requirement for the provisional shot list: **$0**.
- Preserve the full **$100–150** Prototype B cap as contingency for a later hero asset, narration, music, or cloud generation only after a specific need is demonstrated and approved.

## Next audit gaps

1. Confirm whether a museum/open archaeology source offers a permissively licensed 3D artifact useful enough to justify integration; do not delay the prototype for this.
2. Select one neutral music option only after narration rhythm exists; avoid Content-ID-friction candidates when an equivalent clean option exists.
3. Capture the exact source evidence used for brick module dimensions, well/drain geometry, weights and bead/workshop props in the claim ledger before building the factual foreground.
4. Archive license evidence locally when assets are actually acquired; the ledger currently records live evidence links but does not claim downloads have occurred.
