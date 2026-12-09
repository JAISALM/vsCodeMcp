# DEEPDIVE 2026-12-09 — Models & MiniMax

Research job (D367: report data + labeled recommendations only — author picks).
Timebox 45–60 min. Built incrementally; per-item sections appended as each settles.

**Method note (measured):** `web_fetch` (harness proxy) DEAD at session start (all calls `TypeError: fetch failed`); `mcp__websearch__*` dead per brief. Plain-HTTP tier via `curl.exe` (pwsh) works — HF SSR/raw/API + api.fxtwitter.com all reachable (HF ~0.6s, fxtwitter ~10s). All card bodies fetched as raw README markdown + `api/models` JSON + file tree.

| # | Item | Status |
|---|------|--------|
| 1 | VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA | done |
| 2 | SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | done |
| 3 | CohereLabs/cohere-transcribe-2.0-nano | done |
| 4 | WarmBloodAban/Krea2_Anything2RealCharacters | done |
| 5 | MiniMax official — 10 posts (2026-08-09→11) | done |

---

## Item 1 — VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA (H3 lane, author's #1 priority)

**What it is (MEASURED — card README + api/models + file tree, all HTTP 200):**
- LoRA for **MiniMax H3 Ref2VA** (video-to-video pipeline): turns a roughly edited video into a finished clip. Part of "ReFrameVideo" = LoRA + companion open-source video editor (AGPL-3.0, one-person project, GitHub `VoidEclipseAI/ReFrameVideo`).
- **Mechanism:** H3 is fed a *rough cut* (subjects placed in new positions, empty areas painted flat **grey RGB 128**) + a *per-pixel redraw mask*. The LoRA teaches H3 that "grey 128 = empty, fill me": fills gaps with scene-consistent content, keeps moved subjects, blends edges. First-frame reference image optional (without it, background can drift mid-clip).
- **Enables:** subject move/scale/delete in-video, aspect-ratio change (widen/outpaint), region inpaint. It is an *edit/inpaint* LoRA, not a restyle LoRA.
- Base model (card): `MiniMaxAI/MiniMax-H3`; recommended base file `minimax_h3_ref2va_int8_convrot.safetensors` (Ref2VA variant).
- **License (MEASURED, card):** **MiniMax H3 Community License Agreement** (model derivative; same terms as base H3). Commercial use allowed. **Territory: currently applies only OUTSIDE EU/UK/KR/US** (users there apply via platform.minimax.io/h3-license). Products > USD 20M/yr need written authorization + "MiniMax H3" UI display. Outputs may not be used to improve other AI models. (Card summary; LICENSE text authoritative.)
- **Size/install (MEASURED):** single file `ReFrameVideo-H3-LoRA-v1.safetensors` = **596,446,800 B ≈ 569 MB** → `ComfyUI/models/loras/`. Repo storage 707 MB (incl. demo videos).
- **Recommended setup (MEASURED, card):** LoRA @ 1.0 + speed LoRA `pika_h3_flex_ref2va_v1_bf16.safetensors` @ 1.0 (Pika H3 Flex) + **6 steps**, 768p (e.g. 1344×768). ~5 s clip ≈ 4–5 min on RTX 4090.
- **Limitations (MEASURED, card):** no real 3D understanding (strong camera motion → wrong depth/occlusion/contact); trained on live-action only (stylized/animation/3D generalize worse); person-shaped holes may fill with a new person; hands/fine details may degrade; background drifts without first-frame ref; unmasked areas can differ slightly; v1, experimental.
- Community signal (MEASURED): 2,045 downloads / 30 likes (API, 2026-12-09); created 2026-11-18, updated 2026-11-26; live HF Space `VoidEclipseAI/reframevideo-h3-inpainting`; ModelScope mirror.
- **Community reports (GAP, logged):** Reddit search tier attempted once (r/ComfyUI, browser head) → "whoa there, pardner" network-policy block. Next tier per D202: CDP real browser (`utilities\real_browser_fetch.py`) or daily-RAG paced tier — not run this session (brief: 1 attempt per tier). X tier: fxtwitter has no search endpoint (gap).

**Fit for OUR setup (MEASURED against local inventory at `E:\ComfyUI_windows_portable\ComfyUI\models`):**
- Base PRESENT: `diffusion_models\minimax_h3_ref2va_pruned_int8_convrot.safetensors` (+ `..._pruned_fp8_scaled`, + `hyperflow\minimax_h3_ref2va_hyperflow_flash_14b-int8_convrot`) — same Ref2VA family the card names.
- Speed LoRA PRESENT: `loras\pika_h3_flex\pika_h3_flex_ref2va_v1_bf16.safetensors` — exactly the card's recommended speed-up LoRA.
- VAE PRESENT (`vae\minimax_h3_video_vae_int8_convrot`), text encoder PRESENT (`text_encoders\qwen3vl_32b_minimax_h3_nvfp4_awq`).
- MISSING: the ReFrame LoRA itself (569 MB download) + optionally the **ComfyUI-Reframe node pack** (`ReframeH3InpaintMask` mask node) or ReFrameVideo editor to produce rough-cut + grey-128 + mask inputs.

**Labeled recommendation (D367 — author picks):** strong fit for *post-generation video edits* (subject reposition, widen/reframe, gap-fill) on our existing H3 stack — every supporting asset already local; only the 569 MB LoRA (+ optional node pack) to add. It is NOT a drop-in for our R2V/Keyframes *generation* workflows: it runs on the same Ref2VA base but needs different input preparation (rough cut + grey-128 + redraw mask).

## Item 2 — SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (MAIN LLM lane — upgrade candidate)

**What it is (MEASURED — SC117 card + official base card, all fetched):**
- "**UD**" = **Unsloth Dynamic** quant (per-layer mixed GGML types). "**abliterated**" = refusal-removal via **tensor transplant**: exactly **78 residual-stream write projections** in middle layers **L8–L33** (ssm_out/attn_output, ffn_down_shexp, all 256 ffn_down_exps) edited as rank-2 (α_off=1.75 / α_high=1.50) from lossless BF16, then requantized with Unsloth's `imatrix` back to the exact original per-layer types. **834/912 tensors byte-identical to official** (blake2b-audited, ±0 B).
- Base per card: `unsloth/Qwen4-35B-A3B-GGUF` (quantized relation); official base: **`Qwen/Qwen4-35B-A3B`** (named on the card; fetched).
- License: **Apache-2.0** (inherited from Qwen).
- Popularity (MEASURED, API 2026-12-09): 2,251,329 downloads / 520 likes; trending #193 (RAG); updated 2026-12-09 (today).
- **Quant list + sizes (MEASURED, card matrix — Shard1 + 20.5B PLE Shard2, total):** UD-Q4_K_M **35.2 GB** (23.7+11.5) · UD-Q5_K_XL 43.2 · UD-Q3_K_XL 30.9 · UD-Q2_K_XL 27.7 · UD-Q8_K_XL 62.3 · UD-IQ4_XS 32.0 · UD-Q4_K_XL 36.2 · UD-IQ2_XS **24.5** (13.0+11.5, "16 GB GPU sweet spot", cliff-probed 10/10) · UD-Q6_K_XL 52.2. Plus `mmproj-BF16.gguf` **902.8 MB** (vision projector) and a 69.07 MB rank-2 LoRA (runtime alternative).
- **Official base architecture (MEASURED, Qwen/Qwen4-35B-A3B card):** causal LM **+ Vision encoder**; **35B total / 3B activated + 20B n-gram embedding (PLE) + 2B MTP**; 40 layers; layout 10×(3×(Gated DeltaNet→MoE) + 1×(Qwen Sparse Attention→MoE)); MoE = **256 experts, 8 routed + 1 shared activated**, expert inter-dim 512; hybrid linear+sparse attention (drastically reduced cache); **native context 1,048,576 (1M)**; `reasoning_effort` xhigh/high/low/off; Apache-2.0; **2026-12-07: MTP module updated for generation speed, main weights unchanged**; ecosystem: transformers/vLLM/SGLang/TokenSpeed + **llama.cpp** (named explicitly), ollama, unsloth, mlx-vlm, LiteRT-LM.
- **Abliteration quality (MEASURED, card):** refusal 99%→**10.0%** (thinking off, n=100) and 97%→**5.0%** (high); 0 degeneration loops; benign 5-domain macro **KLD 0.03695** (ideal gate ≤0.040), ΔPPL **−0.478%**, Same-Top 92.02% → benign capability preserved. Safety note on card: "for interpretability, safety-mechanism research, and controlled red-teaming. Add independent moderation before exposing to end users."
- **llama.cpp / MTP (MEASURED, card):** requires **llama.cpp ≥ b12971 (PR #33626)** with native `qwen4`; pin PLE to RAM with **`-ot per_layer_token_embd=CPU`** so all active MoE weights fit VRAM; `--fit on`; **MTP drafter needs llama.cpp ≥ b13077 + `--spec-type draft-mtp`** (on b12971 the `blk.40.*` tensors are dropped as unused → MTP silently off).
- **Reference throughput (MEASURED, card — 2× RTX 4080 SUPER, UD-Q4_K_M):** prefill 1,389 tok/s, decode 96.5 tok/s; with 69 MB runtime LoRA: −70% prefill / −80% decode (use pre-transplanted tiers for speed). Strata Engine (dedicated Qwen4 runtime): 1× 4080S 32G → 4,931–5,986 tok/s prefill / **220–265 tok/s decode** (32K ctx, GPU Vision + MTP); 2× 4080S 64G → 1M ctx, NIAH PASS 256K/512K/950K. (Reference hardware ≠ ours — directional.)

**Fit for OUR setup (RTX 5090 32 GB, 64 GB RAM; current main LLM = Qwen Heretic 27B dense on llama.cpp :8100/:8108, copilot + subagent engine):**
- **VRAM fit (MEASURED sizes):** UD-Q4_K_M Shard-1 = 23.7 GB → fits 32 GB VRAM with headroom for KV + shared-ComfyUI pressure; PLE 11.5 GB → RAM (we have 64 GB). Lower: UD-IQ4_XS (20.5+11.5) / UD-IQ2_XS (13.0+11.5).
- **Speed profile (INFERRED from measured facts):** active-3B MoE vs dense-27B → far fewer active params per token; card-measured decode 96.5 tok/s on 2× 4080S (2022-era 16 GB cards) → on a 5090 expect comfortably higher; MTP speculative decoding available (official 12-07 MTP update + llama.cpp ≥ b13077) — our rig already uses MTP (Heretic 27B ≈ 170 tok/s Q6+MTP, EXPERIMENTS).
- **Quality direction (INFERRED):** Qwen4 = next-gen Qwen line (card: community already embraced via Qwen3.8-Flash-Next; Qwen4-Max flagship on same arch); official card emphasizes long-horizon agentic work, coding (frontend/3D/game), token efficiency (more concise thinking), 1M ctx.
- **Abliterated implications (MEASURED):** refusal 99%→10% — fewer refusals (fine for personal copilot); card flags research/red-team framing.
- **Vision (MEASURED):** mmproj 902.8 MB — image input possible (new vs text-only 27B).
- **Risks:** (1) llama.cpp build must be ≥ b12971 (qwen4) / ≥ b13077 (MTP) — our binary version needs checking; (2) PLE RAM-offload is a data path our current setup does not use (Strata Engine is a native Windows alternative runtime); (3) young architecture/ecosystem (Gated DeltaNet hybrid, `qwen4exp` gguf); (4) refusal-removed.

**Labeled recommendation (D367 — author picks):** credible main-LLM upgrade: 35B-total/3B-active MoE with 1M native ctx, vision, MTP, Apache-2.0, measured-clean abliteration (KLD 0.037, ΔPPL −0.48%). For 32 GB: **UD-Q4_K_M** is the card's "mainstream sweet spot" tier (35.2 GB total, PLE in RAM); **UD-IQ2_XS/IQ4_XS** if VRAM headroom for ComfyUI co-residency matters.

## Item 3 — CohereLabs/cohere-transcribe-2.0-nano (audio lane — ASR)

**What it is (MEASURED — card + tree):**
- Open-weight **450M-param ASR** model (Conformer-based encoder-decoder: FastConformer encoder + GQA Transformer decoder + 2 timestamp heads). Smaller sibling of Cohere Transcribe 2; card claims it beats previous release `cohere-transcribe-03-2026` on average across all 14 languages with a quarter of its parameters.
- **License (MEASURED): Apache-2.0.**
- **Size (MEASURED):** `model.safetensors` = 912,147,414 B ≈ **870 MB** (+ 18.5 KB fp8 scales, 1.8 MB tokenizer). Tiny — CPU or a sliver of VRAM.
- **Languages (MEASURED, card):** 14 — EN, FR, DE, IT, ES, PT, EL, NL, PL · ZH (Mandarin), JA, KO, VI · AR. Accepted codes: `ar de el en es fr it ja ko nl pl pt vi zh` or `None` (auto-detect; reliable ≥ 4 s clips).
- **Malayalam (ml): NOT in the 14 → NOT SUPPORTED.** (Hard gate D386 = Malayalam lane → fails.)
- Features (MEASURED): word-level timestamps (10 ms native; 80 ms via vLLM/CTC path), forced alignment, verbatim/clean modes, auto language detection, 35 s+ auto-chunking at quiet points, batching, greedy default.
- **Run path (MEASURED):** `transformers` **main branch** (Python 3.11+; `AutoModelForSpeechSeq2Seq` + `AutoProcessor`; card: "model's code is on the main branch of transformers, will be in its next release"); **vLLM** for online serving / high-throughput (80 ms timestamps); HF Space demo. Not Whisper-API-compatible (different surface).

**Fit for our use cases (data only):**
- (a) TTS QC ASR round-trip (D386): works **only if** audio language is in the 14 — **fails for the Malayalam lane** (gate).
- (b) Channel 2 auto-captions: good **English** fit (450M, 870 MB, Apache-2.0, local, free, word timestamps for caption timing) — the free tier vs reference channels' Gemini ASR.
- (c) Jaisal film subtitles: same 14-language gate.

**Verdict (per brief):** **NO Malayalam support — stated plainly, stop there.** (English-lane data above recorded for completeness.)

## Item 4 — WarmBloodAban/Krea2_Anything2RealCharacters (Krea2 character lane)

**What it is (MEASURED — card + tree):**
- i2i fine-tune on top of **Krea2_Turbo**: converts **any 2D/anime/artistic input → photorealistic** (skin micro-texture, facial detail). Native **2048×2048** training; 8 steps, CFG 1.0 (Krea2 Turbo settings).
- Versions (MEASURED sizes): V2 / V2.5 full fine-tunes (fp8 12.82 GB / int8 13.49 GB each); **V3 = LoRA, 228,587,720 B ≈ 218 MB** ("released as LoRA for Maximum Flexibility" — stacks with Krea2 style/character LoRAs; "final release for the foreseeable future"). V2.5 "fixed incomplete realism translation of V2.5".
- **License (MEASURED, card): Apache-2.0.**
- Trigger (MEASURED): `transform the image to realistic photograph`; auxiliary trained keywords (caucasian/woman/man/muscular; gaze angles; backlight/Film filter/hazy; attire; anatomical). **Dual-image identity transfer (EXPERIMENTAL):** Fig 1 = base anime pose, Fig 2 = reference person; trigger `with the character looking exactly like the one in Figure 2.`
- Community signal (MEASURED): 4,648 downloads / 67 likes (API 2026-12-09); created 2026-08-05; Civitai page (AIGC-Singularity, model 2808492) + RunningHub online demo; repo ships 2 workflow JSONs (V2, V3) — directly loadable.

**Fit for OUR lanes (MEASURED against local inventory):**
- **Krea2_Turbo base PRESENT:** `diffusion_models\krea2_turbo_bf16.safetensors` (+ `krea2_turbo_fp8_scaled`) → V3 LoRA drops into our existing Krea2 rig (8-step / cfg-1 turbo path matches our KSampler settings).
- Overlap/adjacency (MEASURED, local): we already have `loras\Krea2-realism-V2.safetensors` + Identity Edit v1.2 (ref_boost 4.0) for face-locking char1/char2 (D137/D023). Anything2RealCharacters = stylized→photoreal *style conversion* (different job than identity locking); its dual-image persona path is experimental and overlaps our identity-edit workflow.
- Possible uses (data only): channel-2 cast generation (realistic people from stylized refs); photoreal versions of Jaisal/Zidhan frames if a realistic channel is wanted; stacking with our Krea2 style LoRAs (card claims LoRA-stacking compatibility).

**Community reports (GAP, logged):** Reddit search attempt blocked (network policy, see item 1); no independent quality reports retrieved. Card's own V2→V3 improvement claims + 4.6k downloads / 67 likes + Civitai presence are the available signal.

**Labeled recommendation (D367 — author picks):** zero-infrastructure fit (base already local; 218 MB LoRA + shipped workflow JSONs). Relevant if stylized→photoreal conversion is a wanted output for channel-2 cast or character sheets; not a replacement for Identity Edit v1.2 (different job).

## Item 5 — MiniMax official (@MiniMax_AI), 10 posts, 2026-08-09 → 08-11

Full text of ALL 10 posts recovered (tier: `api.fxtwitter.com` — all HTTP 200). Post IDs cited for every claim.

| # | Post ID | Date (UTC) | RT | Carries |
|---|---------|------------|----|---------|
| 1 | `2086253065657790895` | 2026-08-09 00:47 | 65 | **Reddit AMA recap — the roadmap post** |
| 2 | `2086253149308997637` | 2026-08-09 00:48 | 0 | Link: Reddit AMA thread (`r/StableDiffusion/comments/1vh9rtw/ama_minimax_h3_team_ask_us_anything…`) |
| 3 | `2086678799329136969` | 2026-08-10 04:59 | 9 | H3 benchmark + robotics dataset + "so many H3s" |
| 4 | `2086685565722984842` | 2026-08-10 05:26 | 7 | **@ComfyUI livestream thanks** (quantization/offloading/Context-IR) |
| 5 | `2086685611835245038` | 2026-08-10 05:26 | 0 | Link: livestream `youtube.com/watch?v=S9O3FPumX4Q` |
| 6 | `2086724681219068006` | 2026-08-10 08:01 | 6 | **ThursdAI conversation takeaways** |
| 7 | `2086940119324565748` | 2026-08-10 22:17 | 167 | **H3 inference engine for Mac by @antirez (creator of Redis)** |
| 8 | `2087012624831860798` | 2026-08-11 03:05 | 28 | "Still can't believe this is happening" (reaction follow-up) |
| 9 | `2087084610547319058` | 2026-08-11 07:52 | 23 | **Sol Engine** — local H3 inference speed |
| 10 | `2087326474114384381` | 2026-08-11 23:53 | 6 | "Let H3 cook!! 👨🏿‍🍳🔥" (short hype post) |

**Per-post detail (full-text summaries, ID cited):**
1. **`2086253065657790895`** — AMA recap, headline: *"shipping next and YES WE WILL KEEP OPEN UNTIL AGI ARRIVES."* Items: (a) **Open-source mission** — "as copyright matters settle, transitioning to an **Apache-2.0** license is on the table"; a **technical report on H3's development** "in the works and will be published soon." (b) **H3-Regenerate-2K** — "planning to open-source… a dedicated **latent-space DiT regeneration model** — not just a base checkpoint rerun and not a pixel upscaler"; efficiency/quality tuning in progress; local-run target. (c) **Sparse attention** — "MoBA-style, train-aware block selection. Expect a relatively conservative reference implementation in the near term with the goal of zero perceptible quality loss. Let's build device-specific speedups together!" (d) **Low-step variants** — released checkpoint is already CFG-distilled; "a **4-NFE / 8-NFE variant is under active consideration**"; "huge shoutout to the community — the Turbo LoRAs you've built are genuinely fantastic." (e) **Unified image generation & editing** — "YES: we plan to open-source a **unified text-to-image and general image-editing model derived directly from the H3 lineage**. It is currently in post-training refinement." (was the most-asked topic, 193 upvotes). (f) **60-second workflows** — "**Ref2VA supports continuation (just feed the previous clip as the reference)**"; a Redditor's chained 60-second workflow: "That capability is real and was retained from our pretraining phase~."
3. **`2086678799329136969`** — "Looking forward to the **MiniMax H3 benchmark, the MiniMax H3 robotics dataset**, and seeing so many H3s around the world." (benchmark + robotics dataset teased; "so many H3s" = H3-named robots in the wild.)
4. **`2086685565722984842`** — "Huge thanks to **@ComfyUI** for an incredible livestream! From **reference-to-video and native audio, to multi-shot commercial creation**, MiniMax H3 showcased the expanding possibilities of open-weight video models. The stream also took a deep dive into **quantization, offloading, Context-IR, and practical deployment on consumer-grade GPUs**."
6. **`2086724681219068006`** — ThursdAI takeaways: H3 compared directly alongside **Seedance, FLUX and WAN**; @altryne called H3 "the leading open weights open model" — "Open weights, hostable by yourself, finetunable." Within ~48 h of launch the community shipped LoRA support, Apple Silicon/MLX, ComfyUI quantizations. **Omni Reference + character consistency** called "a major leap" (@blizaine: "as good as anything I've seen" for recreating a character across environments; "images, voices, audio and video can all become references"). **Context-IR + Regenerate-2K**: "generate locally with H3, optimize multimodal context when needed, then regenerate a 768p result at 2K using the original references rather than simply upscaling it."
7. **`2086940119324565748`** — "One of the best programmers on Earth just wrote a **MiniMax H3 inference engine for Mac computers**. Open weights mean anyone can bring H3 to any hardware, and sometimes 'anyone' turns out to be the **creator of Redis**. You can't hire this, you can only open-source and let it happen. Thank you **@antirez**. Enjoy, modify, and so forth."
8. **`2087012624831860798`** — "Still can't believe this is happening" (reaction follow-up to the above burst).
9. **`2087084610547319058`** — "If you're struggling with the **inference speed of your local MiniMax H3 model**, this is probably what you're missing. **The community loves Sol Engine** — thank you for setting so many GPUs on fire and making people feel GPU rich!" (teaser; engine details/GitHub in linked media, not in the post body — gap logged.)
10. **`2087326474114384381`** — "Let H3 cook!! 👨🏿‍🍳🔥" (no further claims in body).
2/5. **`2086253149308997637`**, **`2086685611835245038`** — link-only posts (AMA thread URL; livestream URL), as tabulated.

**Overall picture (synthesis — every claim carries its post ID above):**
- **Open-weight policy + timeline:** H3 stays open ("YES WE WILL KEEP OPEN UNTIL AGI ARRIVES" — `2086253065657790895`); Apache-2.0 transition "on the table" pending copyright settlement (`2086253065657790895`). Consistent with item 1 (Nov 2026): derivatives still ship under the MiniMax H3 Community License with non-EU/UK/KR/US territory.
- **Roadmap (all `2086253065657790895` unless noted):** H3-Regenerate-2K open-sourcing (latent-space DiT regeneration, not an upscaler); H3 technical report imminent; sparse-attention (MoBA-style) reference implementation; 4-NFE/8-NFE low-step variants under consideration; unified T2I + general image-editing model from the H3 lineage in post-training. Plus: H3 benchmark + robotics dataset (`2086678799329136969`).
- **Local-inference ecosystem:** antirez (Redis creator) wrote an H3 Mac engine (`2086940119324565748`, reaction `2087012624831860798`); **Sol Engine** = the community local H3 speed engine (`2087084610547319058`); ComfyUI's official H3 livestream covered quantization/offloading/Context-IR on consumer GPUs (`2086685565722984842` + link `2086685611835245038`).
- **Flags for OUR lanes:**
  - **S1 Jaisal H3 R2V sprint:** Ref2VA continuation ("just feed the previous clip as the reference"; 60-second chains "real, retained from pretraining" — `2086253065657790895`) officially validates our >15s chaining approach; our ComfyUI H3 workflows are in the official showcase (`2086685565722984842`).
  - **Item 1 ReFrame LoRA:** the community LoRA ecosystem is officially praised ("the Turbo LoRAs you've built are genuinely fantastic" — `2086253065657790895`); ReFrame runs the same Ref2VA lane our stack already has (ref2va base + Pika Flex speed LoRA verified local).
  - **Watch:** H3-Regenerate-2K (sits directly above our 768p outputs — `2086253065657790895`, `2086724681219068006`); Apache-2.0 transition would change the territory terms currently binding H3 derivatives (item 1 card).

## Final comparison (data + labeled recommendations only — D367)

| # | Item | Verdict-for-us (labeled) | License | Effort | Risk |
|---|------|--------------------------|---------|--------|------|
| 1 | ReFrame H3 LoRA | **Strong H3-lane fit** — post-gen video edit/inpaint (move subject, widen, fill gaps); base + speed LoRA + VAE + TE already local | MiniMax H3 Community (commercial OK; territory non-EU/UK/KR/US) | **Low** — 569 MB LoRA (+ optional ReFrame node pack/editor) | Medium — v1 experimental; live-action only; no 3D; grey-128 input prep = new workflow |
| 2 | Qwen4-35B-A3B abliterated UD | **Main-LLM upgrade candidate** (3B-active MoE, 1M ctx, vision, MTP) — tier choice to author (UD-Q4_K_M 35.2 GB / UD-IQ4_XS 32.0 / UD-IQ2_XS 24.5) | Apache-2.0 | **Medium** — 24–36 GB download + llama.cpp ≥ b13077 check + PLE RAM-offload config | Low-Med — young arch/ecosystem; refusal-removed (99%→10%); PLE offload = new data path |
| 3 | Cohere Transcribe 2 Nano | **English ASR: good free local tier** (450M / 870 MB, word timestamps, Apache-2.0); **Malayalam: NOT supported — D386 gate fails** | Apache-2.0 | Low — 870 MB + transformers main branch | Low for EN; N/A for Malayalam |
| 4 | Krea2 Anything2RealCharacters | **Drop-in Krea2 fit** (Krea2_Turbo base local; 218 MB LoRA; shipped workflow JSONs) — stylized→photoreal; complements, not replaces, Identity Edit v1.2 | Apache-2.0 | **Low** — 218 MB LoRA | Medium — V3 fixed V2.5 realism gaps (card); dual-image identity experimental; independent quality reports thin |
| 5 | MiniMax H3 official signals | **Directional:** H3 stays open; Apache-2.0 "on the table"; Regenerate-2K + unified T2I/editor + 60s Ref2VA continuation on roadmap; Sol Engine + antirez Mac engine = local-speed options | n/a | n/a | n/a — roadmap items unverified until shipped |

## Gap log (2-strike rule applied)

- **`web_fetch` (harness proxy): DEAD** all session (`TypeError: fetch failed` on every URL) → plain-HTTP tier via `curl.exe` used for all 29 fetches (29/29 HTTP 200; HF ~0.6 s, fxtwitter ~10 s).
- **`mcp__websearch__*`: DEAD per brief** — not used.
- **Reddit community tier (items 1 & 4):** 1 attempt each → both "whoa there, pardner" network-policy block (IP × automation-fingerprint wall, consistent with D278 findings). Next tier per D202: CDP real browser (`utilities\real_browser_fetch.py`) or daily-RAG paced tier — not run this session (brief cap: 1 attempt per tier).
- **X community search:** fxtwitter has no search endpoint — sentiment beyond the 10 official posts not retrieved (gap).
- **MiniMax H3 benchmark + robotics dataset:** teased in `2086678799329136969` — content not published at fetch time (expected gap).
- **Sol Engine details / antirez Mac engine repo:** named in posts `2087084610547319058` / `2086940119324565748` — URLs/GitHub not in post bodies (gap).
- **Benchmarks image:** official Qwen4 card publishes scores as an image (`score.png`) — numbers not text-extractable (gap; directional claims only from card prose).

