# Mandatory session protocol — prevent context loss

## At session start
- Re-read AGENTS and controlling strategy. Check remote main and local status; fetch and fast-forward only if safe. No reset/clean/forced checkout/force push, no deletion. Preserve dirty/diverged work and report conflicts; no implicit authority to discard. Record current source SHA and actual access.
- Read director README, architecture, roadmap, state, decisions, lessons, changelog, handoff, relevant role specs, task and episode ledgers. Read Notion task and both review comment surfaces. If inaccessible, record unknown and continue independent reversible work only. Reconcile newer evidence against state before acting.
- Identify chat scope, target milestone, current owner/active agent if known, approved boundaries, output paths, exact acceptance criteria and next task. Check Notion for duplicate/overlapping work; note active scope in task or durable handoff when starting consequential shared work. No stale snapshot overrides live feedback.
- Work on one meaningful slice; use existing canonical files, versioned new media, existing IDs. If another agent is active on overlapping files, coordinate scope and avoid overwriting; no assumption of atomic cross-service locking.

## During work
- Store material user decisions and exact review references, not only chat summaries. Major design changes require creator authorization; routine reversible work stays autonomous. Retain original architecture and roadmap until explicit approved change. Use Notion queue only for risk-based batched human gates.
- Evidence first: record what was actually read/watched/heard/run, concrete outputs, tests and missing capability. Use null/unknown, not zero for unmeasured metrics. Score footage only when evidence supports it. Keep history/rights/approval boundaries.
- Checkpoint at meaningful milestones (target choice, preview, rough cut, review, closeout), before changing workstream or ending a session. Do not commit every minor preview. Version media/reports; do not delete prior outputs. No context window reliance.

## At checkpoint / handoff
1. Save episode outputs and reproducibility metadata; record test/QA coverage, cost/time/attempt counts and next action.
2. Update STATE and HANDOFF with latest snapshot; add only evidenced lessons and consequential decisions, update roadmap/changelog when justified. Don't mark capability validated merely because instructions exist. Preserve prior versions in Git and versioned artifacts.
3. Inspect main for concurrent commits; merge/reconcile safely within authorization, review diff, commit/push durable changes to main if possible. Verify remote commit and intended files. Keep generated media local unless explicitly authorized. Never force or delete.
4. Update existing Notion task and appropriate review entries only after faithful comment capture per Human Review Workflow; no duplicate review queue or task. Include artifact links, state, blockers and next action. If one system fails, retain successful side, note exact unsynced state and recovery step; don't claim synchronization.
5. Report GO/ADJUST/STOP (or blocked) with evidence and limitations. A new agent should be able to resume solely from the repo and Notion. Do not claim asynchronous work after session ends.

## Resume audit
A fresh session can identify current milestone, next action, latest verified source, current approvals/holds, actual local media location, test evidence and outstanding blockers without the previous chat. If missing, repair the durable checkpoint before advancing. Treat the checkpoint as a snapshot, not a new approval. User need not repeat previous context.
