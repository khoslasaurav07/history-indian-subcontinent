"use strict";

const { execFile } = require("node:child_process");
const { promisify } = require("node:util");
const { realpathSync } = require("node:fs");
const path = require("node:path");
const { selectSections, refDisposition } = require("./handoff_sync_pilot.cjs");
const exec = promisify(execFile);
const root = "D:\\history-indian-subcontinent";
const repo = "khoslasaurav07/history-indian-subcontinent";
const director = "director/pilots/DIR-05/";
const A = "DIR-05C-SLICE · repairs closed by creator · 2026-11-29";
const Aqa = "DIR-05C-SLICE v4 · independent findings returned to MAIN";
const Aeff = "DIR-05C-SLICE v4 · review-efficiency pilot · 2026-11-29";
const cases = {
  A: {
    sha: "9650a0ad0289a5537da4a9e498a72b2cbc66c4e1", localObject: true,
    state: [A, Aeff, Aqa], handoff: [A, Aeff, Aqa],
    evidence: [director + "DIR-05C-SLICE-FOUR-CUT-RCA.md",
      director + "DIR-05C-SLICE-REVIEW-HANDOFF-v4.md"],
    laterLesson: { id: "L014", revision: "89cedf17e29ee4531ca67fc045c8ccc0a051c80e" },
    task: ["Bengal repair loop closed at v4", "Bengal v4 · Independent QA return to MAIN",
      "Bengal v4 · MAIN correction after the closing-shot QA handoff"],
    gate: "427f022467708172998dc3dee728837c", source: "DIR-05C-SLICE"
  },
  B: {
    sha: "89cedf17e29ee4531ca67fc045c8ccc0a051c80e",
    state: ["History visual baseline approved · 2026-11-30", "Last integrated march and coin trial · 2026-11-30"],
    handoff: ["Current restart · history visual strategy v2.7 · 2026-11-30", "Final integrated MP4 and channel review · 2026-11-30"],
    evidence: ["research/river-path-sharp-20261130-v1/final-march-coin-20261130-v1/STAGE-CHECKPOINT.md"],
    task: ["History visual method decided", "Final integrated march and payment trial"],
    gate: "429f02246770814ab892eca804531882", source: "DIR-05C-FINAL-MARCH-COIN-V1"
  },
  C: {
    sha: "5c769bd1dc3e22adababb054a2f97959378312f1",
    state: ["CURRENT · 3D laboratory and animated 3D production cancelled · 2026-12-06"],
    handoff: ["CURRENT HANDOFF · 3D-motion work cancelled · 2026-12-06"],
    evidence: ["strategy/POST-3D-ROADMAP-2026-12-06.md"],
    task: ["3D laboratory and animated 3D production cancelled"]
  }
};

async function git(...args) {
  const r = await exec("git", ["--no-optional-locks", ...args], {
    cwd: root, encoding: "utf8", windowsHide: true, maxBuffer: 4 * 1024 * 1024, timeout: 20000
  });
  return r.stdout;
}

async function getText(url) {
  const response = await fetch(url, { signal: AbortSignal.timeout(20000) });
  if (!response.ok) throw new Error("GitHub read failed: " + response.status + " " + url);
  return response.text();
}

async function checkout() {
  if (path.resolve(realpathSync(root)).toLowerCase() !== root.toLowerCase()) throw new Error("Unexpected checkout path");
  const [top, head, status, remote, tracked] = await Promise.all([
    git("rev-parse", "--show-toplevel"), git("rev-parse", "HEAD"), git("status", "--porcelain=v1", "-z"),
    git("ls-remote", "origin", "refs/heads/main"), git("diff", "--name-only", "-z", "HEAD")
  ]);
  if (path.resolve(top.trim()).toLowerCase() !== root.toLowerCase()) throw new Error("Unexpected repository");
  const live = remote.trim().split(/\s+/)[0];
  const disposition = refDisposition(head.trim(), live, status);
  if (disposition === "unknown-ref") throw new Error("Missing live or local ref");
  const result = { head: head.trim(), live, disposition, status: status.split("\0").filter(Boolean) };
  if (head.trim() !== live) {
    const compare = JSON.parse(await getText("https://api.github.com/repos/" + repo + "/compare/" + head.trim() + "..." + live));
    const incoming = (compare.files || []).flatMap(file => [file.filename, file.previous_filename].filter(Boolean));
    const local = tracked.split("\0").filter(Boolean);
    const untracked = result.status.filter(line => line.startsWith("?? ")).map(line => line.slice(3));
    result.trackedOverlap = local.filter(file => incoming.includes(file));
    result.untrackedOverlap = untracked.filter(file => incoming.some(remoteFile =>
      remoteFile === file || (file.endsWith("/") && remoteFile.startsWith(file))));
    result.ahead = compare.ahead_by;
    result.comparisonIncomplete = !Array.isArray(compare.files) || compare.files.length >= 300;
  }
  return result;
}

async function runGit(id, mode, show) {
  const spec = cases[id];
  if (!spec || !["full", "compact"].includes(mode)) throw new Error("Usage: node replay_handoff_sync.cjs A|B|C full|compact [--show]");
  const names = ["director/STATE.md", "director/HANDOFF.md", ...spec.evidence];
  const started = performance.now();
  const lessonUrl = spec.laterLesson && "https://raw.githubusercontent.com/" + repo + "/" +
    spec.laterLesson.revision + "/director/LESSONS-LEARNED.md";
  const [worktree, lessonIndex, docs] = await Promise.all([checkout(), lessonUrl ? getText(lessonUrl) : null, Promise.all(names.map(name =>
    spec.localObject ? git("show", spec.sha + ":" + name) :
      getText("https://raw.githubusercontent.com/" + repo + "/" + spec.sha + "/" + name)))]);
  const sections = [spec.state, spec.handoff];
  const decisions = [];
  const packet = { revision: spec.sha, worktree, records: {} };
  if (lessonUrl) {
    const rows = lessonIndex.split(/\r?\n/).filter(row => row.startsWith("| " + spec.laterLesson.id + " ·"));
    if (rows.length !== 1) throw new Error("Missing or ambiguous later retest");
    packet.laterRetest = { source: lessonUrl, text: rows[0] };
  }
  for (const [index, name] of names.entries()) {
    let value = docs[index];
    if (index < 2 && mode === "compact") {
      const projection = selectSections(value, sections[index], { edge: "first" });
      decisions.push(projection.mode);
      value = projection.text;
    }
    packet.records[name] = value;
  }
  const payload = JSON.stringify(packet);
  return { id, mode, ms: Math.round(performance.now() - started), chars: payload.length,
    revision: spec.sha, live: worktree.live, head: worktree.head, disposition: worktree.disposition,
    overlap: worktree.trackedOverlap?.length, untrackedOverlap: worktree.untrackedOverlap?.length,
    comparisonIncomplete: worktree.comparisonIncomplete, ahead: worktree.ahead, decisions,
    ...(show ? { packet } : {}) };
}

if (require.main === module) {
  const action = process.argv[2];
  const operation = action === "--checkout" ? checkout() :
    action === "--list-cases" ? Promise.resolve(cases) : runGit(action, process.argv[3], process.argv[4] === "--show");
  operation
    .then(result => console.log(JSON.stringify(result)))
    .catch(error => { console.error(error.message); process.exitCode = 1; });
}
module.exports = { cases, runGit };
