# Inkling 2 Mini 3D-Coder — local setup (2026-12-01)

## What it is
- `thinkingmachines/Inkling-2-Mini` base (Thinking Machines, 2026-11-17, Apache-2.0, ~26B-class MoE multimodal, `inkling2_loop` arch: looped transformer, 128 routed experts/8 active, 24 layers GQA 24:8 head_dim 128, 20/24 layers SWA-1024, MTP head, nominal 1M ctx).
- `ccore/Inkling-2-Mini-3D-Coder` = epoch-5 LoRA fine-tune (Three.js 3D scenes from text; 34–86% fewer output tokens vs base). Published as merged GGUF Q4_K_M / Q8_0 / F16 (epoch 5, step 8925, quantized with llama.cpp b12600).
- Files in `D:\models\inkling\`:
  - `Inkling-2-Mini-3D-Coder-Q4_K_M.gguf` — **THE official ccore epoch-5 file**: byte-identical to the repo's `gguf/Inkling-2-Mini-3D-Coder-Q4_K_M.gguf` (both exactly **17,478,093,984 bytes** = "16.28 GB" in GiB / "17.48 GB" decimal — the earlier "earlier revision" suspicion was a GiB-vs-GB unit confusion; sha256 verify running).
  - `mmproj-Inkling-2-Mini-BF16.gguf` (642 MB) — vision projector (optional; 3D-Coder was text-trained; image input verified by ccore on b12720).
  - `adapter_model.safetensors` (0.69 GB) — raw epoch-5 LoRA (from `adapter/`).

## CRITICAL: llama.cpp version
Our old build **b11960 does NOT support `inkling2_loop`** (`unknown model architecture`).
Model verified on **b12600/b12720** by ccore. We download **b12887** (latest, 2026-12-01) → `D:\llama-b12887` (win-cuda-13.5-x64). Do NOT replace `D:\llama` (b11960 runs Qwen on :8100).

## KV-cache math (why context is cheap here)
Per-layer per-token KV = 8 KV heads × 128 dim × 2(K+V) × 2B(f16) = 4 KB.
20/24 layers SWA-1024 → fixed 20×1024×4KB = 81.9 MB; only 4 global layers × 4 KB = **16 KB/token** (vs ~96 KB/token for a normal 26B). MTP block +12.6 MB fixed.
VRAM (5090 32 GB): model 17.48 + mmproj 0.64 + compute ~2 ≈ 20 GB.
- 65K ctx: KV 0.5–1 GB · 262K: 2.1–4.2 GB (q8_0/f16) · 524K: 4.2–8.4 · 1M: 8.4–16.8 (borderline).

## Launch (best config for our machine)
```
D:\llama-b12887\llama-server.exe
  -m D:\models\inkling\Inkling-2-Mini-3D-Coder-Q4_K_M.gguf
  --mmproj D:\models\inkling\mmproj-Inkling-2-Mini-BF16.gguf
  --jinja
  --port 8101
  -ngl 99
  --ctx-size 262144
  --cache-type-k q8_0 --cache-type-v q8_0
  --flash-attn on
  -b 512 -ub 512
  --parallel 1
  --metrics
  # optional MTP spec (model has mtp_config):
  # --spec-type draft-mtp --spec-draft-n-max 4 --spec-draft-n-min 2
```
Generation params (ccore eval): temperature 0.9–1.0, top_p 1.0, reasoning effort ~0.9.

## System prompt (from ccore training/eval — use verbatim)
```
Use only the Three.js core ES module from https://cdnjs.cloudflare.com/ajax/libs/three.js/0.160.0/three.module.min.js. Do not import addons or legacy examples/js paths; implement any camera controls directly inside the HTML.
```
Save output as `index.html`, open in browser.

## Eval notes (ccore README)
- 64K context runs; base model hit 64K limit on complex scenes (needed 256K), fine-tune finished at 29–38K tokens.
- Seeds 64–68 tested; seed 67 used for comparisons.
- Alternatives considered: vLLM (`Blackfrost-AI/Inkling-2-Mini-Derisked`), EXL3 (`grant-ai/Inkling-2-Mini-EXL3`), MLX (Apple-only), strata — GGUF+llama.cpp chosen: smallest moving parts, fits our 32 GB.
- bf16 full = 25 shards ≈ 52 GB — does NOT fit 32 GB; Q4_K_M GGUF is the right quant.
