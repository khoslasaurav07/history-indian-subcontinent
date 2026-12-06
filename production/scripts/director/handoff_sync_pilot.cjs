"use strict";

// Read-only projections. A compact packet is evidence for a human/agent decision.
// It never grants a release or substitutes for independent review.
function selectSections(source, headings, { edge, replay = false } = {}) {
  const fallback = reason => ({ mode: "full", reason, text: source });
  if (!source || !headings?.length || new Set(headings).size !== headings.length) {
    return fallback("No unique section contract");
  }
  const marks = [];
  let fence = "";
  for (const line of source.matchAll(/^(?:## ([^\r\n]+)| {0,3}(`{3,}|~{3,})([^\r\n]*))\r?$/gm)) {
    if (line[2]) {
      if (!fence) fence = line[2];
      else if (line[2].startsWith(fence) && !line[3].trim()) fence = "";
    } else if (!fence) marks.push(line);
  }
  if (fence) return fallback("Unclosed Markdown fence");
  if (!replay && !["first", "last"].includes(edge)) return fallback("Current boundary required");
  const boundary = edge === "last" ? marks.at(-1) : marks[0];
  if (edge && !headings.includes(boundary?.[1])) return fallback("Current boundary changed");
  const selected = [];
  for (const heading of headings) {
    const matches = marks.filter(mark => mark[1] === heading);
    if (matches.length !== 1) return fallback("Missing or ambiguous heading: " + heading);
    const index = marks.indexOf(matches[0]);
    selected.push(source.slice(matches[0].index, marks[index + 1]?.index).trimEnd());
  }
  const preamble = source.slice(0, marks[0].index).trim();
  return { mode: "sections", text: [preamble, ...selected].filter(Boolean).join("\n\n") };
}

function refDisposition(local, live, status) {
  if (![local, live].every(ref => /^[0-9a-f]{40}$/.test(ref))) return "unknown-ref";
  if (local !== live) return status.trim() ? "diverged-snapshot-with-local-work" : "inspect-incoming";
  return status.trim() ? "same-ref-inspect-local-work" : "same-ref";
}

function incompletePage(page) {
  return !page.text || page.truncated || page.unknown_block_count > 0 ||
    page.unknown_block_ids?.length > 0 || /<(?:truncated|unknown)(?:\s|\/?>)/i.test(page.text);
}

function pageProperties(page) {
  const match = page.text?.match(/<properties>\s*([\s\S]*?)\s*<\/properties>/);
  if (!match) return null;
  try { return JSON.parse(match[1]); } catch { return null; }
}

function taskPacket(page, headings, options) {
  const body = page.text?.match(/<content>([\s\S]*?)<\/content>/);
  const properties = pageProperties(page);
  if (!body || !properties || incompletePage(page)) {
    return { mode: "inspect", reason: "Incomplete page or properties", page };
  }
  const section = selectSections(body[1], headings, options);
  if (section.mode === "full") return { mode: "full", reason: section.reason, page };
  return { id: page.id, edited: page.page_last_edited_at, properties, ...section };
}

function reviewEvidence(page, comments, expectedPage, expectedSource) {
  const properties = pageProperties(page);
  const xml = comments.text || "";
  const root = xml.match(/<discussions\b[^>]*>/)?.[0] || "";
  const attr = (tag, name) => {
    const match = tag.match(new RegExp('\\b' + name + '="(\\d+)"'));
    return match ? Number(match[1]) : null;
  };
  const threads = [...xml.matchAll(/(<discussion\b[^>]*>)([\s\S]*?)<\/discussion>/g)];
  const total = attr(root, "total-count");
  const shown = attr(root, "shown-count");
  const preview = page.text?.match(/<page-discussions\b[^>]*>/)?.[0];
  const partial = !/^\s*<discussions\b[^>]*>[\s\S]*<\/discussions>\s*$/.test(xml) ||
    total === null || total !== shown || shown !== threads.length ||
    threads.length !== (xml.match(/<discussion\b/g) || []).length ||
    (preview && attr(preview, "discussion-count") > total) ||
    threads.some(([, tag, body]) => {
      const count = attr(tag, "comment-count");
      const messages = [...body.matchAll(/<comment\b[^>]*>([\s\S]*?)<\/comment>/g)];
      return count === null || count !== attr(tag, "total-comment-count") ||
        count !== messages.length || messages.some(m => !m[1].trim()) ||
        count !== (body.match(/<comment\b/g) || []).length;
    }) ||
    /next-cursor=|<omitted-discussion|omitted-truncated="true"/.test(xml);
  const fieldsPresent = properties && typeof properties["Human Comments"] === "string" &&
    properties["Review Status"] && properties["Source ID"] === expectedSource;
  const captured = page.id === expectedPage && fieldsPresent && !incompletePage(page) && !partial;
  // Preserve exact values, full page and discussion text even on the fallback path.
  return { capture: captured ? "both-surfaces-returned" : "incomplete-hold",
    page, comments };
}

// The caller supplies a single-owner destination with a create-if-absent or
// conditional write. A live Notion append has no atomic conditional write.
// Restrict that adapter to one designated writer, with a fresh read on retry.
async function checkpointOnce(key, body, surfaces) {
  const result = {};
  for (const [name, surface] of Object.entries(surfaces)) {
    try {
      const before = await surface.read(key);
      if (before === body) { result[name] = "already-verified"; continue; }
      if (before !== null) { result[name] = "conflict"; break; }
      await surface.insertIfAbsent(key, body);
      result[name] = (await surface.read(key)) === body ? "verified" : "unverified";
    } catch {
      result[name] = "unknown-after-error";
    }
    if (result[name] !== "verified") break;
  }
  for (const name of Object.keys(surfaces)) result[name] ??= "pending";
  return result;
}

const taskId = "424f022467708179adf6c68accdeb1a0";

// Adapter methods return the connector's parsed page and comments objects.
// Resume needs the task body. A status-only SQL result cannot stand in for it.
async function readNotion(spec, mode, adapter, { replay = false, reviewedTaskVersion } = {}) {
  if (!["full", "compact"].includes(mode)) throw new Error("Unknown read mode");
  const calls = [adapter.page(taskId, false)];
  if (spec.gate) calls.push(adapter.page(spec.gate, true), adapter.comments(spec.gate));
  const [task, gate, comments] = await Promise.all(calls);
  if (task.id !== taskId) throw new Error("Unexpected task page");
  const canProject = replay || (reviewedTaskVersion && reviewedTaskVersion === task.page_last_edited_at);
  const taskResult = mode === "compact" && canProject ?
    taskPacket(task, spec.task, replay ? { replay: true } : { edge: "last" }) :
    { mode: "full", reason: canProject ? undefined : "Read full task at new or unknown version", page: task };
  const packet = { task: taskResult };
  if (spec.gate) packet.review = reviewEvidence(gate, comments, spec.gate, spec.source);
  return packet;
}

// Status is a separate entry point. Validate the connected Tasks schema first.
async function readStatus(adapter) {
  const url = "https://app.notion.com/p/" + taskId;
  try {
    const response = await adapter.status(url);
    const rows = response.results;
    if (!response.has_more && rows?.length === 1 && rows[0].url === url &&
        rows[0]["Task name"] && rows[0].Status) return { mode: "status", row: rows[0] };
  } catch { /* Direct page lookup also works on connections without SQL. */ }
  const page = await adapter.page(taskId, false);
  if (page.id !== taskId) throw new Error("Unexpected task page");
  return { mode: "full", reason: "Status lookup unavailable", page };
}

module.exports = { selectSections, refDisposition, taskPacket, reviewEvidence, checkpointOnce, readNotion, readStatus };
