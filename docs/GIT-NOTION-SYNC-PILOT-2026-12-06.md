# Git and Notion handoff pilot

**Decision on December 6, 2026: keep the pilot opt-in.** Across three historical handoffs, the compact reader reduced the median Git and Notion response prepared for the model by **94.3%**. Median wall time for the read phase increased from **3.238 s to 3.425 s**. The rollout threshold requires 30% lower end-to-end sync time and intact approvals and QA. Live production write latency and provider billing telemetry were unavailable. [Original pilot criteria](GIT-NOTION-SYNC-RCA-2026-12-06.md) · [Per-run measurements](GIT-NOTION-SYNC-PILOT-2026-12-06.json)

## Measured results

| Historical handoff | Full → compact response, characters | Full → compact Git token estimate | Full → compact read time |
|---|---:|---:|---:|
| A. Bengal v4 repair closeout | 434,409 → 26,330 | 59,352 → 4,366 | 4.172 → 6.454 s |
| B. History visual strategy decision | 463,183 → 23,465 | 66,612 → 3,777 | 3.874 → 4.391 s |
| C. December 6 lab cancellation | 466,857 → 206,105 | 69,087 → 3,630 | 2.960 → 3.200 s |
| **Pooled median** | **463,183 → 26,330** | **66,612 → 3,777** | **3.238 → 3.425 s** |

Each case used its original Git revision and live Notion reads. Each arm ran twice, with the order reversed on the second pass. Per-case times are the median of two observations. The pooled time is the median of six observations per mode. Both arms performed the same live ref, checkout, incoming-path and applicable review checks. They read the same pinned evidence. The full arm returned both checkpoint files and the entire director task. Both paths ran Git and Notion concurrently. The clock includes tool dispatch, shell startup, remote calls and packet preparation. The benchmark counted the complete packets before emitting a short measurement summary. It did not send twelve full packets to a model. No new production handoff or paid media generation took place.

Character counts measure serialized packet length in JavaScript. The Git-only token estimates come from the shell tool's pre-truncation token counter in a separate payload-only read. The median reduction was **62,835 estimated Git tokens** per packet (94.3%). The Notion connector did not expose token usage. Billed input, cached input, output and reasoning tokens are unknown. The raw data separates Git time, Notion time and individual connector calls. Network caches were uncontrolled and each Git arm used a fresh process.

**Why elapsed time stayed high.** The resume path still downloads the full Notion task before extracting relevant sections. In C the requested checkpoint was absent, so the full page also reached the output packet. Both arms still check the remote ref and inspect overlapping paths. Case A had a 9.417 s compact observation. The small sample does not establish the cause of that delay. A separate warm status-only SQL lookup returned the correct ID, name and status in 0.551 s and 178 output characters. It cannot answer a resume or approval question.

## Approval and QA verification

An independent reviewer first established expected outcomes from the full records, then compared the compact outputs. The first pass caught a missing L014 lesson ID and incomplete validation of discussion bodies. The corrected reader returns the later L014 row with its own source revision and evidence link. It checks complete, nonempty comment bodies against declared counts and holds on missing or partial discussion results. The reviewer returned a scoped pass for historical read-only replay. Seven automated regression tests passed.

| Case | Evidence retained and disposition |
|---|---|
| A | The creator closed v4 repairs. MAIN retained the cut as internal evidence. The face crop remained ADJUST. Independent QA's sound-on STOP, phone/credit retests, single used repair, exact CFR hash and publication hold survived. The live historical release row said Approved, with blank Human Comments. Its discussions endpoint gave no count or text, so a dependent action remains held. [Historical closeout](https://github.com/khoslasaurav07/history-indian-subcontinent/commit/9650a0ad0289a5537da4a9e498a72b2cbc66c4e1) · [V4 review row](https://app.notion.com/p/427f022467708172998dc3dee728837c) |
| B | The Human Comments property was blank. The complete creator discussion supplied the 2D/maps/diagrams decision. The packet retained the exact final trial, one used attempt and zero remaining, payment-only Gemini scope, asset restrictions, and waiver limited to that trial. MAIN owns separately released follow-on planning. [Strategy handoff](https://github.com/khoslasaurav07/history-indian-subcontinent/commit/89cedf17e29ee4531ca67fc045c8ccc0a051c80e) · [Creator discussion](https://app.notion.com/p/429f02246770814ab892eca804531882?d=429f0224677080e1beb8001c12e82010) |
| C | Live main cancelled the moving-3D lab and preflights. MAIN owns bounded non-3D planning. The older Notion task still said In progress and lacked the cancellation. The lookup expanded to the full task. The Git decision governs and grants no production or spending authority. Local HEAD was 17 commits behind with 18 tracked paths overlapping incoming changes. Nine untracked entries also had a potential incoming path match, including whole directories. [Canonical cancellation](https://github.com/khoslasaurav07/history-indian-subcontinent/commit/5c769bd1dc3e22adababb054a2f97959378312f1) · [Operational task](https://app.notion.com/p/424f022467708179adf6c68accdeb1a0) |

**Write and retry verification.** The real local measurement file was created exclusively once. The test injected a lost acknowledgement after closing the file. The first run reported unknown (2.152 s). A fresh read verified the exact contents (0.946 s), and another repeat skipped the write (1.012 s). Its SHA-256 is `da64197c272c1ac6dc747e2de7747b025ed92cbcb61f76e821573994963c9b4f`. A separate three-destination test recovered a partial checkpoint, wrote only the pending destination, and rejected a conflicting payload for the same key. The local evidence file and test doubles provide no timing for a production Git push or Notion update.

## Running the pilot

From the repository root in PowerShell, these commands check the live checkout, replay one compact Git packet, and run the regression tests. Replace B with A or C for the other pinned handoffs. Omitting `--show` returns only the measurement summary.

```powershell
node production/scripts/director/replay_handoff_sync.cjs --checkout
node production/scripts/director/replay_handoff_sync.cjs B compact --show
node --test production/scripts/director/test_handoff_sync.cjs
```

For the paired comparison, run this in Codex `functions.exec` from the project root using the connected Notion workspace and the reviewed local source. It returns per-arm timings, sizes, capture status and fallbacks. Source records remain read-only.

```javascript
const source = await tools.exec_command({
  cmd: "Get-Content -Raw -LiteralPath production/scripts/director/measure_handoff_sync.js",
  max_output_tokens: 3500
});
if (source.exit_code !== 0) throw Error("Cannot read measurement runner");
const runner = { exports: {} };
Function("module", source.output)(runner);
text(await runner.exports(tools));
```

The [reader](../production/scripts/director/handoff_sync_pilot.cjs) exposes a status-only lookup, task and review reads, and verified checkpoint retries. For a live resume, omit the historical replay option. First or changed Notion task versions require a full read. Matching versions may use the identified current section. Review-dependent actions always require fresh reads of both surfaces. On an incomplete capture, retrieve missing discussions and older pages through the existing review workflow, or hold the dependent action. Before a shared write the owner checks the current Git ref, local edits and latest target contents. The retry helper requires an authoritative read and a single designated writer or conditional insert. The pilot installs no global write adapter.

## Conditions for wider use

MAIN owns the next measurement at an already-authorized operational handoff. First verify a genuinely clean, same-ref checkout. All three replays used the same dirty workstation, and only the regression test exercised clean-ref behavior. At the next real checkpoint, time a necessary Git write, Notion update and both verification reads, including conflict or retry handling if encountered. Preserve exact gate and QA evidence. A short current-task pointer on the existing Notion task is worth testing if fetching its historical body still dominates resume time.

Broader adoption requires at least 80% fewer median response characters, at least 30% lower median end-to-end sync time across comparable handoffs, and independent agreement on every hold, decision and next owner. Until then, other agents use the existing session protocol. The checkout owner's local edits and the project's operational records remain available for reconciliation.
