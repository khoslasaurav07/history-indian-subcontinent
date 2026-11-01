# Prototype B — Geometry Evidence Ledger

**Version:** 0.1  
**Checkpoint:** 02 preparation  
**Status:** Evidence-backed greybox specification. Proxy dimensions are explicitly not archaeological measurements unless a source says otherwise.  
**Purpose:** Prevent technical greybox choices from silently becoming historical claims.

## Rules

1. **Documented morphology** may drive the greybox form.
2. **Proxy dimensions** may be chosen for camera/readability, but must not be narrated or labeled as excavated measurements.
3. A **representative reconstruction** may combine documented feature types for explanatory clarity, but must not be presented as one intact excavated room/street unless tied to that exact context.
4. Greybox approval authorizes only form/scale testing. Factual foreground polish remains a separate human review step.

## Geometry ledger

| ID | Feature | Evidence-backed morphology | Greybox proxy / implementation | What is NOT being claimed | Key sources | Human review |
|---|---|---|---|---|---|---|
| G001 | Street + house-front module | Mohenjo-daro preserves orderly street layouts and baked-brick architecture. Bathing/drain features occur at house/street edges. | One straight camera-controlled street bay, ~4 m visual width with simplified facade masses on both sides. Width is a **composition proxy**, not a site measurement. | Not a replica of a named Mohenjo-daro block; no claim that all streets were this width or facade form. | UNESCO: https://whc.unesco.org/en/list/138/ ; Harappa Mohenjo-daro image set: https://www.harappa.com/slideshows/mohenjo-daro | **Required at CP02** |
| G002 | Representative brick module / wall coursing | Fired/baked brick is extensively documented; recurring Indus brick proportions close to 1:2:4 are well attested. | Use a visually readable 1:2:4-proportioned module for the brick sample and modular coursing. Absolute Blender-unit dimensions are proxies. | Not every brick was identical; not every wall used the exact same course pattern or dimension. | Claim C002 sources in `CLAIM-LEDGER.md`. | **Required at CP02** |
| G003 | Circular well ring | Mohenjo-daro wells include circular structures built with specially shaped / wedge-shaped bricks; some wells are associated with paved/bathing platforms. | Build a circular well as alternating courses of wedge-shaped brick sectors. Use ~1.1 m inner diameter, ~0.25 m wall thickness and ~0.10 m course height only as greybox scale proxies. | These dimensions are not claimed as measurements of a specific excavated well. The greybox does not reproduce a named well exactly. | Harappa Mohenjo-daro slides, especially “Large Well, HR Area” and “Well and platform, DK-G Area”: https://www.harappa.com/slideshows/mohenjo-daro ; https://www.harappa.com/indus6/wellplatform79.html | **Required at CP02** |
| G004 | Bathing platform → small drain → covered street drain + settling feature | Brick bathing platforms with small drains to the street are documented; larger baked-brick street drains, covers and settling/sump features are documented. | Build one flat brick platform at a facade edge, a narrow drain leading toward the street, and a larger covered drain running along the street. Leave a short section uncovered only as an explanatory cutaway. Add one simple settling/sump box. | Not a modern sewer; not proof that every house connected identically; not a literal intact chain from one excavated context unless later tied to one. The exposed cutaway is explanatory, not normal operating appearance. | Kenoyer urban-process PDF: https://www.harappa.com/sites/default/files/pdf/Harappa1986-90_04_Kenoyer-UrbanProcess_1.pdf ; street drains: https://www.harappa.com/blog/mohenjo-daro-street-drains ; DK-I bathing platform: https://www.harappa.com/indus6/bathingfloor82.html ; VS covered drains: https://www.harappa.com/indus6/indiadrains88.html | **Required at CP02** |
| G005 | Craft tabletop: weight + bead proxies | Square-topped cuboid stone weights are documented; several bead forms including barrel, biconical, cylindrical and disc forms are documented. | Use three square-topped cuboid weight proxies of graduated sizes and a small set of barrel/biconical bead proxies. No numeric labels in the greybox. | Not a claim that the exact proxy set was found together; not a merchant scene; no exact mass or commodity without selecting an exemplar. | Kenoyer 2010 weights: https://www.harappa.com/sites/default/files/pdf/Kenoyer%202010%20Measuring%20the%20Harappan%20World.pdf ; Harappa cubical weights: https://www.harappa.com/slide/cubical-weights ; Kenoyer bead typology: https://www.harappa.com/content/stone-beads-indus-tradition-new-perspectives-harappan-bead-typology-technology-and | **Required at CP02 if S05 remains a factual close-up** |
| G006 | Human scale / silhouette proxy | Human presence is a Category C atmospheric inference approved under C007; Mixamo is approved for motion only under A006. | Greybox uses an abstract mannequin solely to test scale/camera. Production pilot later substitutes one distant/partial/obscured rig/motion test. | The greybox mannequin is **not** a Harappan body/costume reconstruction. No hairstyle, ethnicity, caste, occupation or clothing claim. | C007 + A006. | **Required at CP02 before expansion** |

## Greybox camera targets

The build script should create separate cameras rather than a monolithic final sequence:

- **CAM_S02_Street** — wide/medium street entry with G006 only as scale.
- **CAM_S03_Brick** — close view of G002 brick module/coursing.
- **CAM_S04_Drain** — explanatory angle showing G003/G004 and the intentionally exposed cutaway.
- **CAM_S05_Props** — restrained tabletop proxy for G005.

The cameras are framing tests, not storyboard lock.

## CP02 acceptance criteria

- Geometry reads clearly at 1080p without requiring high polygon counts.
- G003 visibly reads as a circular brick-built well, not a modern concrete cylinder.
- G004 clearly distinguishes the small building/bathing drain from the larger street drain.
- Covered portions of the street drain dominate; the open section reads as an explanatory cutaway.
- No modern pipes, grates, concrete sewer forms or invented inscriptions appear.
- G006 remains visually generic and subordinate.
- Every proxy dimension remains labeled as a proxy in code/notes.
- C004 and C009 must be approved before factual polish or locked narration.
