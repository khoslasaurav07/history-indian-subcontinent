# Local ComfyUI storyboard stills

Run from the project root with Python 3.12 or newer. The launcher starts the portable runtime on loopback, submits the stock SDXL graph, waits for the PNG, and stops the process it started. Each run has its own output and scratch directories. Models and generated media stay in the Git-ignored `production/generated/comfyui-local-v1/` folder. Submit image briefs directly to this graph. Project text work stays with the assigned agent.

```powershell
python -B production/scripts/director/run_local_storyboard.py
```

Use `--prompt` and `--seed` for another authorized composition, subject to the stage attempt cap. Use `--ui` to open a local service for an interactive session, visit the loopback URL it prints, and press Ctrl+C in the terminal when finished. The [API graph](../../templates/comfyui-sdxl-storyboard-api-v1.json) contains the checkpoint, prompts, resolution, seed, sampler and decode settings.

## Installed assets

| Asset | Location beneath the generated folder | SHA-256 |
|---|---|---|
| [ComfyUI v0.47.0 Windows NVIDIA portable](https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.47.0) | `ComfyUI_windows_portable_nvidia-v0.47.0.7z`, extracted under `portable-v0.47.0/` | `8ab3f3f22161689436befe60fcc127a306577ab4eec3b524d0ef6ecd1aed8153` |
| [RunDiffusion Juggernaut XL v9](https://huggingface.co/RunDiffusion/Juggernaut-XL-v9) | `models/checkpoints/Juggernaut-XL_v9_RunDiffusionPhoto_v2.safetensors` | `c9e3e68f89b8e38689e1097d4be4573cf308de4e3fd044c64ca697bdb4aa8bca` |

The checkpoint is one of the image models in the [Locally Uncensored catalog](https://github.com/PurpleDoubleD/locally-uncensored#image). The initial test uses text only. Its subject is a modern staged exchange, with both faces and the recipient's hand meant to be readable. This tests framing without introducing a historical claim or ingesting restricted cast assets. A test PNG is an internal synthetic storyboard. For a production shot, record the approved visual target, source and input rights, exact model terms for the intended use, and independent QA in the shot ledger.

Each completed API run preserves the prompt, ComfyUI history, server log, PNG and measured startup/render time under `runs/`. A failed run keeps its log and prompt. The dedicated per-run `scratch/` directory isolates temporary runtime files. No LU cloud account, API key or custom ComfyUI nodes are needed.

## Workstation result, December 6

One 1216 × 832 still completed on the RTX 5060. Startup took 50.06 s and the queued render took 20.19 s. The [candidate and full run evidence](../../generated/comfyui-local-v1/runs/20261206T205136Z-f589d7ee/) are workstation-local. PNG SHA-256 is `24b9ee0f1963770e2e8fa9795d7780a642dda406d1cbd667462d12bc0935b3cf`.

Independent QA issued **ADJUST** for composition. The recipient's profile reads, but the giver's eyes fall outside the frame. Multiple discs and the gap between hands make the exchange ambiguous. One technical test was rendered. If this composition is developed further, the next retest is whether both faces are visible and a single token can be followed into the recipient's hand. The technical run carries no historical or publication approval.

## Reference-guided payment retest · December 6

The creator requested two visible faces, one coin and independent review of payment direction. The [original two-person blocking drawing](../../generated/comfyui-local-v1/payment-reference-v1/blocking-reference.png) was drawn for this test, without cast assets or third-party imagery. The reference shows a left-side payer in blue holding one coin over the right-side recipient's open palm. Both new runs used ComfyUI LoadImage → VAEEncode → KSampler with the original model, seed, resolution and sampling settings. The full graphs, exact input copies and generation histories are in each run directory.

| Candidate | Independent visual finding | Disposition |
|---|---|---|
| [Original text-only photograph](../../generated/comfyui-local-v1/runs/20261206T205136Z-f589d7ee/internal-composition_00001_.png) | Left-to-right offer suggested. Giver's eye cropped out. Several coins in hand and on the table. | ADJUST |
| [Illustrated reference-guided still](../../generated/comfyui-local-v1/runs/20261206T205846Z-a09262b7/internal-composition_00001_.png) | Reviewer identified the blue figure paying the rust figure with high confidence. Both complete profile heads fit, one eye visible per face, exactly one round coin. A gap remains between the coin and the open receiving hand. | PASS for direction, framing and count. ADJUST for completed receipt. |
| [Photographic reference-guided still](../../generated/comfyui-local-v1/runs/20261206T205936Z-26811550/internal-composition_00001_.png) | Both faces fit and the right palm supports the payment, with the left hand still engaged. Several overlapping coins in the palm and many on the table. | ADJUST for coin count |

The independent reviewer saw the stills without the prompt, reference or intended direction. The illustrated version used denoise 0.38 and a composition-specific prompt. The photographic version used denoise 0.80 and the exact original prompt. Both were about 18 seconds per queued render. The first comparison changes prompt and denoise together. The original and the photographic retest share the same prompt and seed. Three composition attempts total including the original. MAIN receives the illustrated candidate for internal storyboard use. L014 face framing passed on both retests. The L016 grip/contact question remains open for the one-coin still. No historical coin design, final shot or publication approval is inferred.

**Creator disposition following the still comparison.** The creator rejected this still-image approach for the intended payment scene, citing face and hand quality and duplicated coins. The prior QA pass covered who paid whom, framing and count in the illustrated candidate. The creator closed the subsequent drawn 2D study at V2, citing the payer’s long, twisted finger. Workstation evidence is in `research/payment-animation-2d-v1/REVIEW-v2.md`.
