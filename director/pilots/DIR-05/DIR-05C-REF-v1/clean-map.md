# Clean-map specification for the Diwani reveal

**Question for this insert:** Where did the revenue grant apply? Show named places associated with the grant. A filling polygon would imply a surveyed jurisdiction or territorial acquisition and needs independent evidence. The test needs neither.

## What reference 5 actually contributes

| Player cue | Inspected picture | What production can learn |
| --- | --- | --- |
| 0:25 | A centered pale title box sits on green geography and dark water. The chapter thumbnail attached to 0:25 instead shows a broader map. | Chapter thumbnails and scrub tiles represent different instants. Do not align narration to either with frame precision. |
| 1:19 → 1:30 | A large green form and a period tag establish the map. At the later cue there is a small point, a pale left annotation and a portrait on the right. The neighboring strip retains the geographic base across overlay changes. | Hold enough landmarks steady for the eye to find the new information. Change the annotation independently of the base. |
| 4:06 | A pale map with a modest left annotation is followed in the strip by a broader view. The watch report describes both a callout and a transregional route around this cue. | Use an explicit scale reset. The path, direction, transition and frame of entry remain unresolved. |
| 7:26 | Separated colored areas and dark coastal water accompany the caption about exile. | A distant destination can justify reframing. The direct sample cannot verify the trajectory the service reports. |
| 8:54 | A small bar near the top and portrait at the right appear on subdued geography. | Once the question becomes quantitative, reduce the map's prominence. EIC has no quantitative split sourced for this insert. |

## Proposed build and acceptance

Use the verified 1776 Rennell–Dury plate from EIC-A04 as a **later locator**, with its date visible. Trace only geography necessary for the point being made. Preserve a clean crop, the untouched source, asset ID, crop bounds, scale/transform, reference marks and landmark residuals. If a required area lies outside the source extent, widen using another cleared period locator or present all three names as text; never invent a coastline to extend the crop. Keep the 12 August 1765 event date visually distinct from the map date. Avoid horizontal wipes that read as conquest, modern political lines, army routes, inferred waterways and reconstructed 1765 borders.

At 1280×720, start with a non-perspective view, 48 px safe margins, region labels around 32–38 px, a date/source line around 24–28 px and leaders around 3 px. These are proposed starting values. Review actual phone-size output. Use a warm pale land tone, dark blue-gray water, one dark ink, one accent. Add shape and wording for emphasis so meaning survives grayscale. Keep an accessible caption area below the active map labels. Use a neutral regional text label or broad locator where a precise centroid would invent administrative precision.

Create separate layers for geography, date and source, leaders, names, and optional archival detail. Bind markers to map-space anchors and counter-scale screen-space labels as needed. Register two or more visible landmarks after a scale change, using additional non-collinear landmarks when fitting a 2D transform. Animate one operation at a time. Over a six-second insert at 24 fps, try frames [0,24) for orientation, [24,48) for the camera to settle, [48,96) for labels keyed to the narration and [96,144) for the completed view. Retime to the actual utterance. A growing leader is a graphic pointer, with no arrowhead or travel icon. Hold all entered names until the clause finishes.

Independent review: at 360 px wide and in grayscale, can the viewer identify the named region, read the event date and tell a 1776 locator from evidence of borders in 1765? Check first/middle/last and full-speed movement for label collisions, sliding anchors, crop pop, missed accents, jagged diagonals and hidden river or coast. Ask aloud what the colored region means. If a viewer answers that the Company owned all this land after the grant, revise symbology before polishing.

Source: [R5](https://www.youtube.com/watch?v=-8pCO_qN9VE&t=79s) · [Project preproduction source and asset mapping](../DIR-05C-PREPROD-PACKAGE-2026-11-27.md)
