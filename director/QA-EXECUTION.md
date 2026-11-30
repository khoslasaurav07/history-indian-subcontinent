# QA Head — incremental technical validation (QA-01 capability increment)

## Current operating policy — delegated production loop (DIR-D019, 2026-11-27)

Creator directs MAIN involvement only for executive decisions or stage-end clearance, not every Film Director/QA handoff. Reporting hierarchy remains Executive Producer → MAIN → Film Director and QA Head; Independent QA Supervisor retains independent oversight and reports QA engineering/escalations to QA Head. **Routine candidate loop is Film Director ↔ Independent QA Supervisor directly**: Supervisor independently inspects content and issues scoped PASS/ADJUST/STOP; Film Director may correct and proceed to the next preauthorized step on scoped clearance or explicit creator waiver, within cumulative stage limits. Record all findings, waivers, evidence and handoffs in shared records; no self-certification. QA Head owns QA standards/tooling and handles genuine detector/tool issues, disputed or material QA risks and stage-level review when necessary, not mandatory serial signoff on each asset. MAIN receives a consolidated completed stage package or a material executive escalation (scope/budget/rights/historical/approval conflict, exhausted cap, unresolved material risk, genuine blocker). Ordinary plans, previews, fixes, audio/shot/assembly intermediate checkpoints do not require MAIN approval or creator chat relay when inside an authorized stage. Creator-reserved approvals still apply through existing Notion queue; verify both Human Comments and discussions, batch reviews, do not invent approvals. Do not bypass mandatory evidence, rights, historical accuracy, spend, final lock/publication or file-safety gates. Stage authority may authorize sequential dependent tasks and one bounded revision without additional MAIN releases; agents stop at stage boundary or executive escalation. No agent-launch capability inferred; local executing roles verify sync and permissions. This current policy supersedes conflicting DIR-D013 serial routing wording; preserve historical records and earlier evidence. MAIN checkpoint summaries remain concise with task/owner/status/next recipient/blockers.


Status: Increment 1 smoke tests and SDK dry-run passed in DIR-02E V11; V11 was rejected. Increment 2 implemented, local replay pending. See [QA Increment 2](QA-INCREMENT-2.md). This is an operational extension of V0.2, not a new director milestone or approval. Creator assigned QA Head (ChatGPT) ownership of reusable QA engineering and integration; independent Quality Supervisor executes footage QA and returns scoped evidence/verdict directly to Film Director inside authorized stages; QA Head handles tooling and material escalations, MAIN receives stage-end clearance or executive escalation. Existing G02, v2.5 and DIR-02E scope/gates remain controlling.

For a character or environment revision, apply the [reconstruction review checks](../production/templates/AI-FILM-DIRECTOR-V02-VISUAL-INTELLIGENCE.md#performance-contact-and-environment-in-reconstructions). Keep engineering clearance scoped to what was measured. The Independent QA Supervisor records the complete picture's creative verdict, observed failures and any missing viewing coverage.

## Evidence-driven workflow
1. Verify local/remote SHA, media hashes and exact frame numbering. Preserve all originals. Reuse previous evidence only when scope and hash match. Run existing FFmpeg/decode/audio and sign-flip metrics; treat pixel changes during camera motion as candidates, not defects or exoneration.
2. Use read-only scene inventory and explicit contracts (object identities, static invariants, intended motion, selected collision pairs). Compare actual material/UV/projection identities against references, not only first-frame consistency. Review every relevant evaluated frame; no render required. Use targeted diagnostic passes if evidence demands them. Do not modify the production scene during independent QA.
3. Review cheap full-timeline motion previews before expensive rendering in subsequent production tasks; full-rate playback is distinct from model sampling. Preview at final renderer settings for shader-sensitive defects, and isolate one variable before correction. Three cheap attempts per method or stricter task cap; no automatic regeneration from QA.
4. Gemini provides sampled perception. Use 1 fps for broad semantic screening, 4 fps for motion screening and 8 fps when brief action or contact warrants it. The 8 fps request path completed a live Bengal review on November 29, 2026. Per-frame sampling timestamps remain unverified. Higher rates need a capability check. Use blind technical review first, then contract-informed localization if warranted. Use native frames, scene data and full-speed viewing to judge motion, physical contact and creative quality. Record actual listening coverage independently.
5. Record report evidence, actual/null cost/time/token usage, limitations and scores/null using existing rubric and score_review.mjs. Return GO_CANDIDATE_ONLY only if applicable gates and evidence allow; otherwise ADJUST/STOP/blocked. No new approvals/holds changes, no production changes during independent comparison.

## Local use (from authorized repository root)
First confirm exact local Blender executable, installed SDK, repository state and existing Gemini test utility. Do not install or upgrade system packages; use the existing environment. The adapter below is a new implementation of the tested inline+FPS method, not a claim that the untracked test script has been inspected or migrated.

Scene inventory (no render, no save):
```powershell
& $blender -b $blend --python-exit-code 2 --python production/scripts/blender/qa_scene.py -- --inventory --output $newInventory
```
Use inventory to write a versioned JSON contract under generated/validation: {"start":1,"end":204,"objects":["actual names"],"static":["actual fixed object names"],"collision_pairs":[["actual moving cover","actual wall"]]}.
Select relevant bricks/floor, covers, soil, projector and camera. Static excludes intended animated objects; explicit contact pairs must both be meshes. Evaluate whole 1–204, examine 70–95 (plus adjacent frames). Contacts are candidates only; first-frame consistency does not prove historical or visual correctness. Inspect shader/image assignment and projected UV on suspected surfaces.
```powershell
& $blender -b $blend --python-exit-code 2 --python production/scripts/blender/qa_scene.py -- --contract $contract --output $newReport
```

Gemini dry run (no API call):
```powershell
python production/scripts/director/qa_gemini_video.py --video $video --model gemini-4-hydrogen --fps 4 --mode technical --cache-dir $qaCache
```
Use exact verified local model/config. Cache keyed by bytes hash, prompt, model, FPS, mode and output limit; cached observations are not independent evidence if shared. Whole supplied MP4 by default; optional native start/end offsets added in Increment 2, live behavior still unverified. For targeting, create new versioned local clips with frame-accurate mapping and retain source hash, offsets and actual decoded coverage. Never overwrite or delete. Inline cap 12 MB. No Files API upload.

**Standing Gemini video QA approval, reaffirmed by the Executive Producer on 2026-11-29.** Run Gemini when needed to inspect project video, including its sound, under the project's applicable spending limits. Cite the standing instruction in the runner's authorization field. Routine checks do not require another permission request. Use 8 fps for short action or contact checks when appropriate. Record the requested sampling rate, model, media identity, observations, actual usage and estimated cost. Follow up suspected brief defects on the native sequence. The USD 0.50 allowance for the single Bengal River V2 call is specific to that check.

The earlier DIR-02E prototype had a zero-new-spend restriction and required an individually approved call. Its restriction belonged to that assignment. Keep calls bounded, reuse a result only for a matching source and configuration, and check billing before repeating an uncertain failure. Purchases, new providers and publication continue to follow their own approval rules.

## V11 immediate acceptance evidence
- Raw Blender 204 frames from frames_v2; assembled 492 at 24fps. Under 1-based source indexing and unmodified 12s insertion, frame 70 starts 14.875s, frame 95 starts 15.9167s. Verify actual assembly mapping before citing.
- Creator reports a bottom brick appearing/disappearing at 70–95 and cover-colored rear/underlying brick surfaces. Compare against approved geometry and previous material assignment correction in hybrid v4. V11 report's camera-parallax sign-flips 60–72 do not resolve either report.
- Inspect original raw PNGs at native resolution through 69–96, then adjacent intervals and full sequence. Compare invariant object state, material slots/face assignments, UV/image mapping, fade values and BVH contact candidates. Classify likely cause vs proven cause; attach exact frames/object IDs. Existing V9–V10 QA-01–06 must remain in regression coverage.
- Existing independent QA report format and DIR-02E score rubric remain canonical; record unknowns. Do not generate V12, repair Blender or alter source media. Return bounded repair recommendations to Film Director; QA Head owns reusable validation changes.

## Validation status
Increment 1 local Blender fixture, SDK compatibility and dry-run were subsequently verified by the independent QA agent; see V11 report. No paid endpoint execution performed by QA Head. Increment 2 requires fresh local tests. Before trusting the utilities, run syntax checks, dry run and inventory; validate static-change and surface-contact behavior using a small controlled local fixture with expected clean/failing cases; verify a known static material mismatch by manual reference comparison. Check compatibility with installed SDK before any approved live call. Report failures without changing production scene. Do not claim a validated capability until actual evidence exists.

## Reproducible smoke tests (no paid calls)
Run from root, with Python bytecode writes disabled (`-B` or `PYTHONDONTWRITEBYTECODE=1`), and Blender in factory startup with auto-execution disabled, not the production blend:

```powershell
python -B production/scripts/director/test_qa_gemini_video.py
& $blender --background --factory-startup --disable-autoexec --python-exit-code 2 --python production/scripts/blender/test_qa_scene.py
```

Expected: Python unittest success and `QA_SCENE_FIXTURE_PASS`. These fixtures check selected contract primitives; they do not prove all Blender scenes, projection/material shaders, or audiovisual perception correct. The actual local run and report are required before claiming success. If a fixture fails, stop relying on that utility and return the trace to QA Head; do not patch production media or expand scope. Actual scene inventory/contract must use verified object names and relevant historical constraints.

## Increment 2 — pre-render regression gate
For explanatory reveals and repeated ambience, run [QA Increment 2](QA-INCREMENT-2.md). First replay the labeled V11 benchmark using the preserved scene/video; then use the same relevant rules or documented adapted contracts for the repaired candidate. Require actual detections on V11, adequate coverage on the candidate and no unresolved prohibited defects before recommending production-quality render. Do not substitute synthetic success or no-candidate output for actual regression evidence. This is a technical check, not final cinematic acceptance.

## Historical DIR-D013 reporting policy (superseded operationally by DIR-D019)

Executive Producer → MAIN Director Architect; Film Director and QA Head report to MAIN. Independent QA Supervisor reports to QA Head. Film Director routes **all produced content** (images, footage, audio, edits and other production candidates) first to Independent QA Supervisor, who independently inspects and returns evidence/verdict to QA Head. QA Head owns QA disposition and clearance; rejected or incomplete content returns to Film Director with bounded corrections. Only QA-cleared content and QA Head's explicit scope/limitations reach MAIN for integration or milestone disposition. Non-content plans, architecture, resource questions and routine discussions go directly Film Director → MAIN via shared handoff, without unnecessary QA routing. No self-certification, bypass of applicable gates, or implication of final creator/publication approval. This operational hierarchy supersedes conflicting routing descriptions in earlier records, without invalidating historical evidence or changing the six specialist functions, rights, human approvals or strategy. Every MAIN checkpoint includes a concise user-facing handoff summary: task ID, owner, deliverables, status (assigned vs executing vs cleared), next recipient and blockers. Persist the same summary in STATE/HANDOFF/Notion. Use GitHub/Notion for MAIN remote review; creator explicitly declined Work-agent use for this continuation. Never infer local Windows synchronization; local executing roles verify it before work.

