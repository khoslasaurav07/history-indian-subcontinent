"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const { selectSections, refDisposition, taskPacket, reviewEvidence, checkpointOnce,
  readNotion, readStatus } = require("./handoff_sync_pilot.cjs");

test("live refs, untracked changes, stale cached refs and missing live data", () => {
  const a = "a".repeat(40), b = "b".repeat(40);
  assert.equal(refDisposition(a, a, ""), "same-ref");
  assert.equal(refDisposition(a, a, "?? candidate.mov"), "same-ref-inspect-local-work");
  assert.equal(refDisposition(a, b, ""), "inspect-incoming");
  assert.equal(refDisposition(a, b, "MM director/STATE.md"), "diverged-snapshot-with-local-work");
  assert.equal(refDisposition(a, "", ""), "unknown-ref");
});

test("exact sections preserve preamble, holds and nested headings", () => {
  const s = "# State\nStanding hold\n## Current\nOne attempt\n### QA\nSTOP\n## History\nOld";
  const result = selectSections(s, ["Current"], { edge: "first" });
  assert.match(result.text, /Standing hold[\s\S]*One attempt[\s\S]*STOP/);
  assert.doesNotMatch(result.text, /Old/);
  for (const source of [s + "\n## Current\nOther", "## Newly reassigned\n" + s, s.replace("## Current", "## Changed")]) {
    assert.equal(selectSections(source, ["Current"], { edge: "first" }).text, source);
  }
  const example = s + "\n```md\n## Current\n```";
  assert.equal(selectSections(example, ["Current"], { edge: "first" }).mode, "sections");
  assert.equal(selectSections(example.slice(0,-3), ["Current"], { edge: "first" }).mode, "full");
});

const taskId = "424f022467708179adf6c68accdeb1a0";
const task = { id: taskId, page_last_edited_at: "v2", text:
  '<properties>{"Status":"In progress"}</properties><content>\n## Prior\nX\n## Current\nHOLD\n</content>' };
test("resume reads the full task on an unknown version and refuses incomplete content", async () => {
  const adapter = { page: async () => task };
  const spec = { task: ["Current"] };
  assert.equal((await readNotion(spec, "compact", adapter)).task.mode, "full");
  assert.equal((await readNotion(spec, "compact", adapter, { reviewedTaskVersion: "v1" })).task.mode, "full");
  assert.equal((await readNotion(spec, "compact", adapter, { reviewedTaskVersion: "v2" })).task.mode, "sections");
  assert.equal(taskPacket({ ...task, unknown_block_count: 1 }, ["Current"], { edge: "last" }).mode, "inspect");
});

test("status query failure or unrelated row falls back to the exact task", async () => {
  const page = async () => task;
  assert.equal((await readStatus({ page, status: async () => { throw Error("quota"); } })).mode, "full");
  assert.equal((await readStatus({ page, status: async () => ({ results: [{ url: "other" }] }) })).mode, "full");
  const status = async url => ({ results: [{ url, "Task name": "Director", Status: "In progress" }], has_more: false });
  assert.equal((await readStatus({ page, status })).mode, "status");
});

test("discussion-only decisions survive and incomplete discussions hold", () => {
  const page = { id: "gate", text: '<properties>{"Human Comments":"","Source ID":"case","Review Status":"Resolved"}</properties>' };
  const xml = '<discussions total-count="1" shown-count="1"><discussion comment-count="1" total-comment-count="1"><comment id="c">Hold for review</comment></discussion></discussions>';
  const check = text => reviewEvidence(page, { text }, "gate", "case");
  assert.equal(check(xml).capture, "both-surfaces-returned");
  assert.equal(check(xml).comments.text, xml);
  for (const broken of ["", xml.replace(/<comment id.*?<\/comment>/,""), xml.replace("Hold for review",""),
    xml.replace("</discussions>",""), xml.replace('total-comment-count="1"','total-comment-count="3"'),
    xml.replace('shown-count="1"','shown-count="0"'), xml.replace('id="c"','id="c" next-cursor="older"')]) {
    assert.equal(check(broken).capture, "incomplete-hold");
  }
  assert.equal(reviewEvidence(page, { text: xml }, "wrong", "case").capture, "incomplete-hold");
  assert.equal(reviewEvidence(page, { text: xml }, "gate", "wrong").capture, "incomplete-hold");
});

test("a committed write with a lost acknowledgement is verified before any retry", async () => {
  function destination(failAfterCommit) {
    const entries = new Map();
    let inserts = 0;
    return { read: async k => entries.has(k) ? entries.get(k) : null,
      insertIfAbsent: async (k, body) => {
        if (entries.has(k)) throw Error("concurrent record");
        entries.set(k, body);
        inserts++;
        if (failAfterCommit) throw Error("lost reply");
      }, count: () => inserts };
  }
  const surfaces = { Git: destination(false), Notion: destination(true), handoff: destination(false) };
  assert.deepEqual(await checkpointOnce("A/v4", "STOP", surfaces),
    { Git: "verified", Notion: "unknown-after-error", handoff: "pending" });
  assert.deepEqual(await checkpointOnce("A/v4", "STOP", surfaces),
    { Git: "already-verified", Notion: "already-verified", handoff: "verified" });
  assert.deepEqual(Object.values(await checkpointOnce("A/v4", "STOP", surfaces)), Array(3).fill("already-verified"));
  assert.equal((await checkpointOnce("A/v4", "PASS", surfaces)).Git, "conflict");
  assert.deepEqual(Object.values(surfaces).map(s => s.count()), [1, 1, 1]);
});

test("the measurement runner exercises both orders and keeps partial run failures", async () => {
  const measure = require("./measure_handoff_sync.js");
  const config = { A: { task: ["Current"] }, B: { task: ["Current"] }, C: { task: ["Missing"] } };
  const source = require("node:fs").readFileSync(require.resolve("./handoff_sync_pilot.cjs"), "utf8");
  let arm = 0, failAt = 0;
  const tools = {
    exec_command: async ({ cmd }) => {
      if (cmd.startsWith("Get-Content")) return { exit_code: 0, output: source };
      if (cmd.endsWith("--list-cases")) return { exit_code: 0, output: JSON.stringify(config) };
      if (++arm === failAt) return { exit_code: 1, output: "remote unavailable" };
      return { exit_code: 0, output: '{"chars":123}' };
    },
    mcp__codex_apps__notion_fetch: async () => ({ content: [{ text: JSON.stringify(task) }] })
  };
  const passed = await measure(tools);
  assert.equal(passed.complete, true);
  assert.equal(passed.runs.length, 12);
  assert.equal(passed.runs[5].notion.taskMode, "full");
  assert.deepEqual(passed.runs.slice(6).map(r => [r.id, r.mode]),
    passed.runs.slice(0, 6).reverse().map(r => [r.id, r.mode]));
  arm = 0; failAt = 3;
  const interrupted = await measure(tools);
  assert.equal(interrupted.complete, false);
  assert.equal(interrupted.runs.length, 2);
});
