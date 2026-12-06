# Local text drafting v1

Use the workstation's local Qwen3 model as the first drafting pass for bounded code changes and small utilities. For writing, use it when a brief instruction can delegate substantial synthesis or repetitive editing. A short prompt or status update whose wording is already clear can be written directly. Count the time to prepare the brief and verify the result when judging whether delegation helps. For coding, include an expected result that would catch a likely edge-case error. Review the answer against the source. Inspect generated code and run the applicable tests before using it. Historical or editorial judgments, publication decisions, permissions, and other consequential approvals follow the existing project workflow.

## Run a draft

### Drafting a handoff

The owner checks live Git first and uses the [session protocol](../../../director/SESSION-PROTOCOL.md) to retrieve the current assignment, the applicable Notion review row and both comment surfaces for any approval-dependent step. When the verified task ID, owner, evidence, disposition, attempts, next recipient and blockers already fit a short update, write the update directly. When a handoff requires distilling longer notes, give Qwen the relevant excerpts and the fields to extract. Check the fields against the source, including exact holds and uncertainty. The owner performs the authorized writes and verifies both destinations.

For an authorized visual study, use the [local ComfyUI runner](LOCAL-COMFYUI.md) and the [validated settings example](../../../research/qwen-comfy-reliability-v1/RESULTS.md). The Film Director records the graph, seed and candidate identifier. Independent QA records its scoped verdict. A text-only handoff uses no GPU render.

From the repository root in PowerShell 7.3 or later:

```powershell
& .\production\scripts\director\invoke-local-text-v1.ps1 -Task Coding -Prompt 'Write a Python function that formats integer seconds as MM:SS. Return only the function.'
```

Use `-PromptPath` with a repository-relative UTF-8 file for multiline material. The runner retains a copy of each formatted prompt in the ignored local model directory. Use inputs cleared for generative AI and keep credentials out of prompts. The model runs once on the CPU, offline, without a persistent service or repository editing tools. The default output budget is 384 tokens in a 4,096-token context. `-MaxTokens` and `-Threads` override the defaults. Use `-Model Smoke` to test the runtime with the smaller checkpoint.

Use local output when it meets the brief and passes review. Revise a small issue directly. If the draft misses a material requirement or needs broader source review, escalate that task with the relevant evidence. Record local prompt and generation tokens from llama.cpp's timing lines. Compare against equivalent completed work, including review and retries, before claiming hosted token savings.

## Runtime and checkpoint

Keep installation files under `production/generated/local-text-v1`. The project ignores this directory. Extract the official Windows x64 CPU archive into a fresh `llama-b13034-cpu` folder and verify checksums with PowerShell `Get-FileHash -Algorithm SHA256` before running. Preserve prior downloads and use a new filename if replacing a failed download.

The llama.cpp runtime is MIT-licensed and the Qwen3 checkpoints are Apache 2.0.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| [llama.cpp b13034 Windows x64 CPU archive](https://github.com/ggml-org/llama.cpp/releases/tag/b13034) | 25,631,207 | `63b7306efe1bdafedb0915c3f1f2f0d5c001da19f560b52b3ce2f5662a79af93` |
| [Qwen3-8B-Q4_K_M.gguf](https://huggingface.co/Qwen/Qwen3-8B-GGUF/blob/main/Qwen3-8B-Q4_K_M.gguf) | 5,027,783,488 | `d98cdcbd03e17ce47681435b5150e34c1417f50b5c0019dd560e4882c5745785` |
| [Qwen3-0.6B-Q8_0.gguf](https://huggingface.co/Qwen/Qwen3-0.6B-GGUF/blob/main/Qwen3-0.6B-Q8_0.gguf) | 639,446,688 | `9465e63a22add5354d9bb4b99e90117043c7124007664907259bd16d043bb031` |

## Workstation smoke tests

On 2026-12-06, the verified 8B checkpoint ran the default CPU workflow on Windows. The writing draft preserved the sample claim identifier `C-14`, the independent review hold, and the publication approval status from a prompt file. The first coding draft incorrectly removed only adjacent duplicates. A second brief specified a set and supplied a nonadjacent-repeat example. The generated function passed the Python checks for empty input, adjacent and nonadjacent repeats, first occurrence ordering, generator input, case, and empty strings.

| 8B test | Result | Prompt tokens | Decode runs | Decode tokens/s | Wall seconds |
|---|---|---:|---:|---:|---:|
| Coding, initial | Failed nonadjacent repeats | 87 | 40 | 7.59 | 11.67 |
| Writing from prompt file | Passed | 97 | 17 | 7.18 | 9.25 |
| Coding, edge-case retest | Passed | 125 | 41 | 7.22 | 13.48 |

The 8B runs consumed 309 local prompt tokens and 98 decode runs as reported by llama.cpp. Hosted inference for the drafts was zero. Savings across the complete workflow, including setup and quality review, remain unmeasured. The workstation logs are under `production/generated/local-text-v1/smoke-8b-4c9896989fe143e4be024b700cfc7490-*` and `production/generated/local-text-v1/coding-retest-8b-6aacc050cdcc4ebcb0408c97f8a4cfd0.*`.

The 0.6B checkpoint loaded and answered both briefs offline on the CPU. Both answers failed their content checks, so use this checkpoint only to diagnose the runtime. The coding answer removed adjacent duplicates only. The writing answer preserved `C-14` and independent review status but omitted the separate publication caveat. The raw logs are retained locally under `production/generated/local-text-v1/smoke-06b-a5f822a5e6f44a828c278c4336af4a2e-*`. The runner now strips llama.cpp's end-of-text footer from returned drafts.

| 0.6B test | Prompt tokens | Decode runs | Decode tokens/s | Wall seconds |
|---|---:|---:|---:|---:|
| Coding | 87 | 36 | 47.90 | 2.35 |
| Writing | 97 | 10 | 45.26 | 1.38 |
