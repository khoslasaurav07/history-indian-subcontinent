// Run in the Codex functions.exec environment with the connected Notion tools.
// Only measurement summaries leave this adapter. Source records are read-only.
async function measureHandoffSync(tools) {
  const directory = "production/scripts/director/";
  const cli = directory + "replay_handoff_sync.cjs";
  const [library, config] = await Promise.all([
    tools.exec_command({ cmd: "Get-Content -Raw -LiteralPath " + directory + "handoff_sync_pilot.cjs", max_output_tokens: 6000 }),
    tools.exec_command({ cmd: "node " + cli + " --list-cases", max_output_tokens: 2000 })
  ]);
  if (library.exit_code !== 0 || config.exit_code !== 0) throw Error("Cannot load local pilot");
  const local = { exports: {} };
  // Evaluate only the project's reviewed local helper. Connector text stays data.
  Function("module", library.output)(local);
  const cases = JSON.parse(config.output);
  const order = ["A full", "A compact", "B compact", "B full", "C full", "C compact",
    "C compact", "C full", "B full", "B compact", "A compact", "A full"];
  const runs = [];
  for (const arm of order) {
    const [id, mode] = arm.split(" ");
    const calls = [];
    async function response(operation, request) {
      const t = Date.now();
      const value = await request();
      const raw = value.content.map(block => block.text || "").join("");
      calls.push({ operation, ms: Date.now() - t, chars: raw.length });
      if (value.isError) throw Error("Failed Notion " + operation);
      return JSON.parse(raw);
    }
    const adapter = {
      page: (id, discussions) => response(discussions ? "review" : "task",
        () => tools.mcp__codex_apps__notion_fetch({ id, include_discussions: discussions })),
      comments: id => response("comments", () => tools.mcp__codex_apps__notion_notion_get_comments({
        page_id: id, include_resolved: true
      }))
    };
    const start = Date.now();
    const [git, notion] = await Promise.allSettled([
      tools.exec_command({ cmd: "node " + cli + " " + id + " " + mode,
        sandbox_permissions: "require_escalated", prefix_rule: ["node", cli],
        justification: "May I run the read-only handoff replay against the live Git ref and pinned evidence?",
        max_output_tokens: 400 }).then(r => {
        if (r.exit_code !== 0) throw Error(r.output);
        return JSON.parse(r.output);
      }),
      local.exports.readNotion(cases[id], mode, adapter, { replay: true }).then(packet => ({
        ms: Date.now() - start, chars: JSON.stringify(packet).length, taskMode: packet.task.mode,
        gate: packet.review?.capture || null, calls
      }))
    ]);
    if (git.status === "rejected" || notion.status === "rejected") {
      return { complete: false, failedArm: arm, runs, reason: String(git.reason || notion.reason) };
    }
    runs.push({ id, mode, wallMs: Date.now() - start, git: git.value, notion: notion.value });
  }
  return { complete: true, runs };
}

module.exports = measureHandoffSync;
