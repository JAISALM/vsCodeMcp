# Inkling 2 Mini 3D-Coder — local setup (2026-12-01)

## HOW TO RUN IT — the author's workflow (2026-12-01, author's questions: "will it figure out context? same agentic approach as Qwen? where?")

**1. Will Inkling figure out workspace context/details? NO — it has no file access.** It is a chat model that sees ONLY what is in the prompt (no tools, no file reads, no workspace awareness). Its 262K context fits a big prompt, but the fine-tune was trained on FOCUSED scene descriptions, so focused = best output. **The context work belongs to the Qwen DSH agent**: read project memory → distill into a tight scene description → save as `D:\models\inkling\gen\prompts\<name>.txt` (one file per scene; description only — the system prompt is added automatically).

**2. Same agentic approach as Qwen? SPLIT IT — Qwen stays the DSH agent, Inkling = a one-shot specialist tool.** Qwen: read memory, plan, prepare prompt files, verify results, fix small HTML bugs (after it's back). Inkling: one prompt → one standalone HTML, nothing else. **Do NOT make Inkling the DSH session's agent** — the 3D-Coder fine-tune writes HTML on every turn and won't use DSH's tools well. **The DSH session runs BEFORE and AFTER generation, never DURING** — the hardware forces it: Qwen holds 29/32 GB VRAM, so the two cannot coexist, and the DSH chat (which runs on Qwen) dies while Inkling runs.

**3. WHERE + HOW (the handoff flow, all in `D:\models\inkling\gen\`):**
1. DSH session (Qwen alive): write scene description files to `gen\prompts\` (e.g. `scene_football_example.txt`).
2. Double-click **`gen\swap_inkling.bat`** — stops Qwen :8100, starts Inkling :8104 (the chat drops — expected).
3. Double-click **`gen\run_queue.bat`** — processes every `gen\prompts\*.txt` via `gen_scene.py` (ccore system prompt verbatim + description, temp 0.95, top_p 1.0, max_tokens 40960) → `gen\results\<name>.json` + `gen\results\<name>.html`. **~30–60 min per scene.**
4. Double-click **`gen\swap_qwen.bat`** — stops Inkling, restarts Qwen with its exact original command, health-checks. The chat comes back.
5. DSH session: open `gen\results\*.html` in a browser, judge, iterate (write a revised prompt → repeat the handoff). All steps logged to `gen\logs\` (swap.log, queue.log, gen.log).
- **One-off football test** (no queue): `D:\models\inkling\test\orchestrator.bat` does the whole cycle in one click (single fixed prompt).

**4. Getting the BEST output** (ccore README + their eval settings):
- **System prompt VERBATIM** (the training prompt — `gen_scene.py` handles it): "Use only the Three.js core ES module from …/three.js/0.160.0/three.module.min.js. Do not import addons or legacy examples/js paths; implement any camera controls directly inside the HTML."
- **Focused descriptions**: subject + action + camera (BASIC angles — the 2D lesson transfers) + style, ONE scene per generation. ccore's fine-tune completes scenes at 29–38K tokens → allow 40960.
- **Sampling**: temperature 0.9–1.0, top_p 1.0 (their eval values; we use 0.95).
- **Iterate**: if a scene is off, write a revised description (say what was wrong) and regenerate — cheaper than asking for a fix inside one long generation.
- **Reference image (optional, untested for the fine-tune)**: the base model is multimodal (mmproj loaded) — ccore verified image input on b12720; the 3D-Coder fine-tune was TEXT-trained, so image conditioning may or may not survive. Worth a test: pass one of our 2D stills + "make this scene in 3D" (needs the `images` field in the chat request — extend `gen_scene.py`).
- **Post-verify on the Qwen side**: open in browser, check the JS console, run the page; small code fixes are the Qwen agent's job after the swap back.

**5. Optional live agent→Inkling loop (SLOW — not the default):** CPU-offload coexistence (e.g. `--n-cpu-moe` / partial `-ngl`) keeps Qwen alive while Inkling runs at ~2–5 tok/s → 2–4 h per scene. Only if the author wants the DSH agent to call Inkling interactively.

## DSH model registration (10:5x, author: "i will change the model in the dsh dropdown — is there a yml change?")
**DONE:** `C:\Users\user\.dsh\profiles\web\cordis.patch.yml` now carries provider **`inkling-3d`** (baseURL `http://localhost:8104/v1` — **8101 is reserved for writing-muse**, so Inkling runs on **8104**; the whole Inkling package was port-migrated 8101→8104), `apiKeyEnv: INKLING_LOCAL_KEY` (set in HKCU user env), model entry `Inkling 2 Mini 3D-Coder (local, scenes)` (ctx 262144, maxTokens 40960, input text+image). YAML validated with pyyaml. **Author flow:** (1) run `D:\models\inkling\gen\swap_inkling.bat` (Qwen stops — chat drops), (2) **restart the DSH GUI** (loads the new provider + env var), (3) pick **"Inkling 2 Mini 3D-Coder (local, scenes)"** in the model dropdown. With DSH running ON Inkling, the session does everything itself — reads project memory, writes scene HTML directly, edits `.md` files — no curl needed; `gen\run_queue.bat` stays for unattended batch. Return: `gen\swap_qwen.bat`.

**Is the fine-tune still a general model? (author's question: "agentic coding + thinking ability too? can it change the instruction md?") — YES.** The base is a full ~26B-class MoE **thinking** model (MTP block; ccore's evals use reasoning effort ~0.9), and the 3D-Coder is a narrow epoch-5 **LoRA** (~7.1k examples) on top — not a retraining — so general coding, instruction-following and reasoning are preserved (it can edit `.md` files, do agentic coding). Two caveats: (a) behavioral BIAS toward HTML/Three.js output — give explicit instructions for non-3D tasks; (b) **DSH tool-calling compatibility is UNVERIFIED** (Qwen3 is tool-trained; Inkling's chat template is unknown to DSH) — the first task in the new session should be a small tool task ("read X file and tell me line 1") to confirm it CALLS tools, not just talks about them.

## TL;DR STATUS (10:25)
Everything is READY except the run itself:
- (a) model file = **byte-identical + sha256-verified** official ccore epoch-5 Q4_K_M ✓
- (b) **b12887 build extracted** to `D:\llama-b12887\`, `inkling2_loop` support **PROVEN** (passes arch validation; only fails on VRAM coexistence with running Qwen) ✓
- (c) one-click **`D:\models\inkling\test\orchestrator.bat`** prepared (stops Qwen :8100 → Inkling :8104 → football 3D test → restarts Qwen) ✓
- **Only remaining step = author runs that batch.** The DSH chat drops while Qwen is down (expected — this chat runs on the :8100 server); the batch continues independently. Results: `test\scene_index.html` (open in browser) + `test\scene_test_response.json` + `test\orchestrator.log`.

## What it is
- `thinkingmachines/Inkling-2-Mini` base (Thinking Machines, 2026-11-17, Apache-2.0, ~26B-class MoE multimodal, `inkling2_loop` arch: looped transformer, 128 routed experts/8 active, 24 layers GQA 24:8 head_dim 128, 20/24 layers SWA-1024, MTP head, nominal 1M ctx).
- `ccore/Inkling-2-Mini-3D-Coder` = epoch-5 LoRA fine-tune (Three.js 3D scenes from text; 34–86% fewer output tokens vs base). Published as merged GGUF Q4_K_M / Q8_0 / F16 (epoch 5, step 8925, quantized with llama.cpp b12600).
- Files in `D:\models\inkling\`:
  - `Inkling-2-Mini-3D-Coder-Q4_K_M.gguf` — **THE official ccore epoch-5 file, VERIFIED**: byte-identical to the repo's `gguf/Inkling-2-Mini-3D-Coder-Q4_K_M.gguf` (both exactly **17,478,093,984 bytes** = 16.28 GiB / 17.48 GB decimal — the "16.28 vs 17.48 GB" scare was a GiB-vs-GB unit confusion) **AND sha256-exact** (`6b86d32c…f7fa1de2b`; recomputed with `Get-FileHash` = manifest value from the raw `resolve` URL — an earlier "mismatch" was a 56-char truncated hash in a fetch display, disproven by re-fetch).
  - `mmproj-Inkling-2-Mini-BF16.gguf` (642 MB) — vision projector (optional; 3D-Coder was text-trained; image input verified by ccore on b12720).
  - `adapter_model.safetensors` (0.69 GB) — raw epoch-5 LoRA (from `adapter/`).

## CRITICAL: llama.cpp version
Our old build **b11960 does NOT support `inkling2_loop`** (`unknown model architecture` — proven by load test).
Model verified on **b12600/b12720** by ccore. **b12887 (latest, 2026-12-01) is DOWNLOADED + EXTRACTED → `D:\llama-b12887\` (win-cuda-13.5-x64), and its `inkling2_loop` support is PROVEN** (llama-cli with `-ngl 0` passes arch validation and proceeds to memory allocation — it OOM'd only because the running Qwen server holds 29,074/32,607 MiB VRAM). Do NOT replace `D:\llama` (b11960 runs Qwen on :8100 — exactly ONE llama-server on the machine, PID 11444; this chat session runs on it, so stopping :8100 drops the chat).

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
  --port 8104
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

### One-click test flow (`D:\models\inkling\test\`)
Author runs **`orchestrator.bat`** (double-click or from a terminal): (1) kills the :8100 Qwen server by port, (2) drains VRAM, (3) launches Inkling on :8104 with the config above (server runs in its own window titled INKLING-8104), (4) polls `/health` up to ~100 min, (5) POSTs the football 3D-scene test (`scene_test_request.json` = ccore system prompt verbatim + football scene, temp 0.95 / top_p 1.0 / max_tokens 40960 — expect 30–60 min generation), (6) `extract_scene.py` writes `scene_index.html`, (7) kills Inkling and **restarts Qwen with its original full command** (byte-for-byte verified from the process table), (8) checks :8100 `/health`. Every step logged to `test\orchestrator.log`. Results: `test\scene_test_response.json` (full API response incl. usage) + `test\scene_index.html` (open in browser).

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
