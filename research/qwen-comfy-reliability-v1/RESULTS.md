# Qwen3-8B with ComfyUI · workstation pilot

December 6, 2026. The question was whether the existing local CPU text model could draft code, prompts and runnable workflows. The RTX 5060 ran the existing Juggernaut XL v9 image checkpoint. Qwen-Image was outside this test. The closed payment animation received no new render. Evidence under `production/generated/` is available on the production workstation. The small settings fixture below is included in Git for other checkouts.

| First-pass task | Result | Evidence |
|---|---|---|
| Fill five settings for an existing SDXL graph | 3/3 valid JSON objects with both prompts and the correct seed, steps and CFG. All three jobs produced PNGs. | [Original briefs, raw responses, execution logs and test outcomes](../../production/generated/qwen-comfy-reliability-v1/) |
| Turn a brief into a useful prompt | 3/3 positive prompts copied the supplied brief verbatim. Negative prompts were added. Improvement over direct prompting is unknown. | Same three briefs, one seed each, no original-prompt control |
| Deliver an image meeting every constraint | 0/3 by independent visual review. A put the coin on the reserved right side and added inscription-like marks. B showed two red pencils instead of the closed red ledger. C showed hands and marked sheets; both faces were missing. | [A](../../production/generated/comfyui-local-v1/runs/20261206T211626Z-e09da197/internal-composition_00001_.png) · [B](../../production/generated/comfyui-local-v1/runs/20261206T211702Z-22bb0fcf/internal-composition_00001_.png) · [C](../../production/generated/comfyui-local-v1/runs/20261206T211734Z-a6fa8b56/internal-composition_00001_.png) |
| Draft three Python helpers from specifications | 17/21 assertions passed. Every helper missed at least one acceptance criterion. | [Coding briefs](coding-briefs.json) · [Test cases](check_cases.py) · [First-pass results](../../production/generated/qwen-comfy-reliability-v1/tests-D-E-F.json) |
| Build a complete seven-node API graph without a template | 0/1. Parsed as JSON, but used top-level nodes/links arrays, integer input references and incorrect port names. Failed structure validation before GPU submission. | [Raw graph](../../production/generated/qwen-comfy-reliability-v1/G-graph.txt) |

The history reader passed 4/5 cases and crashed on a non-dictionary node. The sampler patcher passed 9/11 initially, including invalid cases it rejected for the wrong reason. It rejected valid graphs. One targeted correction fixed the API field layout and deep copy. It still accepted booleans as integers (9/11 again, different cases). The source-link checker passed 4/5 and treated a boolean output index as valid. Code was inspected before local testing. These are small functional tests, not an estimate for all project code.

Eight local text calls, including the one correction, used 1,425 prompt tokens and 1,661 decode runs according to llama.cpp. GPU render times were 19.12, 19.17 and 19.12 seconds, excluding startup. The pipeline reused the independent first-pass outputs, without manual prompt repair. Hosted orchestration and QA also took work; a net billed-token comparison was unavailable.

For the desktop workflow, let Qwen draft narrow settings changes or small utilities, then validate the settings and run edge-case tests. Compare important compositions visually. A hand-authored [settings validator and optional renderer](run_checked_patch.py) is included. From the project root, this example validates the saved A result without generating a new image:

```powershell
python -B research/qwen-comfy-reliability-v1/run_checked_patch.py research/qwen-comfy-reliability-v1/settings-A.json --expected-seed 1351
```

Add `--render` only when another render is wanted. Known-good graphs keep node wiring, model choice and file access outside the generated text.

At main integration, Qwen preserved the task ID, owner, next recipient, attempt count and rollout hold in a one-line handoff rehearsal. llama.cpp reported 102 prompt tokens and 37 decode runs. The settings validator accepted the saved A response with seed 1351 and rejected the same file when the brief required seed 1352. These checks used the CPU and the saved fixture.
