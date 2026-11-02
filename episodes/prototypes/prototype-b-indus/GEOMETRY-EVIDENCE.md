# Prototype B — Geometry Evidence Ledger

**Version:** 0.2  
**Checkpoint:** 02 preparation  
**Status:** Geometry specifications G001–G006 creator-approved in Notion on 2026-11-01. **Actual Blender preview/render validation is still pending.** Proxy dimensions are explicitly not archaeological measurements unless a source says otherwise.  
**Purpose:** Prevent technical greybox choices from silently becoming historical claims.

## Rules

1. **Documented morphology** may drive the greybox form.
2. **Proxy dimensions** may be chosen for camera/readability, but must not be narrated or labeled as excavated measurements.
3. A **representative reconstruction** may combine documented feature types for explanatory clarity, but must not be presented as one intact excavated room/street unless tied to that exact context.
4. Creator approval below authorizes the **greybox specification and implementation direction only**. The generated previews still require technical/visual inspection before the geometry can be treated as validated on screen.
5. Factual foreground polish remains blocked by any unresolved historical/editorial claim that materially affects the feature, especially C004/C009.

## Geometry ledger

| ID | Feature | Evidence-backed morphology | Greybox proxy / implementation | What is NOT being claimed | Key sources | Human review |
|---|---|---|---|---|---|---|
| G001 | Street + house-front module | Mohenjo-daro preserves orderly street layouts and baked-brick architecture. Bathing/drain features occur at house/street edges. | One straight camera-controlled street bay, ~4 m visual width with simplified facade masses on both sides. Width is a **composition proxy**, not a site measurement. | Not a replica of a named Mohenjo-daro block; no claim that all streets were this width or facade form. | UNESCO: https://whc.unesco.org/en/list/138/ ; Harappa Mohenjo-daro image set: https://www.harappa.com/slideshows/mohenjo-daro | **APPROVED SPEC — 2026-11-01; preview pending** |
| G002 | Representative brick module / wall coursing | Fired/baked brick is extensively documented; recurring Indus brick proportions close to 1:2:4 are well attested. | Use a visually readable 1:2:4-proportioned module for the brick sample and modular coursing. Absolute Blender-unit dimensions are proxies. | Not every brick was identical; not every wall used the exact same course pattern or dimension. | Claim C002 sources in `CLAIM-LEDGER.md`. | **APPROVED SPEC — 2026-11-01; preview pending** |
| G003 | Circular well ring | Mohenjo-daro wells include circular structures built with specially shaped / wedge-shaped bricks; some wells are associated with paved/bathing platforms. | Build a circular well as alternating courses of wedge-shaped brick sectors. Use ~1.1 m inner diameter, ~0.25 m wall thickness and ~0.10 m course height only as greybox scale proxies. | These dimensions are not claimed as measurements of a specific excavated well. The greybox does not reproduce a named well exactly. | Harappa Mohenjo-daro slides, especially “Large Well, HR Area” and “Well and platform, DK-G Area”: https://www.harappa.com/slideshows/mohenjo-daro ; https://www.harappa.com/indus6/wellplatform79.html | **APPROVED SPEC — 2026-11-01; preview pending** |
| G004 | Bathing platform → small drain → covered street drain + settling feature | Brick bathing platforms with small drains to the street are documented; larger baked-brick street drains, covers and settling/sump features are documented. | Build one flat brick platform at a facade edge, a narrow drain leading toward the street, and a larger covered drain running along the street. Leave a short section uncovered only as an explanatory cutaway. Add one simple settling/sump box. | Not a modern sewer; not proof that every house connected identically; not a literal intact chain from one excavated context unless later tied to one. The exposed cutaway is explanatory, not normal operating appearance. | `C004-C009-DEEP-DIVE.md`; Harappa street drains: https://www.harappa.com/blog/mohenjo-daro-street-drains ; DK-I bathing platform: https://www.harappa.com/indus6/bathingfloor82.html ; drain outlets/chutes: https://www.harappa.com/indus6/ancientdrains83.html ; https://www.harappa.com/indus6/tcdraintiles89.html | **APPROVED SPEC — 2026-11-01; historical wording C004 still pending; preview pending** |
| G005 | Craft tabletop: weight + bead proxies | Square-topped cuboid stone weights are documented; several bead forms including barrel, biconical, cylindrical and disc forms are documented. | Use three square-topped cuboid weight proxies of graduated sizes and a small set of barrel/biconical bead proxies. No numeric labels in the greybox. | Not a claim that the exact proxy set was found together; not a merchant scene; no exact mass or commodity without selecting an exemplar. | Kenoyer 2010 weights: https://www.harappa.com/sites/default/files/pdf/Kenoyer%202010%20Measuring%20the%20Harappan%20World.pdf ; Harappa cubical weights: https://www.harappa.com/slide/cubical-weights ; Kenoyer bead typology: https://www.harappa.com/content/stone-beads-indus-tradition-new-perspectives-harappan-bead-typology-technology-and | **APPROVED SPEC — 2026-11-01; preview pending** |
| G006 | Human scale / silhouette proxy | Human presence is a Category C atmospheric inference approved under C007; Mixamo is approved for motion only under A006. | Greybox uses an abstract mannequin solely to test scale/camera. Production pilot later substitutes one distant/partial/obscured rig/motion test. If later styling is made period-specific, each visible styling choice needs its own evidence basis. | The greybox mannequin is **not** a Harappan body/costume reconstruction. It does not encode ethnicity, caste, occupation or social identity. | C007 + A006. | **APPROVED SPEC — 2026-11-01; preview pending** |

## Greybox camera targets

The build script creates separate cameras rather than a monolithic final sequence:

- **CAM_S02_Street** — wide/medium street entry with G006 only as scale.
- **CAM_S03_Brick** — close view of G002 brick module/coursing.
- **CAM_S04_Drain** — explanatory angle showing G003/G004 and the intentionally exposed cutaway.
- **CAM_S05_Props** — restrained tabletop proxy for G005.

The cameras are framing tests, not storyboard lock.

## CP02 acceptance criteria

### Specification gate — COMPLETE

- G001–G006 implementation directions approved by creator in Notion on 2026-11-01.
- Proxy-vs-evidence boundary retained.
- No full-city marketplace model is authorized.

### Execution / visual-validation gate — PENDING

The local Blender run still needs to establish that:

- geometry reads clearly at 1080p without requiring high polygon counts;
- G003 visibly reads as a circular brick-built well, not a modern concrete cylinder;
- G004 clearly distinguishes the small building/bathing drain from the larger street drain;
- covered portions of the street drain dominate and the open section reads as an explanatory cutaway;
- no modern pipes, grates, concrete sewer forms or invented inscriptions appear;
- G006 remains visually generic/subordinate at greybox stage;
- the four S02–S05 preview cameras produce useful review frames;
- validation JSON reports no structural failures.

C004 and C009 must be re-reviewed before factual foreground polish or locked narration, but their pending state does **not** prevent the greybox run.