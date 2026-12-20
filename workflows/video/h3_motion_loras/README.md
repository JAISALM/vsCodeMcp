---
base_model: MiniMaxAI/MiniMax-H3
pipeline_tag: image-to-video
library_name: minimax-h3
license: mit
tags:
  - lora
  - motion-lora
  - comfyui
  - minimax-h3
---

# Motion LoRAs for MiniMax H3

Attention-only motion LoRAs trained to transfer distinct animation movement dynamics onto **MiniMax H3 FL2VA** while preserving H3's natural photographic texture, lighting, and detail.

| LoRA | Motion style | Trigger | Workflow |
| --- | --- | --- | --- |
| **[Anim2D Motion V1](./H3_Anim2D_Motion_V1_768.safetensors)** | Classic 2D animation motion — smears, squash-and-stretch, snappy arcs, and expressive whip motion on photorealistic or illustrated subjects. | `Anim2D, ` | [Basic](./H3_Anim2D_Lora_Basic_Workflow.json) |
| **[AnimateDiff V2](./H3_AnimateDiff_V2_768.safetensors)** | Surreal AnimateDiff morphing motion trained to preserve natural realism without waxy drift *(also at [original repo](https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs))*. | `AnimateDiff, ` | [Basic](./H3_AnimateDiff_Lora_Basic_Workflow.json) · [Flow Loop](./H3_Multi_Image_Flow.json) |

*Include the trailing comma + space at the start of your prompt (e.g. `Anim2D, ...`) for full motion strength.*

---

## Recommended ComfyUI Setup

Install or update **[ComfyUI-MiniMaxH3-Experiments](https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment)** (`v0.3.0+`, available in ComfyUI Manager as `comfyui-minimaxh3-experiments`):

- **Load in bypass mode:** Use **`H3ExperimentsBypassLoRA`** instead of standard `LoraLoaderModelOnly` on `INT8 ConvRot` / `NVFP4` H3 checkpoints so quantized base weights are never dequantized/requantized.
- **Anim2D Motion V1 (`H3_Anim2D_Motion_V1_768.safetensors`):**
  - **Strength:** `1.0` with **`start_sigma = 1.0`** and **`end_sigma = 0.75–0.82`** (`0.82` keeps photorealistic visuals cleanest; `0.75` matches Phase 3's exact training floor for maximum 2D motion).
  - **Schedule & sampler:** `H3ExperimentsCustomSigmas` set to **`I2V - Surreal (shift 7, 1.0 anchor)`** (8 steps with 8-step FL2V Turbo LoRA, `er_sde` or `euler`) or `20` steps without Turbo.
  - **Style preservation on I2V / FLF2V:** Pair with **`H3ExperimentsStyleAnchor`** (`style_attn`, blocks `12–32`, `1.0 → 0.88`, `temporal_blend = linear`, `strength = 0.26–0.60`) to lock keyframe texture and lighting while Anim2D drives the motion.
- **AnimateDiff V2 (`H3_AnimateDiff_V2_768.safetensors`):**
  - **Strength:** `0.75–0.80` with **`start_sigma = 1.0`** / **`end_sigma = 0.60`** for smooth I2V & multi-image flow morphs, or `1.0–1.5` for stronger T2V motion.
  - **Schedule:** `H3ExperimentsCustomSigmas` set to **`T2V - Safest`** (T2V) or **`I2V - Safe Surreal`** (I2V / multi-image flow).

---

## Bundled ComfyUI Workflows

Drag and drop any JSON straight into ComfyUI *(also maintained in [ComfyUI-MiniMaxH3-Experiments/example_workflows](https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment/tree/main/example_workflows))*:

- **[H3_Anim2D_Lora_Basic_Workflow.json](./H3_Anim2D_Lora_Basic_Workflow.json)** — Default **Anim2D Motion V1** workflow with a compact `H3 Anim2D Sampler` subgraph, empty bypassed `First Frame (Optional)` / `Last Frame (Optional)` loaders (pre-wired for T2V out of the box; un-bypass with `Ctrl+B` for I2V/FLF2V), unbypassed `Late-Block Style Anchor (Beta)`, and optional bypassed `Sage Attention` & `Fast Preview`.
- **[H3_AnimateDiff_Lora_Basic_Workflow.json](./H3_AnimateDiff_Lora_Basic_Workflow.json)** — Basic single-clip **AnimateDiff V2** workflow (T2V by default with optional bypassed I2V/FLF2V loaders).
- **[H3_Multi_Image_Flow.json](./H3_Multi_Image_Flow.json)** — 8-image seamless continuous loop workflow (local/manual prompts, no Comfy.org sign-in required; includes `Late-Block Style Anchor (Beta)`, `bypass_turbo`, `bypass_realism`, and optional bypassed `Fast Preview` & `Sage Attention`).
- **[H3_Multi_Image_Flow_Auto_Prompt.json](./H3_Multi_Image_Flow_Auto_Prompt.json)** — Same 8-image seamless loop workflow plus the optional bypassed **Gemini Auto-Prompts** group (`H3ExperimentsGeminiFLFBatch`).

---

## Technical Specifications

Both LoRAs were trained on **MiniMax H3 FL2VA** with [Ostris AI Toolkit](https://github.com/ostris/ai-toolkit) using a 3-phase appearance-disentangled recipe (disposable Phase 1 frozen `r=24` appearance absorber `L_app`, attention-only `r=12` motion adapters across all 50 DiT blocks, pre-folded Soft-TAP / partial-RoPE masking, Parseval temporal-bandpass loss, high-sigma sampling, and EMA `0.99`, with the text encoder frozen):

| LoRA | Steps (`GA=2`) | Layers | Rank | Sigma floor |
| --- | --- | --- | ---: | ---: |
| **Anim2D Motion V1** | 1,500 (`512p`) + 1,000 (`768p`) | 100 (attn, 0–49) | 12 | `>= 0.75` |
| **AnimateDiff V2** | 1,750 (`512p`) + 1,000 (`768p`) | 100 (attn, 0–49) | 12 | `>= 0.60` |

- **Anim2D Motion V1 (`H3_Anim2D_Motion_V1_768.safetensors`):** Refined at native `768p` (`864×672`, `960×544`, `1024×448`) from Phase 2 step `1,500` EMA using a dedicated `768p` `r=24` frozen appearance absorber, pure-AC Parseval temporal-bandpass loss (`w_DC = 0.0`, `nyquist_floor = 0.90`), `sigma >= 0.75`, `dropout = 0.10`, `lr = 3e-5 → 3e-6`, and anchored EMA (`0.99`).
- **AnimateDiff V2 (`H3_AnimateDiff_V2_768.safetensors`):** Byte-identical to the release in [`kentskooking/MiniMax-H3-AnimateDiff-LoRAs`](https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs); open-source training kit and checkpoints remain available at [`kentskooking/MiniMax-H3-AnimateDiff-V2-Source`](https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-V2-Source).

## License

LoRA weights and workflows are released under the **MIT License**; use with MiniMax H3 base checkpoints remains subject to the upstream [MiniMax H3 Community License Agreement](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE).
