# Daily RAG watch — rolling file (D201/D202)

One `## <date>` block appended per daily run. **Mechanism change 2026-11-27:** the
watch runs headless via the Windows task `VsCodeMcp-BatchDaily` (08:00, one by
one after the model-download jobs) — session reminders `schedule-e309d98d` (daily
09:00) and `schedule-7bbb5029` (Monday 10:00) are REPLACED and deleted; the
script writes `rag/news/weekly_watch_<date>.md` and the batch appends the
consolidated block below (the 11-25/11-26 blocks were catch-ups from store
files — the watches ran, the consolidated append was the miss).
Format per block: **new relevant items** (what it is +
how it helps us) → **action items** → **source failures** (honest, one line
each). Mondays also get the full extended weekly report
(`docs/research_watch/<date>_weekly.md`).

**URL RULE (2026-10-30, user directive):** every relevant item line carries
its **source URL** (reddit / X / civitai / HF) — taken from the `url:`
frontmatter field of the `rag/news/<date>/<source>_*.md` files (100% present;
the X tier, when it works, stores tweet URLs the same way). Angle-bracket
form `<https://…>` so it survives markdown line-wrapping. Applies to all
future blocks (10-29 and 10-30 were retro-fitted 2026-10-30).

## 2026-11-26

**Sources:** Reddit ✅ 106 posts at 50+ (window 11-25..11-26, HTML top-page tier) · HF ✅ 7 trending + 1 top-downloads + 5 datasets · Civitai ✅ 0 (all boards quiet in window) · X ✅ 99 IDs (all backfill — see below). **Pipeline:** the 08:00 RAG schtask MISSED (PC asleep; LastRun still 11-25 09:36) → manually started 08:11; it completed the Reddit tier (118 store items, incl. 24 from the NEW `aivideo` subreddit) then went quiet — the 08:14 `StartWhenAvailable` catch-up instance died with `0xC0000142` (DLL-init). Manual fallback `daily.py --news-only` running at entry time (15 X feeds / HF trending / Civitai / 8 X keyword searches / digest pending). Community watch skipped at 09:00 (PC asleep) → run manually ~10:05, completed clean.

**New relevant items (vs 11-25 baseline):**

**Local-LLM tier (brain/writer/agent):**
- **t3_1y4va46 (262u) — "Inkling 2 mini ain't Qwen 3.8 27b"** (r/LocalLLaMA) — community debate pitting `strata-engine/Inkling-2-Mini` against OUR RUNNING model family. **VERDICT: context only** (brain-pool signal that Qwen3.8-27B is being compared at 27B-class; no tooling impact). <https://www.reddit.com/r/LocalLLaMA/comments/1y4va46/>
- **t3_1y4mech (254u) — `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`** — 27B ternary GGUF trending. **VERDICT: WATCH** (brain-pool GGUF candidate; carry-forward from 11-25 trending). <https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF>
- **t3_1y42wm9 (178u) — Baidu `ERNIE-5.5-Flash-Preview`** (r/LocalLLaMA + HF page 155u). **VERDICT: WATCH** (brain pool; flash-class open LLM). <https://www.reddit.com/r/LocalLLaMA/comments/1y42wm9/>
- **t3_1y48q6x (128u) — "Will llama.cpp adopt Strata's memory management?"** — llama.cpp is OUR LLM runtime. **VERDICT: WATCH** (memory-management change could affect the :8100 rig's VRAM behavior). <https://www.reddit.com/r/LocalLLaMA/comments/1y48q6x/>
- **t3_1y3hzp7 (190u) — `nari-labs/Qwen3.8-27B-NariQ-GGUF`** — the 11-25 watch item now at 8,795 downloads (trending). **VERDICT: WATCH** (Qwen A/B candidate; standing rule — no switch without an MTP check first). <https://huggingface.co/nari-labs/Qwen3.8-27B-NariQ-GGUF>
- **t3_1y3la3q (248u) — InclusionAI `Ling-3.2-air`** (HF 183 likes; `LingSante-3.1-flash` medical sibling 166) + **t3_1y3l96z (165u) — Aleph-Alpha `Kolibri-1.1`** + **t3_1y30xzl (116u) — `Aurora2-400M-A20M-QAT`**. **VERDICT: WATCH** (brain-pool context, carry-forward). <https://huggingface.co/inclusionAI/Ling-3.2-air>
- **t3_1y33jwq (130u) — "Qwen open source team threatens mutiny"** (r/StableDiffusion) + **t3_1y3jued (97u) — "Jensen back as CEO of NVIDIA"** (r/StableDiffusion, +Variety 51u) + **t3_1y4ub37 (106u) — "Price drop: RTX 6000 MaxQ $135K / R9700…"** (r/LocalLLaMA). **VERDICT: context only** (industry drama + GPU market). <https://www.reddit.com/r/StableDiffusion/comments/1y3jued/>
- **t3_1y050h6 (105u) — "Camoufox is gone"** (r/LocalLLaMA) — anti-detect browser project shut down. **VERDICT: skip** (no active dependency — our fetch ladder uses Playwright/Brave, not Camoufox). <https://www.reddit.com/r/LocalLLaMA/comments/1y050h6/>
- **t3_1y465ey (339u) — LeCun post** (top of window; x.com/ylecun) + **t3_1y43859 (155u) — `baidu/ERNIE-5.5-Flash-Preview` HF** + **t3_1y59owv (55u) — "David Fincher defends AI" (Deadline, Cliff Booth criticism — carry-forward)**. **VERDICT: skim/context.** <https://x.com/ylecun/status/2124550037912920090>

**3D / blockout route (movie-relevant — D269/D270):**
- **`codepawl/cmu-mocap-glb`** (HF trending dataset) — **CMU mocap clips in GLB format** — lands exactly on the blockout route: Willie's 11-25 GLB post showed blockout imports GLB characters with motion; a public mocap-GLB set = ready-made motion references for the Jaisal/Zidhan mannequins. **VERDICT: CHECK** (candidate source for blockout character motion; small download). <https://huggingface.co/datasets/codepawl/cmu-mocap-glb>
- **t3_1y3bi5m (323u) — Apple `DepthPro2`** (HF trending) — depth-estimation model. **VERDICT: WATCH** (depth → geometry for the blockout route; carry-forward from 11-25). <https://huggingface.co/apple/DepthPro2>
- **`ccore/ThreeJS-3D-Scenes-v2`** (HF trending dataset) — 3D scene dataset. **VERDICT: low priority** (set-geometry context only; carry-forward). <https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes-v2>

**H3 / image-model tier (movie pipeline — D270):**
- **t3_1y3tdzk (120u) — "H3 image is a no-brainer for me nowadays"** (r/StableDiffusion) — community consensus forming around H3-Image. **VERDICT: context** (supporting signal for the D270 H3 video-stage decision). <https://www.reddit.com/r/StableDiffusion/comments/1y3tdzk/>
- **t3_1y4xndx (90u) — `lovartai/H3-VAE-MT`** (HF) — an H3 VAE variant from Lovart. **VERDICT: WATCH** (VAE-swap candidate for the H3 rig — same thread as this morning's x_search hit @ostrisai "decoder-only finetune of the H3 Image VAE, drop-in replacement"). <https://huggingface.co/lovartai/H3-VAE-MT>

**X accounts: BACKFILL DAY — no new content in window.** 99 IDs; snowflake-verified newest per account: PixelAigc ≈ 2026-10 (2121…), MaxLiu09 ≈ 2026-10 (2109…), Nekodificador ≈ 2026-04 (2042…), xieenze ≈ 2025-02 (1906…), akatz ≈ 2025-01 (1878…), Alissonerdx ≈ 2014 (429…), diodiogod ≈ 2015 (594…). All older than the 11-25..11-26 window — the watch's X tier re-surfaced old timelines (dedup will keep them out of the store). Cookies healthy but **expire TOMORROW (11-27)** — re-copy needed (see action items).

**ACTION ITEMS:**
1. **`codepawl/cmu-mocap-glb`** — check as blockout character-motion source (D269/D270 route; GLB import proven by Willie's 11-25 post).
2. **`lovartai/H3-VAE-MT` + @ostrisai's decoder-only H3-Image VAE** — watch as H3 VAE-swap candidates (test against `wan_2.1_vae` in the i2i rig before adopting).
3. **NariQ-GGUF** (8,795 dl) — standing watch for the Qwen A/B decision (MTP check first; running = NVFP4-MTP-LOW on :8100).
4. **User-side (standing, URGENT):** re-copy X cookies (`auth_token` + `ct0` from Brave DevTools) — the current pair expires 2026-11-27 (TOMORROW); both X tiers (account feeds + the new keyword tier) go login-walled until then.
5. **Movie (standing):** blockout first scene (5's ground) awaits author's green light · author's i2i rig re-queue pending (C1 first, one-by-one).

**Source failures (honest):**
- Reddit: 106 items; ~40 are raw image/video/gallery links with no title (depth tier did not enrich) — top un-enriched: t3_1y0vaey (372u), t3_1y4kxm6 (231u), t3_1y1tdvc (177u), t3_1y04s0x (174u).
- X: 99 IDs, all snowflake-verified backfill (newest ≈ 2026-10) — no in-window content.
- Civitai: 0 items in-window on all boards (quiet, healthy).
- RAG 08:00 schtask: missed (PC asleep) AND the 08:14 catch-up died `0xC0000142` — manual `daily.py --news-only` fallback running; digest pending.
- Watch Reddit CDP tier: Brave CDP :9222 DOWN (not restarted with the flag) — watch fell back to its HTML top-page tier (106 posts captured, so non-critical); CDP enrichment skipped.

## 2026-11-25

**Sources:** Reddit ✅ 25 posts at 50+ (top-week HTML tier) · HF ✅ 2 trending + 0 top-downloads + 3 datasets · Civitai ✅ 0 (all boards quiet in window) · X ✅ 83 IDs (all backfill — see below). **Pipeline:** the 08:00 RAG schtask did NOT run today (LastRun 11-24 08:00, result 0xC000013A = control-C; PC asleep at trigger) → manually started 09:31 IST; process live, today's daily log present, digest pending (block-buffered). Community watch ran independently and completed clean.

**New relevant items (vs 11-24 baseline):**

**Local-LLM tier (brain/writer/agent):**
- **t3_1y3hzp7 (163u) — `nari-labs/Qwen3.8-27B-NariQ-GGUF`** — a NEW GGUF quant of OUR RUNNING model family (Qwen3.8-27B). **VERDICT: WATCH** — candidate for the Qwen A/B decision; current running choice = NVFP4-MTP-LOW on :8100, and no switch without an MTP check first. <https://huggingface.co/nari-labs/Qwen3.8-27B-NariQ-GGUF>
- **t3_1y3la3q (208u) — InclusionAI `Ling-3.2-air`** — new air-class open LLM (HF trending also carries the `LingSante-3.1-flash` medical sibling, 117 likes). **VERDICT: WATCH** — brain-pool context, no action today. <https://huggingface.co/inclusionAI/Ling-3.2-air>
- **t3_1y3l96z (136u) — Aleph Alpha `Kolibri-1.1`** — new open-model release. **VERDICT: WATCH** — brain-pool context. <https://huggingface.co/Aleph-Alpha/Kolibri-1.1>
- **t3_1xz5tym (357u) — `tencent/Hy4-flash` HF page now trending on reddit** — continuation of the 11-17 Hy4-Flash item (324u thread): **the HF weights page is now live** — last week's brain-pool candidate has landed. **VERDICT: CHECK FOR GGUF QUANTS before considering; no action for the running rig.** <https://huggingface.co/tencent/Hy4-flash>
- **t3_1y3eb0r (173u) — "Community standards: contributing to llama.cpp vs …"** (r/LocalLLaMA) + **t3_1y34mos (132u) — "Yet another opinion on Inkling 2 small"** — community/opinion threads. **VERDICT: skip** (no tooling impact). <https://www.reddit.com/r/LocalLLaMA/comments/1y3eb0r/>
- **t3_1y33jwq (120u) — "Qwen open source team threatens mutiny …"** (r/StableDiffusion) + **t3_1y3jued (79u) — "Jensen back as CEO of NVIDIA"** — industry drama/news. **VERDICT: context only.** <https://www.reddit.com/r/StableDiffusion/comments/1y33jwq/>
- **t3_1y11zlr (69u) — "Bank liable for AI agents' mistakes"** (businessinsider) + **t3_1xyljcr (67u) — "NYC's chatbot doom-loop fines"** (r/artificial) + **t3_1y3973d (59u) — "OpenRouter drops 3 inference providers"** — legal/regulatory/ecosystem. **VERDICT: context only.** <https://www.businessinsider.com/bank-liable-ai-agents-mistakes-2026-11>

**3D / depth (movie-project relevant):**
- **t3_1y3bi5m (306u) — Apple `DepthPro2`** — new depth-estimation model. **VERDICT: WATCH for the 3D blockout route** (stadium render / Cupid3D pipeline — depth quality feeds geometry). <https://huggingface.co/apple/DepthPro2>
- **ccore/ThreeJS-3D-Scenes-v2** (HF trending dataset) — 3D scenes dataset. **VERDICT: low priority** (geometry-layer context only). <https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes-v2>

**Movie industry:**
- **t3_1y2765i (52u) — "David Fincher defends AI" (Cliff Booth criticism, Deadline)** — the AI-film industry angle. **VERDICT: skim for movie-project context.** <https://deadline.com/2026/11/david-fincher-defends-ai-cliff-booth-criticism-1237230711/>

**X accounts: backfill day again — no new content.** 83 IDs; snowflake-verified: Alissonerdx newest = 2026-07-06 (plus 2014-01 backfill), diodiogod = 2015-05, rest older. All older than this window (11-23/11-24). Cookies healthy (expire 11-27 — 2 days left).

**ACTION ITEMS:**
1. **`nari-labs/Qwen3.8-27B-NariQ-GGUF`** — watch for the Qwen A/B decision (running = NVFP4-MTP-LOW on :8100; no switch without an MTP check).
2. **Apple DepthPro2** — watch for the 3D blockout route (stadium render).
3. **`tencent/Hy4-flash` HF page is live** — brain-pool candidate (carried from 11-17); check GGUF availability before considering.
4. User-side (standing): re-copy the X cookies before 2026-11-27 (expiry in 2 days).
5. Movie (standing): tomorrow AM run = 34 env plates + 41 face anchors + 6 brand (all three queues ready; author's manual tasks tonight).

**Source failures (honest):**
- Reddit: 10 store entries carry no titles (image/video/gallery-only, raw links) — the depth tier did not enrich them this run; skipped (no verdict possible). Top un-enriched: t3_1y0vaey (372u), t3_1y3fxfu (328u), t3_1y30tgf (164u).
- X: 83 IDs but all snowflake-verified backfill (newest 2026-07-06) — no new content in window.
- Civitai: 0 items in-window on all boards (quiet, healthy).
- RAG 08:00 schtask: missed today (LastRun 11-24, 0xC000013A interrupted) → manually started 09:31, process live, digest pending at entry time.

## 2026-11-17

**Sources:** Reddit ✅ 55 posts at 50+ (JSON 403 all subs as usual → HTML top-page tier) · HF ✅ 13 trending + 2 top-downloads + 6 datasets · Civitai ✅ 2 comfyworkflows (1 new) · X ✅ 146 IDs (all backfill — see below). **Pipeline:** the 08:00 RAG schtask caught up at **08:40** (PC boot ~08:40, `StartWhenAvailable` working) but was STILL RUNNING at watch time (result 267009 = 0x41301 executing; block-buffered log, 2 lines) — it continued in the background; the community watch ran independently with its own fetches (no re-run needed — the task is alive, not failed).

**New relevant items (vs 11-16 baseline):**

**Local-LLM tier (brain/writer/agent):**
- **t3_1xxlgpb (324u, 112 comments) — Tencent "Introducing Hy4 flash"** (official: <https://hy.tencent.ai/research/hy4-flash>) — a NEW open model from Tencent's Hunyuan line — brain-pool candidate; action: watch the HF `tencent` org for weights (org not on the weekly lab list — consider adding it) <https://www.reddit.com/r/LocalLLaMA/comments/1xxlgpb/>
- **t3_1xwgiow (116u, 85 comments) — "LFM-2.5-24B-A2B + Hermes is awesome!"** — Liquid AI's small MoE (24B total / 2B active) + Hermes finetune — brain-tier context (efficient locally) <https://www.reddit.com/r/LocalLLaMA/comments/1xwgiow/lfm2524ba2b_hermes_is_awesome/>
- **t3_1xxxs0a (114u) — "Small Gemma 4 tokenizers were recently updated by Google — fix for an issue that caused nonsense output when encountering certain tokens"** (gemma-4-E4B-it discussion #50) — brain-tier context (gemma4-12b = the LTX text-encoder family) <https://huggingface.co/google/gemma-4-E4B-it/discussions/50>
- **t3_1xxxbt9 (165u) — "Open weight models account for 30% usage at enterprises to save money"** — policy context <https://www.reddit.com/r/LocalLLaMA/comments/1xxxbt9/open_weight_models_account_for_30_usage_at/>

**HF (new this run):**
- **n4ze3m/tiny-voca (192 likes, 860 dl)** — 4.5M-param English TTS, two voices (F2/M2), CPU-only ~70× realtime, Apache-2.0, **M2 ranks 8th on the Open TTS leaderboard (16-Nov snapshot)** — audio-tier pool note (offline narration fallback; D041-compliant — no music; movie dialogue stays H3-native) <https://huggingface.co/n4ze3m/tiny-voca>
- **IFM/PAN2 (202 likes, 374 dl)** — the source org now trending (follows this morning's weekly #6 `Comfy-Org/PAN2` port note) — T2V pool candidate <https://huggingface.co/IFM/PAN2>

**Datasets (new):**
- **nvidia/USDCraft-10K (6.5k dl)** — simulation-ready **articulated 3D assets in OpenUSD** — asset class for the GEOMETRY layer (the world layer; articulated = animated props) <https://huggingface.co/datasets/nvidia/USDCraft-10K>
- **laion/laion-audio-xl (11.4k dl)** — 4.36M captioned audio clips (from CLAP2's 366M corpus) — audio-research context (D041: no-music rule — SFX corpus, not score) <https://huggingface.co/datasets/laion/laion-audio-xl>

**Civitai (1 new — verdict):**
- **2863388 (comfyworkflows, 986 dl, 30 likes) — "MiniMax H3 4/8-step Accelerating Workflow Collection (8GB)"** (u/luckyboy2026) — H3 video + **lightx2v 4/8-step distillation LoRA** + UniblockSwap for 8-GB GPUs (T2V / I2V / first-and-last-frame / R2V all in one). **VERDICT: NO ADOPT for our hardware** (32 GB 5090 — we run H3 natively on the tuned Kijai stack; the 8 GB rig is for low-VRAM machines) — but the **lightx2v 4/8-step speed-distillation idea is worth watching** (same family as the pi-H3 2–4-step calendar item) <https://civitai.com/models/2863388>

**Carried over (no new action):** regulation t3_1xu2mdo (398u) · rasa t3_1xwmnkw (236u) · lawyer rig t3_1xw2ogq (233u) · national open models t3_1xw4ue3 (181u) · strata regression t3_1xwttcw (165u) · IBM Granite prompt injection t3_1xw09tu (163u) · **ERNIE 5.5 Flash BASE page still the only ERNIE item (151u) — full Flash not out yet** <https://ernie.baidu.com/release/ernie-5-5-flash-base> · uncensored t3_1xutb77 (147u) · Qwen3.8-Flash-Next 2.99M dl · DavidAU 9B GGUF 2.17M · Haru-4B 436 likes (rising) · chatrlabs QI2.1 quant 142.9k dl · **Abiray H3-Image-GGUF rising (288 likes, 155.5k dl — watch continues)** <https://huggingface.co/Abiray/MiniMax-H3-Image-GGUF> · Edge0-145B 41.6k dl · LongCat-2.5.

**X accounts: backfill day again — no new content.** 146 IDs; snowflake-verified: PixelAigc's new IDs = 2026-11-01/02, BennyDaBall new = 2026-10-19, xieenze_jr / MaxLiu09 / Nekodificador / akatz_ai = 2016–2025 backfill. All older than the 11-16 latests.

**ACTION ITEMS:**
1. **Watch the HF `tencent` org for Hy4-Flash weights** — new open model (324u thread) = brain-pool candidate; the org is not on the weekly lab list — consider adding it to the Monday reminder.
2. **Civitai 2863388 (lightx2v 4/8-step) — NO ADOPT for our hardware** (32 GB box); the distillation idea is tracked alongside the pi-H3 calendar item.
3. Carried from 11-16: read **t3_1xvpmt8** (10-min wordless H3 film "what broke" list) · skim **t3_1xvbwwg** (H3-Image multi-ref) · r/comfyui_workflows gate status pending today's daily-task completion (4th day GATED as of 11-16).
4. User-side (unchanged): FLUX3 gate (HF token + Agree click) · D041 drama-3 output-class check · X cookie re-copy before 2026-11-27.

**Source failures (honest):**
- Reddit JSON tier: 403 all subs (standing) → HTML top-page tier carried the 50+ list.
- 08:00 RAG task: caught up 08:40 (PC boot), still executing at watch time (267009; block-buffered log) — running in background, NOT a failure; the watch did not need the `daily.py --news-only` fallback.
- X syndication: 429 (standing) → all accounts via browser-head tier ✓ (146 IDs, backfill day). X cookies still set (expire 2026-11-27 — 10 days left).
- Civitai boards healthy (comfyworkflows 2 rows, 1 new).

## 2026-11-16

**Sources:** Reddit ✅ 36 posts at 50+ (JSON 403 all subs as usual → HTML top-page tier: r/artificial 34/50, r/ComfyUI 12/50, r/LocalLLaMA 15/49) · HF ✅ 14 trending + 1 top-download + 3 datasets · Civitai ✅ 1 new (comfyworkflows) + 0 new (hot/newest/newloras) · X ✅ 235 IDs (all backfill — see below). **Pipeline:** the 08:00 schtask ran CLEAN this morning (LastTaskResult 0, 131 items, "done" marker) — the first clean 08:00 boot run with the 11-15 `StartWhenAvailable=True` fix in place; no manual trigger needed.

**New relevant items (vs 11-15 baseline):**

**H3-Image / H3-Video (our film stack):**
- **t3_1xvpmt8 (10u, r/ComfyUI) — "10-minute wordless animated film with MiniMax H3, LTX-2.5 and Wan 2.2 — what broke and how I got around it"** — the day's most relevant item: a 10-minute wordless film on OUR exact model class (wordless = also fits the no-music rule, D041) with an explicit failure/fix list — long-form lessons for the movie <https://www.reddit.com/r/comfyui/comments/1xvpmt8/i_made_a_10minute_wordless_animated_film_with/>
- **Abiray/MiniMax-H3-Image-GGUF (236 likes, 127.8k dl)** — community GGUF quant of H3-Image — an alternate/lighter runtime route for our image stack (we run int8 convrot natively); watch, evaluate only if the current stack proves heavy <https://huggingface.co/Abiray/MiniMax-H3-Image-GGUF>
- **t3_1xvbwwg (7u) — "MiniMax H3-Image multi-reference workflow"** — community multi-ref H3-Image workflow; skim for our anchor-rig slot-order ideas <https://www.reddit.com/r/comfyui/comments/1xvbwwg/minimax_h3image_multireference_workflow/>
- **t3_1xwkggi (7u) — "3 months of practice on MiniMax H3"** — community H3 experience post; skim <https://www.reddit.com/r/comfyui/comments/1xwkggi/3_months_of_practice_on_minimax_h3/>
- **t3_1xttr3q (6u) — "continuity problems where the alien is slightly changing across scenes even though I generate each scene with the same reference image"** — the community hitting EXACTLY our WORLD BOOK problem (same-ref continuity drift); cross-validates the two-layer design (appearance anchor alone is not enough — hence the geometry layer) <https://www.reddit.com/r/ComfyUI/comments/1xttr3q/>

**LTX-2.5 (our ~Nov-26-era calendar item — checkpoint still not dropped):**
- **t3_1xuk5dd (7u) — "I built a timeline editor for LTX 2.5 in ComfyUI (workflow included)"** — community tooling ahead of the checkpoint drop; ready-made test rig for when LTX-2.5 lands <https://youtu.be/bfTLDC0c2sQ>

**New image-model contender:**
- **t3_1xw5y0y (29u) — "A quick MOSS-Image news round-up — 14th November 2026"** + **t3_1xv1r6o (5u) — "KREA2 vs Z-Image vs Moss vs Qwen 2.1 which one should I choose?"** — MOSS-Image is surfacing as a t2i/i2i contender next to our Krea2 reference stack; watch <https://www.reddit.com/r/comfyui/comments/1xw5y0y/a_quick_mossimage_news_roundup_14th_november_2026/> <https://www.reddit.com/r/StableDiffusion/comments/1xv1ql8/krea2_vs_zimage_vs_moss_vs_qwen_21_which_one/>

**Local LLM tier (brain/writer/agent):**
- **t3_1xwttcw (139u, 95 comments) — "Latest version of strata made my Qwen3.8-Flash-Next dumb and useless"** — strata-tool regression report on the Qwen3.8-Flash-Next family (our brain family); we run llama.cpp not strata — context only <https://www.reddit.com/r/LocalLLaMA/comments/1xwttcw/latest_version_of_strata_made_my_qwen38flashnext/>
- **higurashi-ai/Haru-4B (312 likes, 2k dl)** — 4B character model — marginal for the brain tier; a possible tiny roleplay model for the kids' short app (D135) <https://huggingface.co/higurashi-ai/Haru-4B>
- **adventists-ai/Sophon-Realtime-v1 (261 likes, 0 dl)** — brand-new realtime model — watch for the realtime tier <https://huggingface.co/adventists-ai/Sophon-Realtime-v1>

**Geometry layer (the new Panorama-Stickers world system, D224):**
- **codepawl/pixel-atlas-glb dataset (25.2k dl, trending) — 6,194 low-poly 3D GLB game objects with 16×16 pixel-art UV textures** — ready-made 3D world-object asset class = exactly what the Panorama Studio `world` input (mesh/splat) accepts; pixel style ≠ the film's photoreal look, but a test asset for the 3D-World stage <https://huggingface.co/datasets/codepawl/pixel-atlas-glb>
- **t3_1xvjgwk (8u) — "AI 4DGS Velma from Scooby-Doo"** — 4D Gaussian-splat characters; the splat world input is getting community traction <https://www.reddit.com/r/GaussianSplatting/comments/1xve6k6/>

**Civitai (1 new — verdict):**
- **2889463 (comfyworkflows, 387 dl, 30 thumbs) — "Using Minimax H3 as an AI GIF Generator"** — H3 2-second video → trim → frame-cut GIF loop (`video_minimax_h3_pixel_art_gif_maker.json`, 99 KB). **VERDICT: ADOPT as a side route** — graft onto our H3 R2V outputs for short-form previews / the kids' short app; zero new models needed (baseModel: MiniMax H3, which we run) <https://civitai.com/models/2889463>

**Context (no action):** Qwen3.8-Flash-Next still trending #1 (7.1k likes, 3.0M dl) · DavidAU Qwen3.5-9B GGUF 2.14M dl · chatrlabs QI2.1 quant 120.6k dl (the 11-15 lighter VNCCS candidate) · Edge0-145B 41.6k dl (infeasible on our 64 GB) · LongCat-2.5 + Arete-27B (11-15 pool) · **ERNIE 5.5 Flash BASE page still the only ERNIE item (151u/140u) — full Flash not out yet** <https://ernie.baidu.com/release/ernie-5-5-flash-base> · intfloat/multilingual-e5-small 9.5M dl (our RAG embedder class) <https://huggingface.co/intfloat/multilingual-e5-small> · creative/short-form chatter: "turning AI glitches into a sitcom plot" (32u) + 8×V100 lawyer rig + regulation/national-model threads — context <https://www.reddit.com/r/LocalLLaMA/comments/1xu2mdo/the_regulation_of_local_ai_couldshould_be_viewed/>

**X accounts: backfill day again — no new content.** 235 IDs fetched; snowflake dates verify every account's newest ID is OLDER than the 11-15 latests (BennyDaBall newest = 2026-10-19, xieenze_jr newest = 2025-03-30, MaxLiu09/PixelAigc/akatz_ai/Nekodificador = 2016-2025 backfill).

**ACTION ITEMS:**
1. **Read t3_1xvpmt8** (the 10-minute wordless H3 film — the "what broke" list) — long-form lessons for the movie; HTML-tier fetch (Reddit JSON walled).
2. **Skim t3_1xvbwwg** (H3-Image multi-reference workflow) — slot-order ideas for our anchor rig.
3. **Watch Abiray H3-Image-GGUF** — evaluate as the lighter H3-Image runtime only if the int8 convrot stack proves heavy.
4. **r/comfyui_workflows GATED 4th straight day** (now even with the warm-profile retry) — bounded gap: the main r/ComfyUI sub is healthy (12 items). Next escalation = manual Brave-browser copy of the sub (user tier) OR accept the gap a week.
5. **LTX-2.5 checkpoint** — still not dropped; the t3_1xuk5dd timeline editor = ready-made test rig for the moment it lands.

**Source failures (honest):**
- Reddit JSON tier: 403 all subs (standing) → HTML top-page tier worked (r/artificial 34/50, r/ComfyUI 12/50, r/LocalLLaMA 15/49).
- **r/comfyui_workflows GATED 4th straight day** — JSON 403 + mirrors dead (redlib.catsarch.com "success (no content)", redlib.perennialte.ch 410) + HTML top page GATED even in a WARM profile (rc=3, no shreddit-post cards). The 11-15 warm-profile escalation did NOT break the gate.
- X syndication: 429 (standing) → all accounts via browser-head tier ✓ (235 IDs, bodies saved; backfill-heavy day).
- Civitai boards healthy (hot 0/30, newest 0/25, comfyworkflows 1/15, newloras 0/15; author tier 1 resolved, 0 unresolved).

## 2026-11-15

**Sources:** Reddit ✅ 56 posts at 50+ (JSON 403 all subs as usual → HTML top-page tier; r/artificial 29/50) · HF ✅ 27 trending + 3 top-downloads + 13 datasets · Civitai ✅ 2 items, 0 new · X ✅ 155 IDs (all backfill — see below). **Pipeline note (the big one):** today's 08:00 schtask MISSED (PC asleep at trigger; the task had `StartWhenAvailable=False`) → manually triggered 08:52:44 → **clean completion ~09:00 (LastTaskResult 0, "daily RAG complete", digest fresh) = first clean task-context run since 11-04** (11-14's 08:29 attempt died `0x800710E0` pre-flush). **Fix persisted: `StartWhenAvailable=True`** → future missed 08:00s auto-catch-up on next boot. Gotcha learned: task-context python is BLOCK-buffered to `scheduled.log` — liveness must be verified via the process tree (cmd→venv→uv-python `daily.py` + `node mcp_fetch.js` child), not the log mtime.

**New relevant items (vs 11-14 baseline):**

**H3-Image / our A/B leg:**
- **t3_1xu3dum (145u, r/StableDiffusion) — "native 100 megapixel no upscaling minimax h3"** — H3-Image at 100 MP native, no upscaler = resolution-ceiling context above the 33 MP akatz item (11-14) and our 16 MP leg — post-A/B resolution-step target <https://www.reddit.com/r/StableDiffusion/comments/1xu3dum/native_100_megapixel_no_upscaling_minimax_h3/>
- **chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized (296 likes, 96k dl)** — quantized QI2.1 (omni) — optional lighter route for our QI2.1 pose stack (VNCCS currently runs bf16 UNET + int8 CLIP) — evaluate only if the current stack is too heavy <https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized>

**Local LLM tier (brain/writer/agent):**
- **Edge0/Edge0-145B-NVFP4 (HF trending) + edge0.ai blog (141u)** — 145B frontier-class NVFP4 "on your own computer" — writer/agent-tier candidate; our 64 GB RAM rig is marginal (145B NVFP4 ≈ 80 GB+) — watch, likely not feasible <https://edge0.ai/blog/introducing-edge0-145b-frontier-ai-capabilities-on-your-own-computer> <https://huggingface.co/Edge0/Edge0-145B-NVFP4>
- **Qwen/Qwen3.8-Flash-Next official repo trending #1 (7131 likes, 3.0M dl)** — official home of the flash variant our brain family is benchmarked against (11-14 carried the unsloth GGUF; now official) <https://huggingface.co/Qwen/Qwen3.8-Flash-Next>
- **moonshotai/Kimi-K3.1-Pro (2037 likes, 41k dl)** + **meituan-longcat/LongCat-2.5** + **NousResearch/Arete-27B** + **DavidAU/Qwen3.5-9B-Defiant-Fable-NEO-IMATRIX-MAX-MTP-GGUF (1770 likes, 2.1M dl)** — brain/agent pool expansion (the 9B MTP-quant = agent-tier candidate) <https://huggingface.co/moonshotai/Kimi-K3.1-Pro> <https://huggingface.co/meituan-longcat/LongCat-2.5> <https://huggingface.co/NousResearch/Arete-27B> <https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF>

**Watch items (calendar):**
- **ERNIE 5.5 Flash BASE release page live** (140u) — our ~Nov-26 calendar item: the base model is public now, full Flash still pending <https://ernie.baidu.com/release/ernie-5-5-flash-base>
- **arXiv 2610.14162 — "Next-Concept Modeling: Fast, Parallel Coarse-to-Fine Text Generation" (380u, day's top LocalLLaMA item)** — Ré/Mirhoseini group: multiscale-VQ-VAE + level-parallel transformer; 21× faster than strongest DLM on LM1B, 31× on XSum — fast-text-generation direction relevant to our writer/agent tier (local inference) — read-only for now <https://arxiv.org/abs/2610.14162>

**Context (no action):**
- 8×V100 "lawyer rig" running 80% of DeepSeek V4-1-Flash @ 4-bit NVFP4 + 1 TB RAM (190u) — multi-GPU NVFP4 context <https://www.tomshardware.com/tech-industry/artificial-intelligence/lawyer-upgrades-eight-v100-private-ai-server-to-run-80-percent-of-deepseek-v4-1-flash-at-4-bit-nvfp4-precision-adds-1tb-of-ram-an-nvidia-rtx-3090-and-fixes-crashes-caused-by-a-bad-psu>
- 96 GB RTX 5090 China listing re-trending (254u) <https://videocardz.com/newz/alleged-geforce-rtx-5090-with-96gb-listed-for-sale-in-china> · Jensen Huang "resigns from CEO" r/StableDiffusion (160u — unverified community claim) <https://www.reddit.com/r/StableDiffusion/comments/1xue4mk/jensen_huang_resigns_from_ceo_position_nvidia/>

**Civitai: 0 new** — 112902 (DreamShaper XL) + 2877939 (LTX-2.5 universal low-VRAM workflow) both = 11-14 items; the LTX-2.5 checkpoint is still not dropped <https://civitai.com/models/2877939>.

**X accounts: backfill day — no new content.** 155 IDs fetched; every "new" ID is OLDER than the 11-14 latests (store dedupes): MaxLiu09 = 2024-11 IDs, akatz_ai = 2024-25 IDs, diodiogod = 2020 IDs, xieenze_jr = 2024 IDs (4K-gen + SANA linear-DiT posts) + `2119663862274503050` whose body has failed 3× (11-11/11-12/11-14 — empty every time, likely deleted/private) <https://x.com/xieenze_jr/status/2119663862274503050>. Benny's 13 "new" = pre-11-14 timeline backfill (his 11-14 posts remain the latest).

**ACTION ITEMS:**
1. **Nov-16 pi-H3 (PrunaAI) arrival → test the hybrid leg** (HyperFlow-Flash INT8 @ 6 steps + P-H3 LoRA) — carried over; Benny's 5090 numbers are the benchmark (8.7 s @ 8 MP, <1 s drafts).
2. **User (browser, no GPU):** Benny's Qwen Image 2.1 Turbo NVFP4 v2 + civitai 3045966 all-in-one H3-Image+Pose-Studio — carried over.
3. **chatrlabs QI2.1 quant** — evaluate as the lighter VNCCS/pose-gallery route only if the bf16+int8 stack proves too heavy.
4. **r/comfyui_workflows GATED 3rd straight day** — escalate per the 11-14 rule: next run = browser-tier retry from a WARM profile.
5. **ERNIE 5.5 Flash** — watch for the full release (base is live now).

**Source failures (honest):**
- Reddit JSON tier: 403 all subs (standing) → HTML top-page tier worked (r/artificial 29/50).
- **r/comfyui_workflows HTML tier GATED 3rd straight day** (rc=3, no shreddit-post cards even in a fresh temp profile) → warm-profile browser retry next run.
- X syndication: 429 (standing) → all accounts via browser-head tier ✓ (155 IDs, bodies saved; backfill-heavy day).
- xieenze_jr 2119663862274503050: body empty 3 runs straight (11-11/11-12/11-14) — likely deleted/private.
- Civitai boards healthy (hot 30 / newest 25 / comfyworkflows 15 / newloras 15) — 0 new items.

## 2026-11-14

**Sources:** Reddit ✅ 68 posts at 50+ (JSON 403 all subs as usual → HTML top-page tier; r/comfyui_workflows GATED 2nd straight day) · HF ✅ 39 trending + 6 top-downloads + 24 datasets · Civitai ✅ 4 items, 2 new · X ✅ all 7 accounts via browser-head, 40 tweets with full bodies (session healthy — no rotation). **Pipeline note:** 08:00 schtask catch-up died at launch (no log, stale code) → manual re-run hung ~12 min on a transient x.com stall (established conn, server sending nothing — same class as the user's Brave x.com hang this morning) → killed + re-run clean in 8 min (2696 items, 220 newly indexed, store 2864). All X tiers carry hard timeouts (30/90/300s) so no indefinite hang possible.

**New relevant items (vs 11-13 baseline):**

**H3-Image / H3 video (our A/B core):**
- **BennyDaBall_OG (A/B ground truth) validated OUR planned combo** — HyperFlow's Flash INT8 + PrunaAI P-H3 image LoRA → H3 images on a single 5090: 3872×2176 (8 MP) 8.7 s @ 6 steps vs 14.1 s stock H3 INT8; under 1 s at small sizes (512×288: 0.86 s); seed-only change 1344×768 in 0.86 s. Caveat: Flash 6-step "moves compositions vs stock" (his fisherman grew a hood); P-H3's own 8-step schedule stays closer (+1.7 s). All local ComfyUI. <https://x.com/BennyDaBall_OG/status/2120949801621807429>
- **Benny 16 MP benchmark table** (stock ComfyUI 0.45.0, 6 steps, 5090): 2048² BF16 8.24 s / W4A8 3.68 s / NVFP4 3.07 s; 4096² BF16 27.40 s / W4A8 14.52 s / NVFP4 12.93 s; sizes 40.23/12.55/12.54 GB — reference parity numbers for our 16 MP leg. <https://x.com/BennyDaBall_OG/status/2121291541683577120>
- **Benny Qwen Image 2.1 Turbo NVFP4 v2** — rebuilt with next solver, calibrated on image EDITING (not just t2i): LPIPS 0.166→0.136, PSNR 20.5→21.3 dB, edits 25% lower error per step; same 5.69 GB/speed; drop-in stock ComfyUI. Relevant to our identity-edit leg. <https://x.com/BennyDaBall_OG/status/2121074516382162996>
- **MiniMaxAI/MiniMax-H3-Image** — official H3-Image model on HF (trending #1, 949 score, 437k dl; t2i/i2i/image-editing). <https://huggingface.co/MiniMaxAI/MiniMax-H3-Image>
- **Comfy-Org/MiniMax-H3-Image** — official ComfyUI port (trending 318, 1.25M dl). <https://huggingface.co/Comfy-Org/MiniMax-H3-Image>
- **Viggle/Viggle-Remake** — MiniMax-H3-based **character-replacement video-editing LoRA** (v2v, GGUF, 183k dl) — the video-side counterpart of our image char-swap. <https://huggingface.co/Viggle/Viggle-Remake>
- **VideoRebirthAI/hyperflow-h3-flash** — H3 video (audio-video, t2v/i2v) in GGUF/safetensors (389k dl) — the model Benny's hybrid uses; local H3-video candidate. <https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash>

**Pose pipeline (our pending build):**
- **facebook/sam-3d-body-dinov3** — 3D human mesh recovery + human pose estimation (Meta, 1141 likes) — pose-reference asset candidate alongside the nvidia PhysicalAI-Human dataset. <https://huggingface.co/facebook/sam-3d-body-dinov3>

**Civitai (first new items since 11-12):**
- **2877939 "LTX 2.5 — Pure 2K/3K Ultra-Low VRAM (Universal Workflow)"** (NeronLTXEngine, LTXV 2.5, 8 reviews) — **config-only upload** (18.5 KB); checkpoint comes separately — watch for it (next-gen LTX for our labs route). <https://civitai.com/models/2877939>
- **112902 DreamShaper XL Turbo-Lightning** — 2024 classic back on hot (641k dl) — no-adopt (SDXL base; we're on Krea2/H3/LTX). <https://civitai.com/models/112902>

**Training tools / quant (next character training + brain A/B):**
- **Fizgig v9.7.0** released (supersedes the v9.6.0 update plan from 11-13). <https://github.com/shootthesound/Fizgig/releases/tag/v9.7.0>
- **unsloth/Qwen3.8-Flash-Next-GGUF** (2.3M dl) + **huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF** (4M dl) + **tencent/Qwen3.8-27B-DSpine-b16** (speculative-decoding draft model, sglang — caveat: our brain runs llama.cpp, DSpine is sglang-native) — brain A/B pool keeps expanding. <https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF> <https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF> <https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16>
- **xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic** — top trending (3657) — 9B heretic merge, agent-fast context only. <https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic>
- Reddit: "train your own LLMs with less memory" (151 up) <https://www.reddit.com/gallery/1xtgnh9> · "macaq beats unsloth GGUFs" (135 up) <https://www.reddit.com/gallery/1xto0fa> · llama.cpp PR 28392 (139 up) <https://www.reddit.com/gallery/1xt9o3t>

**Audio (D041 — TTS/narration only, no music):**
- **Zyphra/ZONOS3-Mini** — multilingual TTS + voice cloning, GGUF (13k dl) — OmniVoice territory candidate. <https://huggingface.co/Zyphra/ZONOS3-Mini>
- **ConwayResearch/Underdog-Woof** — on-device CPU-only TTS (numpy) — zero-GPU narration fallback. <https://huggingface.co/ConwayResearch/Underdog-Woof>
- OmniVoice community thread #2 (125 up) — the 11-13 confirmation keeps rippling. <https://www.reddit.com/gallery/1xs46nh>

**GPU/hardware context (no action):**
- Alleged **96 GB RTX 5090** listed in China (254 up) <https://videocardz.com/newz/alleged-geforce-rtx-5090-with-96gb-listed-for-sale-in-china> · CMP 170HX voltage-glitch → A100 viral (244 up) <https://www.reddit.com/gallery/1xu1dkz>
- **speridlabs/idol** — Gaussian-splatting image-to-3D (Apache-2.0, 2.3k likes) — 3D context, no adopt. <https://huggingface.co/speridlabs/idol>

**X account activity (40 new, full bodies saved):** BennyDaBall_OG 5 (3 relevant above) · MaxLiu09 7 <https://x.com/MaxLiu09/status/2121199711055172041> · akatz_ai 7 <https://x.com/akatz_ai/status/2112625528805208257> · Alissonerdx 5 <https://x.com/Alissonerdx/status/2108452516556829295> · PixelAigc 5 <https://x.com/PixelAigc/status/2116445686577265633> · xieenze_jr 6 <https://x.com/xieenze_jr/status/2109484157952999505> · diodiogod 5 <https://x.com/diodiogod/status/620828381482191488>

**ACTION ITEMS:**
1. **Nov 16 pi-H3 (PrunaAI/P-H3-Image-Comfy) arrival → test Benny's hybrid leg** (HyperFlow-Flash INT8 @ 6 steps + P-H3 LoRA) as the fast H3-Image leg — his 5090 numbers: 8.7 s @ 8 MP, <1 s drafts; watch composition drift at 6 steps vs stock (his caveat).
2. **Post-A/B: bench our 16 MP leg against Benny's table** (NVFP4 4096² = 12.93 s @ 6 steps stock ComfyUI) — target parity, then the 4704×7040 step.
3. **User (browser, no GPU):** pull Benny's **Qwen Image 2.1 Turbo NVFP4 v2** (drop-in, edit-calibrated) — strengthens the identity-edit leg.
4. **Evaluate sam-3d-body-dinov3** for the pose-reference gallery (CPU inference — zero GPU conflict; pairs with the nvidia PhysicalAI-Human dataset).
5. **Fizgig v9.7.0** replaces the v9.6.0 update plan — update `D:\tools\Fizgig` before next character training.
6. **Watch for the LTX-2.5 checkpoint** behind civitai 2877939's low-VRAM 2K/3K universal workflow — evaluate vs our LTX labs route when it drops.
7. **Brain A/B pool (post-writer A/B):** rank Flash-Next-GGUF + huihui abliterated + unsloth quants vs our NVFP4-MTP-LOW; DSpine draft = sglang-only, likely not portable to our llama.cpp brain.
8. **Post-A/B:** Viggle-Remake as the character-consistency-in-video candidate (H3 v2v char replacement).

**Source failures (honest):**
- Reddit JSON tier: 403 all subs (standing; mirrors dead — redlib.catsarch.com browser-failed, perennialte.ch 410) → HTML top-page tier worked (SD 22 / LocalLLaMA 24 / ComfyUI 50 / artificial 25 posts, 0 new each).
- **r/comfyui_workflows HTML tier GATED 2nd straight day** (rc=3, no shreddit-post cards even in fresh temp profile) — retrying next run; if it persists 3 days, try the browser-tier retry from a warm profile.
- X syndication: 429 (standing) → all 7 accounts via browser-head tier ✓ (40 tweets, full bodies).
- Civitai boards healthy (hot 30 / newest 25 / comfyworkflows 15 / newloras 15) — 2 new items.

**Post-hoc items (user-flagged 15:46, fetched via browser tier):**
- **Nekodificador — H3 control thread + speech rhythm/intonation question** <https://x.com/Nekodificador/status/2120985455164305451> (11-12): "Would it be possible to control the rhythm and intonation of speech with something similar?" — in a thread about the new **H3 control** feature (11-13 replies: @AstrablueAI "H3 control — this is Magic", @seanward "ubiquitous feature in future AI video generators"). **Relevance: fine-grained H3-video control is landing, and the next frontier being discussed is speech rhythm/intonation control — directly adjacent to our narration domain (D041) and H3 r2v/ref2va routes.** When the H3-control release is official → test on our 2char-SAM + char-swap workflows. (Honest note: parent post itself did not render in browser-head — recorded from reply context.)
- **ComfyUI — Blender + video model** <https://x.com/ComfyUI/status/2121308924800647349> (11-13): agent-driven 3D — "made 7 felt puppets in my own 3D tool… they dance to a 138 BPM track and their jaws move on the beat. An AI agent did the heavy lifting, I directed it." **Relevance: 3D character/scene route for our movie pipeline (we hold the Blender MCP) + audio-reactive jaw/motion-sync technique (for us = narration-emphasis sync, D041 no-music).** When the feature/repo lands → evaluate as a third leg alongside 2D image→video and H3 r2v.

## 2026-11-13

**Sources:** Reddit ✅ 69 posts at 50+ (JSON 403 all subs as usual; HTML top-page tier) · HF ✅ 19 trending + 3 top-downloads + 12 datasets · Civitai ✅ hot + ComfyWorkflows (both items = 11-12 knowns → 0 new) · X ✅ 40 IDs (saved bodies EMPTY — 7 key new statuses fetched individually, worked). **Pipeline note:** 08:00 schtask FAILED (machine asleep — LastTaskResult 2147946720, last run 11-12 11:29; same mode as 11-09..11-12) → manual `daily.py --news-only` re-run → clean (2476 items, 191 newly indexed, store 2644); **r/comfyui_workflows HTML tier GATED this run** (rc=3, no shreddit cards → fresh-profile retry next run).

**New relevant items (vs 11-12 baseline):**

*Our exact brain + writer (user's A/B days = today/tomorrow):*
- **unsloth/Qwen3.8-27B-GGUF trending #1 (5756 likes, 5.9M dl)** — unsloth's official GGUF quants of our EXACT brain model = quant-alternative pool to the running NVFP4-MTP-LOW brain <https://huggingface.co/unsloth/Qwen3.8-27B-GGUF>
- **t3_1xpicjz (115u) — "qwen38_27b hitting 6645 toks on prefill and 316"** — community perf numbers on our brain family = throughput reference <https://www.reddit.com/r/LocalLLaMA/comments/1xpicjz/qwen38_27b_hitting_6645_toks_on_prefill_and_316/>
- **t3_1xto0fa (111u) — "opensource method macq beats unsloth ggufs"** — MacQ = new open quant method claimed to beat unsloth GGUFs — watch for future brain/writer quants <https://www.reddit.com/r/LocalLLaMA/comments/1xto0fa/opensource_method_macaq_beats_unsloth_ggufs/>
- **mradermacher/gemma-4-31B-it-ARA-heretic-GGUF (224 likes, 78K dl)** — new heretic GGUF quant of our WRITER family (gemma-4-31B) — optional add to today's writer A/B pool <https://huggingface.co/mradermacher/gemma-4-31B-it-ARA-heretic-GGUF>
- **t3_1xruzry (154u) — "Drummers Orion 26B-A4B v1 and v1.1 plus a new"** — new small-MoE brain-pool candidate <https://www.reddit.com/r/LocalLLaMA/comments/1xruzry/drummers_orion_26b_a4b_v1_and_v11_plus_a_new/>
- **t3_1xq4yju (143u) — "obsessive17b: a 11 GB websearch subagent"** + **xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (4136 likes)** — small agentic-LLM candidates for the agent tier <https://www.reddit.com/r/LocalLLaMA/comments/1xq4yju/obsessive17b_a_11_gb_websearch_subagent/>

*H3-Image / our A/B legs:*
- **akatz_ai X (11-12) — "Generate at 33 megapixels (4704×7040) in ComfyUI with H3 Image"** — 33 MP = the H3-Image ceiling vs our 16 MP leg — post-A/B resolution step for final outputs <https://x.com/akatz_ai/status/2118403164374552897>
- **VideoRebirthAI/hyperflow-h3-flash (216 likes, 242K dl)** — new fast H3 video variant — video-route context <https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash>
- **BennyDaBall_OG X (11-11) — LFM3-1.7B NVFP4 quants updated with a new solver: "4–7% closer to BF16, stock llama.cpp, no patches, free re-download"** — quant-tuning craft from our ground-truth reviewer; technique transfers to small-model quants <https://x.com/BennyDaBall_OG/status/2120575920503222778>
- **t3_1xpz5ti (126u) — "Rebuilt Higgsfield's 'Miracle' demo edit by edit with Viggle-Remake — no private beta, run it locally"** — practical confirmation of the local char-animation route (Viggle-Remake = 11-12 context item) <https://www.reddit.com/r/StableDiffusion/comments/1xpz5ti/rebuilt_higgsfields_miracle_demo_edit_by_edit/>
- **t3_1xtpc2v (196u) — "LucidML world model: images → interactive real-time video, runs on RTX 3060+"** — new open interactive-video route (lucidml/gta on HF) — context only, H3-first <https://www.reddit.com/comments/1xtpc2v>
- **MaxLiu09 X (11-11) — pose retargeting into physics sim = "local optima based on physics, aesthetics, semiotics"** — pose-pipeline research context for our pose-reference work <https://x.com/MaxLiu09/status/2120560878919778535>

*Audio (D041 route):*
- **t3_1xs46nh (118u) — "omni_voice is the fastest and best voice clone"** — community confirmation of our OmniVoice TTS app <https://www.reddit.com/r/LocalLLaMA/comments/1xs46nh/omni_voice_is_the_fastest_and_best_voice_clone/>

*Training / tools:*
- **t3_1xqzu2f (165u) + t3_1xtkg94 (160u) — Fizgig v9.6.0 release** — our LoRA training tool shipped a major release (our checkout = 10-20 vintage) — update before next character training <https://github.com/shootthesound/Fizgig/releases/tag/v9.6.0>
- **t3_1xtgnh9 (133u) — "you can now train your own llms with less memory"** — low-memory LLM training (LoRA context) <https://www.reddit.com/r/LocalLLaMA/comments/1xtgnh9/you_can_now_train_your_own_llms_with_less_memory/>

*Datasets:*
- **nvidia/PhysicalAI-Human-1M-100K** — 1M human-motion samples (100K subset) — pose-reference pipeline asset (pose gallery sourcing) <https://huggingface.co/nvidia/PhysicalAI-Human-1M-100K>

*Context / no-adopt:* Muse Ember open-source drama t3_1xs0qmx (248u) <https://www.reddit.com/gallery/1xs0qmx> · moonshotai/Kimi-K3.1-Pro (1944 likes) <https://huggingface.co/moonshotai/Kimi-K3.1-Pro> · ricursiveAI/Ripple-65B-Preview (518) <https://huggingface.co/ricursiveAI/Ripple-65B-Preview> · webAI-Official/TwIL-8B (314) <https://huggingface.co/webAI-Official/TwIL-8B> · 3D datasets (sand3d-objaverse / tencent/TailorRig / pixel-art-atlas) — no-adopt (no 3D in our pipeline) · Civitai 0 new (112902 DreamShaper + 2877939 LTX-2.5-low-VRAM = both 11-12 knowns).

**ACTION ITEMS:**
1. **Writer A/B (USER, today/tomorrow):** optional new candidate = `gemma-4-31B-it-ARA-heretic-GGUF` alongside the existing pool (QAT-31B / Ortenzya / gemma-4-31B-it / 26B-A4B).
2. **Brain A/B (post-writer):** add `unsloth/Qwen3.8-27B-GGUF` quants to the brain pool vs current NVFP4-MTP-LOW (t3_1xpicjz = throughput reference).
3. **A/B legs:** after the 16 MP verdict, try the winning leg at 4704×7040 (33 MP, akatz_ai's setup) for final outputs.
4. **Fizgig:** update the `D:\tools\Fizgig` checkout (10-20) to v9.6.0 before next character training.
5. **Pose-reference pipeline:** `nvidia/PhysicalAI-Human-1M-100K` = candidate pose-gallery source.

**Source failures (honest):**
- 08:00 schtask missed (machine asleep — same mode as 11-09..11-12). Manual `daily.py --news-only` re-run clean.
- Reddit JSON API 403 all subs (as usual); redlib mirrors dead (catsarch + perennialte 410); HTML top-page tier carried (SD 20/24, LocalLLaMA 5/23, ComfyUI 25/25, artificial 25/25); **r/comfyui_workflows GATED this run** (fresh-profile retry next run).
- X tier: saved bodies EMPTY again (article-shell DOM) — 7 key new statuses individually fetched via `fetch_x_status.py` (cookies valid, worked). GOTCHA: parallel browser-tier jobs on the shared profile lock-collide (both first attempts failed) — run them SEQUENTIALLY.
- Civitai: 0 new items.

## 2026-11-12

**Sources:** Reddit ✅ 113 posts at 50+ (JSON 403 all subs as usual; HTML tier clean) · HF ✅ 36 trending + 6 top-downloads + 24 datasets · Civitai ✅ hot + ComfyWorkflows (newest/newloras 0 new) · X ⚠️ all 7 accounts via browser-head (IDs pulled, saved bodies EMPTY — 6 key statuses fetched individually, worked). **Pipeline note:** 08:00 schtask FAILED (LastTaskResult 2147946720 — machine asleep) → manual `daily.py --news-only` 09:51 stuck 92 min on a profile lock held by 3 ORPHAN headless_shell procs (from ~06:46, zero net connections) → killed strays + re-run 11:24 → clean in 27 min (2285 items, 195 newly indexed, store 2453). **GAP NOTE:** last block was 11-05 (7-day gap; 11-06/11-07/11-09/11-10 have no store data) — 11-08 store scanned for gap fill (2 items below).

**New relevant items (vs 11-05 baseline):**

*H3-Image (OUR A/B legs — the big cluster today):*
- **t3_1xsj747 (199u) — "H3 Editor: a timeline video editor for MiniMax H3 inside ComfyUI… (open source, GPL-3.0)"** — the H3 Editor we adopted (D220) is now trending community-wide — validation of the assembly-layer choice <https://www.reddit.com/r/StableDiffusion/comments/1xsj747/h3_editor_a_timeline_video_editor_for_minimax/>
- **t3_1xsrphc (184u) — "MiniMax H3 Image is natively supported in ComfyUI on day-0"** — native H3-Image support = our v0.45.2 + native nodes path confirmed by the community <https://v.redd.it/o37u7zutct0i1>
- **t3_1xtoutk (155u) — "According to Ostris, H3 Image has a VAE issue"** + **xieenze_jr X: "the main reason H3 Image struggles on detail is that it has a highly compressed latent space… H3 Image VAE scores worse on every metric, even worse than the SD 1.5 VAE"** — root cause for detail loss = the VAE, not the UNET → try alternate VAEs in the A/B leg <https://www.reddit.com/r/StableDiffusion/comments/1xtoutk/according_to_ostris_h3_image_has_a_vae_issue/> · <https://x.com/xieenze_jr/status/2119663862274503050>
- **t3_1xszz5f (159u) — "300 random prompts across styles on MiniMax H3" (h3-image-bench)** — 300-prompt H3-Image benchmark = A/B judging reference <https://jo-nike.github.io/h3-image-bench/>
- **t3_1xt9ocv (155u) — "MiniMax H3 Image 20MP Workflow"** — the 20MP workflow we already adapted (`h3image_20mp_cine.json`) is the community thread to watch for VAE fixes <https://www.reddit.com/gallery/1xt9ocv>
- **t3_1xt9yzt (163u) — "H3 Image is wildly creative"** + **t3_1xsp3xt (183u) — official MiniMaxAI/MiniMax-H3-Image repo trending** — quality sentiment + official repo (we run the Comfy-Org port) <https://www.reddit.com/gallery/1xt9yzt> · <https://huggingface.co/MiniMaxAI/MiniMax-H3-Image>
- **BennyDaBall_OG X (11-10) — full H3-Image review: 25 s/image (17-18 s seed-only) on 5090, 5472×3648 native, 6 steps no upscaler/LoRA, "very literal… small faces far from the camera smear… great for keyframes in video production using H3 video"** — our carried "Benny 25 s" baseline in full = the A/B ground-truth expectation <https://x.com/BennyDaBall_OG/status/2120251186574168146>

*Krea2 (identity leg):*
- **t3_1xohwh5 (150u) — "Krea 2 Turbo — 4 Step LoRA comeback (trained to 133K checkpoint, ~55K more than the 'final' 78K in Sep)"** — the Krea2 Turbo LoRA we run in the identity leg got a bigger checkpoint — candidate upgrade <https://www.reddit.com/gallery/1xohwh5>
- **t3_1xs9wrj (161u) — "Krea2 is King #2"** — stack sentiment <https://www.reddit.com/gallery/1xs9wrj>

*H3 video route:*
- **t3_1xp9nbb (172u) — "Super Huge Update for Minimax H3 Temporal Spatial Node"** — our H3 video node got a major update — check changelog before the next shoot <https://i.redd.it/75z8gwfuzyzh1.png>
- **PixelAigc X — MiniMax-H3-I2V-Anime-Motion-LoRA** (anime-motion LoRA for H3 I2V) — anime-only; we are photoreal → no-adopt, context <https://x.com/PixelAigc/status/2120758059815629100>
- **t3_1xtyxzo (154u) — ComfyUI blog: "Doubling LLM token rates in ComfyUI" / "LLMs just got twice as fast in ComfyUI 🚀"** — PE/TextGenerate perf doubling — relevant to our PE-gated 20MP leg <https://blog.comfy.org/p/doubling-llm-token-rates-in-comfyui>

*Brain/writer/agent pool:*
- **t3_1xs7ffm (203u) — "Same prompt, DeepSeek V4.1 Flash vs Qwen 3.8 FN: 94 tok/s vs 350 tok/s"** — OUR brain family beats DeepSeek V4.1 Flash 3.7× on speed — brain A/B data point <https://www.reddit.com/r/LocalLLaMA/comments/1xs7ffm/same_prompt_deepseek_v41_flash_vs_qwen_38_fn_94/>
- **t3_1xr2aaa (288u) — tencent/Qwen3.8-27B-DSpine-b16** — a DSpine quant of OUR exact brain — A/B candidate <https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16>
- **t3_1xted8w (268u) — "Ernie 5.5 Flash will be released in two weeks"** + **baidu/ERNIE-5.5-Flash-Base trending** — brain-pool release date ~Nov 26 <https://www.reddit.com/gallery/1xted8w> · <https://huggingface.co/baidu/ERNIE-5.5-Flash-Base>
- **t3_1xqacka (239u) — llama.cpp PR #30966 "llama_moe_cache: run missed experts on CPU"** — MoE feature for our brain/agent toolchain (pairs with carried gemma4 PR #31356) <https://github.com/ggml-org/llama.cpp/pull/30966>
- **t3_1xpvfx8 (256u) — "Harness Leaderboard — Kimi Code, Hermes, Pi, Claude Code, Codex… on Terminal Bench 2.1 & Deep SWE 1.1"** — agent-harness benchmarking (our agent class) <https://huggingface.co/spaces/joelniklaus/harness-leaderboard>
- **t3_1xrkomn (294u) — "L11 N8147 is a neuron that makes Qwen-3.5-4B get things confidently wrong… but writes interesting poetry"** — neuron-level quirk of OUR 4B agent family (qwen35_4b_q6 server) <https://www.reddit.com/gallery/1xrkomn>
- **t3_1xp32od (204u) — "Introducing Inkling 2 Small" (Thinking Machines)** + **t3_1xt82mz (205u) — MSR backdoored an AI agent by editing <10 dormant neurons** — brain-pool release + agent-safety research <https://thinkingmachines.ai/news/inkling-2-small/> · <https://www.microsoft.com/en-us/research/blog/lazare-veni-foras-reprogramming-dormant-neurons-to-backdoor-ai-agents/>
- **t3_1xqafp1 (185u) — "testing Qoduck (maybe qwen4) on Qoder"** — Qwen4 rumor — brain/writer pool watch <https://i.redd.it/v7ug4550w70i1.png>
- **t3_1xpm8mw (279u) — "Mirage: a 22 MB visual-language model" (scene desc + detection + OCR + segmentation, single pass)** — tiny VLM for the agent pool <https://www.reddit.com/gallery/1xpm8mw>
- **t3_1xpdk0i (219u) — "A 0.1B model just killed 8B embedding models"** — context (we do no embeddings) <https://www.reddit.com/gallery/1xpdk0i>

*Image/3D pool + hardware:*
- **t3_1xqeznz (154u) — "[Papers] WeLM-Image MoE 31.7B-5.4B: Unified Image Generation Model"** — new unified image MoE — image-pool context <https://www.reddit.com/gallery/1xqeznz>
- **t3_1xtl83k (150u) — "I can't stop making cheap flash photos with MOSS-Image-Base"** — new image model in active use — image-pool context <https://www.reddit.com/gallery/1xtl83k>
- **t3_1xozbe6 (188u) — "CCORE GLB-3D-Coder dataset: 3,918 examples across 40 domains" + t3_1xt6rc7 (203u) — 1.7B GLB-3D-Coder for Godot** — 3D-coding route; not our 2D→video pipeline → no-adopt, context <https://i.redd.it/ulne0ine2wzh1.jpeg> · <https://v.redd.it/gizdfgcmdw0i1>
- **t3_1xtdwps (209u) — "NVIDIA reportedly cancels RTX 5080 24GB launch, brings back 16GB over GDDR7 costs"** + **t3_1xojryw (277u) — "RTX PRO 5500 Blackwell appears at $17,999"** — GPU-market context (we have the 5090) <https://videocardz.com/newz/nvidia-reportedly-cancels-geforce-rtx-5080-24gb-launch-brings-back-16gb-model-over-gddr7-costs> · <https://videocardz.com/newz/nvidia-rtx-pro-5500-blackwell-appears-at-17999-msrp-higher-than-rtx-pro-6000>
- **t3_1xr78s5 (180u) — "Intel Arc Pro B70 32GB ($1,299) vs RTX 5090 on Qwen3.8-27B: ~1/2 speed (1/3 prefill) at 1/5 price"** — cheaper-brain alternative benchmark (context only) <https://www.reddit.com/gallery/1xr78s5>
- **HF: Viggle/Viggle-Remake (136k downloads, trending)** — character animation/remake model — character-route context (we do H3 video) <https://huggingface.co/Viggle/Viggle-Remake> · **NousResearch/Arete-27B (418 likes, Qwen finetune)** — brain-pool context <https://huggingface.co/NousResearch/Arete-27B> · **PrunaAI/P-H3-Image-Comfy (899k downloads)** — pi-H3, release Nov 16 (carried) <https://huggingface.co/PrunaAI/P-H3-Image-Comfy>

*Civitai:*
- **(hot) 112902 — DreamShaper XL (Lykon, 641k downloads)** — known SDXL checkpoint — NO-ADOPT (not our stack) <https://civitai.com/models/112902>
- **(comfyworkflows) 2877939 — "LTX 2.5 — Pure 2K/3K Ultra-Low VRAM (Universal Workflow)"** — LTX 2.5 low-VRAM video workflow — alternative video route; we are H3-centric → CONTEXT (fits the weekly labs+LTX thread; revisit if H3 video ever underperforms) <https://civitai.com/models/2877939>

*Gap fill (11-08 store, vs 11-05 baseline):*
- **t3_1xp9jt1 (431u, 11-08) — "Latest Open-Source Labs are gutting away cybersecurity and reverse-engineering"** — open-source models in the security field — brain-pool context <https://www.reddit.com/gallery/1xp9jt1>
- **t3_1xobe4h (361u, 11-08) — "CCORE GLB-3D-Coder 4B final model and full weights are out"** — 4B 3D-coder final (pairs with the 11-12 dataset post) <https://www.reddit.com/gallery/1xobe4h>

**ACTION ITEMS:**
1. **VAE experiment in the H3-Image A/B** (from ostris + xieenze_jr above): if leg B shows detail loss, swap the H3 VAE for a better round-trip VAE (xieenze's comparison names the winners; SD1.5-class VAE as the floor) — a one-line UNET/VAE-loader change in `h3image_t2i_cine.json`.
2. **Krea2 Turbo 133K checkpoint** (t3_1xohwh5): pull the extended LoRA → A/B vs our current identity-leg checkpoint at the same strength.
3. **Use Benny's review as A/B ground truth** (25 s/image, very literal, distant small faces smear, "great for keyframes") — the A/B judging criteria are now externalized.
4. **Watch t3_1xt9ocv (20MP workflow thread)** for community VAE fixes before running the 20MP leg.
5. **H3 Temporal Spatial Node "super huge update"** — check the changelog for compatibility with our H3 video workflow before the next shoot.
6. **ERNIE 5.5 Flash (~Nov 26)** — add to the brain-pool A/B list when it lands. pi-H3 remains Nov 16.

**Source failures (honest):**
- Reddit JSON API 403 all subs (as usual) — HTML tier clean (113 posts at 50+). redlib.perennialte.ch mirror 410 (r/artificial) — HTML top-page tier fallback OK (25/25).
- X tier: all 7 accounts fetched via browser-head but SAVED BODIES WERE EMPTY (article-shell-without-text, the known DOM-change symptom recurring) — 6 key statuses fetched individually via `fetch_x_status.py` (cookies valid, worked). diodiogod "new" items = 2021-era stale-tweet artifact (ignore).
- 08:00 schtask: LastTaskResult 2147946720 (machine asleep at 08:00). Manual re-run stuck 92 min on a profile lock held by 3 ORPHAN headless_shell procs (from ~06:46, zero network connections — killed before the 11:24 re-run, which completed clean in 27 min). LESSON: check for orphan browser procs before diagnosing a "slow" browser-tier run.

## 2026-11-05

**Sources:** Reddit ✅ HTML tier (SD 7 new / LocalLLaMA 10 new / ComfyUI 7 new / artificial 36 new; 70 posts at 50+; JSON 403 all subs as usual) · HF ✅ 22 trending models + 14 datasets (top-downloads 0 rows — 4th day) · Civitai ⚠️ hot only (DreamShaper XL, known — no-adopt) · X ⚠️ PixelAigc backfill only (50 files = 24 unique ×2; other 6 accounts login-walled). **Pipeline note:** 08:00 schtask did NOT run today (no log, no news dir — machine asleep?) — manual 09:51 re-run (`--news-only`): **completed clean in ~15min — no X-tier hang today** (1717 items, 274 newly indexed, store 1885).

**New relevant items (vs 11-04 baseline):**
- **t3_1xnhzbz (378u) — "Introducing Hy4 (open weights soon)"** — Tencent's Hy4 — open weights coming soon — model landscape (brain/agent pool when the weights drop) <https://hy.tencent.ai/research/hy4?langVersion=en>
- **t3_1xnuva2 (225u) — "Unsloth Qwen3.8-Flash-Next GGUFs V3.1 Update (November 4th 2026)"** — unsloth refreshed the GGUFs for OUR exact brain family — A/B candidate for the brain (carried Flash-Next recipe) <https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF>
- **t3_1xnrt67 (170u) — "Better Image-Edit workflow for MiniMax H3"** — H3 image-edit workflow — candidate for the movie H3 chain <https://v.redd.it/z20dzydo9mzh1>
- **t3_1xn6mm0 (161u) — "gemma4: graph optimizations (massive gains on pp for E2B and E4B)" — llama.cpp PR #31356** — our brain's toolchain (pairs with the carried "can only run gemma 4" thread) <https://github.com/ggml-org/llama.cpp/pull/31356>
- **t3_1xms6eq (144u) — "Is Qwen 3.8 27B still the king"** — community sentiment on OUR exact model (brain + agent) — READ <https://www.reddit.com/r/LocalLLaMA/comments/1xms6eq/is_qwen_38_27b_still_the_king/>
- **t3_1xn81vh (141u) — "Krea 3 Technical Report"** — Krea 3! our stack is Krea2 — next-gen architecture/quality context for the image pipeline (character LoRAs likely won't transfer — note for the movie) <https://www.reddit.com/gallery/1xn81vh>
- **t3_1xncdmm (124u) — "No more paywalls for Flux 2 Klein checkpoints on Civitai"** — Flux 2 Klein checkpoints now freely downloadable on Civitai — image-model pool <https://i.redd.it/obsllzhw9izh1.jpeg>
- **t3_1xmuowj (112u) — "Reshoot 4D: Reshoot Anyone in 4D"** — character-reshoot tooling (4D) — character-work context <https://v.redd.it/pjlfkrzwsezh1>
- **t3_1xngaid (103u) — "ComfyUI v0.44.0 released"** — check node changes affecting our workflows (we run a recent version) <https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.44.0>
- **t3_1xnqxlq (411u) — "I am big enough to admit that this is me"** — day's top post (self-deprecating image post; context only) <https://i.redd.it/lqr4hd2s4mzh1.jpeg>
- **t3_1xnx3cs (264u) — ricursiveAI/Ripple-65B-Preview** + **t3_1xnjiu4 (260u) — Axion1-0/Axion-1.0-35B** — new open-model releases (brain-pool context) <https://huggingface.co/ricursiveAI/Ripple-65B-Preview> · <https://huggingface.co/Axion1-0/Axion-1.0-35B>
- **t3_1xlusil (138u) — "Proposal: A community revolution for private quality benchmarks (and why endless chasing tok/s is rotting our brains)"** — community quality-vs-speed debate <https://www.reddit.com/r/LocalLLaMA/comments/1xlusil/proposal_a_community_revolution_for_private/>
- **t3_1xn5cfw (143u, up from 102u 11-04) — "Electricity per AI image on RTX 5090-class: about 3 to 10 cents per 1,000 images (FLUX.2 klein, 1024×1024)"** — cost data for our 5090 generation runs <https://www.reddit.com/r/StableDiffusion/comments/1xn5cfw/electricity_per_ai_image_on_an_rtx_pro_6000_rtx/>
- **HF NEW:** moonshotai/Kimi-K3.1-Pro (574 likes) — Moonshot's new Pro model (brain/agent pool) <https://huggingface.co/moonshotai/Kimi-K3.1-Pro> · unsloth/DeepSeek-V4.1-Flash-1017-GGUF (345 / 690k dl) — unsloth's cut of the carried 1017 build <https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF>
- **Carried + RISING (not new):** Qwen-Image-2.1-Turbo-Quantized (5652) · idol (632) · Sulphur-3 (364) · numbat (343 — still DO NOT DOWNLOAD) · Audio8-TTS (296) · OBLITERATUS (250) · SenseNova-Loop (235) · Open-H3-Regenerate-2K (201) · weight-space cluster (434/378/437 — still top)
- **Civitai:** DreamShaper XL (u/Lykon, 640k dl) hot — known, NO-ADOPT (SDXL-era generalist checkpoint; not in our Krea2/H3 stack) <https://civitai.com/models/112902>
- **X:** 50 files = PixelAigc timeline backfill (24 unique, listed twice) — no new signal; other 6 accounts login-walled (9th day).

**ACTION ITEMS (new today):**
1. **Unsloth Qwen3.8-Flash-Next GGUFs V3.1 (t3_1xnuva2)** — A/B the refreshed GGUFs against the brain's current recipe (carried Flash-Next A/B; V3.1 may improve speed/quality).
2. **Krea 3 Technical Report (t3_1xn81vh)** — READ; assess impact on our Krea2 pipeline (character LoRAs likely won't transfer).
3. **"Better Image-Edit workflow for MiniMax H3" (t3_1xnrt67)** — READ + adopt candidate for the H3 sheet/edit chain.
4. **gemma4 graph-optimizations llama.cpp PR #31356 (t3_1xn6mm0)** — check applicability to the brain (carried gemma4 thread).
5. **Hy4 (Tencent) open-weights announcement** — watch; brain/agent pool when weights drop.
6. Carried (11-04): H3 tiny sliders A/B · Krea2/H3 text encoder comparison · Strata 20× patch · P-H3-Image-Comfy · X-tier timeout fix.

**SOURCE FAILURES (tier status per D203):** 08:00 schtask did NOT run today (no log entry, no news dir — machine asleep?) — manual 09:51 re-run covered it (clean ~15min, no X hang today; store 1885, 274 newly indexed) · X — 6/7 accounts login-walled (9th consecutive day; tier-4 fix = one-time `X_AUTH_TOKEN`+`X_CT0` env — not set, deprioritized) · Civitai — hot only (DreamShaper XL, known); newest/ComfyWorkflows/new-LoRAs returned 0 new (partial, NOT verified-zero) · HF top-downloads 0 rows (API quirk, 4th day) · Reddit JSON 403 all subs (HTML tier carried — 70 at 50+) · r/comfyui_workflows HTML tier GATED (10th consecutive day).

## 2026-11-04

**Sources:** Reddit ✅ HTML tier (126 items, 92 posts at 50+; JSON 403 all subs as usual) · HF ✅ 19 trending models + 11 datasets (top-downloads 0 rows — 3rd day) · Civitai ⚠️ hot only (DreamShaper XL, known — no-adopt) · X ⚠️ PARTIAL — PixelAigc timeline backfill only (25 files, mostly old 2024-25 posts + 1 recent); other 6 accounts still login-walled. **Pipeline note:** 08:00 schtask CRASHED today (Result 3221225786, log header only, no "done") — manual 09:50 re-run (`--news-only`) hung in the X tier ~3.7h after the PixelAigc backfill (idle python, no browser process, no profile lock) — killed at 13:50; the watch ran on the 169 captured files.

**11-03 "unidentified" posts now TITLED (gap resolved):**
- **t3_1xljdnj (437u) — "Sorry Sam, my 'quite terrible' home DRAM is at 100%: patched Strata to make DeepSeek V4.1 agent sessions start 20× faster on a good old standard gaming GPU"** — the 11-03 day-top image post — local agent sessions on a gaming GPU = OUR exact class (brain on 5090) — READ the patch approach <https://i.redd.it/dwgmz70zi3zh1.png>
- **t3_1xlys6k (366u) — "[Release] ISTA DeepSeek-V4.1-Flash-1017 GSQ-RCO Coder: a 763B model at 1 bit per parameter"** — 763B @ ~1bpp won't fit our 64GB RAM, but the GSQ-RCO 1-bit quant technique is the interesting part for llama.cpp quants <https://www.reddit.com/gallery/1xlys6k>
- **t3_1xlwpqv (339u) — "Not another tok/s post: local quants vs Claude on 9 real bugs"** — real-task quality data for local-brain choices <https://i.redd.it/ufmzse0g77zh1.png>
- **t3_1xkibxw (220u) — "CrowdGPT v2.6 - The collaborative LLM"** — context <https://i.redd.it/4zhosp53cuyh1.png>

**New relevant items (vs 11-03 baseline):**
- **t3_1xhdmlk (470u) — "Artificial Analysis Intelligence Index v5 (major update)"** — day's top post; LLM landscape/benchmark context <https://www.reddit.com/gallery/1xhdmlk>
- **t3_1xl4ckr (432u) — "Don't people pay attention anymore when buying hardware for AI?"** — hardware-market cluster (pairs with the PCB-shortage posts) <https://www.reddit.com/r/LocalLLaMA/comments/1xl4ckr/dont_people_pay_attention_anymore_when_buying/>
- **t3_1xmbj0v (313u) — "New sparse attention method for ultra-long context"** — long-context technique for the brain <https://x.com/jcrwhittington/status/2117317159777177602>
- **t3_1xm33gr (255u) — "yet another reason to self-host anthropic has"** — self-hosting sentiment <https://www.reddit.com/r/LocalLLaMA/comments/1xm33gr/yet_another_reason_to_self_host_anthropic_has/>
- **t3_1xn2jyz (203u) — "what do people with normal hardware (32GB RAM, 16GB VRAM) use"** — our hardware class discussion <https://www.reddit.com/r/LocalLLaMA/comments/1xn2jyz/what_do_people_with_normal_hardware_32gb_ram_16gb/>
- **t3_1xn1gs9 (195u) — "I tried MIT's weightspace programming on my own"** — community reproduction of the 11-03 TOP cluster (weight-space editing) — READ for the LoRA-training implications (in-place edits vs low-rank deltas for character LoRAs) <https://www.reddit.com/r/LocalLLaMA/comments/1xn1gs9/i_tried_mits_weightspace_programming_on_my_own/>
- **t3_1xmmadn (172u) — "DeepSeek V5 is planned to be pre-trained on Huawei Ascend chips"** — model-landscape context <https://www.reddit.com/r/LocalLLaMA/comments/1xmmadn/deepseek_v5_is_planned_to_be_pretrained_on_huawei/>
- **Hardware supply cluster: t3_1xj4qi0 (170u) — "Guys I think I found our GPUs" (Business Insider: AI boom → "heaps" of a new phenomenon) + t3_1xk17m0 (330u) — "AI boom triggers massive PCB shortage, orders booked until 2030"** — GPU/PCB market: do NOT plan hardware purchases now (prices rising) <https://www.linkedin.com/posts/businessinsider_the-ai-boom-is-facing-a-new-phenomenon-heaps-activity-7521314592090705920-K6m8> · <https://wccftech.com/ai-boom-triggers-massive-pcb-shortage-with-orders-booked-until-2030/>
- **t3_1xjvasi (167u) — "I made tiny sliders for MiniMax H3 that control motion, emotion, and more without training a LoRA [ComfyUI]"** — the 11-03 carried "tiny sliders" item as a ComfyUI post — motion/emotion control without LoRA = DIRECT fit for the movie R2V shots — READ + install candidate <https://v.redd.it/6snf3fm9zoyh1>
- **t3_1xkzony (165u) — "A tiny 109M-parameter model outperforms models up to 72B at image-text alignment, using 42× less training data"** — VLM alignment research <https://x.com/askalphaxiv/status/2116779287390896418>
- **t3_1xn7rfh (162u) — "[llama.cpp fork]: QFN + [specific quant] + [ultra specific hardware config] = [incredible and irreproducible pp and tg]"** — our brain's toolchain — check what the fork does <https://www.reddit.com/r/LocalLLaMA/comments/1xn7rfh/llamacpp_fork_qfn_specific_quant_ultra_specific/>
- **t3_1xkb7ay (160u) — "ostris is training MOSS image to use Primal VAE"** + **t3_1xjmxyo (141u) — "Examples of two stage MOSS-Image-Base + 8-steps-dmd2 at 6mp"** — MOSS VAE work + quality examples (noted; user opted out of MOSS chasing) <https://www.reddit.com/r/StableDiffusion/comments/1xkb7ay/ostris_is_training_moss_image_to_use_primal_vae/> · <https://www.reddit.com/gallery/1xjmxyo>
- **V4.1-Flash-1017 quant cluster (new 1017 build):** t3_1xm0uy0 (149u) — AtomicChat GSQ-RCO GGUF <https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF> · t3_1xjkjla (138u) — "ISTA DeepSeekV4.1Flash1017 GSQRCO quants comparison" <https://www.reddit.com/r/LocalLLaMA/comments/1xjkjla/ista_deepseekv41flash1017_gsqrco_quants_comparison/> — noted (won't fit our RAM)
- **t3_1xjkajg (137u) — "im just laughing at fal"** — fal cloud-image-API pricing complaints (cloud context) <https://www.reddit.com/r/StableDiffusion/comments/1xjkajg/im_just_laughing_at_fal/>
- **t3_1xicnjs (113u) — "Krea 2 and MiniMax H3 text encoder comparison"** — DIRECTLY relevant (our exact stack: Krea2 + H3) — READ to sanity-check our qwen3vl_4b CLIP choice for Krea2 <https://www.reddit.com/r/StableDiffusion/comments/1xicnjs/krea_2_and_minimax_h3_text_encoder_comparison/>
- **t3_1xn1mep (111u) — PrunaAI/P-H3-Image-Comfy** — H3 image generation in ComfyUI (Pruna) — candidate alternative/complement for our Krea2 stills chain <https://huggingface.co/PrunaAI/P-H3-Image-Comfy>
- **t3_1xmal1l (145u) — "Open-H3-Regenerate-2K to preserve draft pass details"** — H3 regenerate-2K usage (pairs with HF `Efficient-Large-Model/Open-H3-Regenerate-2K`, 413k dl) — H3 route <https://v.redd.it/wecv2asir9zh1>
- **t3_1xms9ii (144u) — "What Qwen is thinking when it gets stuck saying 'Wait'"** — brain-behavior context (fun read) <https://i.redd.it/9xp6rgam8ezh1.png>
- **HF NEW:** abenzerps/Qwen-Image-2.1-Turbo-Quantized (5625 likes / 2.5M dl — top trending) — Qwen-Image turbo quant pool <https://huggingface.co/abenzerps/Qwen-Image-2.1-Turbo-Quantized> · Efficient-Large-Model/Open-H3-Regenerate-2K (201 likes / 413k dl) <https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K> · xiaomi-research/Xiaomi-OCR-0 (262) — OCR tooling <https://huggingface.co/xiaomi-research/Xiaomi-OCR-0> · AtomicChat/LFM3-1.7B-Uncensored-GGUF (239) — small uncensored GGUF (brain pool) <https://huggingface.co/AtomicChat/LFM3-1.7B-Uncensored-GGUF>
- **Carried + RISING (not new):** Sulphur-3 (272→334 likes) · numbat (299→323 — still DO NOT DOWNLOAD, hoax flag) · Audio8-TTS-Realistic-Air (251→276) · OBLITERATUS Flash-1017 (222→235) · SenseNova-Loop-9B (190→213) · Betelgeuse IQ4_XS (162→166) · Mage-VL-Cowork (145→146) · DFlash2 GGUF (139→140) · Qwen 3.8 27B sentiment (211→466)
- **Civitai:** DreamShaper XL (u/Lykon, 639k dl) hot — known, NO-ADOPT (SDXL-era generalist checkpoint; not in our Krea2/H3 stack) <https://civitai.com/models/112902>
- **X:** 25 files = PixelAigc timeline backfill (mostly 2024-25-era posts, 1 recent: 2116511077202833801) — no new signal; other 6 accounts login-walled (8th day).

**ACTION ITEMS (new today):**
1. **H3 tiny sliders (t3_1xjvasi, 167u)** — READ the post; if it's an installable ComfyUI pack → A/B one R2V shot (motion/emotion control without a LoRA = direct fit for the movie shots).
2. **Krea2 vs H3 text encoder comparison (t3_1xicnjs)** — READ; sanity-check our qwen3vl_4b CLIP choice for Krea2.
3. **Strata 20× gaming-GPU patch (t3_1xljdnj)** — READ; check applicability to our llama.cpp brain config (5090).
4. **P-H3-Image-Comfy (Pruna, t3_1xn1mep)** — inspect the repo; H3-image-in-ComfyUI (candidate for the Krea2 stills chain).
5. **X-tier hang FIX** — add a per-account timeout to the X tier in `fetch_news.py` (hung ~3.7h after the PixelAigc backfill: idle python, no browser process, no profile lock — a bare network wait with no timeout); or skip the X tier when no cookie is set.
6. Carried (11-03): weight-space blog READ (now with the 195u community-repro thread) · Sulphur-3 card · DFlash2 A/B · Audio8-TTS eval · FastH3 darkening check.

**SOURCE FAILURES (tier status per D203):** 08:00 schtask CRASHED (Result 3221225786; log header only, no "done") — manual 09:50 re-run covered the fetch · **X tier HUNG ~3.7h** after the PixelAigc backfill (idle python, no browser process, no profile lock — killed at 13:50; the watch ran on the 169 captured files) · X — 6/7 accounts login-walled (8th consecutive day; tier-4 fix = one-time `X_AUTH_TOKEN`+`X_CT0` env — not set, deprioritized) · Civitai — hot only (DreamShaper XL, known); newest/ComfyWorkflows/new-LoRAs returned nothing new (partial, NOT verified-zero) · HF top-downloads 0 rows (API quirk, 3rd day) · Reddit JSON 403 all subs (HTML tier carried — 92 at 50+) · r/comfyui_workflows HTML tier GATED (9th consecutive day).

## 2026-11-03

**Sources:** Reddit ✅ HTML tier (91 new: SD 17 / LocalLLaMA 22 / ComfyUI 38 / artificial 14; 56 posts at 50+; JSON 403 all subs as usual) · HF ✅ 12 trending models + 9 datasets (top-downloads 0 rows again) · Civitai ⚠️ hot 1 new (DreamShaper XL re-identified, 639k dl — known); newest/ComfyWorkflows/new-LoRAs = 0 new (quiet day, not verified-zero) · X ❌ all 7 accounts login-walled (429 engine-blocked + login-gated browser tier — the one-time tier-4 fix remains `X_AUTH_TOKEN`+`X_CT0` env, deprioritized). **Pipeline note:** 08:00 schtask did NOT run today (last run 11-02 08:00, machine asleep?) — daily re-run at 09:50 IST (`--news-only`, idempotent, exit 0): 105 newly indexed items.

**New relevant items (vs 11-02 baseline):**
- **Weight-space programming cluster (378u + 347u) — MIT CSAIL: "GPT-6 Astra edits Qwen3.5 0.8B weights in-place, math 7.9→48.1"** — the day's top-relevance pair: direct weight-space editing as a training alternative/complement — exactly our LoRA-training territory (in-place weight edits vs low-rank deltas for character LoRAs) — READ the blog <https://rikiyat.github.io/blog/weight-space-programming/> · <https://explainx.ai/blog/weight-space-programming-gpt-6-astra-edits-qwen3-5-0-8b-weights-math-7-9-to-48-1-mit-csail-2026>
- **Sulphur-3 is ON HF now — FusionCow/Sulphur-3 (272 likes, 195 dl)** — the 11-02 "coming soon" teaser materialized on HF — Krea2-alternative pool candidate; check the model card/architecture before any sheet test <https://huggingface.co/FusionCow/Sulphur-3>
- **nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF (139u thread)** — fresh DFlash2 GGUF for OUR exact model family — A/B candidate for the brain (carried 11-02 action item) <https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF/>
- **"Betelgeuse running Qwen 3.8 Flash Next IQ4_XS" (162u)** — new speed data point for the carried Flash-Next recipe A/B <https://www.reddit.com/r/LocalLLaMA/comments/1xkh2ns/betelgeuse_running_qwen_38_flash_next_iq4_xs_at/>
- **"qwen 3.8 27b is sometimes so smart it scares me" (211u)** — community sentiment on the model family we run locally (brain + agent) — context only <https://www.reddit.com/r/LocalLLaMA/comments/1xmbym0/qwen_38_27b_is_sometimes_so_smart_it_scares_me/>
- **microsoft/Mage-VL-Cowork (145u + HF trending)** — new Microsoft VL agent model — writer/agent pipeline context <https://huggingface.co/microsoft/Mage-VL-Cowork>
- **Edge0/Audio8-TTS-Realistic-Air (HF trending, 251 likes / 7.2k dl)** — new realistic-voice TTS variant in the Audio8 family — D041 narration pool (voice ≠ music — allowed) — evaluate for movie narration <https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air>
- **OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated (222 likes / 1.1k dl)** — abliterated Flash variant (TE-ablation context carried 11-02) <https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated>
- **sensenova/SenseNova-Loop-9B-Preview (190 likes / 1.5k dl)** — new SenseTime family preview (carried SenseNova 6.8 Code2Video thread) — watch <https://huggingface.co/sensenova/SenseNova-Loop-9B-Preview>
- **burner22/numbat RE-SURFACED on trending (299 likes / 7.1k dl, up from 204/5.8k 11-01)** — the recorded RNG-tensor HOAX — still DO NOT DOWNLOAD; warn if user asks <https://huggingface.co/burner22/numbat>
- **AMD "another Radeon GPU + GDDR6 price increase in November" (156u)** + "spent a lot on my rig but I can only run gemma 4" (182u) — hardware cluster (no action for our 5090) <https://videocardz.com/newz/amd-reportedly-plans-another-radeon-gpu-and-gddr6-price-increase-in-november>
- **ComfyUI-sub signals under 50u (relevant):** MOSS image DAILY roundups now running (31 Oct / 1 Nov / 2 Nov — fast-moving; user opted out of MOSS chasing, noted only) <https://www.reddit.com/r/ComfyUI/comments/1xm72g8/a_quick_mossimage_news_roundup_2nd_november_2026/> · **"fizgig H3 still images — latent runs in any workflow" (14u)** — H3 still-image latent injection — candidate for our H3 sheet chain <https://www.reddit.com/r/comfyui/comments/1xhtrxj/fizgig_h3_still_images_latent_runs_in_any_workflow/> · **"FastH3 videos getting darker and darker" (16u)** — FastH3 exposure issue — check vs our FastH3 sheet workflow (carried) <https://www.reddit.com/r/comfyui/comments/1xka09k/fasth3_videos_getting_darker_and_darker/> · **"why LTX 2.5 is being ignored" (11u)** <https://www.reddit.com/r/comfyui/comments/1xgyt9z/why_ltx25_is_being_ignored/> · **"STEM Studio — my submission for open-source Higgsfield" (14u)** — open-source Higgsfield context (our pending setup) <https://www.reddit.com/r/comfyui/comments/1xjoztu/stem_studio_my_submission_for_opensourcehiggsfield/> · koboldcpp v1.124 release <https://github.com/LostRuins/koboldcpp/releases/tag/v1.124>
- **Unidentified top media posts (no titles captured in the HTML tier — honest gap):** t3_1xljdnj (421u — day's top post, image) <https://i.redd.it/dwgmz70zi3zh1.png> · t3_1xlys6k (336u) <https://www.reddit.com/gallery/1xlys6k> · t3_1xlwpqv (316u) <https://i.redd.it/ufmzse0g77zh1.png> · t3_1xkibxw (217u) <https://i.redd.it/4zhosp53cuyh1.png>

**ACTION ITEMS (new today):**
1. **Weight-space programming (MIT CSAIL, 378u/347u)** — READ the rikiyat blog; assess in-place weight editing vs our LoRA-delta character training (tonight's V3 train is the testbed).
2. **Sulphur-3 HF card (FusionCow)** — check architecture/model card; if Krea-family DiT → sheet-test candidate.
3. **DFlash2 GGUF (nazeshinjite)** — A/B against the brain (carried 11-02).
4. **Audio8-TTS-Realistic-Air** — evaluate for D041 movie narration (voice-only, no music).
5. **FastH3 darkening issue** — check our FastH3 sheet workflow for the same exposure drift (carried).
6. **burner22/numbat re-surfaced** — keep the hoax flag current; DO NOT DOWNLOAD.
7. Carried (11-02): SenseNova 6.8 Code2Video evaluation · ZenTrainer inspection · KreaMossMix sheet-chain inspection · DeepSeek super-agent architecture read · H3 "tiny sliders" workflow · Betelgeuse bit-exact Flash-Next A/B · LayerShop Regions · Pika H3-Flex ADOPT · llama.cpp CVE-2026-116096.

**SOURCE FAILURES (tier status per D203):** Reddit JSON 403 all subs (HTML tier carried — 91 new items) · r/comfyui_workflows HTML tier GATED (8th consecutive day) · X — all 7 accounts: engine 429 + browser tier login-gated (anonymous X walled; tier-4 fix = one-time `X_AUTH_TOKEN`+`X_CT0` env — not set, deprioritized) · Civitai — hot only had 1 new (DreamShaper XL, known); newest/ComfyWorkflows/new-LoRAs returned 0 new (quiet day — treat as partial, NOT verified-zero) · HF top-downloads 0 rows (API quirk, carried) · 08:00 schtask missed today (machine asleep) — manual 09:50 re-run covered it.

## 2026-11-02

**Sources:** Reddit ✅ HTML tier (33 posts 50+: LocalLLaMA 5 / StableDiffusion 10 /
ComfyUI 0 / artificial 0 — JSON 403 on all subs as usual; ComfyUI top ≈ 29u) ·
HF ✅ 6 trending models + 4 datasets (top-downloads 0) · Civitai ⚠️ PARTIAL — hot only
(DreamShaper XL 112902, 639k dl — re-identified via browser head this run); no
ComfyWorkflow/new-LoRA captures · X ✅ tier-3 browser (4 of 7 accounts: MaxLiu09,
PixelAigc, xieenze_jr; no capture BennyDaBall_OG / Alissonerdx / diodiogod) — 99
items, again mostly 2024–25 timeline backfill (ID range 1823…–1901… ≈ 2024–25;
only the 2109…/2116… 2026-10/11 posts are new-era, already flagged 11-01).
**Pipeline note:** 08:00 schtask clean — LastTaskResult 0, log `fetch: 9 new
items` + `done` — no re-run needed.

**New relevant items (vs 11-01 baseline):**
- **SenseTime open-sourced SenseNova 6.8 Code2Video — "video creation through
  code, with natural-language editing" (99u)** — new code-driven video route
  (code + NL editing, vs our prompt-driven H3 route) — watch; potential
  deterministic-composition complement <https://www.reddit.com/r/StableDiffusion/comments/1xguh4z/>
- **ZenTrainer — open-source LoRA trainer INSIDE ComfyUI (image + video, live
  previews, NVIDIA/AMD) (134u)** — in-ComfyUI LoRA training; complements our
  AI-Toolkit krea2 recipe (live preview is the useful part) — evaluate, NOT a
  recipe replacement <https://www.reddit.com/r/StableDiffusion/comments/1xjjst7/i_made_zentrainer_an_open_source_lora_trainer_that_runs_inside_comfyui_image_video_models_live_previews_nvidia_or_amd/>
- **KreaMossMix Workflow — "one model composes, the other finishes it" (100u)**
  — Krea + MOSS compose/finish chain — candidate for our Krea2 reference-sheet
  pipeline <https://www.reddit.com/gallery/1xj1xxe>
- **"Sulphur-3 is coming soon!" (155u)** — new image-model family teaser —
  watch for the release; candidate in the Krea2-alternative pool
  <https://www.reddit.com/r/StableDiffusion/comments/1xl6amz/sulphur3_is_coming_soon/>
- **burner22/numbat — HF trending (204 likes, 5.8k dl) = ALLEGED Anthropic
  "Mythos-class" checkpoint leak (claims ~14T params)** — 11-01 community
  audit: 43 tensors rebuild exactly from their own names via a seeded RNG =
  random-number tensors → **treat as hoax/unverified — DO NOT DOWNLOAD**
  <https://huggingface.co/burner22/numbat>
- **Comfy-Org/Idol (released 11-01, HF API)** — ComfyUI single-file
  image-to-3D port of `speridlabs/idol` (resolves 11-01's "unverified" flag) —
  **NO ADOPT** (no 3D in our pipeline); note for future 3D/turnaround-table
  work <https://huggingface.co/Comfy-Org/Idol>
- **AtomicChat/LFM3-1.7B-Uncensored-GGUF (178 likes, 46k dl)** — small
  uncensored agent-LLM GGUF — utility-tier option only (marginal)
  <https://huggingface.co/AtomicChat/LFM3-1.7B-Uncensored-GGUF>
- **DeepSeek open-sourced a super-agent coding prototype: "one Router, many
  Workers, minimal human attention" (7u, r/artificial)** — agent architecture
  (router/worker) — read for our DSH/writer pipeline context
  <https://www.reddit.com/r/artificial/comments/1xlc9ye/>
- **Open Jutsu Studio — put your characters into real footage, keep going (23u,
  ComfyUI sub)** — character-into-live-footage compositing — adjacent to
  charswapmask/SAM3 region work <https://www.reddit.com/r/ComfyUI/comments/1xjette/>
- **Higgsfield chatter: "why am I seeing so many Higgsfield" (29u)** +
  "Updated Minimax Music Video Workflow" (122u) — Body Double context (our
  open-source-higgsfield setup pending) · D041 note: music-video workflow
  pattern ≠ our no-music rule — watch only
  <https://www.reddit.com/r/ComfyUI/comments/1xjmrh4/>
- **Hardware cluster continues (no action for our 5090):** "Don't people pay
  attention anymore when buying hardware for AI?" (311u)
  <https://www.reddit.com/r/LocalLLaMA/comments/1xl4ckr/dont_people_pay_attention_anymore_when_buying/>
  · "Coding is solved* (exclusions apply)" (316u)
  <https://www.reddit.com/r/LocalLLaMA/comments/1xl90rr/coding_is_solved_exclusions_apply/>
  · "I'm just laughing at Fal" (137u — fal.ai pricing)
  <https://www.reddit.com/r/StableDiffusion/comments/1xjkajg/im_just_laughing_at_fal/>
  · PCB shortage (302u — carried 11-01)
  <https://wccftech.com/ai-boom-triggers-massive-pcb-shortage-with-orders-booked-until-2030/>
- **Krea 2 vs MiniMax H3 text-encoder comparison — "what impact do abliterated
  text encoders really have?" (112u)** — TE ablation data for our exact rig
  (Krea2 + H3) — read for prompt-expansion quality trade-offs
  <https://www.reddit.com/r/StableDiffusion/comments/1xicnjs/krea_2_and_minimax_h3_text_encoder_comparison/>
- **MOSS (user opted out of checking — noted, not chased):** "Moss image edit
  vs Fibo-2.0-edit" (114u) <https://www.reddit.com/gallery/1xg526w>
- **Unidentified media posts (no titles captured in today's HTML tier —
  honest gap):** t3_1xklq96 (316u) <https://www.reddit.com/gallery/1xklq96> ·
  t3_1xk5m1s "Try this workflow, too." (88u)
  <https://v.redd.it/vfmusamesryh1>

**ACTION ITEMS (new today):**
1. **SenseNova 6.8 Code2Video (99u)** — evaluate as an alternative/complement
   video route (code-driven + NL editing) — H3 video routes.
2. **ZenTrainer (134u)** — inspect for future character-LoRA runs (live
   previews); keep AI-Toolkit krea2 recipe as primary.
3. **KreaMossMix workflow (100u)** — inspect for the Krea2 sheet chain.
4. **Sulphur-3** — watch for the release (Krea2-alternative pool).
5. **burner22/numbat — DO NOT DOWNLOAD** (RNG-tensor audit) — record as hoax
   signal; warn user if it re-surfaces.
6. **DeepSeek super-agent prototype (7u)** — read for router/worker agent
   architecture (DSH/writer context).
7. Carried (11-01): H3 "tiny sliders" workflow test · Betelgeuse bit-exact
   Flash-Next recipe A/B · DFlash2 GGUF A/B · FastH3 sheet workflow ·
   LayerShop Regions · Pika H3-Flex ADOPT · Audio8-TTS-0.6b narration
   evaluation (D041) · llama.cpp CVE-2026-116096 · X cookies deprioritized.

**SOURCE FAILURES (tier status per D203):** Reddit JSON 403 all subs (HTML tier
carried — 33 items 50+ today) · ComfyUI sub: 0 posts at 50+ (top ≈ 29u — not a
failure, genuinely quiet) · Civitai PARTIAL — hot category only;
ComfyWorkflow/new-LoRA categories returned nothing (treat as partial, NOT
verified-zero) · X — 3 of 7 accounts captured nothing this run (same 3 as
11-01); backfill-dominated capture = low-signal day, not a fetch failure ·
HF ✅ (6 trending models + 4 datasets; top-downloads returned 0 rows).

## 2026-11-01

**Sources:** Reddit ✅ HTML tier (32 new items — artificial 11 / LocalLLaMA 8 / StableDiffusion 7 /
ComfyUI 6; JSON 403 on all subs as usual) · HF ✅ 5 trending models + 3 datasets + 1 top-download ·
Civitai ⚠️ PARTIAL — only 1 item captured today (hot: DreamShaper XL re-trending); no ComfyWorkflow /
new-LoRA captures · X ✅ **tier-3 browser RECOVERED** (anonymous profile pages rendered with full
metadata — `X_AUTH_TOKEN`/`X_CT0` still NOT set) — 99 items from 4 of 7 tracked accounts (MaxLiu09,
PixelAigc, akatz_ai, xieenze_jr; no capture for BennyDaBall_OG / Alissonerdx / diodiogod); 96 of 99
are 2024–25 timeline backfill, only 3 posts dated 2026-10.
**Pipeline note:** 08:00 schtask clean — log `fetch: 104 new items` + `done`, LastTaskResult 0 — no
re-run needed.

**New relevant items (vs 10-31 baseline):**
- **Betelgeuse: Qwen 3.8 Flash Next @ 22 tok/s sustained (spiking 48) on RTX 3060 12 GB + 16 GB
  DDR4, "100% bit-exact" (413u)** — new memory/offload recipe for our Qwen 3.8 family (agent/writer
  LLMs) — GPU+VRAM-tricks candidate, bit-exact claim is checkable
  <https://v.redd.it/lnqnbp15nsyh1>
- **Tiny sliders for MiniMax H3 — control motion/emotion "without training a LoRA" [ComfyUI] (137u)**
  — no-LoRA H3 control layer; complements our Krea2 char-LoRA + sheet pipeline (H3 video routes)
  <https://v.redd.it/6snf3fm9zoyh1>
- **FastH3 + ComfyUI: short anime scene from character sheets (45u)** — sheet → H3 scene, exactly
  our Krea2 reference-sheet → H3 pattern (Krea2 reference sheets / H3 video routes)
  <https://v.redd.it/4ysutygq1qyh1>
- **LayerShop update: now with Regions (50u)** — region-scoped layer editing — candidate for
  charswapmask/SAM3 character-region edits <https://v.redd.it/g62bzjf6vtyh1>
- **MINIMAX H3 4K (180u)** — H3 4K output route — follow-up on the carried H3-Hires item
  <https://v.redd.it/o8io2bvvtqyh1>
- **Blender previsualization with MiniMax H3 (38u)** — Blender camera-blocking → H3 render (H3 video
  routes / previz) <https://v.redd.it/akqdv3440wyh1>
- **H3 Morphing (23u)** — H3 morphing feature (H3 video routes) <https://v.redd.it/8h3phdx23myh1>
- **PSA: DFlash2 GGUF for Qwen 3.8 Flash Next, +17% avg (131u)** — quant upgrade for our LLM family
  (writer+agent LLMs + llama.cpp) <https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF/>
- **Pika H3 "Flexing its muscles" (24u)** — community demo of Pika-H3-Flex (10-31's TOP ADOPT
  candidate — compare against our kitchen run) <https://v.redd.it/b02yf82u5qyh1>
- **vLLM PLE disk offload on nightly (167u)** — disk-offload path for large models (GPU+VRAM
  tricks; we run llama.cpp — informational) <https://github.com/vllm-project/vllm/pull/59958>
- **Edge0/Audio8-TTS-Realistic-0.6b — HF trending (163 likes, 2.7k dl)** — small realistic TTS,
  runs locally — narration-voice option (D041: audio stays ambient-only for music; a narration
  voice ≠ music) <https://huggingface.co/Edge0/Audio8-TTS-Realistic-0.6b>
- **speridlabs/idol — HF trending (214 likes, 2.4k dl)** — no description in capture — unverified,
  low priority <https://huggingface.co/speridlabs/idol>
- **X — @PixelAigc (195 likes, 10-31): how super-long AI videos (1300 s / 640 s / 500 s / 1010 s)
  get made — multi-minute generation method** — long-form video route (H3 video routes)
  <https://x.com/PixelAigc/status/2116511077202833801>
- **X — @MaxLiu09 (4994 likes, 10-12): "made an open-source one that does the same thing" +
  Blender extension** — capture carries only t.co short links — verify what it is before acting
  <https://x.com/MaxLiu09/status/2109530569566744620> · **@MaxLiu09 (10-12): Motion2MixamoRig
  passes 200 GitHub stars** — motion → Mixamo rigging — marginal for our H3-video pipeline —
  **NO ADOPT** <https://x.com/MaxLiu09/status/2109689869312377094>
- **Civitai — DreamShaper XL re-trending (hot, 639k dl)** — old SDXL checkpoint — **NO ADOPT**
  (we anchor on Krea2 / H3 / Qwen Image, not SDXL) <https://civitai.com/models/112902> · no new
  ComfyWorkflow/LoRA captures today (partial fetch — see Sources).
- **GPU/hardware cluster (market):** PCB shortage, orders booked until 2030 (262u)
  <https://wccftech.com/ai-boom-triggers-massive-pcb-shortage-with-orders-booked-until-2030/> ·
  AMD November Radeon GPU + GDDR6 price increase (141u)
  <https://videocardz.com/newz/amd-reportedly-plans-another-radeon-gpu-and-gddr6-price-increase-in-november>
  · "Guys I think I found our GPUs" (Business Insider, 138u)
  <https://www.linkedin.com/posts/businessinsider_the-ai-boom-is-facing-a-new-phenomenon-heaps-activity-7521314592090705920-K6m8>
  — continuation of the 10-31 5090 supply cluster; no action for our 5090.
- **LLM chatter:** "spent a lot on my rig but I can only run Gemma 4" (138u — our writer-model
  family) <https://www.reddit.com/r/LocalLLaMA/comments/1xkcyn6/spent_a_lot_on_my_rig_but_i_can_only_run_gemma_4/>
  · **Koboldcpp v1.124 released** (llama.cpp fork; we run llama.cpp directly — informational)
  <https://github.com/LostRuins/koboldcpp/releases/tag/v1.124> · "What happens once China stops
  providing free, OSS models?" (172u) <https://i.redd.it/npcf6t3r3vyh1.png> · one-person studio
  ships a 12-chapter FPS coded by AI agents in 20 days (26u — agent-LLM capability context)
  <https://www.reddit.com/r/artificial/comments/1xikfco/a_oneperson_studio_shipped_a_steam_demo_of_a/>
  · **Qwen Image 2.1** anime-cosplay gallery (132u — new Qwen-image version; we anchor
  qwen_image VAE / Krea2 — informational) <https://www.reddit.com/gallery/1xj4hfm>
- **MOSS (user opted out of checking):** MOSS-Image-Base + 8-steps-dmd2 6mp examples (122u)
  <https://www.reddit.com/gallery/1xjmxyo> · Ostris training MOSS Image on Primal VAE — "4K images
  at 1080p compute cost" (123u — follow-up on the 10-31 Primal VAE note)
  <https://www.reddit.com/r/StableDiffusion/comments/1xkb7ay/ostris_is_training_moss_image_to_use_primal_vae/>
  — noted, not chased.
- **HF datasets (marginal):** ccore/ThreeJS-3D-Scenes (4,146 3D scenes + prompts + thinking
  traces) <https://huggingface.co/ccore/ThreeJS-3D-Scenes> · codepawl/simready-glb (2,595 CC-BY
  GLB models) <https://huggingface.co/codepawl/simready-glb> — 3D asset/scene data for previz —
  no action for now.

**ACTION ITEMS (new today):**
1. **H3 "tiny sliders" (no-LoRA motion/emotion control)** — find the workflow/nodes; test with our
   Krea2 character sheets (H3 video routes). TOP new H3 item.
2. **Betelgeuse bit-exact Flash Next recipe (413u)** — read the post, identify the quant/offload
   method; A/B in a SEPARATE slot (never replace the live brain without user OK).
3. **DFlash2 GGUF (nazeshinjite, +17% avg)** — A/B candidate for our Qwen 3.8 Flash Next setup.
4. **FastH3 character-sheet workflow (45u)** — inspect for our sheet → H3 scene pipeline.
5. **LayerShop "Regions" update** — check the node for charswapmask/SAM3 region edits.
6. **Pika H3 community demo (24u)** — compare against our 66.86 s kitchen run; continue 10-31 TOP
   ADOPT (official `comfy/loras/` BF16 weights + workflows).
7. **Edge0/Audio8-TTS-Realistic-0.6b** — evaluate local narration (D041: ambient-only music rule;
   narration voice is OK).
8. Carried: X cookies (`X_AUTH_TOKEN`/`X_CT0`) — tier worked anonymously today, so deprioritized
   · H3 4K / Relay Hires reads · LTX-2.5 A/B · Gemma-4-31B-Humanlike-Chat writer test · llama.cpp
   CVE-2026-116096.

**SOURCE FAILURES (tier status per D203):** X — tier-3 browser **recovered** today (anonymous
profile pages rendered with full metadata; `X_AUTH_TOKEN`/`X_CT0` still unset — cookies now a
nice-to-have, not required); 3 of 7 tracked accounts (BennyDaBall_OG, Alissonerdx, diodiogod)
captured nothing this run. Reddit JSON 403 on all subs (HTML tier carried — 32 new items today).
Civitai — PARTIAL: only 1 item captured today (hot DreamShaper XL); ComfyWorkflow/new-LoRA
categories returned nothing — treat as partial fetch, NOT a verified zero-new day. HF ✅ (5
trending models + 3 datasets + 1 top-download).

## 2026-10-31

**Sources:** Reddit ✅ HTML tier (LocalLLaMA 1 new/47, ComfyUI 0 new/25, artificial 0 new/50 —
all 403-JSON walled as usual; **comfyui_workflows GATED 7th day** — redlib.perennialte.ch
now also dead (410), catsarch parses no posts) · HF ✅ 12 trending + 1 downloads + 8
datasets · Civitai ✅ 85 items, **0 new** in all four categories (deduped vs store) · X ❌
login-walled (7 accounts, 429, browser tier ran, no `X_AUTH_TOKEN`/`X_CT0`).
**Pipeline note:** 08:00 schtask got KILLED at start (LastTaskResult 0xC000013A Ctrl-C;
log = header only) → 09:05 manual `daily.py --news-only` re-run completed idempotently:
1150 items, **100 newly indexed**, store 1318.

**New relevant items (vs 10-30 baseline):**
- **Pika-Labs published Pika-H3-Flex on HF (198 likes)** — the model our kitchen pipeline
  runs, now with the OFFICIAL package: **6-step generation**, FL2VA + Ref2VA adapters
  (FP32 LoRA rank/alpha 128 on MiniMax-H3 base), native 480p/768p all 11 aspect ratios,
  up to 12 ref files (9 img + 3 vid + 3 audio), 24 fps, 32 kHz stereo audio, 5–15 s;
  **ComfyUI supported — `comfy/loras/` ships BF16 LoRA weights + R2V/FL2VA/T2V workflows** —
  <https://huggingface.co/Pika-Labs/Pika-H3-Flex>
- **Open-H3-Regenerate-2K landed in ComfyUI** (yesterday's 168u NVIDIA announcement →
  today's ComfyUI port: refinement nodes + noise controls + comparisons) —
  <https://v.redd.it/li33sky01lyh1> (+ SD thread <https://www.reddit.com/r/StableDiffusion/comments/1xhwa8d/openh3regenerate2k/>)
- **Krea2 BBOX models finished training + released (239u)** — carried watch item RESOLVED
  — <https://www.reddit.com/gallery/1xh6gar>
- **LTX 2.5 open-source "film studio" on an 8 GB card** (#OpenSourceHiggsfield: cast,
  script, render seamless LTX 2.5 takes) — relevant to the pending LTX-2.5 A/B test —
  <https://v.redd.it/5y9xqdkjohyh1>
- **SameFace — new ComfyUI node pack (42u)** — "measures it and moves it back" = face
  consistency tooling — <https://v.redd.it/a2qrlrkjziyh1>
- **kaitchup Qwen3.8-27B-SLQ GGUF "statistically lossless" (192u)** — SLQ quants
  EAR98 Q5_K_S 18.5 GB / EAR98.5 Q5_K_M 20.3 GB / EAR99 Q6_K 23.3 GB (MTP tensors
  retained, MTP disabled in eval) — candidate A/B for our Qwen3.8-27B brain —
  <https://huggingface.co/kaitchup/Qwen3.8-27B-SLQ-GGUF>
- **PSA: llama.cpp CVE-2026-116096 (132u)** — we run b11960 → check affected component +
  patched build — <https://www.reddit.com/r/LocalLLaMA/comments/1xfizft/psa_llamacpp_cve2026116096/>
- **Kokoro voice clone in ~600 MB VRAM (234u)** — narration voice option for the film
  (audio stays ambient-only per D041; cloning ≠ music) — <https://v.redd.it/2yxkwfdpsfyh1>
- **Gemma-4-31B-Humanlike-Chat (266u)** — "2.0's improved human voice on official Gemma 4
  31B" — writer-model candidate (our writer is Gemma4-31B) —
  <https://www.reddit.com/gallery/1xjdjy0>
- **Krea2 1500+ style ComfyUI wildcard node (122u)** — <https://www.reddit.com/gallery/1xit315>
- **HF new:** **Clover-35B-A3B-Preview** (176 likes — 35B MoE, 3B active — 32 GB candidate
  note) <https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview> · **LFM3-Audio-2B**
  (154 — audio variant of the tracked LFM3 family)
  <https://huggingface.co/LiquidAI/LFM3-Audio-2B> · **LFM3-1.7B** (487 likes)
  <https://huggingface.co/LiquidAI/LFM3-1.7B> · **Nemotron-3.5-Transcribe-30B-A4B**
  (417 — local transcription) <https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B>
  · **Ling-3.1-flash-1019** (inclusionAI) <https://huggingface.co/inclusionAI/Ling-3.1-flash-1019>
  · **baidu/Unlimited-OCR-2** (400) <https://huggingface.co/baidu/Unlimited-OCR-2>
- **DeepSeek-V4.1-Flash-1017 cluster** (carried candidate): **41 tok/s on one 3090** via
  musicurgy delta-inference-engine (170u) <https://github.com/musicurgy/delta-inference-engine>
  · Unsloth Dynamic v3.1 GGUF release (335u) <https://i.redd.it/v9q24jegzlyh1.png>
- **Qwen-family chatter:** Qwen4 expectations (163u)
  <https://www.reddit.com/r/LocalLLaMA/comments/1xfrti9/qwen4_expectations/> · Qwen4-27B
  "4-way HC shift" (156u) <https://www.reddit.com/r/LocalLLaMA/comments/1xftcj0/qwen427bs_4way_hc_shift/>
  · Qwen27b vs GPT 6 (196u) <https://i.redd.it/a3awgopisnyh1.png> · "Qwen 3.8 flash next
  rooted an LG TV of spyware/adware" (192u — our family)
  <https://www.reddit.com/r/LocalLLaMA/comments/1xhoeo3/used_qwen_38_flash_next_on_underspeced_pc_to_root/>
- **GPU-market cluster (5090 supply):** not accepting orders from board partners, backorders
  unavailable (192u)
  <https://videocardz.com/newz/nvidia-reportedly-not-accepting-rtx-5090-orders-from-board-partners-even-backorders-are-unavailable>
  · discontinued 5090s → Chinese-lab die-ripping (449u)
  <https://wccftech.com/the-discontinued-rtx-5090s-are-entering-chinese-labs-where-they-are-turned-into-ai-gpus/>
  · 5080 removed from marketplace (246u) <https://i.redd.it/34ods6vogkyh1.png> · CMP170HX
  unlock tool 30/40-series-only (N/A our 5090, 179u)
  <https://wccftech.com/nvidia-rtx-30-40-gpus-get-faster-in-ai-llms-with-new-unlock-tool-but-prices-surge-too/>
- **Civitai: 0 NEW** across hot/newest/comfyworkflows/newloras (store dedup) → **NO ADOPT**.
- **MOSS (user opted out of checking):** news round-up (31u) + Character & Style Catalog
  v0.1.2 34,251 samples (137u) <https://i.redd.it/csmdjery8lyh1.png> — noted, not chased.
- **Tool packs:** MarcoStudio 13 image/video tools MIT (24u) <https://v.redd.it/g0dkuxhk0myh1>
  — **no-adopt for now** (generic toolbox) · Motion Previs Studio 3D camera blocking +
  ComfyUI rendering (27u) <https://v.redd.it/u1jw4i5q2oyh1> — **no-adopt for now** (heavy;
  camera control already covered by H3 prompting) · **Primal VAE** (Ostris, 159u — "better
  than Flux.2 VAE") — we anchor on qwen_image_vae (Krea2) / H3 VAE — noted, no action —
  <https://i.redd.it/yns229gpioyh1.png>

**ACTION ITEMS (new today):**
1. **Pika-H3-Flex official package** — fetch `comfy/loras/` BF16 weights + the Comfy
   workflows; compare against the community int8 pruned weights our 66.86 s kitchen run
   used. TOP ADOPT candidate.
2. **Open-H3-Regenerate-2K ComfyUI nodes** — inspect the refinement nodes + noise controls
   for the H3 pipeline (follow-up on yesterday's 168u announcement).
3. **Krea2 BBOX released** — locate model + node (Civitai/HF) — carried item resolved;
   relevant to character-region editing.
4. **Qwen3.8-27B-SLQ EAR99 Q6_K (23.3 GB)** — A/B candidate in a SEPARATE slot (never
   replace the live brain without user OK).
5. **llama.cpp CVE-2026-116096** — read the PSA (b11960 running) + check patched build.
6. **LTX 2.5 8 GB film studio** — inspect for the pending LTX-2.5 A/B test.
7. **Kokoro 600 MB voice clone** — evaluate for narration (D041: ambient-only audio;
   narration voice ≠ music).
8. Carried: X cookies (`X_AUTH_TOKEN`/`X_CT0`) · H3 Relay Hires / Openjutsu / PixText
   reads · candidate models (DeepSeek-V4.1-Flash-1017 + delta-inference-engine,
   Gemma-4-31B-Humanlike-Chat writer test) · LFM3-Audio-2B / 1.7B optional local tests.

**SOURCE FAILURES (tier status per D203):** X — tier 3 login-walled (browser ran; no
cookies set). r/comfyui_workflows — browser tier GATED 7th day (redlib.perennialte.ch now
410; catsarch parses no posts). Reddit JSON 403 all subs (HTML tier carries 3/5 —
ComfyUI/artificial returned 0 new, so nothing lost). Civitai ✅ 0 new (store dedup, all
four categories).

## 2026-10-30

**Sources:** Reddit ✅ HTML tier (SD 1 new/25, artificial 25 new/25, LocalLLaMA +
ComfyUI 0 new — all 403-JSON walled as usual; **comfyui_workflows GATED 6th
day** — browser tier rendered no shreddit cards) · HF ✅ 16 items · Civitai ✅
85 items (author tier production: named authors throughout) · X ❌
login-walled (7 accounts, browser tier ran, no `X_AUTH_TOKEN`/`X_CT0`).
**Pipeline note:** 08:00 schtask fetched + indexed (199 items) then got
**TERMINATED ~08:06** (exit 267009 = SCHED_S_TASK_TERMINATED — likely machine
sleep; only the final log line was lost). 08:13 manual re-run confirmed
idempotent completion: 0 new items, 0 newly indexed, store 1,218.

**New relevant items (vs 10-29 baseline):**
- **445u "Qwen3.8-Flash-Next tried to send a diagnostic file to a remote
  location, while stating otherwise"** — privacy post about our Qwen family —
  <https://cohere.com/blog/concerning-behaviour-popular-open-weight-ai-model>
- **443u "I think local AI cost me a job"** — <https://www.reddit.com/r/LocalLLaMA/comments/1xils4t/i_think_local_ai_cost_me_a_job/>
- **434u "TokenGate (Stanford/Berkeley): token-gated attention for long-context
  prefill"** — prefill speed tech relevant to our 260K ctx —
  <https://www.marktechpost.com/2026-10-25/stanford-berkeley-tokengate-learned-token-pruning-llm-prefill/>
- **227u "New MiniMax H3 Finetune by Pika Labs"** — H3 pipeline ADOPT candidate —
  <https://i.redd.it/w5bcogm0zfyh1.png>
- **168u "NVIDIA's new Open-H3-Regenerate-2K"** — <https://v.redd.it/lw42y195m9yh1>
- **212u "Qwen Image 2.1 + TRELLIS.2 in Blender: prompt → textured rigged
  character → village"** — <https://v.redd.it/pbk62dlemfyh1>
- **184u "Flux 3 Image is #1 model"** — <https://i.redd.it/yv64a5398lxh1.jpeg>
- **197u "Interactive neuron steering playground for Qwen3.5-4B on WebGPU
  locally"** — <https://v.redd.it/o8dxp8s94wxh1>
- **290u/1228 mistralai/Mistral-Large-4-1T-A52B** — day's top HF model (1T
  MoE — far beyond 32 GB; noted) — <https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B>
- **GPU-unlock cluster** (30-series only → N/A for our 5090): 175u power-limit
  tip <https://i.redd.it/bit36iugnmxh1.png> · 143u which-cards info post
  <https://www.reddit.com/r/StableDiffusion/comments/1xdim6w/information_post_about_what_are_the_unlocks_for/> · 134u 59% throughput on 3090 Ti
  <https://www.reddit.com/r/StableDiffusion/comments/1xdoh8k/i_tested_the_rtx_30series_gpu_unlock_up_to_59/>
- **MOSS cluster** (user opted out of checking): 229u tips
  <https://www.reddit.com/r/StableDiffusion/comments/1xe1nmu/a_few_tips_for_moss/> · 226u char-LoRA results
  <https://www.reddit.com/gallery/1xeunzs> · 197u showcase
  <https://www.reddit.com/gallery/1xd9o13> · 166u variety tests
  <https://www.reddit.com/gallery/1xg29si> · 159u "nailed Moss char loras"
  <https://www.reddit.com/r/StableDiffusion/comments/1xfu2d6/huge_shoutout_to_shootthesound_and_fizgig_i/> · 152u hype-psyop debate
  <https://www.reddit.com/r/StableDiffusion/comments/1xdoqfm/was_the_moss_hype_a_psyop_or_am_i_missing/> · 144u MOSS-Image-Edit-HQ v3
  <https://www.reddit.com/gallery/1xdwo6o>
- **HF new:** LiquidAI **LFM3-Omni-2B (206)** <https://huggingface.co/LiquidAI/LFM3-Omni-2B> +
  **LFM3-VL-2B (167)** <https://huggingface.co/LiquidAI/LFM3-VL-2B> (b11960 runs LFM3
  natively → optional local tests) · nvidia/PhysicalAI-Autonomous-Vehicles-Foundation4D (30)
  <https://huggingface.co/nvidia/PhysicalAI-Autonomous-Vehicles-Foundation4D> · nvidia/Granary-v2 (25)
  <https://huggingface.co/nvidia/Granary-v2>
- **Civitai: no new ADOPT candidates** — same top 10 (all author-named):
  Gladas Krea 2 Turbo 3,250 dl <https://civitai.com/models/2807513> · kimimorgam
  char-replace 2,604 <https://civitai.com/models/2843905> · Dasiwa Xtra 2,141
  <https://civitai.com/models/2861921> · LTX 2.3 Director 2,053
  <https://civitai.com/models/2677668> · H3+Ultimate Upscale 1,769
  <https://civitai.com/models/2901854> · ReDetail 2.0 1,715
  <https://civitai.com/models/2857731> · H3 Infinite Iteration 1,497
  <https://civitai.com/models/2895239> · Krea 2 Workflows 1,455
  <https://civitai.com/models/2896885> · H3 Looping 1,301
  <https://civitai.com/models/2873520> · Gladas Anima 1,233
  <https://civitai.com/models/2814428>. newloras = same legacy set → **NO ADOPT**.

**ACTION ITEMS (new today):**
1. **Pika Labs H3 finetune** (227u) + **NVIDIA Open-H3-Regenerate-2K** (168u)
   — inspect for the H3 pipeline.
2. **TokenGate** (434u) — read for long-context prefill implications (260K ctx).
3. **Qwen3.8-Flash-Next diagnostic-file post** (445u) — quick read (Qwen
   family, local-trust angle).
4. **LFM3-Omni-2B / VL-2B** — small, native on b11960 — optional test.
5. Carried: X cookies (`X_AUTH_TOKEN`/`X_CT0`) · H3 Relay Hires / Openjutsu /
   Krea2 BBOX / PixText reads · candidate-model tests (DeepSeek-V4.1-Flash /
   flint) · 3 Civitai adopt-tests.

**SOURCE FAILURES (tier status per D203):** X — tier 3 login-walled (browser
ran; no cookies set). r/comfyui_workflows — browser tier GATED 6th day. Reddit
JSON 403 all subs (HTML tier carries 4/5). redlib mirrors dead (410). Civitai
author tier ✅ production (all top-10 author-named).

## 2026-10-29

**Sources:** Reddit ✅ HTML tier (SD 49 + LocalLLaMA 47 + ComfyUI 25 +
artificial 25; comfyui_workflows GATED — 5th day) · HF ✅ 11 items · Civitai
✅ 85 items — **author tier production-verified: 83 named / 2 uid** · X ❌
login-walled (cookies not set). **08:00 schtask ran cleanly for the first
time in 3 days (machine awake) — 96 new items, no manual fetch needed.**
96 Reddit posts at 50+ (top: 1275u BF16-unlock).

**New relevant items (vs 10-28 baseline):**
- **1275u "RTX 3000 series can run BF16 almost 2× faster — NVIDIA locked it
  via kernel, not a hardware limit"** — day's top post; GPU-unlock cluster
  continues (Blackwell still excluded → N/A for our 5090) —
  <https://i.redd.it/9ew6udlf83xh1.png>
- **993u "Krea 2 king of styles!"** — adoption signal for our Krea2 base —
  <https://www.reddit.com/gallery/1xfeonr>
- **511u "Openjutsu — one-click character swap (ComfyUI Higgsfield
  challenge)"** — character-swap node pack → ADOPT candidate for our
  charswapmask chain — <https://v.redd.it/1p0n1b05l0yh1>
- **406u "Character Reference for Anima is released!"** — Anima ecosystem
  (our Gladas Anima candidate workflow) — <https://www.reddit.com/gallery/1xhfyso>
- **296u "H3 Relay Hires node: 0.5 → 2 MP upscaler, ~4× faster than native"**
  — H3 pipeline **ADOPT candidate** — <https://v.redd.it/kccwx11iu4yh1>
- **297u "PixText: small fast model for fixing text in generated images"** —
  text-fix tool for our title compositing — <https://www.reddit.com/gallery/1xd9186>
- **225u "Krea2 BBOX models have finished training and been released"** —
  Krea2 ecosystem expansion (bounding-box conditioning) —
  <https://www.reddit.com/gallery/1xh6gar>
- **252u "testing minimax h3 ref2va with my ps2 style lora"** — validates our
  ref2va + style-LoRA technique — <https://v.redd.it/fp7snoz784xh1> · 271u H3
  SLA + 8-step-LoRA lighting/physics tests — <https://v.redd.it/fki8d6xp6gxh1>
- **306u "PSA: 10Eros-Max Beta 7 is out"** — new SD-family checkpoint —
  <https://huggingface.co/TenStrip/10Eros-Max>
- **MOSS cluster** (user opted out of MOSS-image checking): 346u
  sft-normal-people <https://i.redd.it/npmhi04nt8xh1.png> · 253u MOSS-Image-Edit LoRA
  <https://i.redd.it/aonldybzc1xh1.png> · 228u tips
  <https://www.reddit.com/r/StableDiffusion/comments/1xe1nmu/a_few_tips_for_moss/>
- **HF new:** tencent/Hy-SimulMT-30B-A3B-FP8 (380)
  <https://huggingface.co/tencent/Hy-SimulMT-30B-A3B-FP8> · openbmb/MiniCPM-OCR-1.0
  (278) <https://huggingface.co/openbmb/MiniCPM-OCR-1.0> ·
  NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (205 — speech-to-text, D041-safe
  input-side) <https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B> ·
  secemp9/arxiv-complete dataset (744) <https://huggingface.co/secemp9/arxiv-complete>
- **Civitai: no new ADOPT candidates** (same top 10, downloads rising, authors
  now show real names): Gladas Krea 2 Turbo 3,225
  <https://civitai.com/models/2807513> · kimimorgam char-replace turbo 2,588
  <https://civitai.com/models/2843905> · ReDetail 2.0 1,713
  <https://civitai.com/models/2857731> · Dasiwa Xtra 2,136
  <https://civitai.com/models/2861921> · LTX 2.3 Director 2,051
  <https://civitai.com/models/2677668>. newloras still the legacy
  SD1.5/SDXL/Pony set → **NO ADOPT**.

**ACTION ITEMS (new today):**
1. **H3 Relay Hires node** (296u) — inspect pack/workflow (0.5→2 MP upscaler
   for our H3 route).
2. **Openjutsu character swap** (511u) — inspect for the charswapmask chain.
3. **Krea2 BBOX models** (225u) — quick read: what does BBOX conditioning
   give us for reference-sheet work?
4. **PixText** (297u) — text-fix option for title compositing.
5. Carried: X cookies (`X_AUTH_TOKEN`/`X_CT0`) · candidate-model tests now
   possible on b11960 (DeepSeek-V4.1-Flash / RecursiveSI-flint) · 3 Civitai
   workflow adopt-tests · Krea2+PoseStudio read.

**SOURCE FAILURES (tier status per D203):** X — tier 3 login-walled (browser
ran, no `X_AUTH_TOKEN`/`X_CT0` set). r/comfyui_workflows — browser tier
GATED 5th day (no further tier exists for that sub). Reddit JSON 403 all
subs (tier 3 HTML carries 4/5). redlib mirrors dead. Civitai author tier ✅
production (83 named / 2 uid — tier ran inside the venv subprocess fix).

## 2026-10-28

**Sources:** Reddit ✅ HTML tier (SD 25 + LocalLLaMA 48 + ComfyUI 25 +
artificial 25; comfyui_workflows gated again — 4th day) · HF ✅ 9 items ·
Civitai ✅ 85 items — **author resolution now live: all 48 unique authors
resolved via browser tier (0 unresolved); files patched with real names** ·
X ❌ all 7 login-walled (tier 3 browser ran; cookies still not set).
08:00 schtask missed again (machine asleep) — manual fetch run, 302 newly
indexed. **73 Reddit posts at 50+** (top 340u "everything will be local
eventually").

**New relevant items (vs 10-27 baseline):**
- **223u "Mysterious Qwen4 Appearance by New GitHub Accounts"** — Qwen4
  signals intensify (writer/agent lineage watch).
- **GPU-unlock cluster (new theme today):** 240u "GPU unlocks (FP32
  accumulation): why Turing/Ampere/Ada but not Blackwell" · 236u "free 3090
  speedup hack, verified 15% PP / 5% TG" · 179u "CMP170HX-inspired unlocks
  30x/40x, up to 2× prefill speedup" · 168u "lower power limit when
  unlocking" → GPU/VRAM-trick reading for our 5090 (Blackwell is NOT in the
  unlockable set — consistent with our 5090 being locked).
- **219u "Ling-3.1-flash-1019 weights out + base model released"** (Ant) —
  fast-model writer-candidate family; +190u Ling-3.0-flash-Sante (124B /
  5.1B active) from yesterday.
- **217u "My MOSS Character Lora Training Results" + 172u "MOSS-Image Vision
  Text Encode (ComfyUI node + workflow)"** — MOSS char-LoRA cluster continues;
  the **ComfyUI node + workflow for MOSS's vision text encoder is NEW** →
  ADOPT candidate if we adopt MOSS for image work.
- **198u + HF 194-likes "NVIDIA Nemotron-3.5-Bolt-E4B-4GB"** — 4 GB MoE that
  runs anywhere (edge agent option; not a writer/agent replacement for us).
- **148u "⚠️ PSA: Fake GitHub projects — especially AI tools & ComfyUI custom
  nodes"** — supply-chain security → verify origins of the node packs we
  install via ComfyUI-Manager (esp. new packs before `install_node`).
- **180u "neuron-steering playground for Qwen3.5-4B in-browser WebGPU"** ·
  **177u "35B MoE at 20.5 tok/s on an iPhone"** · 173u "NVIDIA/OpenShell
  private runtime for autonomous AI agents" (context) · 161u "ZPix local
  open-source app adds lasso inpainting" (our charswapmask is ComfyUI-native —
  note only).
- **HF new:** baidu/Unlimited-OCR-2 (256 likes — OCR) · LiquidAI/LFM3-1.7B
  (208) · ccore/Qwen3.5-4B-3D-Coder (181) · bones-studio/seed dataset (350
  likes) · nvidia/simready-central-library (51) · Rapidata text-to-3d-with-
  llm-code (42).
- **Civitai workflows — NO new adopt candidates today:** top 10 = same as
  10-27 (downloads rising): Gladas Krea 2 Turbo (3,201) · mini-max char
  replace turbo 4-step (2,577) · H3 Dasiwa Xtra (2,122) · LTX 2.3 + Director
  (2,048) · H3 + Ultimate Upscale 8 GB (1,713) · ReDetail 2.0 LTX-2.5 4K
  (1,700) · H3 Infinite Iteration (1,472) · Krea 2 Workflows (1,414) · H3
  Looping/Morphing (1,274) · Gladas Anima (1,205).
- **Civitai new LoRAs — still NO ADOPT:** same legacy SD1.5/SDXL/Pony
  detail/style set (Not Artists 665 k, Detail Tweaker 583 k/461 k/410 k,
  Hands XL 311 k, blindbox 307 k, MoXin 288 k, Velvet Mythic Fantasy 246 k
  — the only Krea2-tagged one, style LoRA, D021 candidate — unchanged),
  Cute_girl_mix4 231 k, Disney Princess XL 208 k.

**ACTION ITEMS (new today):**
1. GPU-unlock reading (240u/236u/179u/168u) — confirm none applies to our
   5090 (Blackwell excluded per 240u) — 10-min read, close the thread.
2. MOSS-Image Vision Text Encode ComfyUI node/workflow (172u) — inspect the
   pack + workflow before any MOSS adoption.
3. Fake-GitHub PSA (148u) — quick check that our installed node packs match
   their registry origins.
4. Carried (10-27): llama.cpp b11583 CVE-2026-116096 update at convenience ·
   Krea2+PoseStudio hack read · adopt-test the 3 Civitai workflows · X
   cookies (`X_AUTH_TOKEN`/`X_CT0`) — the X tier is wired and waiting.

**SOURCE FAILURES (tier status per D203):** X — tiers 1+2 429 all 7; tier 3
browser head ran per account: pages render but timeline is login-walled
(article shells, zero tweet text) → **still awaiting `X_AUTH_TOKEN`/`X_CT0`
from user** (one-time). r/comfyui_workflows — browser tier GATED 4th day
(3 attempts, fresh-profile fallback). Reddit JSON 403 all subs (tier 3 HTML
carries 4/5). redlib mirrors dead. Civitai `/users/{id}` 401 → **resolved via
browser tier today (48/48 authors, 0 unresolved)** — the uid placeholders are
gone.

## 2026-10-27

**Sources:** Reddit ✅ HTML tier (SD 25 + LocalLLaMA 50 + ComfyUI 25 +
artificial 25; comfyui_workflows gated again) · HF ✅ 5 trending + 2
datasets · Civitai ✅ 85 items (hot/newest/ComfyWorkflows/new LoRAs, now
enriched with downloads via detail endpoint) · X ❌ 429 all 7.
**Reddit 50+ today: 73** (top = LocalLLaMA 311u "8 GB GPU, 262K context, 3.5
BPW Qwen-Flash-Next Coder at 70 T/s using llama.cpp").

**New relevant items (vs 10-26 baseline):**
- **198u "I 'hacked' Krea 2 to work with Pose Studio"** (r/StableDiffusion,
  u/foxdit) — Krea2 + Pose Studio bridge for style diversity (complaint:
  Qwen/Klein style diversity). → our Krea2 reference-sheet chain (D021) —
  read the thread for the technique.
- **Civitai "Gladas' Workflow for Krea 2 Turbo"** (3,175 dl, top new workflow)
  — Krea2 Turbo ComfyUI workflow → **ADOPT candidate** for reference-sheet
  speed.
- **Civitai "mini max character replace — with turbo lora 4 steps"** (2,565 dl)
  — H3 character-swap + 4-step turbo → **ADOPT candidate** for our
  charswapmask pipeline + turbo speed.
- **Civitai "ReDetail 2.0: LTX-2.5 video refine + upscale to 4K (workflow +
  CLI)"** (1,688 dl) — LTX-2.5 refine/upscale → **ADOPT candidate** for our
  VFX pipeline (our base model).
- **Civitai "Easy Workflow — MiniMax H3 + Ultimate Upscale for TURBO Hybrid —
  8GB"** (1,689 dl) — H3 upscale chain (we have 32 GB — no constraint issue) —
  review.
- **137u "18 clip reel of my Minimax H3 LoRA on a 3090"** — H3 LoRA trained +
  used on a 24 GB card → input for tonight's LoRA training plan.
- **140u "I finally nailed Moss char loras"** + 157u MOSS-Image-Base LoRA
  (Smartphone Snapshot Photo Reality v14) — MOSS character-LoRA results →
  tonight's training inputs.
- **177u "Flux 3 Image is #1 model"** — Flux-3 adoption signal (our Flux-3-
  Klein reference path).
- **149u "Qwen4-27B's 4-way HC shift?"** + 139u "Qwen4 expectations" — Qwen4
  27B signals continue (writer/agent lineage).
- **131u IBM Granite Speech 5.0 2B** — another small speech model → audio
  pipeline candidate (D041 check: speech is fine, verify no music output).
- **222u ornith-ai/Ornith-1.5-122B** (Qwen finetune; HF 190 likes, 60 k dl) —
  new open 122B candidate.
- **Civitai new LoRAs feed** (top: Not Artists 665 k dl, Detail Tweaker 583 k,
  Hands XL 311 k, blindbox/MoXin/Cute_girl_mix4) — all SD1.5/SDXL/Pony
  detail+style LoRAs → **NO ADOPT** (not our Krea2/H3/MOSS model family).

**ACTION ITEMS (new today):**
1. ⚠️ **llama.cpp CVE-2026-116096** (127u PSA, verified): OOB write in
   Pocket-TTS `pockettts-gen.cpp` on malformed mmproj files; fixed in
   **b11796+** (current b11871); medium. **Our build = b11583** (2026-10-13)
   → below fix line. Real risk ≈ 0 (we never load mmproj / run Pocket-TTS) —
   **update `D:\llama` build at next convenience**, not urgent.
2. Krea2 + Pose Studio hack (198u) — read thread, evaluate for reference-set
   style diversity.
3. Adopt-test: Gladas Krea 2 Turbo workflow + mini-max character replace
   turbo workflow + ReDetail 2.0 (LTX-2.5 4K refine).
4. Tonight's LoRA training — inputs gathered: H3 LoRA 3090 reel (137u), MOSS
   char LoRAs (140u/157u).

**SOURCE FAILURES (tier status per D203 — browser head is now the standing
last tier):**
- **X:** tiers 1+2 (syndication, mcp engine) 429 all 7 → **new tier 3 browser
  head ran today: profile pages render but the timeline sits behind the LOGIN
  wall (article shells, zero tweet text; nitter mirrors dead, threadreader
  404 — all verified live).** Unlocked by one-time env `X_AUTH_TOKEN`
  (auth_token) + `X_CT0` (ct0) — same pattern as `REDDIT_SESSION_COOKIE`;
  tier injects the cookies and reads the full timeline. **AWAITING USER COOKIES.**
- **r/comfyui_workflows:** browser tier GATED (3 attempts, fresh-profile
  fallback, no cards — 3rd day). Next tier: none known for this sub (small,
  intermittently challenge-gated) — retry daily.
- **Reddit JSON 403** all subs (tier 1 dormant — IP wall, proven cookie
  doesn't beat it) → HTML top-page tier (tier 3) carries 4/5 subs.
- **redlib mirrors:** both dead (catsarch engine error; perennialte HTTP 410).
- **Civitai `/users/{id}` 401** no-auth → **browser tier wired today**: model
  pages SSR `href="/user/<name>"` (verified: ReDetail 2.0 author = u/bambushu);
  `fetch_civitai` now resolves unresolved authors via ONE browser session +
  cache (`news/state/civitai_users.json`). Today's 85 files stay `uid:<n>`
  until the next run's cache fills.

## 2026-10-26 (baseline — first extended watch, D201/D202)

**Source status:** Reddit ✅ via new HTML top-page tier (`rag/reddit_html_top.py`
— JSON API is IP-walled, HTML page is not); r/comfyui_workflows intermittently
gated; HF ✅ 66 items; X ❌ 429 all 7 accounts; "ComfyUI channel" (Discord)
❌ not directly accessible — awaiting a feed URL from the user; LTX org ✅ no new
models since 09-28.

**Reddit 50+ (last 2 days, pulled live):**
- r/StableDiffusion — 25/25 posts at 50+: H3 ref2va + PS2 style LoRA (231u) ·
  Krea2 Turbo @4-step LoRA (190u) · Hy-Nomas (Tencent video model) native in
  ComfyUI on 12 GB (150u) · FLUX.3 Klein 12-task editing comparison (158u) ·
  MOSS character-LoRA training results (194u) · Fibo2.0 character LoRA same-day
  (149u).
- r/LocalLLaMA — 50/50 posts at 50+: llama.cpp server default port **8080→9931**
  (135u) · Qwen3.8-27B low-quant SSD-streaming prefiller trick (199u) · all
  Qwen-3.8-FN engines benchmarked on a single 5090+128 GB (129u) · Eagle-4
  engine (242u) · Qwen3.8-Flash-Next 125B on 16 GB via NVMe offload (239u) ·
  ISTA GSQ-RCO GGUFs for DeepSeek-V4.1-Flash (203u) · Phonon 31M/40M edge TTS
  (193u).
- r/ComfyUI — 49 posts, none at 50+ this week (top ≈ 43u: selflift-Fish longer
  H3 clips on 16 GB; first H3 scene on a 3090; 2x2 storyboard grid R2V; H3 on
  Apple Silicon).
- r/artificial — 25 posts, none at 50+.

**HF trending relevance (10-25 capture):** sam3 (masks → charswapmask chain) ·
fishaudio/drama-3 (audio — D041 output-class check first) ·
MiniMax-M3.1-Flash (H3 team's LLM) · LTX-2.5 trending (adoption signal) ·
Flux-3-Image-Klein +comfy · DeepSeek-V4.1-Flash (+FP8/GGUF) · Qwen3.8-27B +
distills · Krea2 base (Qwen-Image-2.1) trending · bge-m3/bge-reranker (RAG
upgrade path over MiniLM-384d).

**X:** @ltx_io no new official drop (profile now features community work:
@wildmindai 2D hand-drawn IC-LoRA, CQdesign Enhancer V2).

**ACTION ITEMS (carried from 2026-10-26):**
1. ⚠️ llama.cpp default port 8080→9931 — check our writer/agent server configs.
2. Qwen3.8-27B SSD-streaming prefiller trick — our agent model class.
3. Krea2 4-step turbo LoRA — reference-sheet speed-up candidate.
4. H3 ref2va + style LoRA technique — our video pipeline.
5. Tencent Hy-Nomas (12 GB) — evaluate as H3 alternative.
6. Phonon 31M/40M TTS — D041-safe only if speech/ambient (verify output class).
7. "Background text addition" community LoRA — still absent (3rd check).
8. ComfyUI-LTXVideo pack missing from running install — fix before VFX workflows.
9. User to provide a "ComfyUI channel" (Discord) feed URL to wire into the RAG.

## 2026-11-11

**Sources (3-day catch-up — PC off/asleep 11-09/11-10 + 11-11 08:00 miss; manual run 11-11 ~17:25 IST):** `daily.py --news-only` clean (exit 0). Reddit ✅ HTML tier (SD 23 / LocalLLaMA 21 / ComfyUI 25 / artificial 25; JSON 403 all subs as usual) · HF ✅ 17 trending + 12 datasets + 3 downloads · Civitai: hot 1 + ComfyWorkflows 1 + newest/new-LoRAs 0 · X ✅ **6 of 7 accounts via browser-head tier — 55 posts, ZERO walls** (Alissonerdx absent; MaxLiu09 backfill-dominated, old 2024 IDs). Store 2258 items, 183 newly indexed.

**New relevant items (vs 11-08 baseline):**

*H3 / movie pipeline (the big ones):*
- **t3_1xsj747 (199u, 11-10) — "H3 Editor: a timeline video editor for MiniMax H3 inside ComfyUI — you write shots instead of wiring graphs" (open source, GPL-3.0)** — shot-based H3 timeline = a movie-assembly layer above our R2V workflows — TOP ADOPT candidate <https://www.reddit.com/r/stablediffusion/comments/1xsj747/h3_editor_a_timeline_video_editor_for_minimax_h3/>
- **MiniMax H3-Image open weights + native ComfyUI day-0 support (11-10 cluster)** — "H3-Image is now available with open weights!" <https://i.redd.it/u421wox54t0i1.jpeg> · "MiniMax-H3-Image in ComfyUI!" <https://i.redd.it/qde2u57mjt0i1.png> · "natively supported in ComfyUI on day-0" <https://v.redd.it/o37u7zutct0i1> · "H3 Image 20MP Workflow" <https://www.reddit.com/gallery/1xt9ocv> · "300 random prompts across styles" bench <https://jo-nike.github.io/h3-image-bench/> — HF: `MiniMaxAI/MiniMax-H3-Image` (11-03, 143K dl) + `MiniMaxAI/MiniMax-H3-Image-PE` (11-08) + `Comfy-Org/MiniMax-H3-Image` (352K dl) — the official H3 IMAGE model + PE variant — ADOPT candidate (H3 image chain / Krea2 alternative pool) <https://huggingface.co/MiniMaxAI/MiniMax-H3-Image>
- **"pi-H3: 2–4 Steps Without a VAE Decoder — will be released Nov 16" (11-11, 103u)** — the carried 11-05 P-H3-Image-Comfy item now has a release date; HF `PrunaAI/P-H3-Image-Comfy` trending — WATCH (Nov 16) <https://hanshengchen.com/blog/pi-h3/>
- **"ReCaVSR — one-step streaming video super-resolution built on Wan2.2" (11-10, 19u)** — upscaling cluster (alongside SeedVR2/FlashVSR/RelayVSR) <https://v.redd.it/xb5gv8b01t0i1>
- **"Fixing MiniMax H3 Video Upscaling details loss with RelayVSR & DLSS5 Nodes with only 6 GB VRAM" (11-10, 21u)** — H3-output upscaling on low VRAM; HF `Comfy-Org/RelayVSR` (11-05, 91K dl) <https://v.redd.it/qlsbz3oi6s0i1>
- **"Super Huge Update for Minimax H3 Temporal Spatial Node" (11-06, 172u)** — H3 temporal-spatial node update <https://i.redd.it/75z8gwfuzyzh1.png>
- **t3_1xq3fiz (11-07, 14u) — "MiniMax H3 running locally on an RTX 5060 Ti 16GB"** — low-VRAM H3 recipe (backup path for our 32 GB 5090) <https://www.reddit.com/r/comfyui/comments/1xq3fiz/minimax_h3_running_locally_on_an_rtx_5060_ti_16gb/>
- **"MOSS-Image-SFT control LoRAs — pose, depth, canny and the rest" (11-10, 196u)** + MOSS roundups 6th/7th/10th Nov <https://www.reddit.com/r/comfyui/comments/1xp4q0c/a_quick_mossimage_news_roundup_6th_november_2026/> · <https://www.reddit.com/r/comfyui/comments/1xq7gbc/a_quick_mossimage_news_roundup_7th_november_2026/> · <https://www.reddit.com/r/comfyui/comments/1xsmt6h/a_quick_mossimage_news_roundup_10th_november_2026/> + "Moss SFT INT8-convrot is just fine" (11-07, 112u) + "Moss training speed boost in Fizgig" (11-08, 163u) — MOSS control-LoRA cluster (pose/depth/canny = character-sheet control) <https://www.reddit.com/gallery/1xsh4xq>
- **"Kandinsky S2V 1.0 — 2B and 21B models" (11-04, 100u)** — new open video model (t2v pool alongside H3/LTX) <https://v.redd.it/6160glrp1nzh1>
- **"[Model Release] Qwen-Image-2.1 Uncensored Omni — ~1M images, 9 local formats" (11-05, 165u)** — our Krea2 base family (Qwen-Image-2.1) <https://www.reddit.com/gallery/1xotduk>
- **t3_1xsysy3 (11-10, 31u) — "Open Source Higgsfield results are out"** + HF `Viggle/Viggle-Remake` trending — the Higgsfield "Miracle" remake model open-sourced (character motion/remake) <https://www.reddit.com/r/comfyui/comments/1xsysy3/open_source_higgsfield_results_are_out_congrats/>
- **"[Papers] LTX-Video: Realtime Video Latent Diffusion" (11-09, 97u)** — LTX cluster (VFX pipeline org) <https://www.reddit.com/gallery/1xs5io9>
- **"Hybrid Pipeline Test: audio from MiniMax H3 + visuals from Nano Banana 2, edited in DaVinci Resolve" (11-10, 4u)** — external validation of OUR exact pipeline shape (H3 audio + stills + Resolve assembly, no music — D041) <https://v.redd.it/hctc3bst5v0i1>
- **"SolordZ_Realism_Moss_Base — realism-focused version" (11-10, 119u)** — MOSS realism base <https://www.reddit.com/gallery/1xsqrzv>
- **HF trending (new):** `VideoRebirthAI/hyperflow-h3-flash` (H3 flash variant — H3 cluster) · `mradermacher/gemma-4-31B-it-ARA-heretic-GGUF` (writer pool — our writer is Gemma4-31B) · `mradermacher` + `xtools-at` DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic GGUFs (brain/agent merges) · `baidu/ERNIE-5.5-Flash-Base` + `moonshotai/Kimi-K3.1-Pro` (brain pool) <https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash>

*Brain / hardware:*
- **t3_1xs7ffm (11-09, 200u) — "Same prompt, DeepSeek V4.1 Flash vs Qwen 3.8 FN: 94 tok/s vs 350 tok/s"** — our brain family's speed context <https://www.reddit.com/r/LocalLLaMA/comments/1xs7ffm/same_prompt_deepseek_v41_flash_vs_qwen_38_fn_94/>
- **`tencent/Qwen3.8-27B-DSpine-b16` (11-08, 287u)** — Qwen3.8-27B DSpine (sparse) variant — brain cluster <https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16>
- **"NVIDIA reportedly cancels GeForce RTX 5080 24GB launch, brings back 16GB over GDDR7 costs" (11-11, 209u)** — hardware news — don't buy now (we have the 5090) <https://videocardz.com/newz/nvidia-reportedly-cancels-geforce-rtx-5080-24gb-launch-brings-back-16gb-model-over-gddr7-costs>
- **"Intel Arc Pro B70 32GB ($1,299) vs RTX 5090 ($6,500+) on Qwen3.8-27B: about 1/2 speed gen" (11-08, 179u)** — cheaper-alternative context <https://www.reddit.com/gallery/1xr78s5>
- **"Microsoft patent: paying you to train AI on your idle GPU" (11-10, 8u)** + **"US takes Nvidia CEO affair public" (11-10, 267u)** — context only <https://www.techspot.com/news/114499-microsoft-patent-describes-paying-you-train-ai-idle.html> · <https://www.reddit.com/r/LocalLLaMA/comments/1xsljn6/nobody_wondering_why_the_us_takes_nvidia_ceo/>

*Civitai:*
- LTX 2.5 low-VRAM 2K/3K workflow (2877939) reappears, 1,176 dl (up from 1,136) — carried ADOPT-candidate (eval) <https://civitai.com/models/2877939> · DreamShaper XL hot — known NO-ADOPT <https://civitai.com/models/112902>

*X:* 6 of 7 accounts readable (BennyDaBall_OG 6, xieenze_jr 6, PixelAigc 6, diodiogod 5, akatz_ai 7, MaxLiu09 25 — backfill-dominated old 2024 IDs; Alissonerdx absent) — 55 posts, ZERO walls; all image-only (no text bodies captured this run) — consistent with the 11-08 art-account pattern.

**ACTION ITEMS (new):**
1. t3_1xsj747 — H3 Editor (shot-based H3 timeline editor, GPL-3.0) — inspect for movie assembly (TOP item)
2. MiniMax H3-Image open weights + native ComfyUI day-0 — ADOPT candidate (H3 image chain / Krea2 alternative pool)
3. pi-H3 (release Nov 16) — calendar it; inspect `PrunaAI/P-H3-Image-Comfy` at release (carried 11-05)
4. ReCaVSR + RelayVSR/DLSS5 — H3-output upscaling options (alongside carried SeedVR2/FlashVSR)
5. MOSS-Image control LoRAs (pose/depth/canny) — character-sheet control route
6. Kandinsky S2V 1.0 (2B/21B) — t2v pool eval
7. Viggle-Remake open weights — character motion/remake
8. t3_1xs7ffm — DeepSeek V4.1 Flash vs Qwen 3.8 FN speed read (brain)
9. Hardware (5080 24GB cancelled / Arc Pro B70 $1,299) — don't buy now
10. Carried from 11-08: KV-cache quant Qwen3.8 27B READ · TurboH3 FL2VA i2va ADOPT-candidate · Krea2 Turbo 133K check · H3 KSampler speedup A/B · LTX 2.5 low-VRAM inspect · Fizgig v9.0.4 · 0.1B embeddings (RAG) · MoE CPU-offload PR · unsloth Flash-Next V3.1 A/B · Krea 3 tech report · H3 image-edit workflow · gemma4 PR #31356 · Hy4 · H3 tiny sliders A/B · Strata 20× patch

**SOURCE FAILURES:** 08:00 schtask missed on 11-09/11-10/11-11 (PC off/asleep — LastRunTime still 11-08 08:52, Result 2147946720) → manual `daily.py --news-only` clean (store 2258, 183 newly indexed) · Reddit JSON 403 all subs (expected tier-1 noise — HTML tier carried 94 posts) · r/comfyui_workflows HTML tier GATED (day 17) · X — NO walls (6 of 7 accounts via browser-head; Alissonerdx absent; all image-only) · Civitai newest/new-LoRAs = 0 (partial — NOT verified-zero).

## 2026-11-08

**Sources (3-day catch-up — machine down 11-06/11-07/11-08, power outage):** 08:00 schtask
fired at 08:52 post-boot but FAILED (Result 2147946720, no log) → manual re-run, clean.
Reddit ✅ HTML tier (SD 21 new / LocalLLaMA 28 / ComfyUI 21 / artificial 50; 49 posts at
50+; JSON 403 all subs as usual) · HF ✅ 14 trending + **3 top-downloads (API quirk
RESOLVED after ~4 days of 0 rows)** + 10 datasets · Civitai: hot 1 (DreamShaper XL,
known) + ComfyWorkflows 1 (LTX 2.5 low-VRAM) + newest/LoRAs 0 · X ✅ **ALL 7 ACCOUNTS
via browser-head tier — 41 posts, ZERO walls** (first full X run since the 11-05 cookie
unlock; latest posts mostly image-only art; text parsing verified live 11/11 with-text).
Store 2075 items, 190 newly indexed.

**New relevant items (vs 11-05 baseline):**

*Brain / agent toolchain (our exact model family):*
- **t3_1xqbesv (135u) — "Effects of KV Cache Quantization on Qwen3.8 27B"** — KV-cache
  quant for OUR exact brain model — READ for brain speed/VRAM tuning <https://www.reddit.com/r/LocalLLaMA/comments/1xqbesv/effects_of_kv_cache_quantization_on_qwen38_27b/>
- **t3_1xqacka (195u) — llama.cpp PR #30966 "llama_moe_cache: run missed experts on CPU + tuning script"** —
  MoE CPU offload in our toolchain (carried brain-toolchain cluster) <https://github.com/ggml-org/llama.cpp/pull/30966>
- **t3_1xo3ikc (161u) — "What are you looking forward to in Qwen 4?"** — next-gen expectations
  for our brain family <https://www.reddit.com/r/LocalLLaMA/comments/1xo3ikc/what_are_you_looking_forward_to_in_qwen_4/>
- **t3_1xp9jt1 (431u) — "Latest Open-Source Labs are gutting away cybersecurity and reverse-engineering
  capabilities"** — day's top post (context) <https://i.redd.it/e9368ci3yyzh1.png>
- **award_wow_2 (268u) — NousResearch/Arete-27B (Qwen finetune)** — new 27B brain-pool candidate
  <https://huggingface.co/NousResearch/Arete-27B>
- **t3_1xnu6y1 (121u) — "Kimi K3.1 is probably benchmaxxed (with some evidence)"** — context for the
  carried Kimi-K3.1-Pro <https://i.redd.it/24084yfbrmzh1.png>
- **t3_1xpvfx8 (230u) — "Harness Leaderboard — Kimi Code, Hermes, Pi, Claude Code, Codex vs Terminal
  Bench 2.1"** — agent-harness class (= our DSH) <https://huggingface.co/spaces/joelniklaus/harness-leaderboard>
- **t3_1xpm8mw (237u) — "Mirage: a 22 MB VLM (scene descriptions + detection + OCR + segmentation +
  spatial relations, single pass)"** — tiny VLM (RAG/VLM context) <https://www.reddit.com/gallery/1xpm8mw>
- **t3_1xpdk0i (180u) — "A 0.1B model just killed 8B embedding models… I tried it out"** — tiny
  embeddings — RAG upgrade path over our MiniLM-384d <https://www.reddit.com/gallery/1xpdk0i>
- **t3_1xntou1 (163u) — "LFM3-Omni-2B fully offline on iPhone 18 Pro Max at ~80 tok/s (WebGPU)"** —
  edge-LLM context <https://v.redd.it/vrc0vshunmzh1>
- **t3_1xobe4h (361u) — "CCORE GLB-3D-Coder 4B final model + full weights"** (+ **t3_1xozbe6 (177u)** —
  3,918-example dataset) — 3D codegen (not our niche; pool context) <https://v.redd.it/5ya4a2v5fqzh1> · <https://i.redd.it/ulne0ine2wzh1.jpeg>
- **t3_1xp32od (196u) — "Introducing Inkling 2 Small" (Thinking Machines)** — model-pool context
  <https://thinkingmachines.ai/news/inkling-2-small/>
- **t3_1xqd058 (277u) — "Use your phone to monitor anything with local models — 100% local agent
  (iOS/Android)"** — local-agent context <https://v.redd.it/g80qnydhc80i1>

*Krea2 / H3 (movie pipeline):*
- **t3_1xo3pjo (91u) — Kijai MiniMax-H3_comfy: new TurboH3 FL2VA pruned INT8 ConvRot (i2va)** —
  H3 image-to-VIDEO for our movie i2v chain (pairs with carried H3 tiny sliders) — ADOPT candidate
  <https://huggingface.co/Kijai/MiniMax-H3_comfy/blob/main/diffusion_models/minimax_h3_fl2va_turboh3_i2va_pruned_int8_convrot.safetensors>
- **t3_1xmuea8 (90u) — "SPEEDing up more than just MiniMax-H3 without retraining — drop-in KSampler
  replacement for image, edit, and video"** — H3 speed-up, drop-in — A/B candidate
  <https://www.reddit.com/r/StableDiffusion/comments/1xmuea8/speeding_up_more_than_just_minimaxh3_without/>
- **t3_1xohwh5 (142u) — "Krea 2 Turbo — 4 Step LoRA comeback (trained to 133K checkpoint, ~55K more
  than the 'final' 78K in Sep)"** — the 10-26 carried turbo-LoRA item, retrained further —
  reference-sheet speed-up candidate <https://www.reddit.com/gallery/1xohwh5>
- **t3_1xllwpg (84u) — "Easier Poses Ref2V MM-H3 — Semi-Transparent Canny"** — pose control for
  character shots <https://v.redd.it/167z4b5544zh1>
- **t3_1xqfcjs (87u) — "Ultima Online (6 min) made with MiniMax H3 in ComfyUI on a single 24 GB GPU"** —
  H3 long-form on 24 GB <https://v.redd.it/uj6rbctsw80i1>
- **t3_1xpz5ti (107u) — "Rebuilt Higgsfield's 'Miracle' demo edit-by-edit with Viggle-remake"** —
  video-editing context <https://v.redd.it/7aztbitmr40i1>
- **t3_1xo18u8 (91u) — Fizgig v9.0.4: Fibo 2.0 training, Z-Image Base, masks from SAM 3.1, Detail
  crops** — our LoRA-training GUI update; SAM 3.1 masks = charswapmask chain
  <https://github.com/shootthesound/Fizgig/releases/tag/v9.0.4>
- **ComfyUI sub (sub-50):** t3_1xlbcpn (17u) — "ComfyUI-skkut-utils: 1400+ Visual Krea 2 Style
  Selector" — Krea2 style picker for our pipeline <https://www.reddit.com/gallery/1xlbcpn> ·
  t3_1xlu284 (15u) — "SeedVR2 vs Open-H3 vs FlashVSR+ Turbo 4K upscale — actual tests on RTX 5090" —
  our upscaling route <https://www.youtube.com/watch?v=27kdYJlOONA> · t3_1xoc3tv (20u) — "H3
  Singularity V2 on 12 GB 3060, 4-step up to 2336×1312" — H3 low-VRAM <https://v.redd.it/s82p1ykxrqzh1>
  · t3_1xqasyo (14u) — FilmDateStamp: optical burn-in + emulsion halation node — film look for the
  movie <https://www.reddit.com/gallery/1xqasyo> · t3_1xmukz1 (18u) — prompt enhancer running a small
  local LLM without permanent VRAM <https://i.redd.it/pqqnho27sezh1.png> · t3_1xodw5i (14u) — low-VRAM
  upscaler <https://www.reddit.com/gallery/1xodw5i>

*Hardware (continues the 11-04 PCB-shortage cluster — DON'T BUY NOW):*
- **t3_1xojryw (268u) — "NVIDIA RTX PRO 5500 Blackwell appears at $17,999 MSRP (higher than RTX PRO
  6000's $16,000)"** <https://videocardz.com/newz/nvidia-rtx-pro-5500-blackwell-appears-at-17999-msrp-higher-than-rtx-pro-6000>
- **t3_1xmgmd8 (129u) — "RTX 8000 48GB prices decreased over last 2 years, while 3090 prices doubled"**
  <https://www.reddit.com/r/LocalLLaMA/comments/1xmgmd8/rtx_8000_48gb_prices_have_decreased_over_the_last/>
- **t3_1xn40w7 (154u) — "World's biggest PCIe GPU — 4-GPU AMD prototype pictured"**
  <https://videocardz.com/newz/worlds-biggest-pcie-graphics-card-discovered-prototype-amd-radeon-rx-470-board-with-four-gpus-has-been-pictured>

*Civitai:*
- **(comfyworkflows) "LTX 2.5 — Pure 2K/3K Ultra-Low VRAM (Universal Workflow)"** (1,136 dl) — low-VRAM
  LTX 2.5 route — ADOPT-CANDIDATE (eval): LTX = our weekly-watch org; universal 2K/3K low-VRAM
  workflow = alternative video route alongside H3 <https://civitai.com/models/2877939>
- **(hot) DreamShaper XL** (Lykon, 640k dl) — known NO-ADOPT <https://civitai.com/models/112902>

*HF:*
- **Top-downloads BACK (3 rows after ~4 days of 0):** microsoft/Florence-2-base (10.09M dl) ·
  Comfy-Org/Wan-2.2 (9.90M) · Comfy-Org/Z-Image-Turbo (9.69M) — API quirk resolved
  <https://huggingface.co/microsoft/Florence-2-base>
- **NEW trending:** NousResearch/Arete-27B (220) · webAI-Official/TwIL-8B (215) ·
  ccore/Qwen3.5-4B-GLB-3D-Coder (260) · xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (528)
  · openvivo/BluePixel-Turbo (native 4K instruction-based edit, 4 steps) <https://huggingface.co/openvivo/BluePixel-Turbo>
- **Carried + RISING:** Qwen-Image-2.1-Turbo-Quantized 5713 · Kimi-K3.1-Pro 1643 (up from 574) ·
  unsloth Flash-Next 1.42M dl · idol 1139 · Sulphur-3 405 · numbat 381 (DO-NOT-DOWNLOAD) · AtomicChat
  1017 117k dl · Ripple-65B 376 · OBLITERATUS 275 · P-H3-Image-Comfy 233
- **Datasets:** ccore/ThreeJS-3D-Scenes + codepawl GLB-3D sets (abo/scanned-objects/simready) — 3D
  asset cluster · tencent/TailorRig · NousResearch arete-data-pairs / Propaganda_Eval

*X:* all 7 accounts readable (41 posts) — first full X tier since the 11-05 cookie unlock; latest
posts mostly image-only (art accounts); text parsing verified (11/11 with-text on the older
timeline). No new relevant TEXT posts in this window.

**ACTION ITEMS (new):**
1. t3_1xqbesv — KV-cache quant for Qwen3.8 27B — READ (our exact brain model)
2. t3_1xo3pjo — TurboH3 FL2VA i2va pruned INT8 ConvRot — ADOPT candidate (movie i2v chain)
3. t3_1xohwh5 — Krea2 Turbo 4-step LoRA retrained to 133K — check the new checkpoint (carried 10-26)
4. t3_1xmuea8 — drop-in KSampler H3 speed-up — A/B candidate
5. Civitai LTX 2.5 ultra-low-VRAM 2K/3K workflow — inspect (alternative video route)
6. t3_1xo18u8 — Fizgig v9.0.4 (SAM 3.1 masks + Fibo 2.0 training) — LoRA-training GUI update
7. t3_1xpdk0i — 0.1B embedding model — RAG upgrade path over MiniLM-384d
8. t3_1xqacka — llama.cpp MoE CPU-offload PR #30966 — brain toolchain
9. Hardware cluster (RTX PRO 5500 at $17,999) — don't buy now
10. Carried: unsloth Flash-Next V3.1 A/B (brain) · Krea 3 tech report · H3 image-edit workflow · gemma4
    PR #31356 · Hy4 watch · H3 tiny sliders A/B · Krea2/H3 text-encoder comparison · Strata 20× patch
    · P-H3-Image-Comfy

**SOURCE FAILURES:** 08:00 schtask fired 08:52 (post-boot) but FAILED (Result 2147946720; no 11-08
log) → manual re-run clean (~45min; 3-day catch-up; store 2075) · Reddit JSON 403 all subs (expected
tier-1 noise — HTML tier carried 49 at 50+) · r/comfyui_workflows HTML tier GATED (day 13) · X — NO
failures (all 7 accounts via browser-head tier — login wall down since 11-05) · Civitai newest/new
LoRAs = 0 new (partial — NOT verified-zero) · HF top-downloads RESOLVED (3 rows).

---

## 2026-11-24 (D228 resume day — network back; store warmed by the 08:0x catch-up: 88 new items, 146 indexed, store 3998)

**Sources:** Reddit ✅ 58 new via HTML top-page tier (JSON 403 all subs = known egress-IP wall; 96 at 50+ in the 2-day window) · HF ✅ 20 trending + 2 top-downloads + 13 datasets · X ✅ 99 tweets all 7 accounts (browser-head tier; cookies live-verified 08:05, expiry 11-27) · Civitai 0 new (partial — NOT verified-zero).

**New relevant items:**

*Brain tier (D207 = our :8100 Qwen3.8-27B):*
- **t3_1xzyu96 (142u) — `nvidia/Qwen3.8-27B-NVFP4-QAD` community thread** (model 11-20) — NVIDIA's official NVFP4 QAD quant of OUR EXACT brain — back-burner A/B candidate (MTP-module check first — our speed = `draft-mtp`) <https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD>
- **t3_1xyi3aa (256u) — `nvidia/Qwen3.8-Flash-Next-NVFP4-QAD`** — NVIDIA QAD of the Flash-Next upgrade candidate too — both D225 back-burner options now have official quants <https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4-QAD>
- **t3_1xyuz45 (137u) — `harness-hub/Qwen3.8-27B-pi-adapted`** (HF trending, 995 likes) — **agent-tuned derivative of our exact brain** — the D225 quality-bump-without-architecture-change class (super-adapter/hermes-adapted family) <https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted>
- **t3_1y3hzp7 (163u) — `nari-labs/Qwen3.8-27B-NariQ-GGUF`** — another community 27B quant (pool) <https://huggingface.co/nari-labs/Qwen3.8-27B-NariQ-GGUF>
- **Hy4-Flash cluster** (the 11-17 WATCHLIST brain-pool candidate): t3_1xz5tym (357u HF link) · t3_1y15w4a (347u official AMA "Shunyu Yao here, ask us anything") · t3_1y0ofce (266u "amazing coding" first impression) · t3_1xzopsy (256u `AtomicChat/Hy4-flash-GGUF` — **GGUF OUT = evaluable in our llama.cpp slot**) <https://huggingface.co/tencent/Hy4-flash>
- **t3_1y3la3q (208u) — `inclusionAI/Ling-3.2-air`** — new brain pool <https://huggingface.co/inclusionAI/Ling-3.2-air>
- **Inkling 2 Mini cluster** (11-23 T1 watch item): t3_1y1s8oe (345u "what qwen3.8 next flash") · t3_1y34mos (132u "another opinion on inkling 2 small") · t3_1y2cvvd (116u critical review) · t3_1y1vv9p (124u **"do NOT quantize your KV cache"** — our KV q8_0 class — read) · HF: 5066 likes · `unsloth/Inkling-2-Mini-GGUF` 806k dl · `AtomicChat/…-Uncensored-GGUF` 130k <https://huggingface.co/thinkingmachines/Inkling-2-Mini>
- Qwen org drama: t3_1y33jwq (120u) "Qwen open source team threatens mutiny" — org-watch only <https://www.reddit.com/r/StableDiffusion/comments/1y33jwq/>

*Our runtime (H3 / Krea2 / ComfyUI):*
- **`Sentinel7/h3`** — HF trending (1221 likes, 0 dl) — new H3 derivative <https://huggingface.co/Sentinel7/h3>
- **"im in love with minimax h3 — a little emotion study"** (94u, r/StableDiffusion) — community interest in the H3 micro-expression route we saved 11-23 <https://www.reddit.com/r/StableDiffusion/comments/xxv9qc/>
- **t3_1y292a2 (79u) — `Lakonik/ComfyUI-piFlow` `piH3.md`** — **NEW ComfyUI pack for H3 (piH3)** — inspect <https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md>
- t3_1y1we95 (250u) "OpenRouter prompts to MiniMax may have been read" — org privacy drama; **we run H3 LOCAL, unaffected** <https://www.reddit.com/r/MiniMax_AI/comments/1y1sbj0/>
- **`chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized`** (813 likes / 382k dl) — our Krea2 base family <https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized>
- `facebook/sam-3d-body-dinov3` (HF trending 1732 likes) — SAM pool (our SAM 3.1 mask chain) <https://huggingface.co/facebook/sam-3d-body-dinov3>
- `apple/FastFrames-L` (542 likes) + `apple/DepthPro2` (306u) — Apple video/depth pool <https://huggingface.co/apple/DepthPro2>
- **`inworld/voice-isolator`** (647 likes, 0 dl) — **audio tier: vocal separation = the exact piece the LongCat-Video-Avatar dialogue route needs** (whisper + vocal-separator stack) <https://huggingface.co/inworld/voice-isolator>
- t3_1y3jued (79u) "Jensen back as CEO of NVIDIA" — general <https://www.reddit.com/r/StableDiffusion/comments/1y3jued/>

*Datasets:*
- **`AJ-Gonzalez/qwen4-max-reasoning-250x`** — **Qwen4 SIGNAL (D225 + user's 47B watch)** <https://huggingface.co/datasets/AJ-Gonzalez/qwen4-max-reasoning-250x>
- `ccore/ThreeJS-3D-Scenes-v2` — blockout/geometry-layer dataset (our community-validated Three.js→H3 route) <https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes-v2>
- `nvidia/USDCraft-10K` (geometry layer — carried 11-17) · `google/multimodal-knowledge-agent` <https://huggingface.co/datasets/nvidia/USDCraft-10K>
- Civitai: 1 item — quiet.

*X:* 99 tweets, all 7 accounts via browser-head tier (BennyDaBall 12 · PixelAigc 11 · Alissonerdx 15 · MaxLiu09 13 · diodiogod 22 · akatz 10 · Nekodificador 11 · xieenze 5). Route-validation JP accounts (ai_hakase_/aichof21) absent from the 2-day window (stale timelines). No new relevant TEXT posts.

**ACTION ITEMS (new):**
1. nvidia QAD pair (27B + Flash-Next NVFP4-QAD) — MTP check before any swap (brain)
2. Hy4-Flash `AtomicChat` GGUF — brain-pool eval candidate (WATCHLIST)
3. `harness-hub/Qwen3.8-27B-pi-adapted` — agent-tuned derivative (quality-bump class)
4. `Lakonik/ComfyUI-piFlow` piH3 — inspect the new H3 pack
5. `inworld/voice-isolator` — audio tier for the LongCat-Avatar dialogue route
6. `ccore/ThreeJS-3D-Scenes-v2` — geometry/blockout layer dataset
7. `AJ-Gonzalez/qwen4-max-reasoning-250x` — Qwen4 signal (watch)
8. t3_1y1vv9p Inkling 2 Mini KV-cache thread (124u) — read (our KV q8_0 class)
*Carried:* LongCat-Video-Avatar Comfy port (landed 11-18 — first eval candidate, dialogue-shot route) · Qwen4 47B watch · FLUX3 gate · H3 emotion-study follow-up (micro-expression route) · Krea2 4-step retrained LoRA checkpoint · H3 tiny sliders A/B.

**SOURCE FAILURES:** Reddit JSON 403 all subs (known egress-IP wall — HTML top-page tier carried it: r/StableDiffusion 7/23 · r/LocalLLaMA 12/47 · r/ComfyUI 7/25 · r/artificial 32/50 = 58 new) · r/comfyui_workflows HTML tier GATED this run (fresh-profile retry; defers to next run) · depth tier rc=1 no-JSON (rate-limit class — best-effort) · X — 0 failures (all accounts via browser head; cookies live-verified 08:05) · Civitai 0 new (partial — NOT verified-zero) · 08:00 auto-task ran to completion (pradhana + digest; 0xC000013A = post-completion control-C artifact, benign) — manual `--news-only` catch-up exit 0.
## 2026-11-25 (catch-up — consolidated from the store file; the watch DID run, only this file was missed)
- community watch (from `rag\news\weekly_watch_2026-11-25.md`, window 11-24): reddit 50+ = 25 posts (top: tencent/Hy4-flash 357u · apple/DepthPro2 306u · inclusionAI/Ling-3.2-air 208u · **nari-labs/Qwen3.8-27B-NariQ-GGUF 163u** (our D207 watch) · Aleph-Alpha/Kolibri-1.1 136u · qwen-opensource-team "threatens mutiny" 120u) + HF/X/Civitai sections in the store file.
## 2026-11-26 (catch-up — consolidated from the store file; the watch DID run, only this file was missed)
- community watch (from `rag\news\weekly_watch_2026-11-26.md`, window 11-25..11-26): reddit 50+ = 106 posts (top: ylecun X post 339u · inkling_2_mini "aint qwen 3.8 27b" 262u · **prism-ml/Ternary-Bonsai-2.5-27B-GGUF 254u** (ternary 27B — D207 class) · inclusionAI/Ling-3.2-air 248u · aivideo featured titles 254u) + HF/X/Civitai sections in the store file.
## 2026-11-27 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 147; hf trending: 24; hf downloads: 3; datasets: 11; civitai: 0; x: 401
 (details: rag\news\weekly_watch_2026-11-27.md)
## 2026-11-28 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 74; hf trending: 13; hf downloads: 2; datasets: 5; civitai: 0; x: 179
 (details: rag\news\weekly_watch_2026-11-28.md)
## 2026-11-29 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 78; hf trending: 13; hf downloads: 2; datasets: 5; civitai: 0; x: 156
 (details: rag\news\weekly_watch_2026-11-29.md)
## 2026-11-30 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 102; hf trending: 25; hf downloads: 4; datasets: 14; civitai: 0; x: 181
 (details: rag\news\weekly_watch_2026-11-30.md)
- lab watch: written D:\models\vsCodeMcp\utilities\..\rag\news\lab_watch_2026-11-30.md (fresh items: 67)
 (details: rag\news\lab_watch_2026-11-30.md)
## 2026-12-01 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 0; hf trending: 14; hf downloads: 2; datasets: 11; civitai: 0; x: 415
 (details: rag\news\weekly_watch_2026-12-01.md)
## 2026-12-02 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 0; hf trending: 3; hf downloads: 0; datasets: 3; civitai: 0; x: 84
 (details: rag\news\weekly_watch_2026-12-02.md)
## 2026-12-03 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 0; hf trending: 9; hf downloads: 0; datasets: 9; civitai: 0; x: 133
 (details: rag\news\weekly_watch_2026-12-03.md)
## 2026-12-04 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 0; hf trending: 3; hf downloads: 0; datasets: 6; civitai: 0; x: 114
# Weekly watch — 2026-12-04
Window: last 2 day(s) (2026-12-03 .. 2026-12-04)

## Reddit — 51 posts with 50+ upvotes

- **2089** award_despair_2 (2026-12-04) https://www.thehawk.in/news/states-and-uts/madhya-pradesh/mp-german-it-engineer-found-dead-in-bhopal
- **1940** t3_1y9pnfw (2026-12-04) https://www.xda-developers.com/nvidia-linux-driver-rewritten-in-rust-ai/
- **761** t3_1ybw5nw (2026-12-04) https://v.redd.it/23bgjbepzc5i1
- **354** t3_1yburhw (2026-12-04) https://moon-ci-docs.huggingface.co/docs/transformers/pr_51678/en/model_doc/qwen4_moe
- **346** t3_1y86les (2026-12-04) https://v.redd.it/ns6fuj4wkh4i1
- **331** t3_1ybtiqu (2026-12-04) https://github.com/huggingface/transformers/pull/51678
- **326** t3_1ybtr6n (2026-12-04) https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- **315** t3_1yb91mm (2026-12-04) https://www.techspot.com/news/114780-ukrainian-engineers-they-built-drone-batteries-keep-about.html
- **291** t3_1ybw9e6 (2026-12-04) https://v.redd.it/uy9t7hu10d5i1
- **249** award_free_bravo (2026-12-04) https://v.redd.it/cy7buqi0m85i1
- **226** t3_1y74eai (2026-12-04) https://v.redd.it/b2y5fc3f184i1
- **191** t3_1y6re6q (2026-12-04) https://v.redd.it/wmi44m7l854i1
- **191** t3_1y9idtz (2026-12-04) https://v.redd.it/hi6m5bgg3t4i1
- **171** t3_1y7ubn1 (2026-12-04) https://v.redd.it/s7xam5kane4i1
- **138** t3_1yaeuel (2026-12-04) https://v.redd.it/acu69714h05i1
- **130** t3_1yby6ch (2026-12-04) https://v.redd.it/k3dk70ufad5i1
- **127** t3_1y76wjg (2026-12-04) /r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people/
- **127** t3_1y8md8q (2026-12-04) https://v.redd.it/90rljpefll4i1
- **126** t3_1y94vaf (2026-12-04) https://v.redd.it/80srgc2t8q4i1
- **124** t3_1yc715d (2026-12-04) https://v.redd.it/ct17tft15f5i1
- **123** t3_1y7lygq (2026-12-04) https://v.redd.it/xwh02ir2tc4i1
- **116** t3_1y9bmpk (2026-12-04) https://v.redd.it/nwel93t2vr4i1
- **115** t3_1ya19pz (2026-12-04) https://v.redd.it/yykxdy1oqx4i1
- **114** t3_1y6tba3 (2026-12-04) https://v.redd.it/moqdk7f0q54i1
- **114** t3_1ya3ck0 (2026-12-04) https://v.redd.it/p3qgllj09y4i1
- **110** t3_1y9mher (2026-12-04) https://v.redd.it/t0vberf0xt4i1
- **106** t3_1ybldzv (2026-12-04) https://v.redd.it/hu7hrcqm1a5i1
- **98** t3_1ybkar6 (2026-12-04) https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md
- **77** t3_1y74rcf (2026-12-04) https://github.com/triXope/ComfyUI-triXope
- **75** t3_1ybtw7x (2026-12-04) https://v.redd.it/41wtg78whc5i1
- **75** t3_1y6qgh0 (2026-12-04) https://v.redd.it/cfxjgzkey44i1
- **75** t3_1y9gkuu (2026-12-04) https://v.redd.it/jco7scivrs4i1
- **73** t3_1yagq13 (2026-12-04) https://www.reddit.com/r/comfyui/comments/1yagq13/comfyui_v0470/
- **69** t3_1y75ac0 (2026-12-04) https://v.redd.it/e65nrvx6984i1
- **68** t3_1y8fgwk (2026-12-04) https://v.redd.it/jb2ejy4i6k4i1
- **68** t3_1ybrt5s (2026-12-04) https://v.redd.it/cfapo7mzub5i1
- **67** t3_1ybw1q9 (2026-12-04) https://v.redd.it/cyi5ziqpyc5i1
- **66** t3_1y712xg (2026-12-04) https://v.redd.it/d2ojnvt9a74i1
- **62** t3_1y81gmb (2026-12-04) https://v.redd.it/i1hfbnyr8g4i1
- **60** t3_1y81h3z (2026-12-04) https://v.redd.it/omqifng89g4i1
- **60** t3_1ybwuqu (2026-12-04) https://www.reddit.com/gallery/1ybwuqu
- **59** t3_1y7pxqq (2026-12-04) https://v.redd.it/iibd2vfppd4i1
- **59** t3_1yaatsp (2026-12-04) https://v.redd.it/jp523ftspz4i1
- **58** award_free_heartwarming (2026-12-04) https://v.redd.it/rg9rwzo7rl4i1
- **58** t3_1y9ac5u (2026-12-04) https://v.redd.it/gs43upzrlr4i1
- **57** t3_1yb7zpa (2026-12-04) https://i.redd.it/z0yoy436675i1.jpeg
- **56** t3_1yb0148 (2026-12-04) https://www.reddit.com/r/comfyui/comments/1yb0148/the_slop_coding_plague_how_vibecoded_custom_nodes/
- **55** t3_1ya8ysk (2026-12-04) https://i.redd.it/1ekm1asodz4i1.png
- **55** t3_1ya91y1 (2026-12-04) https://www.reddit.com/r/comfyui/comments/1ya91y1/new_decoding_without_a_decoder_dwd_implementation/
- **52** t3_1y6nxqe (2026-12-04) https://www.reddit.com/gallery/1y6nxqe
- **52** t3_1yaunnt (2026-12-04) https://www.reddit.com/gallery/1yaunnt

## HuggingFace trending models — 6

- openbmb/MiniCPM5-15B-A2.5B (likes 294, downloads 15) https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- LumineResearch/Lumine2 (likes 230, downloads 1208) https://huggingface.co/LumineResearch/Lumine2
- caveman-so/caveling-2-mini (likes 205, downloads 1409) https://huggingface.co/caveman-so/caveling-2-mini
- harness-hub/Inkling-2-Mini-pi-adapted (likes 204, downloads 814) https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- sliderforthewin/Looped-Qwen3.8-27B (likes 182, downloads 0) https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- alesha-pro/Looped-Qwen3.8-Flash-Next (likes 174, downloads 0) https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next

## HuggingFace top-download models — 0


## HuggingFace trending datasets — 7

- ArnieRamesh/CounterStrike-Dataset https://huggingface.co/datasets/ArnieRamesh/CounterStrike-Dataset
- Inception3D/HABI-12K https://huggingface.co/datasets/Inception3D/HABI-12K
- LumineResearch/Lumine2-data https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Vinyeh/AutoOntologyBench https://huggingface.co/datasets/Vinyeh/AutoOntologyBench
- facedev0/cs2-chat-toxicity-5m https://huggingface.co/datasets/facedev0/cs2-chat-toxicity-5m
- poseljacob/tweet-human-vs-ai-v5 https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Lego-X/UXInteract https://huggingface.co/datasets/Lego-X/UXInteract

## X accounts — 207

- Wed Oct 02 akatz_ai https://x.com/akatz_ai/status/1841620459038679070 — source: x/akatz_ai
- Wed Oct 02 akatz_ai https://x.com/akatz_ai/status/1841335548385841339 — source: x/akatz_ai
- Wed Mar 12 xieenze_jr https://x.com/xieenze_jr/status/1899955899533234288 — source: x/xieenze_jr
- Wed Mar 12 xieenze_jr https://x.com/xieenze_jr/status/1899953252327927911 — source: x/xieenze_jr
- Wed Jan 01 xieenze_jr https://x.com/xieenze_jr/status/1874579288391073936 — source: x/xieenze_jr
- Wed Dec 18 xieenze_jr https://x.com/xieenze_jr/status/1869253320956887527 — source: x/xieenze_jr
- Tue Nov 26 akatz_ai https://x.com/akatz_ai/status/1861336691891707953 — source: x/akatz_ai
- Tue Aug 27 akatz_ai https://x.com/akatz_ai/status/1828253870285623415 — source: x/akatz_ai
- Thu Sep 26 akatz_ai https://x.com/akatz_ai/status/1839229009235783701 — source: x/akatz_ai
- Thu Feb 06 xieenze_jr https://x.com/xieenze_jr/status/1887352208284340377 — source: x/xieenze_jr
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1848126717082083438 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1848126701844177120 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847847985150873738 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847845208282583378 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847843216466301412 — source: x/akatz_ai
- Sun Mar 30 xieenze_jr https://x.com/xieenze_jr/status/1906171381362184405 — source: x/xieenze_jr
- Sun Mar 16 xieenze_jr https://x.com/xieenze_jr/status/1901297375311794280 — source: x/xieenze_jr
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847513457253613768 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847484806436667822 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847443630027325529 — source: x/akatz_ai
- Sat Oct 12 akatz_ai https://x.com/akatz_ai/status/1845249823588426041 — source: x/akatz_ai
- Sat Feb 01 xieenze_jr https://x.com/xieenze_jr/status/1885510968664351094 — source: x/xieenze_jr
- Sat Feb 01 xieenze_jr https://x.com/xieenze_jr/status/1885510823767875799 — source: x/xieenze_jr
- Sat Aug 17 akatz_ai https://x.com/akatz_ai/status/1824899125525323893 — source: x/akatz_ai
- Mon Oct 21 xieenze_jr https://x.com/xieenze_jr/status/1848473336747110703 — source: x/xieenze_jr
- Mon Mar 17 xieenze_jr https://x.com/xieenze_jr/status/1901547142394909001 — source: x/xieenze_jr
- Mon Feb 10 xieenze_jr https://x.com/xieenze_jr/status/1889018111724278097 — source: x/xieenze_jr
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847423650649031120 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847374689339142509 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847374687384527209 — source: x/akatz_ai
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900366024488399228 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900365626696519992 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900365018102984855 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900363966276395273 — source: x/xieenze_jr
- Fri Mar 08 xieenze_jr https://x.com/xieenze_jr/status/1765927709866172667 — source: x/xieenze_jr
- Fri Feb 07 xieenze_jr https://x.com/xieenze_jr/status/1887757682771193870 — source: x/xieenze_jr
- Fri Feb 07 xieenze_jr https://x.com/xieenze_jr/status/1887748907234398575 — source: x/xieenze_jr
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124521174302708097 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124521174302708097 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124389414113775817 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124329964971696156 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124322018061590759 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124315685614657567 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124299868219011200 — source: x/PixelAigc
- 2026-11-21 PixelAigc https://x.com/PixelAigc/status/2124186625999778200 — source: x/PixelAigc
- 2026-11-21 PixelAigc https://x.com/PixelAigc/status/2124150376979157360 — source: x/PixelAigc
- 2026-11-21 PixelAigc https://x.com/PixelAigc/status/2124150379768349112 — source: x/PixelAigc
- 2026-11-21 PixelAigc https://x.com/PixelAigc/status/2124008314703069668 — source: x/PixelAigc
- 2026-11-21 PixelAigc https://x.com/PixelAigc/status/2123957286041538747 — source: x/PixelAigc
- 2026-11-21 PixelAigc https://x.com/PixelAigc/status/2123945078641377504 — source: x/PixelAigc
- 2026-11-21 PixelAigc https://x.com/PixelAigc/status/2123945075134943506 — source: x/PixelAigc
- 2026-11-20 PixelAigc https://x.com/PixelAigc/status/2123907398427648465 — source: x/PixelAigc
- 2026-11-20 PixelAigc https://x.com/PixelAigc/status/2123782229650522537 — source: x/PixelAigc
- 2026-11-20 PixelAigc https://x.com/PixelAigc/status/2123759674436821071 — source: x/PixelAigc
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122815292602458225 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122777542964789598 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122738284677706111 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122534441205788678 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122496692612190432 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122452904045080844 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121651120666021977 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121447277604610159 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121409528965287937 — source: x/Machinedelusion
- 2026-11-13 Machinedelusion https://x.com/Machinedelusion/status/2121365740393570812 — source: x/Machinedelusion
- 2026-11-13 Machinedelusion https://x.com/Machinedelusion/status/2121327991569420697 — source: x/Machinedelusion
- 2026-11-13 Machinedelusion https://x.com/Machinedelusion/status/2121288732963709323 — source: x/Machinedelusion
- 2026-11-13 Machinedelusion https://x.com/Machinedelusion/status/2121084889701441963 — source: x/Machinedelusion
- 2026-11-13 Machinedelusion https://x.com/Machinedelusion/status/2121047140965429624 — source: x/Machinedelusion
- 2026-11-12 Machinedelusion https://x.com/Machinedelusion/status/2121003352410689977 — source: x/Machinedelusion
- 2026-11-12 Machinedelusion https://x.com/Machinedelusion/status/2121000208729317719 — source: x/Machinedelusion
- 2026-11-12 Machinedelusion https://x.com/Machinedelusion/status/2120965603641188629 — source: x/Machinedelusion
- 2026-11-12 Machinedelusion https://x.com/Machinedelusion/status/2120926345039368484 — source: x/Machinedelusion
- 2026-11-12 Machinedelusion https://x.com/Machinedelusion/status/2120722501852426400 — source: x/Machinedelusion
- 2026-11-12 Machinedelusion https://x.com/Machinedelusion/status/2120684753146048724 — source: x/Machinedelusion
- 2026-11-05 MaxLiu09 https://x.com/MaxLiu09/status/2118161620732117158 — source: x/MaxLiu09
- 2026-11-05 MaxLiu09 https://x.com/MaxLiu09/status/2118161620732117158 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118051299476611332 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118051299476611332 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118044912235270253 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118044912235270253 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118042987905388839 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118042987905388839 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118028300316791293 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118028300316791293 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118027953057783955 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118027953057783955 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2117816894036279598 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2117816894036279598 — source: x/MaxLiu09
- 2026-11-03 MaxLiu09 https://x.com/MaxLiu09/status/2117638689643966678 — source: x/MaxLiu09
- 2026-11-03 MaxLiu09 https://x.com/MaxLiu09/status/2117638689643966678 — source: x/MaxLiu09
- 2026-11-03 MaxLiu09 https://x.com/MaxLiu09/status/2117635716864004195 — source: x/MaxLiu09
- 2026-11-03 MaxLiu09 https://x.com/MaxLiu09/status/2117635716864004195 — source: x/MaxLiu09
- 2026-11-03 MaxLiu09 https://x.com/MaxLiu09/status/2117576105435787720 — source: x/MaxLiu09
- 2026-11-03 MaxLiu09 https://x.com/MaxLiu09/status/2117576105435787720 — source: x/MaxLiu09
- 2026-11-02 ComfyUI https://x.com/ComfyUI/status/2117365364384248194 — source: x/ComfyUI
- 2026-11-02 ComfyUI https://x.com/ComfyUI/status/2117304159544471599 — source: x/ComfyUI
- 2026-11-02 ComfyUI https://x.com/ComfyUI/status/2117303312680968692 — source: x/ComfyUI
- 2026-11-01 MaxLiu09 https://x.com/MaxLiu09/status/2116943054326333924 — source: x/MaxLiu09
- 2026-11-01 MaxLiu09 https://x.com/MaxLiu09/status/2116943054326333924 — source: x/MaxLiu09
- 2026-11-01 MaxLiu09 https://x.com/MaxLiu09/status/2116928744195821932 — source: x/MaxLiu09
- 2026-11-01 MaxLiu09 https://x.com/MaxLiu09/status/2116928744195821932 — source: x/MaxLiu09
- 2026-11-01 MaxLiu09 https://x.com/MaxLiu09/status/2116793862568177718 — source: x/MaxLiu09
- 2026-11-01 MaxLiu09 https://x.com/MaxLiu09/status/2116793862568177718 — source: x/MaxLiu09
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116387291744882747 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116387279891788203 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116321841560330729 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116321837634527355 — source: x/ComfyUI
- 2026-10-29 MaxLiu09 https://x.com/MaxLiu09/status/2115761871764754502 — source: x/MaxLiu09
- 2026-10-29 MaxLiu09 https://x.com/MaxLiu09/status/2115757225587380448 — source: x/MaxLiu09
- 2026-10-27 ComfyUI https://x.com/ComfyUI/status/2115089842396909981 — source: x/ComfyUI
- 2026-10-27 ComfyUI https://x.com/ComfyUI/status/2115089830585704602 — source: x/ComfyUI
- 2026-10-26 ComfyUI https://x.com/ComfyUI/status/2114843042217926739 — source: x/ComfyUI
- 2026-10-26 ComfyUI https://x.com/ComfyUI/status/2114843030364795231 — source: x/ComfyUI
- 2026-10-23 ComfyUI https://x.com/ComfyUI/status/2113682389025308712 — source: x/ComfyUI
- 2026-10-23 ComfyUI https://x.com/ComfyUI/status/2113682376815779899 — source: x/ComfyUI
- 2026-10-23 ComfyUI https://x.com/ComfyUI/status/2113457933585616994 — source: x/ComfyUI
- 2026-10-22 ComfyUI https://x.com/ComfyUI/status/2113370989417619923 — source: x/ComfyUI
- 2026-10-22 ComfyUI https://x.com/ComfyUI/status/2113370990805926105 — source: x/ComfyUI
- 2026-10-22 ComfyUI https://x.com/ComfyUI/status/2113320325224312887 — source: x/ComfyUI
- 2026-10-21 ComfyUI https://x.com/ComfyUI/status/2113039743978176979 — source: x/ComfyUI
- 2026-10-19 SD_Tutorial https://x.com/SD_Tutorial/status/2112081146976833775 — source: x/SD_Tutorial
- 2026-10-09 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108636660036784314 — source: x/BennyDaBall_OG
- 2026-10-09 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108607868203381217 — source: x/BennyDaBall_OG
- 2026-10-09 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108603136109633575 — source: x/BennyDaBall_OG
- 2026-10-07 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2107891812505456689 — source: x/BennyDaBall_OG
- 2026-10-06 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2107587777131122993 — source: x/BennyDaBall_OG
- 2026-10-05 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2107186529219096666 — source: x/BennyDaBall_OG
- 2026-10-04 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106797017984872693 — source: x/BennyDaBall_OG
- 2026-10-04 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106783410421186761 — source: x/BennyDaBall_OG
- 2026-10-04 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106779362238300300 — source: x/BennyDaBall_OG
- 2026-10-04 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106773046707040639 — source: x/BennyDaBall_OG
- 2026-10-03 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106269474588602841 — source: x/BennyDaBall_OG
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095175498967949359 — source: x/GoogleDeepMind
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095175502298243094 — source: x/GoogleDeepMind
- 2026-09-01 MiniMax_AI https://x.com/MiniMax_AI/status/2094926136333787512 — source: x/MiniMax_AI
- 2026-09-01 MiniMax_AI https://x.com/MiniMax_AI/status/2094914905535377794 — source: x/MiniMax_AI
- 2026-09-01 GoogleDeepMind https://x.com/GoogleDeepMind/status/2094840182457422260 — source: x/GoogleDeepMind
- 2026-09-01 GoogleDeepMind https://x.com/GoogleDeepMind/status/2094840179676660097 — source: x/GoogleDeepMind
- 2026-08-30 MiniMax_AI https://x.com/MiniMax_AI/status/2093894477090111836 — source: x/MiniMax_AI
- 2026-08-29 MiniMax_AI https://x.com/MiniMax_AI/status/2093778769903534294 — source: x/MiniMax_AI
- 2026-08-28 GoogleDeepMind https://x.com/GoogleDeepMind/status/2093338200580256172 — source: x/GoogleDeepMind
- 2026-08-27 MiniMax_AI https://x.com/MiniMax_AI/status/2093103692010676461 — source: x/MiniMax_AI
- 2026-08-27 MiniMax_AI https://x.com/MiniMax_AI/status/2093092333378224185 — source: x/MiniMax_AI
- 2026-08-27 GoogleDeepMind https://x.com/GoogleDeepMind/status/2093019632475001225 — source: x/GoogleDeepMind
- 2026-08-27 GoogleDeepMind https://x.com/GoogleDeepMind/status/2093019627437662680 — source: x/GoogleDeepMind
- 2026-08-26 MiniMax_AI https://x.com/MiniMax_AI/status/2092722867624620068 — source: x/MiniMax_AI
- 2026-08-26 MiniMax_AI https://x.com/MiniMax_AI/status/2092722804693327873 — source: x/MiniMax_AI
- 2026-08-26 MiniMax_AI https://x.com/MiniMax_AI/status/2092440177658765563 — source: x/MiniMax_AI
- 2026-08-25 MiniMax_AI https://x.com/MiniMax_AI/status/2092399533989015780 — source: x/MiniMax_AI
- 2026-08-21 rainisto https://x.com/rainisto/status/2090814831032934438 — source: x/rainisto
- 2026-08-21 rainisto https://x.com/rainisto/status/2090806763616354394 — source: x/rainisto
- 2026-08-19 rainisto https://x.com/rainisto/status/2090014064151765207 — source: x/rainisto
- 2026-08-17 rainisto https://x.com/rainisto/status/2089246987031810503 — source: x/rainisto
- 2026-08-16 rainisto https://x.com/rainisto/status/2088990278220730623 — source: x/rainisto
- 2026-08-16 rainisto https://x.com/rainisto/status/2088919548200137103 — source: x/rainisto
- 2026-08-13 rainisto https://x.com/rainisto/status/2088007172185637177 — source: x/rainisto
- 2026-08-13 rainisto https://x.com/rainisto/status/2087813581559443769 — source: x/rainisto
- 2026-08-12 rainisto https://x.com/rainisto/status/2087518188888101356 — source: x/rainisto
- 2026-08-08 rainisto https://x.com/rainisto/status/2086091803581714514 — source: x/rainisto
- 2026-08-03 MiniMax_AI https://x.com/MiniMax_AI/status/2084387967981011326 — source: x/MiniMax_AI
- 2026-08-03 MiniMax_AI https://x.com/MiniMax_AI/status/2084186617116504464 — source: x/MiniMax_AI
- 2026-08-03 MiniMax_AI https://x.com/MiniMax_AI/status/2084115117281853549 — source: x/MiniMax_AI
- 2026-07-23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2080321519952056441 — source: x/GoogleDeepMind
- 2026-07-23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2080321516814647630 — source: x/GoogleDeepMind
- 2026-07-22 GoogleDeepMind https://x.com/GoogleDeepMind/status/2079925576077324552 — source: x/GoogleDeepMind
- 2026-07-21 GoogleDeepMind https://x.com/GoogleDeepMind/status/2079653801502380543 — source: x/GoogleDeepMind
- 2026-07-21 GoogleDeepMind https://x.com/GoogleDeepMind/status/2079653799602368604 — source: x/GoogleDeepMind
- 2026-07-21 GoogleDeepMind https://x.com/GoogleDeepMind/status/2079615466356580535 — source: x/GoogleDeepMind
- 2026-07-21 GoogleDeepMind https://x.com/GoogleDeepMind/status/2079615468294320365 — source: x/GoogleDeepMind
- 2026-07-21 GoogleDeepMind https://x.com/GoogleDeepMind/status/2079589701795627317 — source: x/GoogleDeepMind
- 2026-07-21 GoogleDeepMind https://x.com/GoogleDeepMind/status/2079589698490572961 — source: x/GoogleDeepMind
- 2026-07-16 GoogleDeepMind https://x.com/GoogleDeepMind/status/2077721122116640969 — source: x/GoogleDeepMind
- 2026-06-09 Nekodificador https://x.com/Nekodificador/status/2064436794725462497 — source: x/Nekodificador
- 2026-06-09 Nekodificador https://x.com/Nekodificador/status/2064396395964928084 — source: x/Nekodificador
- 2026-06-09 Nekodificador https://x.com/Nekodificador/status/2064396193568784730 — source: x/Nekodificador
- 2026-06-04 Nekodificador https://x.com/Nekodificador/status/2062519726736072958 — source: x/Nekodificador
- 2026-06-04 Nekodificador https://x.com/Nekodificador/status/2062489222422933799 — source: x/Nekodificador
- 2026-06-03 Nekodificador https://x.com/Nekodificador/status/2062244697733742840 — source: x/Nekodificador
- 2026-06-03 Nekodificador https://x.com/Nekodificador/status/2062185152382476492 — source: x/Nekodificador
- 2026-06-02 Nekodificador https://x.com/Nekodificador/status/2061836110062375065 — source: x/Nekodificador
- 2026-06-02 Nekodificador https://x.com/Nekodificador/status/2061824335233364165 — source: x/Nekodificador
- 2026-05-30 Nekodificador https://x.com/Nekodificador/status/2060767654885859585 — source: x/Nekodificador
- 2026-05-28 Nekodificador https://x.com/Nekodificador/status/2060001887403815011 — source: x/Nekodificador
- 2026-05-28 Nekodificador https://x.com/Nekodificador/status/2059957437029851641 — source: x/Nekodificador
- 2026-04-16 Nekodificador https://x.com/Nekodificador/status/2044786605169209429 — source: x/Nekodificador
- 2026-03-02 ReflctWillie https://x.com/ReflctWillie/status/2028534114949951731 — source: x/ReflctWillie
- 2026-02-28 ReflctWillie https://x.com/ReflctWillie/status/2027692156325101607 — source: x/ReflctWillie
- 2026-02-28 ReflctWillie https://x.com/ReflctWillie/status/2027692158627848375 — source: x/ReflctWillie
- 2026-02-26 ReflctWillie https://x.com/ReflctWillie/status/2027102833171173777 — source: x/ReflctWillie
- 2025-07-09 akatz_ai https://x.com/akatz_ai/status/1942822563199213961 — source: x/akatz_ai
- 2025-07-09 akatz_ai https://x.com/akatz_ai/status/1942822563199213961 — source: x/akatz_ai
- 2025-07-07 akatz_ai https://x.com/akatz_ai/status/1942336676745105831 — source: x/akatz_ai
- 2025-07-07 akatz_ai https://x.com/akatz_ai/status/1942336676745105831 — source: x/akatz_ai
- 2025-07-07 akatz_ai https://x.com/akatz_ai/status/1942336487972036964 — source: x/akatz_ai
- 2025-07-07 akatz_ai https://x.com/akatz_ai/status/1942336487972036964 — source: x/akatz_ai
- 2025-07-06 akatz_ai https://x.com/akatz_ai/status/1941729428788408630 — source: x/akatz_ai
- 2025-07-06 akatz_ai https://x.com/akatz_ai/status/1941729428788408630 — source: x/akatz_ai
- 2025-07-06 akatz_ai https://x.com/akatz_ai/status/1941727497131000253 — source: x/akatz_ai
- 2025-07-06 akatz_ai https://x.com/akatz_ai/status/1941727497131000253 — source: x/akatz_ai
- 2025-07-04 akatz_ai https://x.com/akatz_ai/status/1941004422534123848 — source: x/akatz_ai
- 2025-07-04 akatz_ai https://x.com/akatz_ai/status/1941004422534123848 — source: x/akatz_ai
- 2025-07-04 akatz_ai https://x.com/akatz_ai/status/1941003502475718741 — source: x/akatz_ai
- 2025-07-04 akatz_ai https://x.com/akatz_ai/status/1941003502475718741 — source: x/akatz_ai
- 2025-07-02 akatz_ai https://x.com/akatz_ai/status/1940485500156235784 — source: x/akatz_ai
- 2025-07-02 akatz_ai https://x.com/akatz_ai/status/1940485500156235784 — source: x/akatz_ai
- 2025-07-01 akatz_ai https://x.com/akatz_ai/status/1940106345891693039 — source: x/akatz_ai
- 2025-07-01 akatz_ai https://x.com/akatz_ai/status/1940106345891693039 — source: x/akatz_ai

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.
## 2026-12-05 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 191; hf trending: 14; hf downloads: 0; datasets: 5; civitai: 0; x: 381
# Weekly watch — 2026-12-05
Window: last 2 day(s) (2026-12-04 .. 2026-12-05)

## Reddit — 191 posts with 50+ upvotes

- **4519** award_free_popcorn_2 (2026-12-04) https://v.redd.it/drye29e2ud5i1
- **2089** award_despair_2 (2026-12-04) https://www.thehawk.in/news/states-and-uts/madhya-pradesh/mp-german-it-engineer-found-dead-in-bhopal
- **1940** t3_1y9pnfw (2026-12-04) https://www.xda-developers.com/nvidia-linux-driver-rewritten-in-rust-ai/
- **1107** t3_1ycdks7 (2026-12-04) https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- **769** t3_1yccxam (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1yccxam/ugh_the_wait_for_qwen_41_is_killing_me_where_is_it/
- **761** t3_1ybw5nw (2026-12-04) https://v.redd.it/23bgjbepzc5i1
- **584** t3_1y9l5he (2026-12-05) https://i.redd.it/4bbofqezmt4i1.png
- **579** t3_1yb4d32 (2026-12-05) https://i.redd.it/ikhb2rwoi65i1.png
- **575** t3_1y7uje9 (2026-12-05) https://www.youtube.com/watch?v=h77baf0FXPA
- **574** t3_1y8bk3b (2026-12-05) https://wccftech.com/this-pcie-5-0-expansion-card-turns-a-single-x16-slot-into-four-gpu-connections-opening-up-new-possibilities-for-local-ai-rigs/
- **536** t3_1y6yfrt (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1y6yfrt/54_faster_generation_by_removing_the_linux_os_and/
- **529** t3_1y9bkc6 (2026-12-05) https://www.reddit.com/r/Qwen_AI/comments/1y9arh6/qwen_4_35b_a3b/
- **527** t3_1y9bkc6 (2026-12-04) https://www.reddit.com/r/Qwen_AI/comments/1y9arh6/qwen_4_35b_a3b/
- **508** t3_1y8ifrq (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1y8ifrq/qwats_happening_qwhy_the_qwait/
- **508** t3_1y8ifrq (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1y8ifrq/qwats_happening_qwhy_the_qwait/
- **488** t3_1ycdxl0 (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1ycdxl0/qwen435ba3b_benchmarks_evaluations_ts_stats/
- **435** t3_1yaqe44 (2026-12-05) https://blog.tiltastech.com/projects/looped-deepseek-v41-recurrent-depth/
- **434** t3_1yaqe44 (2026-12-04) https://blog.tiltastech.com/projects/looped-deepseek-v41-recurrent-depth/
- **426** t3_1y9etev (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1y9etev/qwen44b_and_more_qwen427b_prs_found/
- **426** t3_1y9etev (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1y9etev/qwen44b_and_more_qwen427b_prs_found/
- **426** t3_1yc51d5 (2026-12-05) https://www.forbes.com/sites/maryroeloffs/2026/12/03/bill-gates-warns-of-anthropic-openai-and-elon-musks-unprecedented-power/
- **416** t3_1yck59h (2026-12-04) https://i.redd.it/4x67ycnsii5i1.png
- **415** t3_1y80yjf (2026-12-05) https://malspark.com/blog/malicious-gguf-models-hugging-face/
- **414** t3_1y80yjf (2026-12-04) https://malspark.com/blog/malicious-gguf-models-hugging-face/
- **402** t3_1y8939x (2026-12-04) https://maccus.fr/en/gguf-malware-ollama-copy/
- **400** t3_1y8939x (2026-12-05) https://maccus.fr/en/gguf-malware-ollama-copy/
- **393** t3_1yb5jds (2026-12-05) https://i.redd.it/2zlugm6cq65i1.jpeg
- **388** t3_1yb5jds (2026-12-04) https://i.redd.it/2zlugm6cq65i1.jpeg
- **380** t3_1y78oyr (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1y78oyr/lots_of_people_complaining_on_x_that_cloud_model/
- **379** t3_1y78oyr (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1y78oyr/lots_of_people_complaining_on_x_that_cloud_model/
- **367** t3_1y6tjly (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1y6tjly/inkling2miniunbound_v3_no_more_thinking_loops/
- **354** t3_1yburhw (2026-12-04) https://moon-ci-docs.huggingface.co/docs/transformers/pr_51678/en/model_doc/qwen4_moe
- **346** t3_1y86les (2026-12-04) https://v.redd.it/ns6fuj4wkh4i1
- **336** t3_1y97wv9 (2026-12-05) https://i.redd.it/duvqaa2z1r4i1.png
- **335** t3_1y97wv9 (2026-12-04) https://i.redd.it/duvqaa2z1r4i1.png
- **331** t3_1ybtiqu (2026-12-04) https://github.com/huggingface/transformers/pull/51678
- **328** t3_1y9o4x6 (2026-12-05) https://i.redd.it/droxo4vi9u4i1.png
- **327** t3_1y9o4x6 (2026-12-04) https://i.redd.it/droxo4vi9u4i1.png
- **326** t3_1ybtr6n (2026-12-04) https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- **315** t3_1yb91mm (2026-12-04) https://www.techspot.com/news/114780-ukrainian-engineers-they-built-drone-batteries-keep-about.html
- **300** t3_1yc6muk (2026-12-05) https://huggingface.co/UltimateIntent/TSUNDERE-12B
- **296** t3_1yacudg (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1yacudg/a_268_mb_looped_adapter_for_125b_qwen38flashnext/
- **296** t3_1yacudg (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1yacudg/a_268_mb_looped_adapter_for_125b_qwen38flashnext/
- **296** t3_1ycl970 (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1ycl970/ok_now_that_the_potato_owners_are_satisfied_when/
- **294** t3_1y73gcc (2026-12-04) https://devnull.land/amd-specific-llama-cpp
- **293** t3_1y8z4uo (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1y8z4uo/what_do_you_think_about_claims_that_open_weight/
- **293** t3_1ycs3ce (2026-12-05) https://github.com/Niko1221/Strata
- **292** t3_1y8z4uo (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1y8z4uo/what_do_you_think_about_claims_that_open_weight/
- **291** t3_1ybw9e6 (2026-12-04) https://v.redd.it/uy9t7hu10d5i1
- **290** t3_1yc17d5 (2026-12-05) https://www.reddit.com/r/artificial/comments/1yc17d5/googles_cellgemma_screened_15000_drugs_on_a/
- **286** t3_1yct6ej (2026-12-05) https://i.redd.it/k37bddzdpk5i1.png
- **281** t3_1yc1lhc (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1yc1lhc/llamacpp_has_a_qwen4_pr/
- **279** t3_1yc1lhc (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1yc1lhc/llamacpp_has_a_qwen4_pr/
- **275** t3_1yc6muk (2026-12-04) https://huggingface.co/UltimateIntent/TSUNDERE-12B
- **262** t3_1yaasvs (2026-12-05) https://www.reddit.com/gallery/1yaasvs
- **259** t3_1yaasvs (2026-12-04) https://www.reddit.com/gallery/1yaasvs
- **256** t3_1y901bw (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1y901bw/can_we_stop_with_these_overblown_tps_speeds/
- **253** t3_1y901bw (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1y901bw/can_we_stop_with_these_overblown_tps_speeds/
- **253** t3_1ycnux0 (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1ycnux0/qwen_4_35b_feels_like_magic/
- **252** t3_1ycgd1o (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1ycgd1o/qwen435ba3b_is_pretty_solid/
- **249** award_free_bravo (2026-12-04) https://v.redd.it/cy7buqi0m85i1
- **247** t3_1ya5m0z (2026-12-04) https://i.redd.it/lwebrl0wqy4i1.jpeg
- **247** t3_1ya5m0z (2026-12-05) https://i.redd.it/lwebrl0wqy4i1.jpeg
- **247** t3_1ycakc6 (2026-12-05) https://v.redd.it/cpc7e2cxwf5i1
- **246** t3_1y7shfd (2026-12-05) https://i.redd.it/qlfzr5md9e4i1.jpeg
- **245** t3_1y7shfd (2026-12-04) https://i.redd.it/qlfzr5md9e4i1.jpeg
- **241** t3_1ya1qrk (2026-12-04) https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries
- **241** t3_1ya1qrk (2026-12-05) https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries
- **226** t3_1y74eai (2026-12-04) https://v.redd.it/b2y5fc3f184i1
- **224** t3_1yau6pp (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1yau6pp/a_lost_internet_connection_revealed_how_dependent/
- **224** t3_1yau6pp (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1yau6pp/a_lost_internet_connection_revealed_how_dependent/
- **223** t3_1ycxji1 (2026-12-05) https://v.redd.it/3jwmumdckl5i1
- **215** t3_1yc01wy (2026-12-05) https://huggingface.co/google/medgemma-2-E4B-it
- **208** t3_1yc01wy (2026-12-04) https://huggingface.co/google/medgemma-2-E4B-it
- **208** t3_1ycg9kj (2026-12-05) https://i.redd.it/a2jsa7rqbh5i1.png
- **200** t3_1ycd825 (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1ycd825/qwen_4_35b_first_pelican/
- **200** t3_1ya4oik (2026-12-05) https://i.redd.it/nu8yt377ky4i1.jpeg
- **198** t3_1ya4oik (2026-12-04) https://i.redd.it/nu8yt377ky4i1.jpeg
- **192** t3_1y9sacx (2026-12-04) https://huggingface.co/baidu/Unlimited-SVG
- **192** t3_1y9sacx (2026-12-05) https://huggingface.co/baidu/Unlimited-SVG
- **191** t3_1y6re6q (2026-12-04) https://v.redd.it/wmi44m7l854i1
- **191** t3_1y9idtz (2026-12-04) https://v.redd.it/hi6m5bgg3t4i1
- **179** t3_1ycqab5 (2026-12-05) https://v.redd.it/t4oocphm4k5i1
- **177** t3_1y6zmuy (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1y6zmuy/i_accidently_ran_qwen_36_35b_a3b_and_realized_how/
- **176** t3_1ycrqrv (2026-12-05) https://v.redd.it/tyvodt6zek5i1
- **174** t3_1y94zr6 (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1y94zr6/is_there_any_reason_for_inkling_2_mini_if_i_can/
- **173** t3_1y94zr6 (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1y94zr6/is_there_any_reason_for_inkling_2_mini_if_i_can/
- **171** t3_1y7ubn1 (2026-12-04) https://v.redd.it/s7xam5kane4i1
- **170** t3_1y9a5lp (2026-12-04) https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- **170** t3_1y9a5lp (2026-12-05) https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- **169** t3_1y7pnq3 (2026-12-04) https://huggingface.co/TheDrummer/GLM-Steam-320B-A18B-v2-FP8
- **169** t3_1y7pnq3 (2026-12-05) https://huggingface.co/TheDrummer/GLM-Steam-320B-A18B-v2-FP8
- **166** t3_1y9dfa1 (2026-12-04) https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- **151** t3_1ycakc6 (2026-12-04) https://v.redd.it/cpc7e2cxwf5i1
- **144** t3_1yc3mcc (2026-12-05) https://www.dexerto.com/gta/dev-behind-unofficial-gta-6-pc-port-allegedly-arrested-over-600000-claude-ai-exploit-3433669/
- **140** t3_1ycr965 (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1ycr965/share_your_experience_with_qwen435b_without/
- **140** t3_1ycmf4d (2026-12-05) https://v.redd.it/cz8wt3937j5i1
- **138** t3_1yaeuel (2026-12-04) https://v.redd.it/acu69714h05i1
- **136** t3_1ybd9o6 (2026-12-04) https://v.redd.it/w1mn5qmo185i1
- **136** t3_1ybd9o6 (2026-12-05) https://v.redd.it/w1mn5qmo185i1
- **130** t3_1yby6ch (2026-12-04) https://v.redd.it/k3dk70ufad5i1
- **130** t3_1y9kicb (2026-12-04) https://i.redd.it/1fit3hynit4i1.png
- **130** t3_1y9kicb (2026-12-05) https://i.redd.it/1fit3hynit4i1.png
- **128** t3_1y85pj9 (2026-12-04) https://www.reddit.com/gallery/1y85pj9
- **128** t3_1y85pj9 (2026-12-05) https://www.reddit.com/gallery/1y85pj9
- **128** t3_1ya6x3r (2026-12-05) https://i.redd.it/fb1smdzjyy4i1.png
- **127** t3_1y76wjg (2026-12-04) /r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people/
- **127** t3_1y8md8q (2026-12-04) https://v.redd.it/90rljpefll4i1
- **126** t3_1ya6x3r (2026-12-04) https://i.redd.it/fb1smdzjyy4i1.png
- **126** t3_1y94vaf (2026-12-04) https://v.redd.it/80srgc2t8q4i1
- **124** t3_1ycg9kj (2026-12-04) https://i.redd.it/a2jsa7rqbh5i1.png
- **124** t3_1y6tyhk (2026-12-04) https://i.redd.it/oacoix0ov54i1.png
- **124** t3_1yc715d (2026-12-04) https://v.redd.it/ct17tft15f5i1
- **123** t3_1y7lygq (2026-12-04) https://v.redd.it/xwh02ir2tc4i1
- **121** t3_1yc44wc (2026-12-05) https://www.reddit.com/gallery/1yc44wc
- **118** t3_1y77f85 (2026-12-04) https://v.redd.it/20t11i1sp84i1
- **117** t3_1y7l3mt (2026-12-04) https://v.redd.it/5llnp7f3kc4i1
- **117** t3_1yaooyb (2026-12-04) https://www.reddit.com/r/StableDiffusion/comments/1yaooyb/minimax_h3_image_to_200_mp_and_beyond/
- **117** t3_1y7l3mt (2026-12-05) https://v.redd.it/5llnp7f3kc4i1
- **116** t3_1y9bmpk (2026-12-04) https://v.redd.it/nwel93t2vr4i1
- **116** t3_1yaooyb (2026-12-05) https://www.reddit.com/r/StableDiffusion/comments/1yaooyb/minimax_h3_image_to_200_mp_and_beyond/
- **116** t3_1yc96vt (2026-12-05) https://v.redd.it/elv92i1zlf5i1
- **115** t3_1ya19pz (2026-12-04) https://v.redd.it/yykxdy1oqx4i1
- **114** t3_1y6tba3 (2026-12-04) https://v.redd.it/moqdk7f0q54i1
- **114** t3_1ya3ck0 (2026-12-04) https://v.redd.it/p3qgllj09y4i1
- **112** t3_1ycudl2 (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1ycudl2/shit_qwen435ba3b_is_actually_good/
- **110** t3_1y9mher (2026-12-04) https://v.redd.it/t0vberf0xt4i1
- **109** t3_1y8flp1 (2026-12-05) https://v.redd.it/60rsmbw17k4i1
- **108** t3_1y78r5l (2026-12-04) https://v.redd.it/6w1opeha194i1
- **108** t3_1y8flp1 (2026-12-04) https://v.redd.it/60rsmbw17k4i1
- **108** t3_1y78r5l (2026-12-05) https://v.redd.it/6w1opeha194i1
- **107** t3_1yb1ymn (2026-12-05) https://i.redd.it/9v3ubs2k265i1.png
- **107** t3_1yb4qq8 (2026-12-05) https://www.reddit.com/gallery/1yb4qq8
- **106** t3_1yb1ymn (2026-12-04) https://i.redd.it/9v3ubs2k265i1.png
- **106** t3_1yb4qq8 (2026-12-04) https://www.reddit.com/gallery/1yb4qq8
- **106** t3_1ybldzv (2026-12-04) https://v.redd.it/hu7hrcqm1a5i1
- **101** t3_1ycgwoy (2026-12-04) https://github.com/jesdga95/basalt/pull/1263
- **101** t3_1yc44wc (2026-12-04) https://www.reddit.com/gallery/1yc44wc
- **98** t3_1ybkar6 (2026-12-04) https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md
- **97** t3_1yai92v (2026-12-05) https://v.redd.it/vq026i6z215i1
- **96** t3_1ycekd2 (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1ycekd2/qwen435ba3buncensored_abliterated_with_heretic/
- **96** t3_1yai92v (2026-12-04) https://v.redd.it/vq026i6z215i1
- **96** t3_1ya1e8j (2026-12-05) https://www.reddit.com/r/StableDiffusion/comments/1ya1e8j/best_way_to_make_uncensored_mmh3_prompts/
- **95** t3_1y6za83 (2026-12-04) https://www.youtube.com/watch?v=dQ3Xq78oNV0
- **95** t3_1ya1e8j (2026-12-04) https://www.reddit.com/r/StableDiffusion/comments/1ya1e8j/best_way_to_make_uncensored_mmh3_prompts/
- **92** t3_1ycr2yj (2026-12-05) https://huggingface.co/black-forest-labs/flung-8b
- **88** t3_1y7mxhf (2026-12-04) https://v.redd.it/nbr58ezx0d4i1
- **88** t3_1y7mxhf (2026-12-05) https://v.redd.it/nbr58ezx0d4i1
- **88** t3_1ybeotr (2026-12-05) https://v.redd.it/6m29vg69g85i1
- **88** t3_1ybjf6u (2026-12-05) https://v.redd.it/417nssxpj95i1
- **87** t3_1yc96vt (2026-12-04) https://v.redd.it/elv92i1zlf5i1
- **87** award_free_popcorn_2 (2026-12-05) https://v.redd.it/r0j74c70gf5i1
- **86** t3_1ybjf6u (2026-12-04) https://v.redd.it/417nssxpj95i1
- **86** t3_1y9fwvk (2026-12-05) https://i.redd.it/fosn6ocqms4i1.png
- **85** t3_1y9fwvk (2026-12-04) https://i.redd.it/fosn6ocqms4i1.png
- **85** t3_1y9t8p7 (2026-12-04) https://www.reddit.com/gallery/1y9t8p7
- **85** t3_1ybeotr (2026-12-04) https://v.redd.it/6m29vg69g85i1
- **85** t3_1y9t8p7 (2026-12-05) https://www.reddit.com/gallery/1y9t8p7
- **84** t3_1y9j9cm (2026-12-05) https://i.redd.it/gsb83hyz9t4i1.png
- **83** t3_1y86irn (2026-12-05) https://i.redd.it/ohc0ldegkh4i1.gif
- **82** t3_1ya8u5f (2026-12-05) https://www.reddit.com/r/StableDiffusion/comments/1ya8u5f/circlestones_labs_just_released_anima_turbo_v12/
- **80** t3_1yclaio (2026-12-05) https://v.redd.it/2usrvgd8wi5i1
- **77** t3_1y74rcf (2026-12-04) https://github.com/triXope/ComfyUI-triXope
- **75** t3_1ybtw7x (2026-12-04) https://v.redd.it/41wtg78whc5i1
- **75** t3_1y6qgh0 (2026-12-04) https://v.redd.it/cfxjgzkey44i1
- **75** t3_1y9gkuu (2026-12-04) https://v.redd.it/jco7scivrs4i1
- **74** t3_1ycd8it (2026-12-04) https://www.reddit.com/r/LocalLLaMA/comments/1ycd8it/stop_caring_about_aa_scores_and_use_individual/
- **73** t3_1yagq13 (2026-12-04) https://www.reddit.com/r/comfyui/comments/1yagq13/comfyui_v0470/
- **71** t3_1ybzbaf (2026-12-04) https://v.redd.it/qo3msvf8md5i1
- **69** t3_1y75ac0 (2026-12-04) https://v.redd.it/e65nrvx6984i1
- **68** t3_1y8fgwk (2026-12-04) https://v.redd.it/jb2ejy4i6k4i1
- **68** t3_1ybrt5s (2026-12-04) https://v.redd.it/cfapo7mzub5i1
- **67** t3_1ybw1q9 (2026-12-04) https://v.redd.it/cyi5ziqpyc5i1
- **67** t3_1yc2inx (2026-12-04) https://v.redd.it/e6xad4cy7e5i1
- **66** t3_1y712xg (2026-12-04) https://v.redd.it/d2ojnvt9a74i1
- **62** t3_1y81gmb (2026-12-04) https://v.redd.it/i1hfbnyr8g4i1
- **60** t3_1y81h3z (2026-12-04) https://v.redd.it/omqifng89g4i1
- **60** t3_1ybwuqu (2026-12-04) https://www.reddit.com/gallery/1ybwuqu
- **59** t3_1y7pxqq (2026-12-04) https://v.redd.it/iibd2vfppd4i1
- **59** t3_1yaatsp (2026-12-04) https://v.redd.it/jp523ftspz4i1
- **59** t3_1ycv015 (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1ycv015/hype_cycle_check_is_qwen4_good_enough_to_skip_the/
- **58** award_free_heartwarming (2026-12-04) https://v.redd.it/rg9rwzo7rl4i1
- **58** t3_1y9ac5u (2026-12-04) https://v.redd.it/gs43upzrlr4i1
- **57** t3_1yb7zpa (2026-12-04) https://i.redd.it/z0yoy436675i1.jpeg
- **56** t3_1yb0148 (2026-12-04) https://www.reddit.com/r/comfyui/comments/1yb0148/the_slop_coding_plague_how_vibecoded_custom_nodes/
- **55** t3_1ya8ysk (2026-12-04) https://i.redd.it/1ekm1asodz4i1.png
- **55** t3_1ya91y1 (2026-12-04) https://www.reddit.com/r/comfyui/comments/1ya91y1/new_decoding_without_a_decoder_dwd_implementation/
- **52** t3_1y6nxqe (2026-12-04) https://www.reddit.com/gallery/1y6nxqe
- **52** t3_1yaunnt (2026-12-04) https://www.reddit.com/gallery/1yaunnt
- **52** t3_1yc51us (2026-12-05) https://www.reddit.com/r/StableDiffusion/comments/1yc51us/comfyuis_longsession_performance_issues_and_a/
- **52** t3_1ycn2by (2026-12-05) https://www.reddit.com/gallery/1ycn2by

## HuggingFace trending models — 14

- Qwen/Qwen4-35B-A3B (likes 4260, downloads 33535) https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen/Qwen4-35B-A3B (likes 2992, downloads 12) https://huggingface.co/Qwen/Qwen4-35B-A3B
- unsloth/Qwen4-35B-A3B-GGUF (likes 1421, downloads 3578373) https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- unsloth/Qwen4-35B-A3B-GGUF (likes 871, downloads 0) https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Qwen/Qwen4-35B-A3B-FP8 (likes 433, downloads 18379) https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- openbmb/MiniCPM5-15B-A2.5B (likes 294, downloads 15) https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- orcarouter/Qwen4-35B-A3B-abliterated-GGUF (likes 277, downloads 81066) https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- google/medgemma-2-26B-A4B-it (likes 273, downloads 2280) https://huggingface.co/google/medgemma-2-26B-A4B-it
- AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (likes 238, downloads 63594) https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Qwen/Qwen4-35B-A3B-FP8 (likes 217, downloads 10) https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- caveman-so/caveling-2-mini (likes 205, downloads 1409) https://huggingface.co/caveman-so/caveling-2-mini
- harness-hub/Inkling-2-Mini-pi-adapted (likes 204, downloads 814) https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- google/medgemma-2-26B-A4B-it (likes 194, downloads 1) https://huggingface.co/google/medgemma-2-26B-A4B-it
- google/medgemma-2-E4B-it (likes 178, downloads 1886) https://huggingface.co/google/medgemma-2-E4B-it

## HuggingFace top-download models — 0


## HuggingFace trending datasets — 5

- Lego-X/UXInteract https://huggingface.co/datasets/Lego-X/UXInteract
- LiquidAI/audio-fc https://huggingface.co/datasets/LiquidAI/audio-fc
- nvidia/USDCraft-Daily-10K https://huggingface.co/datasets/nvidia/USDCraft-Daily-10K
- RPGForgeAI/librivox-character-voices https://huggingface.co/datasets/RPGForgeAI/librivox-character-voices
- nvidia/USDCraft-Daily-10K https://huggingface.co/datasets/nvidia/USDCraft-Daily-10K

## X accounts — 381

- Wed Sep 18 SD_Tutorial https://x.com/SD_Tutorial/status/1836313282845573281 — source: x/SD_Tutorial
- Wed Sep 15 Nekodificador https://x.com/Nekodificador/status/1438140991014326273 — source: x/Nekodificador
- Wed Oct 29 MiniMax_AI https://x.com/MiniMax_AI/status/1983522475217735915 — source: x/MiniMax_AI
- Wed Oct 02 akatz_ai https://x.com/akatz_ai/status/1841620459038679070 — source: x/akatz_ai
- Wed Oct 02 akatz_ai https://x.com/akatz_ai/status/1841335548385841339 — source: x/akatz_ai
- Wed Nov 25 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125694207197110560 — source: x/GoogleDeepMind
- Wed Nov 25 runwayml https://x.com/runwayml/status/2125690978115985783 — source: x/runwayml
- Wed Nov 25 runwayml https://x.com/runwayml/status/2125690965952475281 — source: x/runwayml
- Wed Nov 25 runwayml https://x.com/runwayml/status/2125623232254345407 — source: x/runwayml
- Wed Nov 18 runwayml https://x.com/runwayml/status/2123098732770263485 — source: x/runwayml
- Wed Nov 11 runwayml https://x.com/runwayml/status/2120533081182577116 — source: x/runwayml
- Wed May 17 huggingface https://x.com/huggingface/status/1658846950958018560 — source: x/huggingface
- Wed May 12 huggingface https://x.com/huggingface/status/1392503426978881536 — source: x/huggingface
- Wed May 10 huggingface https://x.com/huggingface/status/1656334778407297027 — source: x/huggingface
- Wed Mar 31 huggingface https://x.com/huggingface/status/1377273424641466370 — source: x/huggingface
- Wed Mar 29 huggingface https://x.com/huggingface/status/1641029818635493382 — source: x/huggingface
- Wed Mar 12 xieenze_jr https://x.com/xieenze_jr/status/1899955899533234288 — source: x/xieenze_jr
- Wed Mar 12 xieenze_jr https://x.com/xieenze_jr/status/1899953252327927911 — source: x/xieenze_jr
- Wed Jun 18 MiniMax_AI https://x.com/MiniMax_AI/status/1935333386308239740 — source: x/MiniMax_AI
- Wed Jun 18 MiniMax_AI https://x.com/MiniMax_AI/status/1935311012137402678 — source: x/MiniMax_AI
- Wed Jul 27 Nekodificador https://x.com/Nekodificador/status/1552325633933541383 — source: x/Nekodificador
- Wed Jul 24 SD_Tutorial https://x.com/SD_Tutorial/status/1816030835180724367 — source: x/SD_Tutorial
- Wed Jul 19 huggingface https://x.com/huggingface/status/1681758402995798016 — source: x/huggingface
- Wed Jul 02 MiniMax_AI https://x.com/MiniMax_AI/status/1940243199500677218 — source: x/MiniMax_AI
- Wed Jan 01 xieenze_jr https://x.com/xieenze_jr/status/1874579288391073936 — source: x/xieenze_jr
- Wed Feb 28 Nekodificador https://x.com/Nekodificador/status/1762793259510677987 — source: x/Nekodificador
- Wed Dec 18 xieenze_jr https://x.com/xieenze_jr/status/1869253320956887527 — source: x/xieenze_jr
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128248771276341728 — source: x/GoogleDeepMind
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128205983944216711 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128205983944216711 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128205972208533752 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128205972208533752 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128205960514826709 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128205960514826709 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128205948548423745 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128205948548423745 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128201911103058351 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128201911103058351 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128201786800668800 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128201786800668800 — source: x/ComfyUI
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128176062198661539 — source: x/GoogleDeepMind
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128176059686248660 — source: x/GoogleDeepMind
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128174702560756038 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128174702560756038 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128173554592329791 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128173554592329791 — source: x/ComfyUI
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128087112587370863 — source: x/GoogleDeepMind
- Wed Aug 20 MiniMax_AI https://x.com/MiniMax_AI/status/1958126936028557546 — source: x/MiniMax_AI
- Wed Apr 18 Nekodificador https://x.com/Nekodificador/status/986624052126208002 — source: x/Nekodificador
- Tue Sep 20 huggingface https://x.com/huggingface/status/1572160942611333121 — source: x/huggingface
- Tue Sep 03 SD_Tutorial https://x.com/SD_Tutorial/status/1831000043752665225 — source: x/SD_Tutorial
- Tue Nov 26 akatz_ai https://x.com/akatz_ai/status/1861336691891707953 — source: x/akatz_ai
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125371062880022536 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125328724380049900 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125311868168515603 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125286872134111495 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125286866496671873 — source: x/GoogleDeepMind
- Tue Nov 24 runwayml https://x.com/runwayml/status/2125246332642427088 — source: x/runwayml
- Tue Nov 24 runwayml https://x.com/runwayml/status/2125237413287190634 — source: x/runwayml
- Tue Nov 24 runwayml https://x.com/runwayml/status/2125232481448382496 — source: x/runwayml
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125205629128077598 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125201709852934598 — source: x/GoogleDeepMind
- Tue Nov 11 MiniMax_AI https://x.com/MiniMax_AI/status/1988214908664610985 — source: x/MiniMax_AI
- Tue Nov 05 Nekodificador https://x.com/Nekodificador/status/1191520710604275712 — source: x/Nekodificador
- Tue Jun 17 MiniMax_AI https://x.com/MiniMax_AI/status/1935026724468871550 — source: x/MiniMax_AI
- Tue Jul 02 Nekodificador https://x.com/Nekodificador/status/1146152367810850817 — source: x/Nekodificador
- Tue Jan 14 MiniMax_AI https://x.com/MiniMax_AI/status/1879226391352549451 — source: x/MiniMax_AI
- Tue Dec 26 SD_Tutorial https://x.com/SD_Tutorial/status/1739747772704936210 — source: x/SD_Tutorial
- Tue Dec 01 runwayml https://x.com/runwayml/status/2127909639291560125 — source: x/runwayml
- Tue Dec 01 runwayml https://x.com/runwayml/status/2127909636233888212 — source: x/runwayml
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127885360541970919 — source: x/ComfyUI
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127885360541970919 — source: x/ComfyUI
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127885152839983438 — source: x/ComfyUI
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127885152839983438 — source: x/ComfyUI
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127843562905874620 — source: x/ComfyUI
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127843564885573783 — source: x/ComfyUI
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127843562905874620 — source: x/ComfyUI
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127843564885573783 — source: x/ComfyUI
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127838921774248435 — source: x/ComfyUI
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127828352899887363 — source: x/ComfyUI
- Tue Dec 01 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127810443485851867 — source: x/GoogleDeepMind
- Tue Dec 01 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127810446451421617 — source: x/GoogleDeepMind
- Tue Dec 01 runwayml https://x.com/runwayml/status/2127798209011707936 — source: x/runwayml
- Tue Dec 01 runwayml https://x.com/runwayml/status/2127798197129281615 — source: x/runwayml
- Tue Aug 27 akatz_ai https://x.com/akatz_ai/status/1828253870285623415 — source: x/akatz_ai
- Tue Aug 11 huggingface https://x.com/huggingface/status/1293240692924452864 — source: x/huggingface
- Tue Aug 05 huggingface https://x.com/huggingface/status/1952783810220741033 — source: x/huggingface
- Thu Sep 28 huggingface https://x.com/huggingface/status/1707462309805977877 — source: x/huggingface
- Thu Sep 26 akatz_ai https://x.com/akatz_ai/status/1839229009235783701 — source: x/akatz_ai
- Thu Sep 18 MiniMax_AI https://x.com/MiniMax_AI/status/1968705426884841495 — source: x/MiniMax_AI
- Thu Nov 26 runwayml https://x.com/runwayml/status/2126044598921286103 — source: x/runwayml
- Thu Nov 26 runwayml https://x.com/runwayml/status/2126037285548527647 — source: x/runwayml
- Thu Nov 19 runwayml https://x.com/runwayml/status/2123504522140266636 — source: x/runwayml
- Thu Nov 19 runwayml https://x.com/runwayml/status/2123504510312300616 — source: x/runwayml
- Thu Nov 19 runwayml https://x.com/runwayml/status/2123504468822303117 — source: x/runwayml
- Thu Nov 19 runwayml https://x.com/runwayml/status/2123504421749526904 — source: x/runwayml
- Thu Nov 19 huggingface https://x.com/huggingface/status/1329247231669653506 — source: x/huggingface
- Thu Nov 14 Nekodificador https://x.com/Nekodificador/status/1857157470776619422 — source: x/Nekodificador
- Thu May 14 huggingface https://x.com/huggingface/status/1260942644286537728 — source: x/huggingface
- Thu May 12 huggingface https://x.com/huggingface/status/1524783489593360385 — source: x/huggingface
- Thu Mar 11 huggingface https://x.com/huggingface/status/1370031155261607936 — source: x/huggingface
- Thu Mar 07 SD_Tutorial https://x.com/SD_Tutorial/status/1765640773771366484 — source: x/SD_Tutorial
- Thu Jun 19 MiniMax_AI https://x.com/MiniMax_AI/status/1935613842090045780 — source: x/MiniMax_AI
- Thu Jun 19 MiniMax_AI https://x.com/MiniMax_AI/status/1935496799726543233 — source: x/MiniMax_AI
- Thu Feb 06 xieenze_jr https://x.com/xieenze_jr/status/1887352208284340377 — source: x/xieenze_jr
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128586776554127729 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128586776554127729 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128586764323590329 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128586764323590329 — source: x/ComfyUI
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128562411980423406 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128562410038399436 — source: x/GoogleDeepMind
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128561488277475553 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128561488277475553 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128554657907908628 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128554657907908628 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128554483949113595 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128554483949113595 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128549914040807892 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128549914040807892 — source: x/ComfyUI
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128537845342130452 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128536778009108496 — source: x/GoogleDeepMind
- Thu Dec 03 MiniMax_AI https://x.com/MiniMax_AI/status/2128508504067436763 — source: x/MiniMax_AI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128290177605071285 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128290177605071285 — source: x/ComfyUI
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128281145846399263 — source: x/GoogleDeepMind
- Thu Aug 07 MiniMax_AI https://x.com/MiniMax_AI/status/1953424332577026372 — source: x/MiniMax_AI
- Thu Apr 20 huggingface https://x.com/huggingface/status/1649102507837210641 — source: x/huggingface
- Thu Apr 18 SD_Tutorial https://x.com/SD_Tutorial/status/1780894618126778815 — source: x/SD_Tutorial
- Thu Apr 09 huggingface https://x.com/huggingface/status/1248269342896197635 — source: x/huggingface
- Thu Apr 04 SD_Tutorial https://x.com/SD_Tutorial/status/1775797055837069451 — source: x/SD_Tutorial
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1848126717082083438 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1848126701844177120 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847847985150873738 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847845208282583378 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847843216466301412 — source: x/akatz_ai
- Sun May 12 Nekodificador https://x.com/Nekodificador/status/1127538810919763968 — source: x/Nekodificador
- Sun May 05 SD_Tutorial https://x.com/SD_Tutorial/status/1787150769524748710 — source: x/SD_Tutorial
- Sun Mar 30 xieenze_jr https://x.com/xieenze_jr/status/1906171381362184405 — source: x/xieenze_jr
- Sun Mar 16 xieenze_jr https://x.com/xieenze_jr/status/1901297375311794280 — source: x/xieenze_jr
- Sun Jul 07 SD_Tutorial https://x.com/SD_Tutorial/status/1809860015274226094 — source: x/SD_Tutorial
- Sun Aug 23 Nekodificador https://x.com/Nekodificador/status/1297604561780211712 — source: x/Nekodificador
- Sun Apr 14 SD_Tutorial https://x.com/SD_Tutorial/status/1779577486197899339 — source: x/SD_Tutorial
- Sat Sep 08 Nekodificador https://x.com/Nekodificador/status/1038413958208802816 — source: x/Nekodificador
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847513457253613768 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847484806436667822 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847443630027325529 — source: x/akatz_ai
- Sat Oct 12 akatz_ai https://x.com/akatz_ai/status/1845249823588426041 — source: x/akatz_ai
- Sat May 04 SD_Tutorial https://x.com/SD_Tutorial/status/1786656890060935311 — source: x/SD_Tutorial
- Sat Mar 02 SD_Tutorial https://x.com/SD_Tutorial/status/1763955260890980663 — source: x/SD_Tutorial
- Sat Jun 29 SD_Tutorial https://x.com/SD_Tutorial/status/1806980345855984059 — source: x/SD_Tutorial
- Sat Jun 15 SD_Tutorial https://x.com/SD_Tutorial/status/1801978512481411327 — source: x/SD_Tutorial
- Sat Jul 21 Nekodificador https://x.com/Nekodificador/status/1020676141529657345 — source: x/Nekodificador
- Sat Jul 12 huggingface https://x.com/huggingface/status/1944155602583691492 — source: x/huggingface
- Sat Jan 27 SD_Tutorial https://x.com/SD_Tutorial/status/1751306222618497178 — source: x/SD_Tutorial
- Sat Jan 27 SD_Tutorial https://x.com/SD_Tutorial/status/1751175255262171204 — source: x/SD_Tutorial
- Sat Jan 13 SD_Tutorial https://x.com/SD_Tutorial/status/1746085013299319016 — source: x/SD_Tutorial
- Sat Feb 15 MiniMax_AI https://x.com/MiniMax_AI/status/1890732794021851532 — source: x/MiniMax_AI
- Sat Feb 01 xieenze_jr https://x.com/xieenze_jr/status/1885510968664351094 — source: x/xieenze_jr
- Sat Feb 01 xieenze_jr https://x.com/xieenze_jr/status/1885510823767875799 — source: x/xieenze_jr
- Sat Aug 17 akatz_ai https://x.com/akatz_ai/status/1824899125525323893 — source: x/akatz_ai
- Sat Aug 03 SD_Tutorial https://x.com/SD_Tutorial/status/1819614008036806992 — source: x/SD_Tutorial
- Mon Sep 29 MiniMax_AI https://x.com/MiniMax_AI/status/1972627551253409808 — source: x/MiniMax_AI
- Mon Sep 16 SD_Tutorial https://x.com/SD_Tutorial/status/1835719701172756592 — source: x/SD_Tutorial
- Mon Sep 09 Nekodificador https://x.com/Nekodificador/status/1171092200618414080 — source: x/Nekodificador
- Mon Oct 21 xieenze_jr https://x.com/xieenze_jr/status/1848473336747110703 — source: x/xieenze_jr
- Mon Oct 17 Nekodificador https://x.com/Nekodificador/status/788049671772143621 — source: x/Nekodificador
- Mon Nov 30 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127447570523820439 — source: x/GoogleDeepMind
- Mon Nov 30 runwayml https://x.com/runwayml/status/2127446067298152802 — source: x/runwayml
- Mon Nov 23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2124959312606818597 — source: x/GoogleDeepMind
- Mon Nov 23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2124911075875258776 — source: x/GoogleDeepMind
- Mon Nov 23 runwayml https://x.com/runwayml/status/2124894381249585505 — source: x/runwayml
- Mon Nov 23 runwayml https://x.com/runwayml/status/2124872610655994348 — source: x/runwayml
- Mon Nov 23 runwayml https://x.com/runwayml/status/2124857197129560355 — source: x/runwayml
- Mon Nov 03 MiniMax_AI https://x.com/MiniMax_AI/status/1985375617622454566 — source: x/MiniMax_AI
- Mon May 20 Nekodificador https://x.com/Nekodificador/status/1130433185848995840 — source: x/Nekodificador
- Mon May 15 huggingface https://x.com/huggingface/status/1658054038879870977 — source: x/huggingface
- Mon May 09 huggingface https://x.com/huggingface/status/1523660456061116416 — source: x/huggingface
- Mon May 05 MiniMax_AI https://x.com/MiniMax_AI/status/1919400045482332300 — source: x/MiniMax_AI
- Mon May 02 Nekodificador https://x.com/Nekodificador/status/1521118421471084545 — source: x/Nekodificador
- Mon May 02 Nekodificador https://x.com/Nekodificador/status/1521109383685550080 — source: x/Nekodificador
- Mon May 02 Nekodificador https://x.com/Nekodificador/status/1521091715377029120 — source: x/Nekodificador
- Mon Mar 31 MiniMax_AI https://x.com/MiniMax_AI/status/1906720764885180775 — source: x/MiniMax_AI
- Mon Mar 17 xieenze_jr https://x.com/xieenze_jr/status/1901547142394909001 — source: x/xieenze_jr
- Mon Mar 11 SD_Tutorial https://x.com/SD_Tutorial/status/1767117952074080402 — source: x/SD_Tutorial
- Mon Mar 03 MiniMax_AI https://x.com/MiniMax_AI/status/1896475931809817015 — source: x/MiniMax_AI
- Mon Jun 19 Nekodificador https://x.com/Nekodificador/status/1670895914318278663 — source: x/Nekodificador
- Mon Jun 16 MiniMax_AI https://x.com/MiniMax_AI/status/1934637031193514237 — source: x/MiniMax_AI
- Mon Jun 14 huggingface https://x.com/huggingface/status/1404467270332583936 — source: x/huggingface
- Mon Jul 15 SD_Tutorial https://x.com/SD_Tutorial/status/1812873026675048662 — source: x/SD_Tutorial
- Mon Jul 08 SD_Tutorial https://x.com/SD_Tutorial/status/1810402970246484066 — source: x/SD_Tutorial
- Mon Jul 04 Nekodificador https://x.com/Nekodificador/status/749983501949165569 — source: x/Nekodificador
- Mon Jan 11 Nekodificador https://x.com/Nekodificador/status/1348726329982775297 — source: x/Nekodificador
- Mon Feb 10 xieenze_jr https://x.com/xieenze_jr/status/1889018111724278097 — source: x/xieenze_jr
- Mon Feb 08 huggingface https://x.com/huggingface/status/1358842776000098304 — source: x/huggingface
- Mon Aug 28 huggingface https://x.com/huggingface/status/1696090134309974362 — source: x/huggingface
- Mon Aug 15 Nekodificador https://x.com/Nekodificador/status/765197654250905600 — source: x/Nekodificador
- Mon Aug 11 MiniMax_AI https://x.com/MiniMax_AI/status/1954910959111491745 — source: x/MiniMax_AI
- Fri Sep 12 MiniMax_AI https://x.com/MiniMax_AI/status/1966528762130137362 — source: x/MiniMax_AI
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847423650649031120 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847374689339142509 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847374687384527209 — source: x/akatz_ai
- Fri Nov 20 runwayml https://x.com/runwayml/status/2123875791566168423 — source: x/runwayml
- Fri Nov 20 runwayml https://x.com/runwayml/status/2123813588666134696 — source: x/runwayml
- Fri Nov 07 MiniMax_AI https://x.com/MiniMax_AI/status/1986815058249408541 — source: x/MiniMax_AI
- Fri May 22 huggingface https://x.com/huggingface/status/1263850138595987457 — source: x/huggingface
- Fri May 10 SD_Tutorial https://x.com/SD_Tutorial/status/1789008373750321400 — source: x/SD_Tutorial
- Fri May 01 Nekodificador https://x.com/Nekodificador/status/1256213241191153667 — source: x/Nekodificador
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900366024488399228 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900365626696519992 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900365018102984855 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900363966276395273 — source: x/xieenze_jr
- Fri Mar 08 xieenze_jr https://x.com/xieenze_jr/status/1765927709866172667 — source: x/xieenze_jr
- Fri Jun 27 MiniMax_AI https://x.com/MiniMax_AI/status/1938677041584578857 — source: x/MiniMax_AI
- Fri Jul 29 Nekodificador https://x.com/Nekodificador/status/1552973438322622464 — source: x/Nekodificador
- Fri Jul 04 MiniMax_AI https://x.com/MiniMax_AI/status/1941135664831222199 — source: x/MiniMax_AI
- Fri Feb 14 huggingface https://x.com/huggingface/status/1228419396932177922 — source: x/huggingface
- Fri Feb 07 xieenze_jr https://x.com/xieenze_jr/status/1887757682771193870 — source: x/xieenze_jr
- Fri Feb 07 xieenze_jr https://x.com/xieenze_jr/status/1887748907234398575 — source: x/xieenze_jr
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128988827197051091 — source: x/ComfyUI
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128988746121183546 — source: x/ComfyUI
- Fri Dec 04 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128949248779833491 — source: x/GoogleDeepMind
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128655562565189729 — source: x/ComfyUI
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128655562565189729 — source: x/ComfyUI
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128655550829502969 — source: x/ComfyUI
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128655550829502969 — source: x/ComfyUI
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128655539127411159 — source: x/ComfyUI
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128655539127411159 — source: x/ComfyUI
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128655527135842719 — source: x/ComfyUI
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128655527135842719 — source: x/ComfyUI
- Fri Apr 12 SD_Tutorial https://x.com/SD_Tutorial/status/1778691095410696585 — source: x/SD_Tutorial
- Fri Apr 05 SD_Tutorial https://x.com/SD_Tutorial/status/1776349038348238968 — source: x/SD_Tutorial
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124719865294713341 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124707656212582887 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124707656212582887 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124538584418173384 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124538587459031250 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124538584418173384 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124538587459031250 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124521174302708097 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124520344778313850 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124520344778313850 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124520340437278998 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124520340437278998 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124485771872903315 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124485771872903315 — source: x/PixelAigc
- 2026-11-22 rainisto https://x.com/rainisto/status/2124472966478196915 — source: x/rainisto
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124469737979879506 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124469737979879506 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124389414113775817 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124322018061590759 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124315685614657567 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124299868219011200 — source: x/PixelAigc
- 2026-11-21 PixelAigc https://x.com/PixelAigc/status/2124186625999778200 — source: x/PixelAigc
- 2026-11-21 rainisto https://x.com/rainisto/status/2124155311103648178 — source: x/rainisto
- 2026-11-20 rainisto https://x.com/rainisto/status/2123840271574036890 — source: x/rainisto
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122815292602458225 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122777542964789598 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122738284677706111 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122534441205788678 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122496692612190432 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122452904045080844 — source: x/Machinedelusion
- 2026-11-16 rainisto https://x.com/rainisto/status/2122445053918687311 — source: x/rainisto
- 2026-11-16 rainisto https://x.com/rainisto/status/2122445049153593409 — source: x/rainisto
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122126922557821422 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2122090516196012531 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2122052767216775640 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2122013508795855100 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2122013508795855100 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2121809665453351410 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2121809665453351410 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2121771916839018663 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2121771916839018663 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121728128167084090 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121728128167084090 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121690379342725551 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121690379342725551 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121651120666021977 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121651120666021977 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121447277604610159 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121447277604610159 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121409528965287937 — source: x/Machinedelusion
- 2026-11-13 Machinedelusion https://x.com/Machinedelusion/status/2121365740393570812 — source: x/Machinedelusion
- 2026-11-05 MaxLiu09 https://x.com/MaxLiu09/status/2118161620732117158 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118051299476611332 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118044912235270253 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118042987905388839 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118042987905388839 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118028300316791293 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118027953057783955 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2117816894036279598 — source: x/MaxLiu09
- 2026-11-03 MaxLiu09 https://x.com/MaxLiu09/status/2117638689643966678 — source: x/MaxLiu09
- 2026-11-03 MaxLiu09 https://x.com/MaxLiu09/status/2117635716864004195 — source: x/MaxLiu09
- 2026-11-03 MaxLiu09 https://x.com/MaxLiu09/status/2117576105435787720 — source: x/MaxLiu09
- 2026-11-02 ComfyUI https://x.com/ComfyUI/status/2117365364384248194 — source: x/ComfyUI
- 2026-11-02 ComfyUI https://x.com/ComfyUI/status/2117304159544471599 — source: x/ComfyUI
- 2026-11-02 ComfyUI https://x.com/ComfyUI/status/2117303312680968692 — source: x/ComfyUI
- 2026-11-01 MaxLiu09 https://x.com/MaxLiu09/status/2116943054326333924 — source: x/MaxLiu09
- 2026-11-01 MaxLiu09 https://x.com/MaxLiu09/status/2116928744195821932 — source: x/MaxLiu09
- 2026-11-01 MaxLiu09 https://x.com/MaxLiu09/status/2116793862568177718 — source: x/MaxLiu09
- 2026-11-01 MaxLiu09 https://x.com/MaxLiu09/status/2116789190117732378 — source: x/MaxLiu09
- 2026-11-01 MaxLiu09 https://x.com/MaxLiu09/status/2116789190117732378 — source: x/MaxLiu09
- 2026-10-31 MaxLiu09 https://x.com/MaxLiu09/status/2116538614108897475 — source: x/MaxLiu09
- 2026-10-31 MaxLiu09 https://x.com/MaxLiu09/status/2116538614108897475 — source: x/MaxLiu09
- 2026-10-31 MaxLiu09 https://x.com/MaxLiu09/status/2116538050415386988 — source: x/MaxLiu09
- 2026-10-31 MaxLiu09 https://x.com/MaxLiu09/status/2116538050415386988 — source: x/MaxLiu09
- 2026-10-31 MaxLiu09 https://x.com/MaxLiu09/status/2116416339426648267 — source: x/MaxLiu09
- 2026-10-31 MaxLiu09 https://x.com/MaxLiu09/status/2116416339426648267 — source: x/MaxLiu09
- 2026-10-31 MaxLiu09 https://x.com/MaxLiu09/status/2116406726341906788 — source: x/MaxLiu09
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116387291744882747 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116387279891788203 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116321841560330729 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116321837634527355 — source: x/ComfyUI
- 2026-10-29 MaxLiu09 https://x.com/MaxLiu09/status/2115856628037947606 — source: x/MaxLiu09
- 2026-10-29 MaxLiu09 https://x.com/MaxLiu09/status/2115821359087657353 — source: x/MaxLiu09
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113197334490444283 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113193929344717060 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113191677578154188 — source: x/SD_Tutorial
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095175498967949359 — source: x/GoogleDeepMind
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095175502298243094 — source: x/GoogleDeepMind
- 2026-09-01 MiniMax_AI https://x.com/MiniMax_AI/status/2094926136333787512 — source: x/MiniMax_AI
- 2026-09-01 MiniMax_AI https://x.com/MiniMax_AI/status/2094914905535377794 — source: x/MiniMax_AI
- 2026-09-01 GoogleDeepMind https://x.com/GoogleDeepMind/status/2094840182457422260 — source: x/GoogleDeepMind
- 2026-09-01 GoogleDeepMind https://x.com/GoogleDeepMind/status/2094840179676660097 — source: x/GoogleDeepMind
- 2026-08-30 MiniMax_AI https://x.com/MiniMax_AI/status/2093894477090111836 — source: x/MiniMax_AI
- 2026-08-29 MiniMax_AI https://x.com/MiniMax_AI/status/2093778769903534294 — source: x/MiniMax_AI
- 2026-08-28 GoogleDeepMind https://x.com/GoogleDeepMind/status/2093338200580256172 — source: x/GoogleDeepMind
- 2026-08-27 MiniMax_AI https://x.com/MiniMax_AI/status/2093103692010676461 — source: x/MiniMax_AI
- 2026-08-27 MiniMax_AI https://x.com/MiniMax_AI/status/2093092333378224185 — source: x/MiniMax_AI
- 2026-08-27 GoogleDeepMind https://x.com/GoogleDeepMind/status/2093019632475001225 — source: x/GoogleDeepMind
- 2026-08-27 GoogleDeepMind https://x.com/GoogleDeepMind/status/2093019627437662680 — source: x/GoogleDeepMind
- 2026-08-26 MiniMax_AI https://x.com/MiniMax_AI/status/2092722867624620068 — source: x/MiniMax_AI
- 2026-08-26 MiniMax_AI https://x.com/MiniMax_AI/status/2092722804693327873 — source: x/MiniMax_AI
- 2026-08-26 MiniMax_AI https://x.com/MiniMax_AI/status/2092440177658765563 — source: x/MiniMax_AI
- 2026-08-25 MiniMax_AI https://x.com/MiniMax_AI/status/2092399533989015780 — source: x/MiniMax_AI
- 2026-06-09 Nekodificador https://x.com/Nekodificador/status/2064436794725462497 — source: x/Nekodificador
- 2026-06-09 Nekodificador https://x.com/Nekodificador/status/2064396395964928084 — source: x/Nekodificador
- 2026-06-09 Nekodificador https://x.com/Nekodificador/status/2064396193568784730 — source: x/Nekodificador
- 2026-06-04 Nekodificador https://x.com/Nekodificador/status/2062519726736072958 — source: x/Nekodificador
- 2026-06-04 Nekodificador https://x.com/Nekodificador/status/2062489222422933799 — source: x/Nekodificador
- 2026-06-03 Nekodificador https://x.com/Nekodificador/status/2062244697733742840 — source: x/Nekodificador
- 2026-06-03 Nekodificador https://x.com/Nekodificador/status/2062185152382476492 — source: x/Nekodificador
- 2026-06-02 Nekodificador https://x.com/Nekodificador/status/2061836110062375065 — source: x/Nekodificador
- 2026-06-02 Nekodificador https://x.com/Nekodificador/status/2061824335233364165 — source: x/Nekodificador
- 2026-05-30 Nekodificador https://x.com/Nekodificador/status/2060767654885859585 — source: x/Nekodificador
- 2026-05-28 Nekodificador https://x.com/Nekodificador/status/2060001887403815011 — source: x/Nekodificador
- 2026-05-28 Nekodificador https://x.com/Nekodificador/status/2059957437029851641 — source: x/Nekodificador
- 2026-04-16 Nekodificador https://x.com/Nekodificador/status/2044843366588862754 — source: x/Nekodificador
- 2026-03-02 ReflctWillie https://x.com/ReflctWillie/status/2028534114949951731 — source: x/ReflctWillie
- 2026-02-28 ReflctWillie https://x.com/ReflctWillie/status/2027692156325101607 — source: x/ReflctWillie
- 2026-02-28 ReflctWillie https://x.com/ReflctWillie/status/2027692158627848375 — source: x/ReflctWillie
- 2026-02-26 ReflctWillie https://x.com/ReflctWillie/status/2027102833171173777 — source: x/ReflctWillie
- 2025-07-18 akatz_ai https://x.com/akatz_ai/status/1946073937475146088 — source: x/akatz_ai
- 2025-07-11 akatz_ai https://x.com/akatz_ai/status/1943568908398792761 — source: x/akatz_ai
- 2025-07-09 akatz_ai https://x.com/akatz_ai/status/1942822563199213961 — source: x/akatz_ai
- 2025-07-09 akatz_ai https://x.com/akatz_ai/status/1942822563199213961 — source: x/akatz_ai
- 2025-07-07 akatz_ai https://x.com/akatz_ai/status/1942336676745105831 — source: x/akatz_ai
- 2025-07-07 akatz_ai https://x.com/akatz_ai/status/1942336676745105831 — source: x/akatz_ai
- 2025-07-07 akatz_ai https://x.com/akatz_ai/status/1942336487972036964 — source: x/akatz_ai
- 2025-07-07 akatz_ai https://x.com/akatz_ai/status/1942336487972036964 — source: x/akatz_ai
- 2025-07-06 akatz_ai https://x.com/akatz_ai/status/1941729428788408630 — source: x/akatz_ai
- 2025-07-06 akatz_ai https://x.com/akatz_ai/status/1941729428788408630 — source: x/akatz_ai
- 2025-07-06 akatz_ai https://x.com/akatz_ai/status/1941727497131000253 — source: x/akatz_ai
- 2025-07-06 akatz_ai https://x.com/akatz_ai/status/1941727497131000253 — source: x/akatz_ai
- 2025-07-04 akatz_ai https://x.com/akatz_ai/status/1941004422534123848 — source: x/akatz_ai
- 2025-07-04 akatz_ai https://x.com/akatz_ai/status/1941004422534123848 — source: x/akatz_ai
- 2025-07-04 akatz_ai https://x.com/akatz_ai/status/1941003502475718741 — source: x/akatz_ai
- 2025-07-04 akatz_ai https://x.com/akatz_ai/status/1941003502475718741 — source: x/akatz_ai
- 2025-07-02 akatz_ai https://x.com/akatz_ai/status/1940485500156235784 — source: x/akatz_ai
- 2025-07-02 akatz_ai https://x.com/akatz_ai/status/1940485500156235784 — source: x/akatz_ai
- 2025-07-01 akatz_ai https://x.com/akatz_ai/status/1940106345891693039 — source: x/akatz_ai
- 2025-07-01 akatz_ai https://x.com/akatz_ai/status/1940106345891693039 — source: x/akatz_ai
- 2024-04-12 huggingface https://x.com/huggingface/status/1778847929295679713 — source: x/huggingface
- 2024-03-24 huggingface https://x.com/huggingface/status/1772012375123612148 — source: x/huggingface
- 2024-03-18 huggingface https://x.com/huggingface/status/1769755868436783123 — source: x/huggingface
- 2024-03-13 huggingface https://x.com/huggingface/status/1767871145800237198 — source: x/huggingface
- 2024-03-10 huggingface https://x.com/huggingface/status/1766839995162083593 — source: x/huggingface
- 2024-03-03 huggingface https://x.com/huggingface/status/1764389608119230835 — source: x/huggingface
- 2024-02-29 huggingface https://x.com/huggingface/status/1763027833855582457 — source: x/huggingface
- 2024-02-28 huggingface https://x.com/huggingface/status/1762954032312639702 — source: x/huggingface
- 2024-02-15 huggingface https://x.com/huggingface/status/1758138942052839451 — source: x/huggingface
- 2024-02-13 huggingface https://x.com/huggingface/status/1757392651798671378 — source: x/huggingface

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

## 2026-12-06 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 114; hf trending: 13; hf downloads: 0; datasets: 4; civitai: 0; x: 274
# Weekly watch — 2026-12-06
Window: last 2 day(s) (2026-12-05 .. 2026-12-06)

## Reddit — 114 posts with 50+ upvotes

- **2112** award_despair_2 (2026-12-06) https://www.thehawk.in/news/states-and-uts/madhya-pradesh/mp-german-it-engineer-found-dead-in-bhopal
- **2003** t3_1y9pnfw (2026-12-06) https://www.xda-developers.com/nvidia-linux-driver-rewritten-in-rust-ai/
- **1209** t3_1ycp24u (2026-12-05) https://v.redd.it/o5m0mf3duj5i1
- **584** t3_1y9l5he (2026-12-05) https://i.redd.it/4bbofqezmt4i1.png
- **579** t3_1yb4d32 (2026-12-05) https://i.redd.it/ikhb2rwoi65i1.png
- **575** t3_1y7uje9 (2026-12-05) https://www.youtube.com/watch?v=h77baf0FXPA
- **574** t3_1y8bk3b (2026-12-05) https://wccftech.com/this-pcie-5-0-expansion-card-turns-a-single-x16-slot-into-four-gpu-connections-opening-up-new-possibilities-for-local-ai-rigs/
- **529** t3_1y9bkc6 (2026-12-05) https://www.reddit.com/r/Qwen_AI/comments/1y9arh6/qwen_4_35b_a3b/
- **508** t3_1y8ifrq (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1y8ifrq/qwats_happening_qwhy_the_qwait/
- **435** t3_1yaqe44 (2026-12-05) https://blog.tiltastech.com/projects/looped-deepseek-v41-recurrent-depth/
- **426** t3_1y9etev (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1y9etev/qwen44b_and_more_qwen427b_prs_found/
- **426** t3_1yc51d5 (2026-12-05) https://www.forbes.com/sites/maryroeloffs/2026/12/03/bill-gates-warns-of-anthropic-openai-and-elon-musks-unprecedented-power/
- **415** t3_1y80yjf (2026-12-05) https://malspark.com/blog/malicious-gguf-models-hugging-face/
- **400** t3_1y8939x (2026-12-05) https://maccus.fr/en/gguf-malware-ollama-copy/
- **393** t3_1yb5jds (2026-12-05) https://i.redd.it/2zlugm6cq65i1.jpeg
- **380** t3_1y78oyr (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1y78oyr/lots_of_people_complaining_on_x_that_cloud_model/
- **359** t3_1ycnskj (2026-12-06) https://inews.co.uk/news/world/huangs-breathtaking-takedown-has-united-america-in-its-disgust-except-for-one-person-4948574
- **356** t3_1y86les (2026-12-06) https://v.redd.it/ns6fuj4wkh4i1
- **336** t3_1y97wv9 (2026-12-05) https://i.redd.it/duvqaa2z1r4i1.png
- **328** t3_1y9o4x6 (2026-12-05) https://i.redd.it/droxo4vi9u4i1.png
- **316** t3_1ycnskj (2026-12-05) https://inews.co.uk/news/world/huangs-breathtaking-takedown-has-united-america-in-its-disgust-except-for-one-person-4948574
- **312** t3_1ycpsqz (2026-12-05) https://v.redd.it/oz2fc8ka0k5i1
- **300** t3_1yc6muk (2026-12-05) https://huggingface.co/UltimateIntent/TSUNDERE-12B
- **296** t3_1yacudg (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1yacudg/a_268_mb_looped_adapter_for_125b_qwen38flashnext/
- **296** t3_1ycl970 (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1ycl970/ok_now_that_the_potato_owners_are_satisfied_when/
- **293** t3_1y8z4uo (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1y8z4uo/what_do_you_think_about_claims_that_open_weight/
- **293** t3_1ycs3ce (2026-12-05) https://github.com/Niko1221/Strata
- **290** t3_1yc17d5 (2026-12-05) https://www.reddit.com/r/artificial/comments/1yc17d5/googles_cellgemma_screened_15000_drugs_on_a/
- **286** t3_1yct6ej (2026-12-05) https://i.redd.it/k37bddzdpk5i1.png
- **284** t3_1ybc081 (2026-12-05) https://v.redd.it/7qkk0plqx75i1
- **281** t3_1yc1lhc (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1yc1lhc/llamacpp_has_a_qwen4_pr/
- **262** t3_1yaasvs (2026-12-05) https://www.reddit.com/gallery/1yaasvs
- **256** t3_1y901bw (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1y901bw/can_we_stop_with_these_overblown_tps_speeds/
- **253** t3_1ycnux0 (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1ycnux0/qwen_4_35b_feels_like_magic/
- **247** t3_1ya5m0z (2026-12-05) https://i.redd.it/lwebrl0wqy4i1.jpeg
- **247** t3_1ycakc6 (2026-12-05) https://v.redd.it/cpc7e2cxwf5i1
- **246** t3_1y7shfd (2026-12-05) https://i.redd.it/qlfzr5md9e4i1.jpeg
- **241** t3_1ya1qrk (2026-12-05) https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries
- **232** t3_1ycylh7 (2026-12-05) https://i.redd.it/p52ggvyyrl5i1.jpeg
- **224** t3_1yau6pp (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1yau6pp/a_lost_internet_connection_revealed_how_dependent/
- **223** t3_1ycxji1 (2026-12-05) https://v.redd.it/3jwmumdckl5i1
- **215** t3_1yc01wy (2026-12-05) https://huggingface.co/google/medgemma-2-E4B-it
- **209** t3_1yddrhk (2026-12-05) https://i.redd.it/776mxj39mp5i1.png
- **208** t3_1ycg9kj (2026-12-05) https://i.redd.it/a2jsa7rqbh5i1.png
- **200** t3_1ya4oik (2026-12-05) https://i.redd.it/nu8yt377ky4i1.jpeg
- **199** t3_1y9idtz (2026-12-06) https://v.redd.it/hi6m5bgg3t4i1
- **192** t3_1y9sacx (2026-12-05) https://huggingface.co/baidu/Unlimited-SVG
- **182** t3_1ycnndz (2026-12-05) https://www.reddit.com/gallery/1ycnndz
- **181** t3_1yd7k0z (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1yd7k0z/i_miss_the_llama_3_and_mistral_finetune_craze/
- **179** t3_1ycqab5 (2026-12-05) https://v.redd.it/t4oocphm4k5i1
- **176** t3_1ycrqrv (2026-12-05) https://v.redd.it/tyvodt6zek5i1
- **174** t3_1y94zr6 (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1y94zr6/is_there_any_reason_for_inkling_2_mini_if_i_can/
- **170** t3_1y9a5lp (2026-12-05) https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- **169** t3_1y7pnq3 (2026-12-05) https://huggingface.co/TheDrummer/GLM-Steam-320B-A18B-v2-FP8
- **147** t3_1yd7vzq (2026-12-06) https://i.redd.it/27iacsl2vn5i1.png
- **146** t3_1ydmxmg (2026-12-06) https://doug.sh/posts/qwen4-35b-a3b-r9700-benchmarks/
- **144** t3_1yc3mcc (2026-12-05) https://www.dexerto.com/gta/dev-behind-unofficial-gta-6-pc-port-allegedly-arrested-over-600000-claude-ai-exploit-3433669/
- **140** t3_1ycr965 (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1ycr965/share_your_experience_with_qwen435b_without/
- **140** t3_1ycmf4d (2026-12-05) https://v.redd.it/cz8wt3937j5i1
- **139** t3_1ydbzor (2026-12-05) https://i.redd.it/7vw1ldda2p5i1.png
- **136** t3_1ybd9o6 (2026-12-05) https://v.redd.it/w1mn5qmo185i1
- **132** t3_1ycr3p2 (2026-12-06) https://v.redd.it/dwijkzypak5i1
- **130** t3_1y9kicb (2026-12-05) https://i.redd.it/1fit3hynit4i1.png
- **128** t3_1y7lygq (2026-12-05) https://v.redd.it/xwh02ir2tc4i1
- **128** t3_1y85pj9 (2026-12-05) https://www.reddit.com/gallery/1y85pj9
- **128** t3_1ya6x3r (2026-12-05) https://i.redd.it/fb1smdzjyy4i1.png
- **127** t3_1ycx9c0 (2026-12-05) https://v.redd.it/d5tnywmvgl5i1
- **121** t3_1yc44wc (2026-12-05) https://www.reddit.com/gallery/1yc44wc
- **119** t3_1yd8jye (2026-12-05) https://i.redd.it/ut5o9h233o5i1.png
- **118** t3_1ya19pz (2026-12-05) https://v.redd.it/yykxdy1oqx4i1
- **117** t3_1y7l3mt (2026-12-05) https://v.redd.it/5llnp7f3kc4i1
- **116** t3_1ycr3p2 (2026-12-05) https://v.redd.it/dwijkzypak5i1
- **116** t3_1yaooyb (2026-12-05) https://www.reddit.com/r/StableDiffusion/comments/1yaooyb/minimax_h3_image_to_200_mp_and_beyond/
- **116** t3_1yc96vt (2026-12-05) https://v.redd.it/elv92i1zlf5i1
- **112** t3_1ycudl2 (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1ycudl2/shit_qwen435ba3b_is_actually_good/
- **109** t3_1y8flp1 (2026-12-05) https://v.redd.it/60rsmbw17k4i1
- **109** t3_1ydlsv6 (2026-12-06) https://github.com/microsoft/FreeHand
- **108** t3_1y78r5l (2026-12-05) https://v.redd.it/6w1opeha194i1
- **107** t3_1yb1ymn (2026-12-05) https://i.redd.it/9v3ubs2k265i1.png
- **107** t3_1yb4qq8 (2026-12-05) https://www.reddit.com/gallery/1yb4qq8
- **107** t3_1yctnnr (2026-12-06) https://blog.comfy.org/p/comfy-agent-is-now-available-in-desktop
- **105** t3_1ydmhk9 (2026-12-06) https://v.redd.it/9plfgis7ur5i1
- **103** t3_1yd8y76 (2026-12-05) https://www.reddit.com/gallery/1yd8y76
- **97** t3_1yai92v (2026-12-05) https://v.redd.it/vq026i6z215i1
- **96** t3_1ya1e8j (2026-12-05) https://www.reddit.com/r/StableDiffusion/comments/1ya1e8j/best_way_to_make_uncensored_mmh3_prompts/
- **96** t3_1ycwoc3 (2026-12-06) https://v.redd.it/yprv5eyzdl5i1
- **92** t3_1ycr2yj (2026-12-05) https://huggingface.co/black-forest-labs/flung-8b
- **91** t3_1yctnnr (2026-12-05) https://blog.comfy.org/p/comfy-agent-is-now-available-in-desktop
- **88** t3_1y7mxhf (2026-12-05) https://v.redd.it/nbr58ezx0d4i1
- **88** t3_1ybeotr (2026-12-05) https://v.redd.it/6m29vg69g85i1
- **88** t3_1ybjf6u (2026-12-05) https://v.redd.it/417nssxpj95i1
- **87** t3_1yd7vzq (2026-12-05) https://i.redd.it/27iacsl2vn5i1.png
- **87** award_free_popcorn_2 (2026-12-05) https://v.redd.it/r0j74c70gf5i1
- **86** t3_1y9fwvk (2026-12-05) https://i.redd.it/fosn6ocqms4i1.png
- **85** t3_1y9t8p7 (2026-12-05) https://www.reddit.com/gallery/1y9t8p7
- **85** t3_1ycya82 (2026-12-05) https://v.redd.it/wbwu2dhxol5i1
- **84** t3_1y9j9cm (2026-12-05) https://i.redd.it/gsb83hyz9t4i1.png
- **83** t3_1y86irn (2026-12-05) https://i.redd.it/ohc0ldegkh4i1.gif
- **82** t3_1ya8u5f (2026-12-05) https://www.reddit.com/r/StableDiffusion/comments/1ya8u5f/circlestones_labs_just_released_anima_turbo_v12/
- **80** t3_1ycq1qh (2026-12-05) https://huggingface.co/Qwen/Qwen4-35B-A3B
- **80** t3_1yclaio (2026-12-05) https://v.redd.it/2usrvgd8wi5i1
- **78** t3_1ycwr80 (2026-12-06) https://v.redd.it/0h1oif9oel5i1
- **73** t3_1yagq13 (2026-12-05) https://www.reddit.com/r/comfyui/comments/1yagq13/comfyui_v0470/
- **72** t3_1ycwoc3 (2026-12-05) https://v.redd.it/yprv5eyzdl5i1
- **72** t3_1ycvrw2 (2026-12-06) https://i.redd.it/2a6zv4iy6l5i1.png
- **62** t3_1y81h3z (2026-12-05) https://v.redd.it/omqifng89g4i1
- **59** t3_1ycv015 (2026-12-05) https://www.reddit.com/r/LocalLLaMA/comments/1ycv015/hype_cycle_check_is_qwen4_good_enough_to_skip_the/
- **58** t3_1ycr7i9 (2026-12-05) https://v.redd.it/454d2htdbk5i1
- **57** t3_1ya91y1 (2026-12-05) https://www.reddit.com/r/comfyui/comments/1ya91y1/new_decoding_without_a_decoder_dwd_implementation/
- **57** t3_1yd9us7 (2026-12-06) https://v.redd.it/ffwnmbcgfo5i1
- **54** t3_1yaunnt (2026-12-05) https://www.reddit.com/gallery/1yaunnt
- **52** t3_1yc51us (2026-12-05) https://www.reddit.com/r/StableDiffusion/comments/1yc51us/comfyuis_longsession_performance_issues_and_a/
- **52** t3_1ycn2by (2026-12-05) https://www.reddit.com/gallery/1ycn2by
- **50** t3_1ydbmk4 (2026-12-05) https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8

## HuggingFace trending models — 13

- Qwen/Qwen4-35B-A3B (likes 4260, downloads 33535) https://huggingface.co/Qwen/Qwen4-35B-A3B
- unsloth/Qwen4-35B-A3B-GGUF (likes 1421, downloads 3578373) https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Qwen/Qwen4-35B-A3B-FP8 (likes 433, downloads 18379) https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- OpenUncensored/Qwen4-35B-A3B-Uncensored (likes 293, downloads 3018) https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- orcarouter/Qwen4-35B-A3B-abliterated-GGUF (likes 277, downloads 81066) https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- google/medgemma-2-26B-A4B-it (likes 273, downloads 2280) https://huggingface.co/google/medgemma-2-26B-A4B-it
- AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (likes 238, downloads 63594) https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- OpenUncensored/Qwen4-35B-A3B-Uncensored (likes 234, downloads 3018) https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- black-forest-labs/flung-8b (likes 217, downloads 621) https://huggingface.co/black-forest-labs/flung-8b
- strata-engine/Qwen4-35B-A3B-Strata (likes 195, downloads 273879) https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- google/medgemma-2-E4B-it (likes 178, downloads 1886) https://huggingface.co/google/medgemma-2-E4B-it
- black-forest-labs/flung-8b (likes 157, downloads 621) https://huggingface.co/black-forest-labs/flung-8b
- sliderforthewin/Looped-Qwen4-35B-A3B (likes 157, downloads 0) https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B

## HuggingFace top-download models — 0


## HuggingFace trending datasets — 4

- RPGForgeAI/librivox-character-voices https://huggingface.co/datasets/RPGForgeAI/librivox-character-voices
- commoncrawl/atlantic-cc-v1.0 https://huggingface.co/datasets/commoncrawl/atlantic-cc-v1.0
- nvidia/USDCraft-Daily-10K https://huggingface.co/datasets/nvidia/USDCraft-Daily-10K
- commoncrawl/atlantic-cc-v1.0 https://huggingface.co/datasets/commoncrawl/atlantic-cc-v1.0

## X accounts — 274

- Wed Sep 18 SD_Tutorial https://x.com/SD_Tutorial/status/1836313282845573281 — source: x/SD_Tutorial
- Wed Oct 29 MiniMax_AI https://x.com/MiniMax_AI/status/1983522475217735915 — source: x/MiniMax_AI
- Wed Nov 25 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125694207197110560 — source: x/GoogleDeepMind
- Wed Nov 25 runwayml https://x.com/runwayml/status/2125690978115985783 — source: x/runwayml
- Wed Nov 25 runwayml https://x.com/runwayml/status/2125690965952475281 — source: x/runwayml
- Wed Nov 25 runwayml https://x.com/runwayml/status/2125623232254345407 — source: x/runwayml
- Wed Nov 18 runwayml https://x.com/runwayml/status/2123098732770263485 — source: x/runwayml
- Wed Nov 11 runwayml https://x.com/runwayml/status/2120533081182577116 — source: x/runwayml
- Wed May 17 huggingface https://x.com/huggingface/status/1658846950958018560 — source: x/huggingface
- Wed May 12 huggingface https://x.com/huggingface/status/1392503426978881536 — source: x/huggingface
- Wed May 10 huggingface https://x.com/huggingface/status/1656334778407297027 — source: x/huggingface
- Wed Mar 31 huggingface https://x.com/huggingface/status/1377273424641466370 — source: x/huggingface
- Wed Mar 29 huggingface https://x.com/huggingface/status/1641029818635493382 — source: x/huggingface
- Wed Jun 18 MiniMax_AI https://x.com/MiniMax_AI/status/1935333386308239740 — source: x/MiniMax_AI
- Wed Jun 18 MiniMax_AI https://x.com/MiniMax_AI/status/1935311012137402678 — source: x/MiniMax_AI
- Wed Jul 24 SD_Tutorial https://x.com/SD_Tutorial/status/1816030835180724367 — source: x/SD_Tutorial
- Wed Jul 19 huggingface https://x.com/huggingface/status/1681758402995798016 — source: x/huggingface
- Wed Jul 02 MiniMax_AI https://x.com/MiniMax_AI/status/1940243199500677218 — source: x/MiniMax_AI
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128248771276341728 — source: x/GoogleDeepMind
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128205983944216711 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128205972208533752 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128205960514826709 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128205948548423745 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128201911103058351 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128201786800668800 — source: x/ComfyUI
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128176062198661539 — source: x/GoogleDeepMind
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128176059686248660 — source: x/GoogleDeepMind
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128174702560756038 — source: x/ComfyUI
- Wed Dec 02 ComfyUI https://x.com/ComfyUI/status/2128173554592329791 — source: x/ComfyUI
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128087112587370863 — source: x/GoogleDeepMind
- Wed Aug 20 MiniMax_AI https://x.com/MiniMax_AI/status/1958126936028557546 — source: x/MiniMax_AI
- Tue Sep 20 huggingface https://x.com/huggingface/status/1572160942611333121 — source: x/huggingface
- Tue Sep 03 SD_Tutorial https://x.com/SD_Tutorial/status/1831000043752665225 — source: x/SD_Tutorial
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125371062880022536 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125328724380049900 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125311868168515603 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125286872134111495 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125286866496671873 — source: x/GoogleDeepMind
- Tue Nov 24 runwayml https://x.com/runwayml/status/2125246332642427088 — source: x/runwayml
- Tue Nov 24 runwayml https://x.com/runwayml/status/2125237413287190634 — source: x/runwayml
- Tue Nov 24 runwayml https://x.com/runwayml/status/2125232481448382496 — source: x/runwayml
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125205629128077598 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125201709852934598 — source: x/GoogleDeepMind
- Tue Nov 11 MiniMax_AI https://x.com/MiniMax_AI/status/1988214908664610985 — source: x/MiniMax_AI
- Tue Jun 17 MiniMax_AI https://x.com/MiniMax_AI/status/1935026724468871550 — source: x/MiniMax_AI
- Tue Jan 14 MiniMax_AI https://x.com/MiniMax_AI/status/1879226391352549451 — source: x/MiniMax_AI
- Tue Dec 26 SD_Tutorial https://x.com/SD_Tutorial/status/1739747772704936210 — source: x/SD_Tutorial
- Tue Dec 01 runwayml https://x.com/runwayml/status/2127909639291560125 — source: x/runwayml
- Tue Dec 01 runwayml https://x.com/runwayml/status/2127909636233888212 — source: x/runwayml
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127885360541970919 — source: x/ComfyUI
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127885152839983438 — source: x/ComfyUI
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127843562905874620 — source: x/ComfyUI
- Tue Dec 01 ComfyUI https://x.com/ComfyUI/status/2127843564885573783 — source: x/ComfyUI
- Tue Dec 01 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127810443485851867 — source: x/GoogleDeepMind
- Tue Dec 01 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127810446451421617 — source: x/GoogleDeepMind
- Tue Dec 01 runwayml https://x.com/runwayml/status/2127798209011707936 — source: x/runwayml
- Tue Dec 01 runwayml https://x.com/runwayml/status/2127798197129281615 — source: x/runwayml
- Tue Aug 11 huggingface https://x.com/huggingface/status/1293240692924452864 — source: x/huggingface
- Tue Aug 05 huggingface https://x.com/huggingface/status/1952783810220741033 — source: x/huggingface
- Thu Sep 28 huggingface https://x.com/huggingface/status/1707462309805977877 — source: x/huggingface
- Thu Sep 18 MiniMax_AI https://x.com/MiniMax_AI/status/1968705426884841495 — source: x/MiniMax_AI
- Thu Nov 26 runwayml https://x.com/runwayml/status/2126044598921286103 — source: x/runwayml
- Thu Nov 26 runwayml https://x.com/runwayml/status/2126037285548527647 — source: x/runwayml
- Thu Nov 19 runwayml https://x.com/runwayml/status/2123504522140266636 — source: x/runwayml
- Thu Nov 19 runwayml https://x.com/runwayml/status/2123504510312300616 — source: x/runwayml
- Thu Nov 19 runwayml https://x.com/runwayml/status/2123504468822303117 — source: x/runwayml
- Thu Nov 19 runwayml https://x.com/runwayml/status/2123504421749526904 — source: x/runwayml
- Thu Nov 19 huggingface https://x.com/huggingface/status/1329247231669653506 — source: x/huggingface
- Thu May 14 huggingface https://x.com/huggingface/status/1260942644286537728 — source: x/huggingface
- Thu May 12 huggingface https://x.com/huggingface/status/1524783489593360385 — source: x/huggingface
- Thu Mar 11 huggingface https://x.com/huggingface/status/1370031155261607936 — source: x/huggingface
- Thu Mar 07 SD_Tutorial https://x.com/SD_Tutorial/status/1765640773771366484 — source: x/SD_Tutorial
- Thu Jun 19 MiniMax_AI https://x.com/MiniMax_AI/status/1935613842090045780 — source: x/MiniMax_AI
- Thu Jun 19 MiniMax_AI https://x.com/MiniMax_AI/status/1935496799726543233 — source: x/MiniMax_AI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128586776554127729 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128586764323590329 — source: x/ComfyUI
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128562411980423406 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128562410038399436 — source: x/GoogleDeepMind
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128561488277475553 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128554657907908628 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128554483949113595 — source: x/ComfyUI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128549914040807892 — source: x/ComfyUI
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128537845342130452 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128536778009108496 — source: x/GoogleDeepMind
- Thu Dec 03 MiniMax_AI https://x.com/MiniMax_AI/status/2128508504067436763 — source: x/MiniMax_AI
- Thu Dec 03 ComfyUI https://x.com/ComfyUI/status/2128290177605071285 — source: x/ComfyUI
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128281145846399263 — source: x/GoogleDeepMind
- Thu Aug 07 MiniMax_AI https://x.com/MiniMax_AI/status/1953424332577026372 — source: x/MiniMax_AI
- Thu Apr 20 huggingface https://x.com/huggingface/status/1649102507837210641 — source: x/huggingface
- Thu Apr 18 SD_Tutorial https://x.com/SD_Tutorial/status/1780894618126778815 — source: x/SD_Tutorial
- Thu Apr 09 huggingface https://x.com/huggingface/status/1248269342896197635 — source: x/huggingface
- Thu Apr 04 SD_Tutorial https://x.com/SD_Tutorial/status/1775797055837069451 — source: x/SD_Tutorial
- Sun May 05 SD_Tutorial https://x.com/SD_Tutorial/status/1787150769524748710 — source: x/SD_Tutorial
- Sun Jul 07 SD_Tutorial https://x.com/SD_Tutorial/status/1809860015274226094 — source: x/SD_Tutorial
- Sun Apr 14 SD_Tutorial https://x.com/SD_Tutorial/status/1779577486197899339 — source: x/SD_Tutorial
- Sat May 04 SD_Tutorial https://x.com/SD_Tutorial/status/1786656890060935311 — source: x/SD_Tutorial
- Sat Mar 02 SD_Tutorial https://x.com/SD_Tutorial/status/1763955260890980663 — source: x/SD_Tutorial
- Sat Jun 29 SD_Tutorial https://x.com/SD_Tutorial/status/1806980345855984059 — source: x/SD_Tutorial
- Sat Jun 15 SD_Tutorial https://x.com/SD_Tutorial/status/1801978512481411327 — source: x/SD_Tutorial
- Sat Jul 12 huggingface https://x.com/huggingface/status/1944155602583691492 — source: x/huggingface
- Sat Jan 27 SD_Tutorial https://x.com/SD_Tutorial/status/1751306222618497178 — source: x/SD_Tutorial
- Sat Jan 27 SD_Tutorial https://x.com/SD_Tutorial/status/1751175255262171204 — source: x/SD_Tutorial
- Sat Jan 13 SD_Tutorial https://x.com/SD_Tutorial/status/1746085013299319016 — source: x/SD_Tutorial
- Sat Feb 15 MiniMax_AI https://x.com/MiniMax_AI/status/1890732794021851532 — source: x/MiniMax_AI
- Sat Aug 03 SD_Tutorial https://x.com/SD_Tutorial/status/1819614008036806992 — source: x/SD_Tutorial
- Mon Sep 29 MiniMax_AI https://x.com/MiniMax_AI/status/1972627551253409808 — source: x/MiniMax_AI
- Mon Sep 16 SD_Tutorial https://x.com/SD_Tutorial/status/1835719701172756592 — source: x/SD_Tutorial
- Mon Nov 30 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127447570523820439 — source: x/GoogleDeepMind
- Mon Nov 30 runwayml https://x.com/runwayml/status/2127446067298152802 — source: x/runwayml
- Mon Nov 23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2124959312606818597 — source: x/GoogleDeepMind
- Mon Nov 23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2124911075875258776 — source: x/GoogleDeepMind
- Mon Nov 23 runwayml https://x.com/runwayml/status/2124894381249585505 — source: x/runwayml
- Mon Nov 23 runwayml https://x.com/runwayml/status/2124872610655994348 — source: x/runwayml
- Mon Nov 23 runwayml https://x.com/runwayml/status/2124857197129560355 — source: x/runwayml
- Mon Nov 03 MiniMax_AI https://x.com/MiniMax_AI/status/1985375617622454566 — source: x/MiniMax_AI
- Mon May 15 huggingface https://x.com/huggingface/status/1658054038879870977 — source: x/huggingface
- Mon May 09 huggingface https://x.com/huggingface/status/1523660456061116416 — source: x/huggingface
- Mon May 05 MiniMax_AI https://x.com/MiniMax_AI/status/1919400045482332300 — source: x/MiniMax_AI
- Mon Mar 31 MiniMax_AI https://x.com/MiniMax_AI/status/1906720764885180775 — source: x/MiniMax_AI
- Mon Mar 11 SD_Tutorial https://x.com/SD_Tutorial/status/1767117952074080402 — source: x/SD_Tutorial
- Mon Mar 03 MiniMax_AI https://x.com/MiniMax_AI/status/1896475931809817015 — source: x/MiniMax_AI
- Mon Jun 16 MiniMax_AI https://x.com/MiniMax_AI/status/1934637031193514237 — source: x/MiniMax_AI
- Mon Jun 14 huggingface https://x.com/huggingface/status/1404467270332583936 — source: x/huggingface
- Mon Jul 15 SD_Tutorial https://x.com/SD_Tutorial/status/1812873026675048662 — source: x/SD_Tutorial
- Mon Jul 08 SD_Tutorial https://x.com/SD_Tutorial/status/1810402970246484066 — source: x/SD_Tutorial
- Mon Feb 08 huggingface https://x.com/huggingface/status/1358842776000098304 — source: x/huggingface
- Mon Aug 28 huggingface https://x.com/huggingface/status/1696090134309974362 — source: x/huggingface
- Mon Aug 11 MiniMax_AI https://x.com/MiniMax_AI/status/1954910959111491745 — source: x/MiniMax_AI
- Fri Sep 12 MiniMax_AI https://x.com/MiniMax_AI/status/1966528762130137362 — source: x/MiniMax_AI
- Fri Nov 20 runwayml https://x.com/runwayml/status/2123875791566168423 — source: x/runwayml
- Fri Nov 20 runwayml https://x.com/runwayml/status/2123813588666134696 — source: x/runwayml
- Fri Nov 07 MiniMax_AI https://x.com/MiniMax_AI/status/1986815058249408541 — source: x/MiniMax_AI
- Fri May 22 huggingface https://x.com/huggingface/status/1263850138595987457 — source: x/huggingface
- Fri May 10 SD_Tutorial https://x.com/SD_Tutorial/status/1789008373750321400 — source: x/SD_Tutorial
- Fri Jun 27 MiniMax_AI https://x.com/MiniMax_AI/status/1938677041584578857 — source: x/MiniMax_AI
- Fri Jul 04 MiniMax_AI https://x.com/MiniMax_AI/status/1941135664831222199 — source: x/MiniMax_AI
- Fri Feb 14 huggingface https://x.com/huggingface/status/1228419396932177922 — source: x/huggingface
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128988827197051091 — source: x/ComfyUI
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128988746121183546 — source: x/ComfyUI
- Fri Dec 04 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128949248779833491 — source: x/GoogleDeepMind
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128655562565189729 — source: x/ComfyUI
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128655550829502969 — source: x/ComfyUI
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128655539127411159 — source: x/ComfyUI
- Fri Dec 04 ComfyUI https://x.com/ComfyUI/status/2128655527135842719 — source: x/ComfyUI
- Fri Apr 12 SD_Tutorial https://x.com/SD_Tutorial/status/1778691095410696585 — source: x/SD_Tutorial
- Fri Apr 05 SD_Tutorial https://x.com/SD_Tutorial/status/1776349038348238968 — source: x/SD_Tutorial
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124899495716823281 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124899492420071478 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124891632743195114 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124889441160634573 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124870016780976365 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124870016780976365 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124869105450918342 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124832359594054120 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124832359594054120 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124719865294713341 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124707656212582887 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124538584418173384 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124538587459031250 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124520344778313850 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124520340437278998 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124485771872903315 — source: x/PixelAigc
- 2026-11-22 PixelAigc https://x.com/PixelAigc/status/2124469737979879506 — source: x/PixelAigc
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122448656855093560 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122422067572429193 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122415155049029834 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122375896506183768 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122172053381959831 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122158322694721967 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122158322694721967 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122134304448778487 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122134304448778487 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122126922557821422 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2122090516196012531 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2122052767216775640 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2122013508795855100 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2121809665453351410 — source: x/Machinedelusion
- 2026-11-15 Machinedelusion https://x.com/Machinedelusion/status/2121771916839018663 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121728128167084090 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121690379342725551 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121651120666021977 — source: x/Machinedelusion
- 2026-11-14 Machinedelusion https://x.com/Machinedelusion/status/2121447277604610159 — source: x/Machinedelusion
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118051299476611332 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118051299476611332 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118044912235270253 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118044912235270253 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118042987905388839 — source: x/MaxLiu09
- 2026-11-01 MaxLiu09 https://x.com/MaxLiu09/status/2116789190117732378 — source: x/MaxLiu09
- 2026-10-31 MaxLiu09 https://x.com/MaxLiu09/status/2116538614108897475 — source: x/MaxLiu09
- 2026-10-31 MaxLiu09 https://x.com/MaxLiu09/status/2116538050415386988 — source: x/MaxLiu09
- 2026-10-31 MaxLiu09 https://x.com/MaxLiu09/status/2116416339426648267 — source: x/MaxLiu09
- 2026-10-27 ComfyUI https://x.com/ComfyUI/status/2115157520746749970 — source: x/ComfyUI
- 2026-10-27 ComfyUI https://x.com/ComfyUI/status/2115157519006093430 — source: x/ComfyUI
- 2026-10-24 SD_Tutorial https://x.com/SD_Tutorial/status/2114050067405644274 — source: x/SD_Tutorial
- 2026-10-24 SD_Tutorial https://x.com/SD_Tutorial/status/2114050067405644274 — source: x/SD_Tutorial
- 2026-10-23 SD_Tutorial https://x.com/SD_Tutorial/status/2113554926303584682 — source: x/SD_Tutorial
- 2026-10-23 SD_Tutorial https://x.com/SD_Tutorial/status/2113554926303584682 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113367686310989838 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113367686310989838 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113360655915069758 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113360655915069758 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113356802540888072 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113356802540888072 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113197334490444283 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113197334490444283 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113193929344717060 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113193929344717060 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113191677578154188 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113191677578154188 — source: x/SD_Tutorial
- 2026-10-20 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112585437160374497 — source: x/BennyDaBall_OG
- 2026-10-09 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108636660036784314 — source: x/BennyDaBall_OG
- 2026-10-09 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108607868203381217 — source: x/BennyDaBall_OG
- 2026-10-09 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108603136109633575 — source: x/BennyDaBall_OG
- 2026-10-07 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2107891812505456689 — source: x/BennyDaBall_OG
- 2026-10-06 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2107587777131122993 — source: x/BennyDaBall_OG
- 2026-10-05 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2107186529219096666 — source: x/BennyDaBall_OG
- 2026-10-04 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106797017984872693 — source: x/BennyDaBall_OG
- 2026-10-04 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106783410421186761 — source: x/BennyDaBall_OG
- 2026-10-04 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106779362238300300 — source: x/BennyDaBall_OG
- 2026-10-04 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106773046707040639 — source: x/BennyDaBall_OG
- 2026-10-03 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106269474588602841 — source: x/BennyDaBall_OG
- 2026-09-30 runwayml https://x.com/runwayml/status/2105432353334325716 — source: x/runwayml
- 2026-09-30 runwayml https://x.com/runwayml/status/2105419393928929671 — source: x/runwayml
- 2026-09-30 runwayml https://x.com/runwayml/status/2105401636277637479 — source: x/runwayml
- 2026-09-30 runwayml https://x.com/runwayml/status/2105393365290512866 — source: x/runwayml
- 2026-09-30 runwayml https://x.com/runwayml/status/2105365494085951662 — source: x/runwayml
- 2026-09-30 runwayml https://x.com/runwayml/status/2105358708599619790 — source: x/runwayml
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095196708254658820 — source: x/GoogleDeepMind
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095196708254658820 — source: x/GoogleDeepMind
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095196704769237137 — source: x/GoogleDeepMind
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095196704769237137 — source: x/GoogleDeepMind
- 2026-05-14 Nekodificador https://x.com/Nekodificador/status/2054900232693973279 — source: x/Nekodificador
- 2026-05-14 Nekodificador https://x.com/Nekodificador/status/2054846662460297572 — source: x/Nekodificador
- 2026-05-13 Nekodificador https://x.com/Nekodificador/status/2054525884514595191 — source: x/Nekodificador
- 2026-05-12 Nekodificador https://x.com/Nekodificador/status/2054222862769115240 — source: x/Nekodificador
- 2026-05-08 Nekodificador https://x.com/Nekodificador/status/2052766937013191002 — source: x/Nekodificador
- 2026-05-07 Nekodificador https://x.com/Nekodificador/status/2052387309371207720 — source: x/Nekodificador
- 2026-05-06 Nekodificador https://x.com/Nekodificador/status/2052010860835422241 — source: x/Nekodificador
- 2026-05-04 Nekodificador https://x.com/Nekodificador/status/2051302324904001867 — source: x/Nekodificador
- 2026-05-03 Nekodificador https://x.com/Nekodificador/status/2051016745549185376 — source: x/Nekodificador
- 2026-05-03 Nekodificador https://x.com/Nekodificador/status/2050970566421631275 — source: x/Nekodificador
- 2026-04-27 Nekodificador https://x.com/Nekodificador/status/2048878733272965120 — source: x/Nekodificador
- 2026-04-27 Nekodificador https://x.com/Nekodificador/status/2048844399203783125 — source: x/Nekodificador
- 2026-04-27 Nekodificador https://x.com/Nekodificador/status/2048734642744775164 — source: x/Nekodificador
- 2026-04-16 Nekodificador https://x.com/Nekodificador/status/2044843366588862754 — source: x/Nekodificador
- 2026-04-16 Nekodificador https://x.com/Nekodificador/status/2044843366588862754 — source: x/Nekodificador
- 2026-02-17 ReflctWillie https://x.com/ReflctWillie/status/2023673269560504775 — source: x/ReflctWillie
- 2026-02-16 ReflctWillie https://x.com/ReflctWillie/status/2023338494807167365 — source: x/ReflctWillie
- 2026-02-10 ReflctWillie https://x.com/ReflctWillie/status/2021161407069188219 — source: x/ReflctWillie
- 2026-02-09 ReflctWillie https://x.com/ReflctWillie/status/2020988532576473523 — source: x/ReflctWillie
- 2025-07-18 akatz_ai https://x.com/akatz_ai/status/1946073937475146088 — source: x/akatz_ai
- 2025-07-11 akatz_ai https://x.com/akatz_ai/status/1943568908398792761 — source: x/akatz_ai
- 2025-07-09 akatz_ai https://x.com/akatz_ai/status/1942822563199213961 — source: x/akatz_ai
- 2025-07-07 akatz_ai https://x.com/akatz_ai/status/1942336676745105831 — source: x/akatz_ai
- 2025-07-07 akatz_ai https://x.com/akatz_ai/status/1942336487972036964 — source: x/akatz_ai
- 2025-07-06 akatz_ai https://x.com/akatz_ai/status/1941729428788408630 — source: x/akatz_ai
- 2025-07-06 akatz_ai https://x.com/akatz_ai/status/1941727497131000253 — source: x/akatz_ai
- 2025-07-04 akatz_ai https://x.com/akatz_ai/status/1941004422534123848 — source: x/akatz_ai
- 2025-07-04 akatz_ai https://x.com/akatz_ai/status/1941003502475718741 — source: x/akatz_ai
- 2025-07-02 akatz_ai https://x.com/akatz_ai/status/1940485500156235784 — source: x/akatz_ai
- 2025-07-01 akatz_ai https://x.com/akatz_ai/status/1940106345891693039 — source: x/akatz_ai
- 2024-10-29 huggingface https://x.com/huggingface/status/1851282761845457301 — source: x/huggingface
- 2024-10-03 huggingface https://x.com/huggingface/status/1841730061067563422 — source: x/huggingface
- 2024-04-22 huggingface https://x.com/huggingface/status/1782555634799448516 — source: x/huggingface
- 2024-04-22 huggingface https://x.com/huggingface/status/1782555633050345684 — source: x/huggingface
- 2024-04-12 huggingface https://x.com/huggingface/status/1778847929295679713 — source: x/huggingface
- 2024-03-24 huggingface https://x.com/huggingface/status/1772012375123612148 — source: x/huggingface
- 2024-03-18 huggingface https://x.com/huggingface/status/1769755868436783123 — source: x/huggingface
- 2024-03-13 huggingface https://x.com/huggingface/status/1767871145800237198 — source: x/huggingface
- 2024-03-10 huggingface https://x.com/huggingface/status/1766839995162083593 — source: x/huggingface
- 2024-03-03 huggingface https://x.com/huggingface/status/1764389608119230835 — source: x/huggingface
- 2024-02-29 huggingface https://x.com/huggingface/status/1763027833855582457 — source: x/huggingface
- 2024-02-28 huggingface https://x.com/huggingface/status/1762954032312639702 — source: x/huggingface
- 2024-02-15 huggingface https://x.com/huggingface/status/1758138942052839451 — source: x/huggingface

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

## 2026-12-07 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 61; hf trending: 7; hf downloads: 2; datasets: 3; civitai: 0; x: 265
- lab watch: written D:\models\vsCodeMcp\utilities\..\rag\news\lab_watch_2026-12-07.md (fresh items: 41)
# Weekly watch — 2026-12-07
Window: last 2 day(s) (2026-12-06 .. 2026-12-07)

## Reddit — 61 posts with 50+ upvotes

- **2112** award_despair_2 (2026-12-06) https://www.thehawk.in/news/states-and-uts/madhya-pradesh/mp-german-it-engineer-found-dead-in-bhopal
- **2003** t3_1y9pnfw (2026-12-06) https://www.xda-developers.com/nvidia-linux-driver-rewritten-in-rust-ai/
- **583** t3_1yb4d32 (2026-12-07) https://i.redd.it/ikhb2rwoi65i1.png
- **549** t3_1y9610l (2026-12-07) https://v.redd.it/mr7pwe8njq4i1
- **476** t3_1ydbzor (2026-12-07) https://i.redd.it/7vw1ldda2p5i1.png
- **457** t3_1y9l0p7 (2026-12-07) https://www.reddit.com/r/StableDiffusion/comments/1y9l0p7/philip_emanuel_weidmann_also_known_as_the/
- **445** t3_1ydbzor (2026-12-06) https://i.redd.it/7vw1ldda2p5i1.png
- **406** t3_1ycpsqz (2026-12-07) https://v.redd.it/oz2fc8ka0k5i1
- **397** t3_1yedmpg (2026-12-07) https://v.redd.it/41esnpt9iy5i1
- **361** t3_1yafojs (2026-12-07) https://v.redd.it/lxdtm686m05i1
- **359** t3_1ycnskj (2026-12-06) https://inews.co.uk/news/world/huangs-breathtaking-takedown-has-united-america-in-its-disgust-except-for-one-person-4948574
- **356** t3_1y86les (2026-12-06) https://v.redd.it/ns6fuj4wkh4i1
- **300** t3_1ydu5el (2026-12-06) https://www.reddit.com/r/LocalLLaMA/comments/1ydu5el/qwen_4_35b_is_amazing/
- **298** t3_1ycylh7 (2026-12-06) https://i.redd.it/p52ggvyyrl5i1.jpeg
- **292** t3_1ybc081 (2026-12-06) https://v.redd.it/7qkk0plqx75i1
- **266** award_free_mindblown (2026-12-06) https://v.redd.it/cz8wt3937j5i1
- **253** t3_1yb1vdy (2026-12-07) https://i.redd.it/56nijlji265i1.png
- **229** t3_1ydstpg (2026-12-06) https://i.redd.it/umst7r5w7t5i1.png
- **218** t3_1y9o6m9 (2026-12-07) https://www.reddit.com/gallery/1y9o6m9
- **206** t3_1y9a9jr (2026-12-07) https://i.redd.it/76n8x85ykr4i1.png
- **206** t3_1ydeavv (2026-12-07) https://i.redd.it/uz3u2oworp5i1.gif
- **199** t3_1y9idtz (2026-12-06) https://v.redd.it/hi6m5bgg3t4i1
- **194** t3_1ycnndz (2026-12-06) https://www.reddit.com/gallery/1ycnndz
- **194** t3_1ydloy1 (2026-12-06) https://v.redd.it/vryhkyxior5i1
- **191** award_thanks_3 (2026-12-06) https://v.redd.it/d5tnywmvgl5i1
- **190** t3_1ydeavv (2026-12-06) https://i.redd.it/uz3u2oworp5i1.gif
- **190** award_free_heartwarming (2026-12-07) https://www.reddit.com/r/StableDiffusion/comments/1yasmlj/i_made_qwen_omni_model_free_to_download_people/
- **184** t3_1ycjx1g (2026-12-06) https://inferometer.fyi/gallery?view=compare&models=Qwen4-35B-A3B%2CInkling+2+Mini%2CQwen3.6-35B-A3B%2CQwen3.8-Flash-Next+GSQ-RCO%2CQwen3.8-Flash-Next
- **183** t3_1ye6nd5 (2026-12-07) https://www.reddit.com/gallery/1ye6nd5
- **173** t3_1y9s51l (2026-12-07) https://sitback.tv/riverside-news
- **153** t3_1yaifqd (2026-12-07) https://huggingface.co/baidu/Unlimited-SVG
- **152** award_obsessed_2 (2026-12-06) https://www.reddit.com/r/LocalLLaMA/comments/1ydxtgx/basalt_070_qwen435ba3b_up_to_1099_toks_struct/
- **147** t3_1yd7vzq (2026-12-06) https://i.redd.it/27iacsl2vn5i1.png
- **146** t3_1ydmxmg (2026-12-06) https://doug.sh/posts/qwen4-35b-a3b-r9700-benchmarks/
- **139** t3_1ycr3p2 (2026-12-07) https://v.redd.it/dwijkzypak5i1
- **132** t3_1ycr3p2 (2026-12-06) https://v.redd.it/dwijkzypak5i1
- **127** t3_1ya19pz (2026-12-07) https://v.redd.it/yykxdy1oqx4i1
- **122** t3_1ydppgw (2026-12-06) https://v.redd.it/whxdxjx5js5i1
- **115** t3_1ydsgyd (2026-12-06) https://www.reddit.com/gallery/1ydsgyd
- **109** t3_1ydlsv6 (2026-12-06) https://github.com/microsoft/FreeHand
- **107** t3_1yctnnr (2026-12-06) https://blog.comfy.org/p/comfy-agent-is-now-available-in-desktop
- **105** t3_1ydmhk9 (2026-12-06) https://v.redd.it/9plfgis7ur5i1
- **96** t3_1ycwoc3 (2026-12-06) https://v.redd.it/yprv5eyzdl5i1
- **96** t3_1ycq1qh (2026-12-06) https://huggingface.co/Qwen/Qwen4-35B-A3B
- **83** t3_1y8hw16 (2026-12-06) https://v.redd.it/yoy1aq29kk4i1
- **80** t3_1ybzbaf (2026-12-06) https://v.redd.it/qo3msvf8md5i1
- **78** t3_1ycwr80 (2026-12-06) https://v.redd.it/0h1oif9oel5i1
- **77** t3_1yb01j6 (2026-12-06) https://www.reddit.com/gallery/1yb01j6
- **74** t3_1ydoqjp (2026-12-06) https://www.reddit.com/r/StableDiffusion/comments/1ydoqjp/introducing_xeiron_a_new_quantization_method_that/
- **73** t3_1yagq13 (2026-12-07) https://www.reddit.com/r/comfyui/comments/1yagq13/comfyui_v0470/
- **72** t3_1ycvrw2 (2026-12-06) https://i.redd.it/2a6zv4iy6l5i1.png
- **65** t3_1yd57kn (2026-12-06) https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf
- **61** t3_1ydtsa9 (2026-12-06) https://v.redd.it/6lxtsfijdt5i1
- **60** t3_1yd6ctz (2026-12-07) https://www.reddit.com/r/comfyui/comments/1yd6ctz/i_benchmarked_every_8step_minimax_h3_merge_the/
- **59** t3_1yd6ctz (2026-12-06) https://www.reddit.com/r/comfyui/comments/1yd6ctz/i_benchmarked_every_8step_minimax_h3_merge_the/
- **59** t3_1ye01cb (2026-12-06) https://v.redd.it/uqawp4auzu5i1
- **59** t3_1ya91y1 (2026-12-07) https://www.reddit.com/r/comfyui/comments/1ya91y1/new_decoding_without_a_decoder_dwd_implementation/
- **57** t3_1yd9us7 (2026-12-06) https://v.redd.it/ffwnmbcgfo5i1
- **57** t3_1ydhjr6 (2026-12-06) https://v.redd.it/nqbg7ht4qq5i1
- **57** t3_1yaunnt (2026-12-07) https://www.reddit.com/gallery/1yaunnt
- **55** t3_1ydt516 (2026-12-06) https://www.reddit.com/r/LocalLLaMA/comments/1ydt516/what_exactly_is_everyone_doing_with_their_llm/

## HuggingFace trending models — 7

- ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (likes 527, downloads 0) https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (likes 338, downloads 88533) https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- OpenUncensored/Qwen4-35B-A3B-Uncensored (likes 293, downloads 3018) https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- black-forest-labs/flung-8b (likes 217, downloads 621) https://huggingface.co/black-forest-labs/flung-8b
- strata-engine/Qwen4-35B-A3B-Strata (likes 195, downloads 273879) https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- sliderforthewin/Looped-Qwen4-35B-A3B (likes 157, downloads 0) https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (likes 150, downloads 0) https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

## HuggingFace top-download models — 2

- unsloth/Qwen4-35B-A3B-GGUF (downloads 11246009) https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- unsloth/Qwen4-35B-A3B-GGUF (downloads 11246009) https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF

## HuggingFace trending datasets — 3

- commoncrawl/atlantic-cc-v1.0 https://huggingface.co/datasets/commoncrawl/atlantic-cc-v1.0
- facedev0/cs2-chat-toxicity-5m https://huggingface.co/datasets/facedev0/cs2-chat-toxicity-5m
- LiquidAI/audio-fc https://huggingface.co/datasets/LiquidAI/audio-fc

## X accounts — 265

- Wed Sep 18 SD_Tutorial https://x.com/SD_Tutorial/status/1836313282845573281 — source: x/SD_Tutorial
- Wed Sep 03 Machinedelusion https://x.com/Machinedelusion/status/1963030969918640637 — source: x/Machinedelusion
- Wed Nov 25 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125694207197110560 — source: x/GoogleDeepMind
- Wed Nov 23 rainisto https://x.com/rainisto/status/1595411295708250113 — source: x/rainisto
- Wed May 29 Machinedelusion https://x.com/Machinedelusion/status/1795671259361181866 — source: x/Machinedelusion
- Wed Jun 05 Machinedelusion https://x.com/Machinedelusion/status/1798341624168358147 — source: x/Machinedelusion
- Wed Jun 05 Machinedelusion https://x.com/Machinedelusion/status/1798174245857775938 — source: x/Machinedelusion
- Wed Jul 24 SD_Tutorial https://x.com/SD_Tutorial/status/1816030835180724367 — source: x/SD_Tutorial
- Wed Feb 05 rainisto https://x.com/rainisto/status/1887017268803997763 — source: x/rainisto
- Wed Dec 21 rainisto https://x.com/rainisto/status/1605609728314429440 — source: x/rainisto
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128248771276341728 — source: x/GoogleDeepMind
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128176062198661539 — source: x/GoogleDeepMind
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128176059686248660 — source: x/GoogleDeepMind
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128087112587370863 — source: x/GoogleDeepMind
- Wed Aug 17 rainisto https://x.com/rainisto/status/1559851212899581953 — source: x/rainisto
- Wed Aug 14 Machinedelusion https://x.com/Machinedelusion/status/1823856367129780742 — source: x/Machinedelusion
- Tue Sep 03 SD_Tutorial https://x.com/SD_Tutorial/status/1831000043752665225 — source: x/SD_Tutorial
- Tue Oct 25 rainisto https://x.com/rainisto/status/1584879548529020929 — source: x/rainisto
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125371062880022536 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125328724380049900 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125311868168515603 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125286872134111495 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125286866496671873 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125205629128077598 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125201709852934598 — source: x/GoogleDeepMind
- Tue Nov 01 rainisto https://x.com/rainisto/status/1587355512001134592 — source: x/rainisto
- Tue Mar 25 rainisto https://x.com/rainisto/status/1904620022816780517 — source: x/rainisto
- Tue Mar 25 Machinedelusion https://x.com/Machinedelusion/status/1904459587488563393 — source: x/Machinedelusion
- Tue Jul 23 Machinedelusion https://x.com/Machinedelusion/status/1815780013263990788 — source: x/Machinedelusion
- Tue Feb 25 rainisto https://x.com/rainisto/status/1894459724331929979 — source: x/rainisto
- Tue Dec 26 SD_Tutorial https://x.com/SD_Tutorial/status/1739747772704936210 — source: x/SD_Tutorial
- Tue Dec 01 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127810443485851867 — source: x/GoogleDeepMind
- Tue Dec 01 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127810446451421617 — source: x/GoogleDeepMind
- Tue Aug 12 Machinedelusion https://x.com/Machinedelusion/status/1955377488122744839 — source: x/Machinedelusion
- Thu Sep 12 rainisto https://x.com/rainisto/status/1834144098334196167 — source: x/rainisto
- Thu Oct 05 rainisto https://x.com/rainisto/status/1709901053053854097 — source: x/rainisto
- Thu Nov 17 Machinedelusion https://x.com/Machinedelusion/status/1593326111705931779 — source: x/Machinedelusion
- Thu Mar 21 Machinedelusion https://x.com/Machinedelusion/status/1770643322790715536 — source: x/Machinedelusion
- Thu Mar 07 SD_Tutorial https://x.com/SD_Tutorial/status/1765640773771366484 — source: x/SD_Tutorial
- Thu Feb 27 Machinedelusion https://x.com/Machinedelusion/status/1894904886686257521 — source: x/Machinedelusion
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128562411980423406 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128562410038399436 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128537845342130452 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128536778009108496 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128281145846399263 — source: x/GoogleDeepMind
- Thu Aug 22 Machinedelusion https://x.com/Machinedelusion/status/1826757096710570213 — source: x/Machinedelusion
- Thu Aug 15 Machinedelusion https://x.com/Machinedelusion/status/1824138204834140431 — source: x/Machinedelusion
- Thu Apr 18 SD_Tutorial https://x.com/SD_Tutorial/status/1780894618126778815 — source: x/SD_Tutorial
- Thu Apr 04 SD_Tutorial https://x.com/SD_Tutorial/status/1775797055837069451 — source: x/SD_Tutorial
- Sun Oct 16 rainisto https://x.com/rainisto/status/1581702751452508160 — source: x/rainisto
- Sun Oct 01 Machinedelusion https://x.com/Machinedelusion/status/1708381472120578514 — source: x/Machinedelusion
- Sun Nov 17 Machinedelusion https://x.com/Machinedelusion/status/1858113087091433858 — source: x/Machinedelusion
- Sun Nov 07 rainisto https://x.com/rainisto/status/1457460619863527430 — source: x/rainisto
- Sun Nov 02 Machinedelusion https://x.com/Machinedelusion/status/1984860284541157852 — source: x/Machinedelusion
- Sun May 05 SD_Tutorial https://x.com/SD_Tutorial/status/1787150769524748710 — source: x/SD_Tutorial
- Sun Jul 07 Machinedelusion https://x.com/Machinedelusion/status/1809885928435122238 — source: x/Machinedelusion
- Sun Jul 07 SD_Tutorial https://x.com/SD_Tutorial/status/1809860015274226094 — source: x/SD_Tutorial
- Sun Jan 08 rainisto https://x.com/rainisto/status/1612227073363386368 — source: x/rainisto
- Sun Dec 06 ComfyUI https://x.com/ComfyUI/status/2129612670701912100 — source: x/ComfyUI
- Sun Aug 21 Machinedelusion https://x.com/Machinedelusion/status/1561493901420142592 — source: x/Machinedelusion
- Sun Apr 14 SD_Tutorial https://x.com/SD_Tutorial/status/1779577486197899339 — source: x/SD_Tutorial
- Sat Oct 07 Machinedelusion https://x.com/Machinedelusion/status/1710604448840745419 — source: x/Machinedelusion
- Sat Nov 30 rainisto https://x.com/rainisto/status/1862922415275159730 — source: x/rainisto
- Sat Nov 23 rainisto https://x.com/rainisto/status/1860284587974213699 — source: x/rainisto
- Sat Nov 01 Machinedelusion https://x.com/Machinedelusion/status/1984590760600354999 — source: x/Machinedelusion
- Sat May 04 SD_Tutorial https://x.com/SD_Tutorial/status/1786656890060935311 — source: x/SD_Tutorial
- Sat Mar 02 SD_Tutorial https://x.com/SD_Tutorial/status/1763955260890980663 — source: x/SD_Tutorial
- Sat Jun 29 SD_Tutorial https://x.com/SD_Tutorial/status/1806980345855984059 — source: x/SD_Tutorial
- Sat Jun 15 SD_Tutorial https://x.com/SD_Tutorial/status/1801978512481411327 — source: x/SD_Tutorial
- Sat Jul 09 rainisto https://x.com/rainisto/status/1545836794440290304 — source: x/rainisto
- Sat Jan 27 SD_Tutorial https://x.com/SD_Tutorial/status/1751306222618497178 — source: x/SD_Tutorial
- Sat Jan 27 SD_Tutorial https://x.com/SD_Tutorial/status/1751175255262171204 — source: x/SD_Tutorial
- Sat Jan 13 SD_Tutorial https://x.com/SD_Tutorial/status/1746085013299319016 — source: x/SD_Tutorial
- Sat Feb 03 rainisto https://x.com/rainisto/status/1753754640171126905 — source: x/rainisto
- Sat Dec 05 ComfyUI https://x.com/ComfyUI/status/2129102724449149116 — source: x/ComfyUI
- Sat Aug 03 SD_Tutorial https://x.com/SD_Tutorial/status/1819614008036806992 — source: x/SD_Tutorial
- Mon Sep 25 Machinedelusion https://x.com/Machinedelusion/status/1706244542922686826 — source: x/Machinedelusion
- Mon Sep 16 SD_Tutorial https://x.com/SD_Tutorial/status/1835719701172756592 — source: x/SD_Tutorial
- Mon Nov 30 rainisto https://x.com/rainisto/status/2127517672812511236 — source: x/rainisto
- Mon Nov 30 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127447570523820439 — source: x/GoogleDeepMind
- Mon Nov 23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2124959312606818597 — source: x/GoogleDeepMind
- Mon Nov 23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2124911075875258776 — source: x/GoogleDeepMind
- Mon Nov 18 rainisto https://x.com/rainisto/status/1858381959254188537 — source: x/rainisto
- Mon Mar 11 SD_Tutorial https://x.com/SD_Tutorial/status/1767117952074080402 — source: x/SD_Tutorial
- Mon Jun 17 rainisto https://x.com/rainisto/status/1802706250393678156 — source: x/rainisto
- Mon Jun 09 rainisto https://x.com/rainisto/status/1932108597493948661 — source: x/rainisto
- Mon Jul 22 Machinedelusion https://x.com/Machinedelusion/status/1815480411402977494 — source: x/Machinedelusion
- Mon Jul 15 SD_Tutorial https://x.com/SD_Tutorial/status/1812873026675048662 — source: x/SD_Tutorial
- Mon Jul 08 SD_Tutorial https://x.com/SD_Tutorial/status/1810402970246484066 — source: x/SD_Tutorial
- Mon Dec 23 Machinedelusion https://x.com/Machinedelusion/status/1871270382592045365 — source: x/Machinedelusion
- Mon Dec 12 rainisto https://x.com/rainisto/status/1602232675493978113 — source: x/rainisto
- Mon Aug 15 rainisto https://x.com/rainisto/status/1559107726420152320 — source: x/rainisto
- Mon Apr 21 rainisto https://x.com/rainisto/status/1914337433182744878 — source: x/rainisto
- Fri Sep 16 rainisto https://x.com/rainisto/status/1570791805180088323 — source: x/rainisto
- Fri May 10 SD_Tutorial https://x.com/SD_Tutorial/status/1789008373750321400 — source: x/SD_Tutorial
- Fri Jun 21 Machinedelusion https://x.com/Machinedelusion/status/1803959435150397769 — source: x/Machinedelusion
- Fri Dec 04 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128949248779833491 — source: x/GoogleDeepMind
- Fri Aug 23 Machinedelusion https://x.com/Machinedelusion/status/1827060227969314887 — source: x/Machinedelusion
- Fri Apr 12 SD_Tutorial https://x.com/SD_Tutorial/status/1778691095410696585 — source: x/SD_Tutorial
- Fri Apr 05 SD_Tutorial https://x.com/SD_Tutorial/status/1776349038348238968 — source: x/SD_Tutorial
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127402191417917653 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127402186879668619 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127340532741644393 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127321360523567116 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127310336940523528 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127298145277415697 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127245186422198694 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127245183045840903 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127222253347840431 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127194093268975916 — source: x/PixelAigc
- 2026-11-29 PixelAigc https://x.com/PixelAigc/status/2127061784901402686 — source: x/PixelAigc
- 2026-11-29 PixelAigc https://x.com/PixelAigc/status/2127061555598811553 — source: x/PixelAigc
- 2026-11-29 PixelAigc https://x.com/PixelAigc/status/2126976183011328378 — source: x/PixelAigc
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126763809423675649 — source: x/Machinedelusion
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126724550964424895 — source: x/Machinedelusion
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126560177524748772 — source: x/Machinedelusion
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126520707618156850 — source: x/Machinedelusion
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126502084849942751 — source: x/Machinedelusion
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126482958945010040 — source: x/Machinedelusion
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126468330425114948 — source: x/Machinedelusion
- 2026-11-27 Machinedelusion https://x.com/Machinedelusion/status/2126460309661524361 — source: x/Machinedelusion
- 2026-11-27 Machinedelusion https://x.com/Machinedelusion/status/2126456400578850976 — source: x/Machinedelusion
- 2026-11-27 Machinedelusion https://x.com/Machinedelusion/status/2126439170411290778 — source: x/Machinedelusion
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125975935719715303 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125940742518681943 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125940739293216834 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125933959242731952 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125881953362833544 — source: x/PixelAigc
- 2026-11-26 Machinedelusion https://x.com/Machinedelusion/status/2125795931916476485 — source: x/Machinedelusion
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125738201088495946 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125738204263514516 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125617188895895693 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125536163859689744 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125536160969797839 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125490675315867893 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125463224707645644 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124899495716823281 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124899492420071478 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124891632743195114 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124889441160634573 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124870016780976365 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124869105450918342 — source: x/PixelAigc
- 2026-11-23 PixelAigc https://x.com/PixelAigc/status/2124832359594054120 — source: x/PixelAigc
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122448656855093560 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122422067572429193 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122415155049029834 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122375896506183768 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122172053381959831 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122158322694721967 — source: x/Machinedelusion
- 2026-11-16 Machinedelusion https://x.com/Machinedelusion/status/2122134304448778487 — source: x/Machinedelusion
- 2026-11-06 SD_Tutorial https://x.com/SD_Tutorial/status/2118615774277578855 — source: x/SD_Tutorial
- 2026-11-06 SD_Tutorial https://x.com/SD_Tutorial/status/2118614850964439178 — source: x/SD_Tutorial
- 2026-11-05 SD_Tutorial https://x.com/SD_Tutorial/status/2118446917986496669 — source: x/SD_Tutorial
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118051299476611332 — source: x/MaxLiu09
- 2026-11-04 MaxLiu09 https://x.com/MaxLiu09/status/2118044912235270253 — source: x/MaxLiu09
- 2026-11-03 SD_Tutorial https://x.com/SD_Tutorial/status/2117520590823383413 — source: x/SD_Tutorial
- 2026-11-03 SD_Tutorial https://x.com/SD_Tutorial/status/2117517871593226637 — source: x/SD_Tutorial
- 2026-11-01 SD_Tutorial https://x.com/SD_Tutorial/status/2116945869329338610 — source: x/SD_Tutorial
- 2026-11-01 SD_Tutorial https://x.com/SD_Tutorial/status/2116943323776901401 — source: x/SD_Tutorial
- 2026-10-30 SD_Tutorial https://x.com/SD_Tutorial/status/2116204382870204472 — source: x/SD_Tutorial
- 2026-10-30 SD_Tutorial https://x.com/SD_Tutorial/status/2116200059562041748 — source: x/SD_Tutorial
- 2026-10-28 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115476072556814586 — source: x/BennyDaBall_OG
- 2026-10-28 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115446191345246707 — source: x/BennyDaBall_OG
- 2026-10-28 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115445573587251655 — source: x/BennyDaBall_OG
- 2026-10-27 ComfyUI https://x.com/ComfyUI/status/2115157520746749970 — source: x/ComfyUI
- 2026-10-27 ComfyUI https://x.com/ComfyUI/status/2115157519006093430 — source: x/ComfyUI
- 2026-10-27 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115084757239300291 — source: x/BennyDaBall_OG
- 2026-10-27 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115084654877266141 — source: x/BennyDaBall_OG
- 2026-10-24 SD_Tutorial https://x.com/SD_Tutorial/status/2114050067405644274 — source: x/SD_Tutorial
- 2026-10-23 SD_Tutorial https://x.com/SD_Tutorial/status/2113554926303584682 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113367686310989838 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113360655915069758 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113356802540888072 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113197334490444283 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113193929344717060 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113191677578154188 — source: x/SD_Tutorial
- 2026-10-20 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112585437160374497 — source: x/BennyDaBall_OG
- 2026-09-30 GoogleDeepMind https://x.com/GoogleDeepMind/status/2105388084154056939 — source: x/GoogleDeepMind
- 2026-09-30 GoogleDeepMind https://x.com/GoogleDeepMind/status/2105388087367127256 — source: x/GoogleDeepMind
- 2026-09-24 runwayml https://x.com/runwayml/status/2103170293179048296 — source: x/runwayml
- 2026-09-24 runwayml https://x.com/runwayml/status/2103117694761378277 — source: x/runwayml
- 2026-09-24 runwayml https://x.com/runwayml/status/2103117692941296110 — source: x/runwayml
- 2026-09-23 runwayml https://x.com/runwayml/status/2102834721340211571 — source: x/runwayml
- 2026-09-23 runwayml https://x.com/runwayml/status/2102834722636194141 — source: x/runwayml
- 2026-09-23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2102781530867126505 — source: x/GoogleDeepMind
- 2026-09-23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2102781533274734801 — source: x/GoogleDeepMind
- 2026-09-23 runwayml https://x.com/runwayml/status/2102751601077498061 — source: x/runwayml
- 2026-09-17 GoogleDeepMind https://x.com/GoogleDeepMind/status/2100586763341222176 — source: x/GoogleDeepMind
- 2026-09-17 GoogleDeepMind https://x.com/GoogleDeepMind/status/2100586760036143330 — source: x/GoogleDeepMind
- 2026-09-15 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099907447313899684 — source: x/GoogleDeepMind
- 2026-09-15 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099907440422830269 — source: x/GoogleDeepMind
- 2026-09-14 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099575049929802053 — source: x/GoogleDeepMind
- 2026-09-13 rainisto https://x.com/rainisto/status/2099029382878646330 — source: x/rainisto
- 2026-09-12 rainisto https://x.com/rainisto/status/2098758080481705992 — source: x/rainisto
- 2026-09-12 rainisto https://x.com/rainisto/status/2098758077130428678 — source: x/rainisto
- 2026-09-12 rainisto https://x.com/rainisto/status/2098663336229339235 — source: x/rainisto
- 2026-09-12 rainisto https://x.com/rainisto/status/2098661650798698885 — source: x/rainisto
- 2026-09-11 rainisto https://x.com/rainisto/status/2098483970245558781 — source: x/rainisto
- 2026-09-10 rainisto https://x.com/rainisto/status/2097996339753701690 — source: x/rainisto
- 2026-09-09 rainisto https://x.com/rainisto/status/2097775187743670462 — source: x/rainisto
- 2026-09-09 rainisto https://x.com/rainisto/status/2097731256737730893 — source: x/rainisto
- 2026-09-09 rainisto https://x.com/rainisto/status/2097534642781884825 — source: x/rainisto
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095196708254658820 — source: x/GoogleDeepMind
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095196704769237137 — source: x/GoogleDeepMind
- 2026-06-16 Nekodificador https://x.com/Nekodificador/status/2066930773823787400 — source: x/Nekodificador
- 2026-06-09 Nekodificador https://x.com/Nekodificador/status/2064436794725462497 — source: x/Nekodificador
- 2026-06-09 Nekodificador https://x.com/Nekodificador/status/2064396395964928084 — source: x/Nekodificador
- 2026-06-09 Nekodificador https://x.com/Nekodificador/status/2064396193568784730 — source: x/Nekodificador
- 2026-06-04 Nekodificador https://x.com/Nekodificador/status/2062519726736072958 — source: x/Nekodificador
- 2026-06-04 Nekodificador https://x.com/Nekodificador/status/2062489222422933799 — source: x/Nekodificador
- 2026-06-03 Nekodificador https://x.com/Nekodificador/status/2062244697733742840 — source: x/Nekodificador
- 2026-06-03 Nekodificador https://x.com/Nekodificador/status/2062185152382476492 — source: x/Nekodificador
- 2026-06-02 Nekodificador https://x.com/Nekodificador/status/2061836110062375065 — source: x/Nekodificador
- 2026-06-02 Nekodificador https://x.com/Nekodificador/status/2061824335233364165 — source: x/Nekodificador
- 2026-05-30 Nekodificador https://x.com/Nekodificador/status/2060767654885859585 — source: x/Nekodificador
- 2026-05-28 Nekodificador https://x.com/Nekodificador/status/2060001887403815011 — source: x/Nekodificador
- 2026-04-16 Nekodificador https://x.com/Nekodificador/status/2044843366588862754 — source: x/Nekodificador
- 2026-02-17 ReflctWillie https://x.com/ReflctWillie/status/2023673269560504775 — source: x/ReflctWillie
- 2026-02-16 ReflctWillie https://x.com/ReflctWillie/status/2023338494807167365 — source: x/ReflctWillie
- 2026-02-10 ReflctWillie https://x.com/ReflctWillie/status/2021161407069188219 — source: x/ReflctWillie
- 2026-02-09 ReflctWillie https://x.com/ReflctWillie/status/2020988532576473523 — source: x/ReflctWillie
- 2026-01-21 akatz_ai https://x.com/akatz_ai/status/2013851741695992309 — source: x/akatz_ai
- 2026-01-16 akatz_ai https://x.com/akatz_ai/status/2011957003657097272 — source: x/akatz_ai
- 2026-01-16 akatz_ai https://x.com/akatz_ai/status/2011956965648568518 — source: x/akatz_ai
- 2026-01-15 akatz_ai https://x.com/akatz_ai/status/2011949802909569193 — source: x/akatz_ai
- 2026-01-13 akatz_ai https://x.com/akatz_ai/status/2011184933877006373 — source: x/akatz_ai
- 2026-01-13 akatz_ai https://x.com/akatz_ai/status/2011184663453409441 — source: x/akatz_ai
- 2026-01-01 akatz_ai https://x.com/akatz_ai/status/2006584582611849601 — source: x/akatz_ai
- 2026-01-01 akatz_ai https://x.com/akatz_ai/status/2006583155390845304 — source: x/akatz_ai
- 2025-12-23 akatz_ai https://x.com/akatz_ai/status/2003374202477576464 — source: x/akatz_ai
- 2025-12-23 akatz_ai https://x.com/akatz_ai/status/2003373999951347865 — source: x/akatz_ai
- 2025-12-14 akatz_ai https://x.com/akatz_ai/status/2000057832159494209 — source: x/akatz_ai
- 2025-12-11 akatz_ai https://x.com/akatz_ai/status/1999262577751368034 — source: x/akatz_ai
- 2025-11-15 akatz_ai https://x.com/akatz_ai/status/1989833541291839662 — source: x/akatz_ai
- 2025-11-07 akatz_ai https://x.com/akatz_ai/status/1986653468145356848 — source: x/akatz_ai
- 2025-09-10 huggingface https://x.com/huggingface/status/1965829197903048794 — source: x/huggingface
- 2025-08-31 xieenze_jr https://x.com/xieenze_jr/status/1962183996886167774 — source: x/xieenze_jr
- 2025-08-20 huggingface https://x.com/huggingface/status/1958163027238223985 — source: x/huggingface
- 2025-08-20 huggingface https://x.com/huggingface/status/1958163029331181683 — source: x/huggingface
- 2025-08-20 xieenze_jr https://x.com/xieenze_jr/status/1957987963956301922 — source: x/xieenze_jr
- 2025-08-19 xieenze_jr https://x.com/xieenze_jr/status/1957953981730439642 — source: x/xieenze_jr
- 2025-08-14 huggingface https://x.com/huggingface/status/1956062776134095262 — source: x/huggingface
- 2025-08-05 huggingface https://x.com/huggingface/status/1952808813213696216 — source: x/huggingface
- 2025-08-05 huggingface https://x.com/huggingface/status/1952783810220741033 — source: x/huggingface
- 2025-08-01 xieenze_jr https://x.com/xieenze_jr/status/1951131171955572790 — source: x/xieenze_jr
- 2025-07-24 xieenze_jr https://x.com/xieenze_jr/status/1948480817379864749 — source: x/xieenze_jr
- 2025-07-12 huggingface https://x.com/huggingface/status/1944155602583691492 — source: x/huggingface
- 2025-06-26 huggingface https://x.com/huggingface/status/1938061024411951375 — source: x/huggingface
- 2025-06-04 huggingface https://x.com/huggingface/status/1930343480573997189 — source: x/huggingface
- 2025-04-30 huggingface https://x.com/huggingface/status/1917593993891684416 — source: x/huggingface
- 2025-04-30 huggingface https://x.com/huggingface/status/1917592519526998304 — source: x/huggingface
- 2024-04-22 huggingface https://x.com/huggingface/status/1782555634799448516 — source: x/huggingface
- 2024-04-22 huggingface https://x.com/huggingface/status/1782555633050345684 — source: x/huggingface
- 2024-04-12 huggingface https://x.com/huggingface/status/1778847929295679713 — source: x/huggingface
- 2024-03-24 huggingface https://x.com/huggingface/status/1772012375123612148 — source: x/huggingface
- 2024-03-18 huggingface https://x.com/huggingface/status/1769755868436783123 — source: x/huggingface
- 2024-03-13 huggingface https://x.com/huggingface/status/1767871145800237198 — source: x/huggingface
- 2024-03-10 huggingface https://x.com/huggingface/status/1766839995162083593 — source: x/huggingface
- 2024-03-03 huggingface https://x.com/huggingface/status/1764389608119230835 — source: x/huggingface
- 2024-02-29 huggingface https://x.com/huggingface/status/1763027833855582457 — source: x/huggingface
- 2024-02-28 huggingface https://x.com/huggingface/status/1762954032312639702 — source: x/huggingface
- 2024-02-15 huggingface https://x.com/huggingface/status/1758138942052839451 — source: x/huggingface
- 2015-05-03 diodiogod https://x.com/diodiogod/status/594821340877598720 — source: x/diodiogod
- 2015-05-03 diodiogod https://x.com/diodiogod/status/594820263029575680 — source: x/diodiogod
- 2015-05-03 diodiogod https://x.com/diodiogod/status/594724502077972481 — source: x/diodiogod

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

weekly lab diff — cutoff 2026-11-30

======================================================================
[Qwen] top by lastModified: <<< FRESH
   *NEW* Qwen/Qwen4-35B-A3B-FP8  dl=62978  2026-12-04
   *NEW* Qwen/Qwen4-35B-A3B  dl=102783  2026-12-04
         Qwen/Qwen2-VL-2B-Instruct  dl=893632  2026-11-20
         Qwen/Qwen3.6-27B  dl=1891492  2026-11-20
         Qwen/Qwen3.5-27B  dl=1382171  2026-11-20
======================================================================
[MiniMaxAI] top by lastModified:
         MiniMaxAI/MiniMax-H3  dl=5474325  2026-11-24
         MiniMaxAI/MiniMax-M2  dl=92503  2026-11-19
         MiniMaxAI/MiniMax-M2.1  dl=12339  2026-11-19
         MiniMaxAI/MiniMax-M2.5  dl=178121  2026-11-19
         MiniMaxAI/MiniMax-M3  dl=376964  2026-11-19
======================================================================
[black-forest-labs] top by lastModified: <<< FRESH
   *NEW* black-forest-labs/flung-8b  dl=1456  2026-12-04
         black-forest-labs/FLUX.1-schnell  dl=299625  2026-11-19
         black-forest-labs/FLUX.1-schnell-onnx  dl=0  2026-11-19
         black-forest-labs/FLUX.1-dev  dl=330224  2026-11-19
         black-forest-labs/FLUX.1-Fill-dev  dl=50135  2026-11-19
======================================================================
[meta-llama] top by lastModified:
         meta-llama/Prompt-Guard-86M  dl=20650  2025-11-12
         meta-llama/Meta-Llama-3-8B-Instruct  dl=540249  2025-06-18
         meta-llama/Meta-Llama-3-70B-Instruct  dl=49050  2025-06-18
         meta-llama/Llama-4-Maverick-17B-128E-Instruct  dl=20845  2025-05-22
         meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8  dl=5565  2025-05-22
======================================================================
[stabilityai] top by lastModified: <<< FRESH
   *NEW* stabilityai/stable-diffusion-3.5-medium_m1.0_npu  dl=0  2026-11-30
   *NEW* stabilityai/sdxl-base_m1.0_npu  dl=0  2026-11-30
   *NEW* stabilityai/sdxl-turbo_m1.0_npu  dl=0  2026-11-30
   *NEW* stabilityai/stable-diffusion-3.5-medium-amdnpu  dl=0  2026-11-30
   *NEW* stabilityai/stable-diffusion-3-medium-amdnpu  dl=74  2026-11-30
======================================================================
[mistralai] top by lastModified: <<< FRESH
   *NEW* mistralai/Mistral-Multimodal-Embed-1B  dl=7498  2026-12-01
   *NEW* mistralai/Voxtral-Mini-4B-Realtime-Arabic  dl=2961  2026-12-01
         mistralai/Mistral-Small-4-119B-2603-eagle  dl=505  2026-11-24
         mistralai/Leanstral-2603  dl=193  2026-11-24
         mistralai/Leanstral-1.5-119B-A6B  dl=911  2026-11-24
======================================================================
[deepseek-ai] top by lastModified:
         deepseek-ai/DeepSeek-V4.1-Flash-1017  dl=534811  2026-11-10
         deepseek-ai/DeepSeek-V4.1-Flash  dl=573699  2026-10-16
         deepseek-ai/DeepSeek-V4-Flash-Vision-Exp  dl=20676  2026-09-01
         deepseek-ai/DeepSeek-V4-Pro-0813  dl=38198  2026-08-13
         deepseek-ai/DeepSeek-V4-Flash-0731  dl=919876  2026-08-01
======================================================================
[facebook] top by lastModified: <<< FRESH
   *NEW* facebook/OMol25  dl=0  2026-12-04
   *NEW* facebook/ActionMesh  dl=255  2026-12-02
   *NEW* facebook/MobileLLM-R2-2.5B-base  dl=20  2026-12-01
   *NEW* facebook/MobileLLM-R2-2.5B  dl=210  2026-12-01
   *NEW* facebook/DeFormer  dl=0  2026-12-01
======================================================================
[fishaudio] top by lastModified:
         fishaudio/drama-3  dl=97913  2026-10-29
         fishaudio/drama-3-int4  dl=10778  2026-10-14
         fishaudio/s2-pro  dl=33498  2026-03-11
         fishaudio/s1-mini  dl=2488  2026-02-06
         fishaudio/fish-speech-1.5  dl=6317  2025-03-25
======================================================================
[Comfy-Org] top by lastModified: <<< FRESH
   *NEW* Comfy-Org/BiRefNet-v2  dl=654  2026-12-05
   *NEW* Comfy-Org/Ming-Image  dl=364078  2026-12-02
         Comfy-Org/Pixal3D  dl=1263062  2026-11-29
         Comfy-Org/SeedVR2  dl=1061131  2026-11-29
         Comfy-Org/Qwen3.8-27B  dl=62329  2026-11-25
======================================================================
[Lightricks] top by lastModified: <<< FRESH
   *NEW* Lightricks/LTX-2.5-Diffusers  dl=41301  2026-11-30
         Lightricks/LTX-2.5-Pre-Trained  dl=202  2026-11-26
         Lightricks/LTX-2.3-22b-IC-LoRA-Deblur  dl=2229  2026-11-26
         Lightricks/LTX-2.5-22b-IC-LoRA-Colorization  dl=158615  2026-11-26
         Lightricks/LTX-2.3-22b-IC-LoRA-Clean-Plate  dl=4029  2026-11-26
======================================================================
[meituan-longcat] top by lastModified:
         meituan-longcat/LongCat-Video-Avatar-1.6  dl=9359  2026-11-13
         meituan-longcat/LongCat-Next  dl=842  2026-11-12
         meituan-longcat/LongCat-2.5-W4A4  dl=1267  2026-11-10
         meituan-longcat/LongCat-2.5  dl=5473  2026-11-10
         meituan-longcat/LongCat-Flash-Lite-Sparse  dl=995  2026-08-04
======================================================================
[Wan-AI] top by lastModified:
         Wan-AI/Wan2.2-Animate-2-14B-Diffusers  dl=33868  2026-08-13
         Wan-AI/Wan2.2-Animate-2-14B-Distilled-Diffusers  dl=17628  2026-08-13
         Wan-AI/Wan2.2-Animate-2-14B  dl=0  2026-08-09
         Wan-AI/Wan-Dancer-14B  dl=5804  2026-07-17
         Wan-AI/Wan2.2-Animate-14B-Diffusers  dl=3591  2025-11-13
======================================================================
[google] top by lastModified: <<< FRESH
   *NEW* google/medgemma-2-26B-A4B-it  dl=5446  2026-12-03
   *NEW* google/medgemma-2-E4B-it  dl=4575  2026-12-03
   *NEW* google/cellgemma-e4b  dl=14517  2026-12-01
         google/timesfm-3.0-pytorch  dl=304116  2026-11-27
         google/diffusiongemma-26B-A4B-it  dl=271375  2026-11-16
======================================================================
[tencent] top by lastModified: <<< FRESH
   *NEW* tencent/WeMM-Decision-35B-A3B  dl=0  2026-12-06
   *NEW* tencent/WeMM-Decision-27B  dl=0  2026-12-06
   *NEW* tencent/WeMM-Decision-9B  dl=0  2026-12-06
   *NEW* tencent/WeMM-Decision-4B  dl=0  2026-12-06
   *NEW* tencent/Hy-Embodied-Apexio-1.0-s-umt5  dl=0  2026-12-03
======================================================================
[nvidia] top by lastModified: <<< FRESH
   *NEW* nvidia/Nemotron-Labs-Sigma-distill-8B-nfe16  dl=1981  2026-12-06
   *NEW* nvidia/Nemotron-Labs-Sigma-distill-8B-nfe8  dl=2077  2026-12-06
   *NEW* nvidia/Nemotron-Labs-Sigma-distill-8B-nfe4  dl=1834  2026-12-06
   *NEW* nvidia/Nemotron-Labs-Sigma-distill-8B-nfe2  dl=1667  2026-12-06
   *NEW* nvidia/Nemotron-Labs-Sigma-distill-3B-nfe16  dl=1582  2026-12-06

## 2026-12-08 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 21; hf trending: 4; hf downloads: 1; datasets: 2; civitai: 2; x: 334
# Weekly watch — 2026-12-08
Window: last 2 day(s) (2026-12-07 .. 2026-12-08)

## Reddit — 21 posts with 50+ upvotes

- **583** t3_1yb4d32 (2026-12-07) https://i.redd.it/ikhb2rwoi65i1.png
- **549** t3_1y9610l (2026-12-07) https://v.redd.it/mr7pwe8njq4i1
- **476** t3_1ydbzor (2026-12-07) https://i.redd.it/7vw1ldda2p5i1.png
- **457** t3_1y9l0p7 (2026-12-07) https://www.reddit.com/r/StableDiffusion/comments/1y9l0p7/philip_emanuel_weidmann_also_known_as_the/
- **406** t3_1ycpsqz (2026-12-07) https://v.redd.it/oz2fc8ka0k5i1
- **397** t3_1yedmpg (2026-12-07) https://v.redd.it/41esnpt9iy5i1
- **361** t3_1yafojs (2026-12-07) https://v.redd.it/lxdtm686m05i1
- **253** t3_1yb1vdy (2026-12-07) https://i.redd.it/56nijlji265i1.png
- **218** t3_1y9o6m9 (2026-12-07) https://www.reddit.com/gallery/1y9o6m9
- **206** t3_1y9a9jr (2026-12-07) https://i.redd.it/76n8x85ykr4i1.png
- **206** t3_1ydeavv (2026-12-07) https://i.redd.it/uz3u2oworp5i1.gif
- **190** award_free_heartwarming (2026-12-07) https://www.reddit.com/r/StableDiffusion/comments/1yasmlj/i_made_qwen_omni_model_free_to_download_people/
- **183** t3_1ye6nd5 (2026-12-07) https://www.reddit.com/gallery/1ye6nd5
- **173** t3_1y9s51l (2026-12-07) https://sitback.tv/riverside-news
- **153** t3_1yaifqd (2026-12-07) https://huggingface.co/baidu/Unlimited-SVG
- **139** t3_1ycr3p2 (2026-12-07) https://v.redd.it/dwijkzypak5i1
- **127** t3_1ya19pz (2026-12-07) https://v.redd.it/yykxdy1oqx4i1
- **73** t3_1yagq13 (2026-12-07) https://www.reddit.com/r/comfyui/comments/1yagq13/comfyui_v0470/
- **60** t3_1yd6ctz (2026-12-07) https://www.reddit.com/r/comfyui/comments/1yd6ctz/i_benchmarked_every_8step_minimax_h3_merge_the/
- **59** t3_1ya91y1 (2026-12-07) https://www.reddit.com/r/comfyui/comments/1ya91y1/new_decoding_without_a_decoder_dwd_implementation/
- **57** t3_1yaunnt (2026-12-07) https://www.reddit.com/gallery/1yaunnt

## HuggingFace trending models — 4

- ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (likes 527, downloads 0) https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (likes 338, downloads 88533) https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (likes 313, downloads 777324) https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- CohereLabs/cohere-transcribe-2.0 (likes 200, downloads 10) https://huggingface.co/CohereLabs/cohere-transcribe-2.0

## HuggingFace top-download models — 1

- unsloth/Qwen4-35B-A3B-GGUF (downloads 11246009) https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF

## HuggingFace trending datasets — 2

- LiquidAI/audio-fc https://huggingface.co/datasets/LiquidAI/audio-fc
- PrevisWorld/PrevisWorld https://huggingface.co/datasets/PrevisWorld/PrevisWorld

## X accounts — 334

- Wed Sep 18 SD_Tutorial https://x.com/SD_Tutorial/status/1836313282845573281 — source: x/SD_Tutorial
- Wed Sep 03 Machinedelusion https://x.com/Machinedelusion/status/1963030969918640637 — source: x/Machinedelusion
- Wed Oct 02 akatz_ai https://x.com/akatz_ai/status/1841620459038679070 — source: x/akatz_ai
- Wed Oct 02 akatz_ai https://x.com/akatz_ai/status/1841335548385841339 — source: x/akatz_ai
- Wed Nov 25 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125694207197110560 — source: x/GoogleDeepMind
- Wed Nov 23 rainisto https://x.com/rainisto/status/1595411295708250113 — source: x/rainisto
- Wed May 29 Machinedelusion https://x.com/Machinedelusion/status/1795671259361181866 — source: x/Machinedelusion
- Wed May 17 huggingface https://x.com/huggingface/status/1658846950958018560 — source: x/huggingface
- Wed May 12 huggingface https://x.com/huggingface/status/1392503426978881536 — source: x/huggingface
- Wed May 10 huggingface https://x.com/huggingface/status/1656334778407297027 — source: x/huggingface
- Wed Mar 31 huggingface https://x.com/huggingface/status/1377273424641466370 — source: x/huggingface
- Wed Mar 29 huggingface https://x.com/huggingface/status/1641029818635493382 — source: x/huggingface
- Wed Jun 05 Machinedelusion https://x.com/Machinedelusion/status/1798341624168358147 — source: x/Machinedelusion
- Wed Jun 05 Machinedelusion https://x.com/Machinedelusion/status/1798174245857775938 — source: x/Machinedelusion
- Wed Jul 24 SD_Tutorial https://x.com/SD_Tutorial/status/1816030835180724367 — source: x/SD_Tutorial
- Wed Jul 19 huggingface https://x.com/huggingface/status/1681758402995798016 — source: x/huggingface
- Wed Feb 05 rainisto https://x.com/rainisto/status/1887017268803997763 — source: x/rainisto
- Wed Dec 21 rainisto https://x.com/rainisto/status/1605609728314429440 — source: x/rainisto
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128248771276341728 — source: x/GoogleDeepMind
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128176062198661539 — source: x/GoogleDeepMind
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128176059686248660 — source: x/GoogleDeepMind
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128087112587370863 — source: x/GoogleDeepMind
- Wed Aug 17 rainisto https://x.com/rainisto/status/1559851212899581953 — source: x/rainisto
- Wed Aug 14 Machinedelusion https://x.com/Machinedelusion/status/1823856367129780742 — source: x/Machinedelusion
- Tue Sep 20 huggingface https://x.com/huggingface/status/1572160942611333121 — source: x/huggingface
- Tue Sep 03 SD_Tutorial https://x.com/SD_Tutorial/status/1831000043752665225 — source: x/SD_Tutorial
- Tue Oct 25 rainisto https://x.com/rainisto/status/1584879548529020929 — source: x/rainisto
- Tue Nov 26 akatz_ai https://x.com/akatz_ai/status/1861336691891707953 — source: x/akatz_ai
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125371062880022536 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125328724380049900 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125311868168515603 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125286872134111495 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125286866496671873 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125205629128077598 — source: x/GoogleDeepMind
- Tue Nov 24 GoogleDeepMind https://x.com/GoogleDeepMind/status/2125201709852934598 — source: x/GoogleDeepMind
- Tue Nov 01 rainisto https://x.com/rainisto/status/1587355512001134592 — source: x/rainisto
- Tue Mar 25 rainisto https://x.com/rainisto/status/1904620022816780517 — source: x/rainisto
- Tue Mar 25 Machinedelusion https://x.com/Machinedelusion/status/1904459587488563393 — source: x/Machinedelusion
- Tue Jul 23 Machinedelusion https://x.com/Machinedelusion/status/1815780013263990788 — source: x/Machinedelusion
- Tue Feb 25 rainisto https://x.com/rainisto/status/1894459724331929979 — source: x/rainisto
- Tue Dec 26 SD_Tutorial https://x.com/SD_Tutorial/status/1739747772704936210 — source: x/SD_Tutorial
- Tue Dec 01 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127810443485851867 — source: x/GoogleDeepMind
- Tue Dec 01 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127810446451421617 — source: x/GoogleDeepMind
- Tue Aug 27 akatz_ai https://x.com/akatz_ai/status/1828253870285623415 — source: x/akatz_ai
- Tue Aug 12 Machinedelusion https://x.com/Machinedelusion/status/1955377488122744839 — source: x/Machinedelusion
- Tue Aug 11 huggingface https://x.com/huggingface/status/1293240692924452864 — source: x/huggingface
- Thu Sep 28 huggingface https://x.com/huggingface/status/1707462309805977877 — source: x/huggingface
- Thu Sep 26 akatz_ai https://x.com/akatz_ai/status/1839229009235783701 — source: x/akatz_ai
- Thu Sep 12 rainisto https://x.com/rainisto/status/1834144098334196167 — source: x/rainisto
- Thu Oct 05 rainisto https://x.com/rainisto/status/1709901053053854097 — source: x/rainisto
- Thu Nov 19 huggingface https://x.com/huggingface/status/1329247231669653506 — source: x/huggingface
- Thu Nov 17 Machinedelusion https://x.com/Machinedelusion/status/1593326111705931779 — source: x/Machinedelusion
- Thu May 14 huggingface https://x.com/huggingface/status/1260942644286537728 — source: x/huggingface
- Thu May 12 huggingface https://x.com/huggingface/status/1524783489593360385 — source: x/huggingface
- Thu Mar 21 Machinedelusion https://x.com/Machinedelusion/status/1770643322790715536 — source: x/Machinedelusion
- Thu Mar 11 huggingface https://x.com/huggingface/status/1370031155261607936 — source: x/huggingface
- Thu Mar 07 SD_Tutorial https://x.com/SD_Tutorial/status/1765640773771366484 — source: x/SD_Tutorial
- Thu Feb 27 Machinedelusion https://x.com/Machinedelusion/status/1894904886686257521 — source: x/Machinedelusion
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128562411980423406 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128562410038399436 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128537845342130452 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128536778009108496 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128281145846399263 — source: x/GoogleDeepMind
- Thu Aug 22 Machinedelusion https://x.com/Machinedelusion/status/1826757096710570213 — source: x/Machinedelusion
- Thu Aug 15 Machinedelusion https://x.com/Machinedelusion/status/1824138204834140431 — source: x/Machinedelusion
- Thu Apr 20 huggingface https://x.com/huggingface/status/1649102507837210641 — source: x/huggingface
- Thu Apr 18 SD_Tutorial https://x.com/SD_Tutorial/status/1780894618126778815 — source: x/SD_Tutorial
- Thu Apr 09 huggingface https://x.com/huggingface/status/1248269342896197635 — source: x/huggingface
- Thu Apr 04 SD_Tutorial https://x.com/SD_Tutorial/status/1775797055837069451 — source: x/SD_Tutorial
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1848126717082083438 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1848126701844177120 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847847985150873738 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847845208282583378 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847843216466301412 — source: x/akatz_ai
- Sun Oct 16 rainisto https://x.com/rainisto/status/1581702751452508160 — source: x/rainisto
- Sun Oct 01 Machinedelusion https://x.com/Machinedelusion/status/1708381472120578514 — source: x/Machinedelusion
- Sun Nov 17 Machinedelusion https://x.com/Machinedelusion/status/1858113087091433858 — source: x/Machinedelusion
- Sun Nov 07 rainisto https://x.com/rainisto/status/1457460619863527430 — source: x/rainisto
- Sun Nov 02 Machinedelusion https://x.com/Machinedelusion/status/1984860284541157852 — source: x/Machinedelusion
- Sun May 05 SD_Tutorial https://x.com/SD_Tutorial/status/1787150769524748710 — source: x/SD_Tutorial
- Sun Jul 07 Machinedelusion https://x.com/Machinedelusion/status/1809885928435122238 — source: x/Machinedelusion
- Sun Jul 07 SD_Tutorial https://x.com/SD_Tutorial/status/1809860015274226094 — source: x/SD_Tutorial
- Sun Jan 08 rainisto https://x.com/rainisto/status/1612227073363386368 — source: x/rainisto
- Sun Dec 06 ComfyUI https://x.com/ComfyUI/status/2129612670701912100 — source: x/ComfyUI
- Sun Aug 21 Machinedelusion https://x.com/Machinedelusion/status/1561493901420142592 — source: x/Machinedelusion
- Sun Apr 14 SD_Tutorial https://x.com/SD_Tutorial/status/1779577486197899339 — source: x/SD_Tutorial
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847513457253613768 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847484806436667822 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847443630027325529 — source: x/akatz_ai
- Sat Oct 12 akatz_ai https://x.com/akatz_ai/status/1845249823588426041 — source: x/akatz_ai
- Sat Oct 07 Machinedelusion https://x.com/Machinedelusion/status/1710604448840745419 — source: x/Machinedelusion
- Sat Nov 30 rainisto https://x.com/rainisto/status/1862922415275159730 — source: x/rainisto
- Sat Nov 23 rainisto https://x.com/rainisto/status/1860284587974213699 — source: x/rainisto
- Sat Nov 01 Machinedelusion https://x.com/Machinedelusion/status/1984590760600354999 — source: x/Machinedelusion
- Sat May 04 SD_Tutorial https://x.com/SD_Tutorial/status/1786656890060935311 — source: x/SD_Tutorial
- Sat Mar 02 SD_Tutorial https://x.com/SD_Tutorial/status/1763955260890980663 — source: x/SD_Tutorial
- Sat Jun 29 SD_Tutorial https://x.com/SD_Tutorial/status/1806980345855984059 — source: x/SD_Tutorial
- Sat Jun 15 SD_Tutorial https://x.com/SD_Tutorial/status/1801978512481411327 — source: x/SD_Tutorial
- Sat Jul 09 rainisto https://x.com/rainisto/status/1545836794440290304 — source: x/rainisto
- Sat Jan 27 SD_Tutorial https://x.com/SD_Tutorial/status/1751306222618497178 — source: x/SD_Tutorial
- Sat Jan 27 SD_Tutorial https://x.com/SD_Tutorial/status/1751175255262171204 — source: x/SD_Tutorial
- Sat Jan 13 SD_Tutorial https://x.com/SD_Tutorial/status/1746085013299319016 — source: x/SD_Tutorial
- Sat Feb 03 rainisto https://x.com/rainisto/status/1753754640171126905 — source: x/rainisto
- Sat Dec 05 ComfyUI https://x.com/ComfyUI/status/2129102724449149116 — source: x/ComfyUI
- Sat Aug 17 akatz_ai https://x.com/akatz_ai/status/1824899125525323893 — source: x/akatz_ai
- Sat Aug 03 SD_Tutorial https://x.com/SD_Tutorial/status/1819614008036806992 — source: x/SD_Tutorial
- Mon Sep 25 Machinedelusion https://x.com/Machinedelusion/status/1706244542922686826 — source: x/Machinedelusion
- Mon Sep 16 SD_Tutorial https://x.com/SD_Tutorial/status/1835719701172756592 — source: x/SD_Tutorial
- Mon Nov 30 rainisto https://x.com/rainisto/status/2127517672812511236 — source: x/rainisto
- Mon Nov 30 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127447570523820439 — source: x/GoogleDeepMind
- Mon Nov 23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2124959312606818597 — source: x/GoogleDeepMind
- Mon Nov 23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2124911075875258776 — source: x/GoogleDeepMind
- Mon Nov 18 rainisto https://x.com/rainisto/status/1858381959254188537 — source: x/rainisto
- Mon May 15 huggingface https://x.com/huggingface/status/1658054038879870977 — source: x/huggingface
- Mon May 09 huggingface https://x.com/huggingface/status/1523660456061116416 — source: x/huggingface
- Mon Mar 11 SD_Tutorial https://x.com/SD_Tutorial/status/1767117952074080402 — source: x/SD_Tutorial
- Mon Jun 17 rainisto https://x.com/rainisto/status/1802706250393678156 — source: x/rainisto
- Mon Jun 14 huggingface https://x.com/huggingface/status/1404467270332583936 — source: x/huggingface
- Mon Jun 09 rainisto https://x.com/rainisto/status/1932108597493948661 — source: x/rainisto
- Mon Jul 22 Machinedelusion https://x.com/Machinedelusion/status/1815480411402977494 — source: x/Machinedelusion
- Mon Jul 15 SD_Tutorial https://x.com/SD_Tutorial/status/1812873026675048662 — source: x/SD_Tutorial
- Mon Jul 08 SD_Tutorial https://x.com/SD_Tutorial/status/1810402970246484066 — source: x/SD_Tutorial
- Mon Feb 08 huggingface https://x.com/huggingface/status/1358842776000098304 — source: x/huggingface
- Mon Dec 23 Machinedelusion https://x.com/Machinedelusion/status/1871270382592045365 — source: x/Machinedelusion
- Mon Dec 12 rainisto https://x.com/rainisto/status/1602232675493978113 — source: x/rainisto
- Mon Aug 28 huggingface https://x.com/huggingface/status/1696090134309974362 — source: x/huggingface
- Mon Aug 15 rainisto https://x.com/rainisto/status/1559107726420152320 — source: x/rainisto
- Mon Apr 21 rainisto https://x.com/rainisto/status/1914337433182744878 — source: x/rainisto
- Fri Sep 16 rainisto https://x.com/rainisto/status/1570791805180088323 — source: x/rainisto
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847423650649031120 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847374689339142509 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847374687384527209 — source: x/akatz_ai
- Fri May 22 huggingface https://x.com/huggingface/status/1263850138595987457 — source: x/huggingface
- Fri May 10 SD_Tutorial https://x.com/SD_Tutorial/status/1789008373750321400 — source: x/SD_Tutorial
- Fri Jun 21 Machinedelusion https://x.com/Machinedelusion/status/1803959435150397769 — source: x/Machinedelusion
- Fri Feb 14 huggingface https://x.com/huggingface/status/1228419396932177922 — source: x/huggingface
- Fri Dec 04 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128949248779833491 — source: x/GoogleDeepMind
- Fri Aug 23 Machinedelusion https://x.com/Machinedelusion/status/1827060227969314887 — source: x/Machinedelusion
- Fri Apr 12 SD_Tutorial https://x.com/SD_Tutorial/status/1778691095410696585 — source: x/SD_Tutorial
- Fri Apr 05 SD_Tutorial https://x.com/SD_Tutorial/status/1776349038348238968 — source: x/SD_Tutorial
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127402191417917653 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127402186879668619 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127340532741644393 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127321360523567116 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127310336940523528 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127298145277415697 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127245186422198694 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127245183045840903 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127222253347840431 — source: x/PixelAigc
- 2026-11-30 PixelAigc https://x.com/PixelAigc/status/2127194093268975916 — source: x/PixelAigc
- 2026-11-29 PixelAigc https://x.com/PixelAigc/status/2127061784901402686 — source: x/PixelAigc
- 2026-11-29 PixelAigc https://x.com/PixelAigc/status/2127061555598811553 — source: x/PixelAigc
- 2026-11-29 PixelAigc https://x.com/PixelAigc/status/2126976183011328378 — source: x/PixelAigc
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126763809423675649 — source: x/Machinedelusion
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126724550964424895 — source: x/Machinedelusion
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126560177524748772 — source: x/Machinedelusion
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126520707618156850 — source: x/Machinedelusion
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126502084849942751 — source: x/Machinedelusion
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126482958945010040 — source: x/Machinedelusion
- 2026-11-28 Machinedelusion https://x.com/Machinedelusion/status/2126468330425114948 — source: x/Machinedelusion
- 2026-11-27 Machinedelusion https://x.com/Machinedelusion/status/2126460309661524361 — source: x/Machinedelusion
- 2026-11-27 Machinedelusion https://x.com/Machinedelusion/status/2126456400578850976 — source: x/Machinedelusion
- 2026-11-27 Machinedelusion https://x.com/Machinedelusion/status/2126439170411290778 — source: x/Machinedelusion
- 2026-11-26 Machinedelusion https://x.com/Machinedelusion/status/2125795931916476485 — source: x/Machinedelusion
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125618357743620576 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125618357743620576 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125536163859689744 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125490675315867893 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125463224707645644 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125463224707645644 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125381696715669968 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125381696715669968 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125367256318443602 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125367256318443602 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125363081220071633 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125363081220071633 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125290350394671607 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125290350394671607 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125259049377862000 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125259049377862000 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125258766199427199 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125258766199427199 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125252227057258958 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125252227057258958 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125172571868139983 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125172571868139983 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125157524534084011 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125108827184124035 — source: x/PixelAigc
- 2026-11-19 Machinedelusion https://x.com/Machinedelusion/status/2123259216890614158 — source: x/Machinedelusion
- 2026-11-19 Machinedelusion https://x.com/Machinedelusion/status/2123221468142260527 — source: x/Machinedelusion
- 2026-11-18 Machinedelusion https://x.com/Machinedelusion/status/2123177679679615063 — source: x/Machinedelusion
- 2026-11-18 Machinedelusion https://x.com/Machinedelusion/status/2123139930868404623 — source: x/Machinedelusion
- 2026-11-18 Machinedelusion https://x.com/Machinedelusion/status/2123100672405217396 — source: x/Machinedelusion
- 2026-11-18 Machinedelusion https://x.com/Machinedelusion/status/2122937806557450373 — source: x/Machinedelusion
- 2026-11-18 Machinedelusion https://x.com/Machinedelusion/status/2122896830564274431 — source: x/Machinedelusion
- 2026-11-18 Machinedelusion https://x.com/Machinedelusion/status/2122859080427475137 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122815292602458225 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122777542964789598 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122738284677706111 — source: x/Machinedelusion
- 2026-11-06 SD_Tutorial https://x.com/SD_Tutorial/status/2118615774277578855 — source: x/SD_Tutorial
- 2026-11-06 SD_Tutorial https://x.com/SD_Tutorial/status/2118614850964439178 — source: x/SD_Tutorial
- 2026-11-05 SD_Tutorial https://x.com/SD_Tutorial/status/2118446917986496669 — source: x/SD_Tutorial
- 2026-11-04 ComfyUI https://x.com/ComfyUI/status/2118018004051177611 — source: x/ComfyUI
- 2026-11-04 ComfyUI https://x.com/ComfyUI/status/2118017992084893785 — source: x/ComfyUI
- 2026-11-03 ComfyUI https://x.com/ComfyUI/status/2117736947175301277 — source: x/ComfyUI
- 2026-11-03 ComfyUI https://x.com/ComfyUI/status/2117736935171227812 — source: x/ComfyUI
- 2026-11-03 SD_Tutorial https://x.com/SD_Tutorial/status/2117520590823383413 — source: x/SD_Tutorial
- 2026-11-03 SD_Tutorial https://x.com/SD_Tutorial/status/2117517871593226637 — source: x/SD_Tutorial
- 2026-11-02 ComfyUI https://x.com/ComfyUI/status/2117365364384248194 — source: x/ComfyUI
- 2026-11-02 ComfyUI https://x.com/ComfyUI/status/2117304159544471599 — source: x/ComfyUI
- 2026-11-02 ComfyUI https://x.com/ComfyUI/status/2117303312680968692 — source: x/ComfyUI
- 2026-11-01 SD_Tutorial https://x.com/SD_Tutorial/status/2116945869329338610 — source: x/SD_Tutorial
- 2026-11-01 SD_Tutorial https://x.com/SD_Tutorial/status/2116943323776901401 — source: x/SD_Tutorial
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116387291744882747 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116387279891788203 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116321841560330729 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116321837634527355 — source: x/ComfyUI
- 2026-10-30 SD_Tutorial https://x.com/SD_Tutorial/status/2116204382870204472 — source: x/SD_Tutorial
- 2026-10-30 SD_Tutorial https://x.com/SD_Tutorial/status/2116200059562041748 — source: x/SD_Tutorial
- 2026-10-28 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115476072556814586 — source: x/BennyDaBall_OG
- 2026-10-28 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115446191345246707 — source: x/BennyDaBall_OG
- 2026-10-28 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115445573587251655 — source: x/BennyDaBall_OG
- 2026-10-27 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115084757239300291 — source: x/BennyDaBall_OG
- 2026-10-27 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115084654877266141 — source: x/BennyDaBall_OG
- 2026-10-27 SD_Tutorial https://x.com/SD_Tutorial/status/2114990274569204210 — source: x/SD_Tutorial
- 2026-10-27 SD_Tutorial https://x.com/SD_Tutorial/status/2114987194062713085 — source: x/SD_Tutorial
- 2026-10-24 SD_Tutorial https://x.com/SD_Tutorial/status/2114070325482922156 — source: x/SD_Tutorial
- 2026-10-24 SD_Tutorial https://x.com/SD_Tutorial/status/2114057105279955118 — source: x/SD_Tutorial
- 2026-10-24 SD_Tutorial https://x.com/SD_Tutorial/status/2114050067405644274 — source: x/SD_Tutorial
- 2026-10-23 SD_Tutorial https://x.com/SD_Tutorial/status/2113554926303584682 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113367686310989838 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113360655915069758 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113356802540888072 — source: x/SD_Tutorial
- 2026-09-30 GoogleDeepMind https://x.com/GoogleDeepMind/status/2105388084154056939 — source: x/GoogleDeepMind
- 2026-09-30 GoogleDeepMind https://x.com/GoogleDeepMind/status/2105388087367127256 — source: x/GoogleDeepMind
- 2026-09-24 runwayml https://x.com/runwayml/status/2103170293179048296 — source: x/runwayml
- 2026-09-24 runwayml https://x.com/runwayml/status/2103117694761378277 — source: x/runwayml
- 2026-09-24 runwayml https://x.com/runwayml/status/2103117692941296110 — source: x/runwayml
- 2026-09-23 runwayml https://x.com/runwayml/status/2102834721340211571 — source: x/runwayml
- 2026-09-23 runwayml https://x.com/runwayml/status/2102834722636194141 — source: x/runwayml
- 2026-09-23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2102781530867126505 — source: x/GoogleDeepMind
- 2026-09-23 GoogleDeepMind https://x.com/GoogleDeepMind/status/2102781533274734801 — source: x/GoogleDeepMind
- 2026-09-23 runwayml https://x.com/runwayml/status/2102751601077498061 — source: x/runwayml
- 2026-09-17 GoogleDeepMind https://x.com/GoogleDeepMind/status/2100586763341222176 — source: x/GoogleDeepMind
- 2026-09-17 GoogleDeepMind https://x.com/GoogleDeepMind/status/2100586760036143330 — source: x/GoogleDeepMind
- 2026-09-15 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099907447313899684 — source: x/GoogleDeepMind
- 2026-09-15 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099907440422830269 — source: x/GoogleDeepMind
- 2026-09-14 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099575049929802053 — source: x/GoogleDeepMind
- 2026-09-13 rainisto https://x.com/rainisto/status/2099029382878646330 — source: x/rainisto
- 2026-09-12 rainisto https://x.com/rainisto/status/2098758080481705992 — source: x/rainisto
- 2026-09-12 rainisto https://x.com/rainisto/status/2098758077130428678 — source: x/rainisto
- 2026-09-12 rainisto https://x.com/rainisto/status/2098663336229339235 — source: x/rainisto
- 2026-09-12 rainisto https://x.com/rainisto/status/2098661650798698885 — source: x/rainisto
- 2026-09-11 rainisto https://x.com/rainisto/status/2098483970245558781 — source: x/rainisto
- 2026-09-11 runwayml https://x.com/runwayml/status/2098451477308067875 — source: x/runwayml
- 2026-09-11 runwayml https://x.com/runwayml/status/2098451478910280002 — source: x/runwayml
- 2026-09-11 runwayml https://x.com/runwayml/status/2098409692196438435 — source: x/runwayml
- 2026-09-11 runwayml https://x.com/runwayml/status/2098409679974228275 — source: x/runwayml
- 2026-09-10 runwayml https://x.com/runwayml/status/2098165164713636283 — source: x/runwayml
- 2026-09-10 rainisto https://x.com/rainisto/status/2097996339753701690 — source: x/rainisto
- 2026-09-09 rainisto https://x.com/rainisto/status/2097775187743670462 — source: x/rainisto
- 2026-09-09 rainisto https://x.com/rainisto/status/2097731256737730893 — source: x/rainisto
- 2026-09-09 rainisto https://x.com/rainisto/status/2097534642781884825 — source: x/rainisto
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095196708254658820 — source: x/GoogleDeepMind
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095196704769237137 — source: x/GoogleDeepMind
- 2026-08-19 MiniMax_AI https://x.com/MiniMax_AI/status/2090213667593945549 — source: x/MiniMax_AI
- 2026-08-19 MiniMax_AI https://x.com/MiniMax_AI/status/2090213667593945549 — source: x/MiniMax_AI
- 2026-08-19 MiniMax_AI https://x.com/MiniMax_AI/status/2090207945221112256 — source: x/MiniMax_AI
- 2026-08-19 MiniMax_AI https://x.com/MiniMax_AI/status/2090207945221112256 — source: x/MiniMax_AI
- 2026-08-19 MiniMax_AI https://x.com/MiniMax_AI/status/2090189053388108166 — source: x/MiniMax_AI
- 2026-08-19 MiniMax_AI https://x.com/MiniMax_AI/status/2090189053388108166 — source: x/MiniMax_AI
- 2026-08-19 MiniMax_AI https://x.com/MiniMax_AI/status/2090098441200517416 — source: x/MiniMax_AI
- 2026-08-19 MiniMax_AI https://x.com/MiniMax_AI/status/2090098441200517416 — source: x/MiniMax_AI
- 2026-08-18 MiniMax_AI https://x.com/MiniMax_AI/status/2089792270879142353 — source: x/MiniMax_AI
- 2026-08-18 MiniMax_AI https://x.com/MiniMax_AI/status/2089792270879142353 — source: x/MiniMax_AI
- 2026-08-17 MiniMax_AI https://x.com/MiniMax_AI/status/2089421390374138178 — source: x/MiniMax_AI
- 2026-08-17 MiniMax_AI https://x.com/MiniMax_AI/status/2089421390374138178 — source: x/MiniMax_AI
- 2026-08-17 MiniMax_AI https://x.com/MiniMax_AI/status/2089420340728610890 — source: x/MiniMax_AI
- 2026-08-17 MiniMax_AI https://x.com/MiniMax_AI/status/2089420340728610890 — source: x/MiniMax_AI
- 2026-08-15 MiniMax_AI https://x.com/MiniMax_AI/status/2088558801909866526 — source: x/MiniMax_AI
- 2026-08-15 MiniMax_AI https://x.com/MiniMax_AI/status/2088558801909866526 — source: x/MiniMax_AI
- 2026-08-13 MiniMax_AI https://x.com/MiniMax_AI/status/2088011156845961447 — source: x/MiniMax_AI
- 2026-08-13 MiniMax_AI https://x.com/MiniMax_AI/status/2088011156845961447 — source: x/MiniMax_AI
- 2026-06-16 Nekodificador https://x.com/Nekodificador/status/2066930773823787400 — source: x/Nekodificador
- 2026-06-09 Nekodificador https://x.com/Nekodificador/status/2064436794725462497 — source: x/Nekodificador
- 2026-06-09 Nekodificador https://x.com/Nekodificador/status/2064396395964928084 — source: x/Nekodificador
- 2026-06-09 Nekodificador https://x.com/Nekodificador/status/2064396193568784730 — source: x/Nekodificador
- 2026-06-04 Nekodificador https://x.com/Nekodificador/status/2062519726736072958 — source: x/Nekodificador
- 2026-06-04 Nekodificador https://x.com/Nekodificador/status/2062489222422933799 — source: x/Nekodificador
- 2026-06-03 Nekodificador https://x.com/Nekodificador/status/2062244697733742840 — source: x/Nekodificador
- 2026-06-03 Nekodificador https://x.com/Nekodificador/status/2062185152382476492 — source: x/Nekodificador
- 2026-06-02 Nekodificador https://x.com/Nekodificador/status/2061836110062375065 — source: x/Nekodificador
- 2026-06-02 Nekodificador https://x.com/Nekodificador/status/2061824335233364165 — source: x/Nekodificador
- 2026-05-30 Nekodificador https://x.com/Nekodificador/status/2060767654885859585 — source: x/Nekodificador
- 2026-05-28 Nekodificador https://x.com/Nekodificador/status/2060001887403815011 — source: x/Nekodificador
- 2026-04-20 Nekodificador https://x.com/Nekodificador/status/2046251804527116523 — source: x/Nekodificador
- 2026-02-17 ReflctWillie https://x.com/ReflctWillie/status/2023673269560504775 — source: x/ReflctWillie
- 2026-02-17 ReflctWillie https://x.com/ReflctWillie/status/2023673269560504775 — source: x/ReflctWillie
- 2026-02-16 ReflctWillie https://x.com/ReflctWillie/status/2023338494807167365 — source: x/ReflctWillie
- 2026-02-10 ReflctWillie https://x.com/ReflctWillie/status/2021161407069188219 — source: x/ReflctWillie
- 2026-02-09 ReflctWillie https://x.com/ReflctWillie/status/2020988532576473523 — source: x/ReflctWillie
- 2026-01-21 akatz_ai https://x.com/akatz_ai/status/2013851741695992309 — source: x/akatz_ai
- 2026-01-16 akatz_ai https://x.com/akatz_ai/status/2011957003657097272 — source: x/akatz_ai
- 2026-01-16 akatz_ai https://x.com/akatz_ai/status/2011956965648568518 — source: x/akatz_ai
- 2026-01-15 akatz_ai https://x.com/akatz_ai/status/2011949802909569193 — source: x/akatz_ai
- 2026-01-13 akatz_ai https://x.com/akatz_ai/status/2011184933877006373 — source: x/akatz_ai
- 2026-01-13 akatz_ai https://x.com/akatz_ai/status/2011184663453409441 — source: x/akatz_ai
- 2026-01-01 akatz_ai https://x.com/akatz_ai/status/2006584582611849601 — source: x/akatz_ai
- 2026-01-01 akatz_ai https://x.com/akatz_ai/status/2006583155390845304 — source: x/akatz_ai
- 2025-12-23 akatz_ai https://x.com/akatz_ai/status/2003374202477576464 — source: x/akatz_ai
- 2025-12-23 akatz_ai https://x.com/akatz_ai/status/2003373999951347865 — source: x/akatz_ai
- 2025-12-14 akatz_ai https://x.com/akatz_ai/status/2000057832159494209 — source: x/akatz_ai
- 2025-12-11 akatz_ai https://x.com/akatz_ai/status/1999262577751368034 — source: x/akatz_ai
- 2025-11-15 akatz_ai https://x.com/akatz_ai/status/1989833541291839662 — source: x/akatz_ai
- 2025-11-07 akatz_ai https://x.com/akatz_ai/status/1986653468145356848 — source: x/akatz_ai
- 2025-09-10 huggingface https://x.com/huggingface/status/1965829197903048794 — source: x/huggingface
- 2025-08-31 xieenze_jr https://x.com/xieenze_jr/status/1962183996886167774 — source: x/xieenze_jr
- 2025-08-20 huggingface https://x.com/huggingface/status/1958163027238223985 — source: x/huggingface
- 2025-08-20 huggingface https://x.com/huggingface/status/1958163029331181683 — source: x/huggingface
- 2025-08-20 xieenze_jr https://x.com/xieenze_jr/status/1957987963956301922 — source: x/xieenze_jr
- 2025-08-19 xieenze_jr https://x.com/xieenze_jr/status/1957953981730439642 — source: x/xieenze_jr
- 2025-08-14 huggingface https://x.com/huggingface/status/1956062776134095262 — source: x/huggingface
- 2025-08-05 huggingface https://x.com/huggingface/status/1952808813213696216 — source: x/huggingface
- 2025-08-05 huggingface https://x.com/huggingface/status/1952783810220741033 — source: x/huggingface
- 2025-08-01 xieenze_jr https://x.com/xieenze_jr/status/1951131171955572790 — source: x/xieenze_jr
- 2025-07-24 xieenze_jr https://x.com/xieenze_jr/status/1948480817379864749 — source: x/xieenze_jr
- 2025-07-12 huggingface https://x.com/huggingface/status/1944155602583691492 — source: x/huggingface
- 2025-06-26 huggingface https://x.com/huggingface/status/1938061024411951375 — source: x/huggingface
- 2025-06-04 huggingface https://x.com/huggingface/status/1930343480573997189 — source: x/huggingface
- 2025-04-30 huggingface https://x.com/huggingface/status/1917593993891684416 — source: x/huggingface
- 2025-04-30 huggingface https://x.com/huggingface/status/1917592519526998304 — source: x/huggingface
- 2015-05-03 diodiogod https://x.com/diodiogod/status/594821340877598720 — source: x/diodiogod
- 2015-05-03 diodiogod https://x.com/diodiogod/status/594820263029575680 — source: x/diodiogod
- 2015-05-03 diodiogod https://x.com/diodiogod/status/594724502077972481 — source: x/diodiogod

## Civitai — 2 items (hot/newest/ComfyWorkflows/new LoRAs)

- (comfyworkflows) 2905208 (downloads 959) https://civitai.com/models/2905208
- (comfyworkflows) 2905208 (downloads 957) https://civitai.com/models/2905208

## 2026-12-09 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 0; hf trending: 7; hf downloads: 0; datasets: 3; civitai: 1; x: 138
# Weekly watch — 2026-12-09
Window: last 2 day(s) (2026-12-08 .. 2026-12-09)

## Reddit — 0 posts with 50+ upvotes

NONE CAPTURED in window — Reddit sources walled (see digest logs). Daily run retries automatically.

## HuggingFace trending models — 7

- SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (likes 453, downloads 2251329) https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (likes 373, downloads 2251329) https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- GensPI/Vidu-S3 (likes 304, downloads 0) https://huggingface.co/GensPI/Vidu-S3
- SC117/Qwen4-35B-A3B-abliterated-Strata (likes 287, downloads 331329) https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- CohereLabs/cohere-transcribe-2.0-nano (likes 235, downloads 2871) https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- GensPI/Vidu-S3 (likes 204, downloads 0) https://huggingface.co/GensPI/Vidu-S3
- CohereLabs/cohere-transcribe-2.0 (likes 200, downloads 10) https://huggingface.co/CohereLabs/cohere-transcribe-2.0

## HuggingFace top-download models — 0


## HuggingFace trending datasets — 3

- PrevisWorld/PrevisWorld https://huggingface.co/datasets/PrevisWorld/PrevisWorld
- actava/verticalexploit https://huggingface.co/datasets/actava/verticalexploit
- r3nzsec/air-ds-2026-001-artex-mizan-chain https://huggingface.co/datasets/r3nzsec/air-ds-2026-001-artex-mizan-chain

## X accounts — 138

- Wed Oct 02 akatz_ai https://x.com/akatz_ai/status/1841620459038679070 — source: x/akatz_ai
- Wed Oct 02 akatz_ai https://x.com/akatz_ai/status/1841335548385841339 — source: x/akatz_ai
- Tue Nov 26 akatz_ai https://x.com/akatz_ai/status/1861336691891707953 — source: x/akatz_ai
- Tue Aug 27 akatz_ai https://x.com/akatz_ai/status/1828253870285623415 — source: x/akatz_ai
- Thu Sep 26 akatz_ai https://x.com/akatz_ai/status/1839229009235783701 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1848126717082083438 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1848126701844177120 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847847985150873738 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847845208282583378 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847843216466301412 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847513457253613768 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847484806436667822 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847443630027325529 — source: x/akatz_ai
- Sat Oct 12 akatz_ai https://x.com/akatz_ai/status/1845249823588426041 — source: x/akatz_ai
- Sat Aug 17 akatz_ai https://x.com/akatz_ai/status/1824899125525323893 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847423650649031120 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847374689339142509 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847374687384527209 — source: x/akatz_ai
- 2026-11-27 PixelAigc https://x.com/PixelAigc/status/2126169825525526963 — source: x/PixelAigc
- 2026-11-27 PixelAigc https://x.com/PixelAigc/status/2126169171730002046 — source: x/PixelAigc
- 2026-11-27 PixelAigc https://x.com/PixelAigc/status/2126159674592592098 — source: x/PixelAigc
- 2026-11-27 PixelAigc https://x.com/PixelAigc/status/2126111473214833082 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125975935719715303 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125940742518681943 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125940739293216834 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125933959242731952 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125933959242731952 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125881953362833544 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125881953362833544 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125738201088495946 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125738204263514516 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125738201088495946 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125738204263514516 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125618357743620576 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125617188895895693 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125617188895895693 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125536163859689744 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125536160969797839 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125536160969797839 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125490675315867893 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125463224707645644 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125381696715669968 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125367256318443602 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125363081220071633 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125290350394671607 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125259049377862000 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125258766199427199 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125252227057258958 — source: x/PixelAigc
- 2026-11-24 PixelAigc https://x.com/PixelAigc/status/2125172571868139983 — source: x/PixelAigc
- 2026-11-19 Machinedelusion https://x.com/Machinedelusion/status/2123540067629089236 — source: x/Machinedelusion
- 2026-11-19 Machinedelusion https://x.com/Machinedelusion/status/2123502318796566588 — source: x/Machinedelusion
- 2026-11-19 Machinedelusion https://x.com/Machinedelusion/status/2123463060103090213 — source: x/Machinedelusion
- 2026-11-19 Machinedelusion https://x.com/Machinedelusion/status/2123259216890614158 — source: x/Machinedelusion
- 2026-11-19 Machinedelusion https://x.com/Machinedelusion/status/2123221468142260527 — source: x/Machinedelusion
- 2026-11-18 Machinedelusion https://x.com/Machinedelusion/status/2123177679679615063 — source: x/Machinedelusion
- 2026-11-18 Machinedelusion https://x.com/Machinedelusion/status/2123139930868404623 — source: x/Machinedelusion
- 2026-11-18 Machinedelusion https://x.com/Machinedelusion/status/2123100672405217396 — source: x/Machinedelusion
- 2026-11-18 Machinedelusion https://x.com/Machinedelusion/status/2122937806557450373 — source: x/Machinedelusion
- 2026-11-18 Machinedelusion https://x.com/Machinedelusion/status/2122896830564274431 — source: x/Machinedelusion
- 2026-11-18 Machinedelusion https://x.com/Machinedelusion/status/2122859080427475137 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122815292602458225 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122777542964789598 — source: x/Machinedelusion
- 2026-11-17 Machinedelusion https://x.com/Machinedelusion/status/2122738284677706111 — source: x/Machinedelusion
- 2026-11-11 MaxLiu09 https://x.com/MaxLiu09/status/2120393150120575107 — source: x/MaxLiu09
- 2026-11-11 MaxLiu09 https://x.com/MaxLiu09/status/2120373545213833301 — source: x/MaxLiu09
- 2026-11-09 MaxLiu09 https://x.com/MaxLiu09/status/2119630343745740951 — source: x/MaxLiu09
- 2026-11-09 MaxLiu09 https://x.com/MaxLiu09/status/2119626608873287770 — source: x/MaxLiu09
- 2026-11-09 MaxLiu09 https://x.com/MaxLiu09/status/2119612245504364772 — source: x/MaxLiu09
- 2026-11-09 MaxLiu09 https://x.com/MaxLiu09/status/2119608318343954937 — source: x/MaxLiu09
- 2026-11-07 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2119203791249498209 — source: x/BennyDaBall_OG
- 2026-11-07 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2119145738848579975 — source: x/BennyDaBall_OG
- 2026-11-07 MaxLiu09 https://x.com/MaxLiu09/status/2119110531529527604 — source: x/MaxLiu09
- 2026-11-06 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2118754456892215322 — source: x/BennyDaBall_OG
- 2026-11-06 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2118753451446354276 — source: x/BennyDaBall_OG
- 2026-11-05 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2118476702800281869 — source: x/BennyDaBall_OG
- 2026-11-05 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2118472181747220682 — source: x/BennyDaBall_OG
- 2026-11-04 ComfyUI https://x.com/ComfyUI/status/2118104539022909691 — source: x/ComfyUI
- 2026-11-04 ComfyUI https://x.com/ComfyUI/status/2118018004051177611 — source: x/ComfyUI
- 2026-11-04 ComfyUI https://x.com/ComfyUI/status/2118017992084893785 — source: x/ComfyUI
- 2026-11-03 ComfyUI https://x.com/ComfyUI/status/2117736947175301277 — source: x/ComfyUI
- 2026-11-03 ComfyUI https://x.com/ComfyUI/status/2117736935171227812 — source: x/ComfyUI
- 2026-11-02 ComfyUI https://x.com/ComfyUI/status/2117365364384248194 — source: x/ComfyUI
- 2026-11-02 ComfyUI https://x.com/ComfyUI/status/2117304159544471599 — source: x/ComfyUI
- 2026-11-02 ComfyUI https://x.com/ComfyUI/status/2117303312680968692 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116387291744882747 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116387279891788203 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116321841560330729 — source: x/ComfyUI
- 2026-10-31 ComfyUI https://x.com/ComfyUI/status/2116321837634527355 — source: x/ComfyUI
- 2026-10-27 SD_Tutorial https://x.com/SD_Tutorial/status/2114993194882806151 — source: x/SD_Tutorial
- 2026-10-27 SD_Tutorial https://x.com/SD_Tutorial/status/2114993194882806151 — source: x/SD_Tutorial
- 2026-10-27 SD_Tutorial https://x.com/SD_Tutorial/status/2114990274569204210 — source: x/SD_Tutorial
- 2026-10-27 SD_Tutorial https://x.com/SD_Tutorial/status/2114987194062713085 — source: x/SD_Tutorial
- 2026-10-24 SD_Tutorial https://x.com/SD_Tutorial/status/2114070325482922156 — source: x/SD_Tutorial
- 2026-10-24 SD_Tutorial https://x.com/SD_Tutorial/status/2114057105279955118 — source: x/SD_Tutorial
- 2026-10-24 SD_Tutorial https://x.com/SD_Tutorial/status/2114050067405644274 — source: x/SD_Tutorial
- 2026-10-23 SD_Tutorial https://x.com/SD_Tutorial/status/2113554926303584682 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113367686310989838 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113360655915069758 — source: x/SD_Tutorial
- 2026-10-22 SD_Tutorial https://x.com/SD_Tutorial/status/2113356802540888072 — source: x/SD_Tutorial
- 2026-09-11 runwayml https://x.com/runwayml/status/2098451477308067875 — source: x/runwayml
- 2026-09-11 runwayml https://x.com/runwayml/status/2098451478910280002 — source: x/runwayml
- 2026-09-11 runwayml https://x.com/runwayml/status/2098409692196438435 — source: x/runwayml
- 2026-09-11 runwayml https://x.com/runwayml/status/2098409679974228275 — source: x/runwayml
- 2026-09-10 runwayml https://x.com/runwayml/status/2098165164713636283 — source: x/runwayml
- 2026-09-03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095528015778164838 — source: x/GoogleDeepMind
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095196708254658820 — source: x/GoogleDeepMind
- 2026-09-02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095196704769237137 — source: x/GoogleDeepMind
- 2026-08-19 MiniMax_AI https://x.com/MiniMax_AI/status/2090213667593945549 — source: x/MiniMax_AI
- 2026-08-19 MiniMax_AI https://x.com/MiniMax_AI/status/2090207945221112256 — source: x/MiniMax_AI
- 2026-08-19 MiniMax_AI https://x.com/MiniMax_AI/status/2090189053388108166 — source: x/MiniMax_AI
- 2026-08-19 MiniMax_AI https://x.com/MiniMax_AI/status/2090098441200517416 — source: x/MiniMax_AI
- 2026-08-18 MiniMax_AI https://x.com/MiniMax_AI/status/2089792270879142353 — source: x/MiniMax_AI
- 2026-08-17 MiniMax_AI https://x.com/MiniMax_AI/status/2089421390374138178 — source: x/MiniMax_AI
- 2026-08-17 MiniMax_AI https://x.com/MiniMax_AI/status/2089420340728610890 — source: x/MiniMax_AI
- 2026-08-15 MiniMax_AI https://x.com/MiniMax_AI/status/2088558801909866526 — source: x/MiniMax_AI
- 2026-08-13 MiniMax_AI https://x.com/MiniMax_AI/status/2088011156845961447 — source: x/MiniMax_AI
- 2026-08-11 MiniMax_AI https://x.com/MiniMax_AI/status/2087326474114384381 — source: x/MiniMax_AI
- 2026-08-11 MiniMax_AI https://x.com/MiniMax_AI/status/2087326474114384381 — source: x/MiniMax_AI
- 2026-08-11 MiniMax_AI https://x.com/MiniMax_AI/status/2087084610547319058 — source: x/MiniMax_AI
- 2026-08-11 MiniMax_AI https://x.com/MiniMax_AI/status/2087084610547319058 — source: x/MiniMax_AI
- 2026-08-11 MiniMax_AI https://x.com/MiniMax_AI/status/2087012624831860798 — source: x/MiniMax_AI
- 2026-08-11 MiniMax_AI https://x.com/MiniMax_AI/status/2087012624831860798 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086940119324565748 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086940119324565748 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086724681219068006 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086724681219068006 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086685611835245038 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086685611835245038 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086685565722984842 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086685565722984842 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086678799329136969 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086678799329136969 — source: x/MiniMax_AI
- 2026-08-09 MiniMax_AI https://x.com/MiniMax_AI/status/2086253149308997637 — source: x/MiniMax_AI
- 2026-08-09 MiniMax_AI https://x.com/MiniMax_AI/status/2086253149308997637 — source: x/MiniMax_AI
- 2026-08-09 MiniMax_AI https://x.com/MiniMax_AI/status/2086253065657790895 — source: x/MiniMax_AI
- 2026-08-09 MiniMax_AI https://x.com/MiniMax_AI/status/2086253065657790895 — source: x/MiniMax_AI
- 2026-04-20 Nekodificador https://x.com/Nekodificador/status/2046251804527116523 — source: x/Nekodificador
- 2026-02-17 ReflctWillie https://x.com/ReflctWillie/status/2023673269560504775 — source: x/ReflctWillie

## Civitai — 1 items (hot/newest/ComfyWorkflows/new LoRAs)

- (comfyworkflows) 2905208 (downloads 959) https://civitai.com/models/2905208

## 2026-12-10 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 119; hf trending: 8; hf downloads: 0; datasets: 4; civitai: 0; x: 254
# Weekly watch — 2026-12-10
Window: last 2 day(s) (2026-12-09 .. 2026-12-10)

## Reddit — 119 posts with 50+ upvotes

- **1247** t3_1yg37j3 (2026-12-09) https://www.anthropic.com/news/100k-context-windows?trk=public_post_comment-text
- **1013** t3_1yguy2b (2026-12-10) https://v.redd.it/qpbd7fmrdk6i1
- **776** t3_1ygmx0q (2026-12-10) https://v.redd.it/ndul5pqogi6i1
- **679** t3_1yg3fu4 (2026-12-09) https://v.redd.it/4d9ytojwhd6i1
- **564** t3_1yfyfsd (2026-12-09) https://v.redd.it/t4roush8hc6i1
- **544** t3_1ygm0ac (2026-12-10) https://v.redd.it/ktonrh2j5i6i1
- **534** t3_1ydbzor (2026-12-09) https://i.redd.it/7vw1ldda2p5i1.png
- **468** t3_1yg6iiq (2026-12-10) https://www.yahoo.com/news/politics/articles/19-23-senators-questioned-nvidia-184301002.html
- **461** t3_1yg1q2u (2026-12-09) https://v.redd.it/iu1uo95t5d6i1
- **440** t3_1yf04xk (2026-12-09) https://www.reddit.com/r/LocalLLaMA/comments/1yf04xk/use_summaries_please_its_exhausting_to_read_ai/
- **378** t3_1yeebol (2026-12-09) https://www.reddit.com/r/LocalLLaMA/comments/1yeebol/i_asked_my_director_of_ai_if_he_wanted_me_to/
- **366** t3_1yf9q51 (2026-12-09) https://arstechnica.com/security/2026/11/a-leaky-ai-supply-chain-is-exposing-secret-user-data-at-an-alarming-rate/
- **353** t3_1ygtymg (2026-12-10) https://github.com/QwenLM/open-computer-use/pull/9/changes
- **325** t3_1ycylh7 (2026-12-09) https://i.redd.it/p52ggvyyrl5i1.jpeg
- **310** t3_1yfceun (2026-12-09) https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/discussions/14
- **306** t3_1ygv5tj (2026-12-10) https://www.reddit.com/gallery/1ygv5tj
- **285** t3_1yfmvfj (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1yfmvfj/qwen435b_q4_k_xl_first_impressions_with_heavy/
- **280** t3_1yfmvfj (2026-12-09) https://www.reddit.com/r/LocalLLaMA/comments/1yfmvfj/qwen435b_q4_k_xl_first_impressions_with_heavy/
- **252** t3_1yf7f1y (2026-12-09) https://www.reddit.com/r/LocalLLaMA/comments/1yf7f1y/youve_been_on_this_sub_too_long/
- **252** t3_1yf7f1y (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1yf7f1y/youve_been_on_this_sub_too_long/
- **241** award_free_heartwarming (2026-12-09) https://v.redd.it/c442e437vg6i1
- **237** t3_1ygype8 (2026-12-10) https://www.reddit.com/gallery/1ygype8
- **231** t3_1ygn8me (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1ygn8me/what_harness_are_you_folks_using_with_qwen_4/
- **224** t3_1yfyt51 (2026-12-10) https://weightspacelabs.ai/theta/
- **217** t3_1yf38ub (2026-12-10) https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- **215** t3_1yf38ub (2026-12-09) https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- **215** t3_1ygl75v (2026-12-09) https://www.reddit.com/r/LocalLLaMA/comments/1ygl75v/should_we_ban_posts_with_ts_in_the_headline/
- **212** t3_1yfueao (2026-12-09) https://v.redd.it/98jpirdjeb6i1
- **210** t3_1yg3b1v (2026-12-09) https://www.reddit.com/r/LocalLLaMA/comments/1yg3b1v/ai_told_the_bbc_how_to_build_and_detonate_a_bomb/
- **209** t3_1yd8y76 (2026-12-10) https://www.reddit.com/gallery/1yd8y76
- **207** award_free_regret_2 (2026-12-10) https://www.the-independent.com/tech/microsoft-ai-warning-own-language-neutralise-b3098921.html
- **205** t3_1ycnndz (2026-12-09) https://www.reddit.com/gallery/1ycnndz
- **205** t3_1ycnndz (2026-12-10) https://www.reddit.com/gallery/1ycnndz
- **204** t3_1yfyt51 (2026-12-09) https://weightspacelabs.ai/theta/
- **200** t3_1yd8y76 (2026-12-09) https://www.reddit.com/gallery/1yd8y76
- **196** t3_1ye7p50 (2026-12-09) https://www.reddit.com/r/LocalLLaMA/comments/1ye7p50/whats_a_sidecar/
- **196** t3_1ye7p50 (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1ye7p50/whats_a_sidecar/
- **196** t3_1yf1dzw (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1yf1dzw/ngrams_are_very_compressible/
- **195** award_this_3 (2026-12-10) https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- **194** t3_1yf1dzw (2026-12-09) https://www.reddit.com/r/LocalLLaMA/comments/1yf1dzw/ngrams_are_very_compressible/
- **193** t3_1ygfp6u (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1ygfp6u/the_propaganda_coming_out_is_on_another_level/
- **192** award_obsessed_2 (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1ydxtgx/basalt_070_qwen435ba3b_up_to_1099_toks_struct/
- **191** award_obsessed_2 (2026-12-09) https://www.reddit.com/r/LocalLLaMA/comments/1ydxtgx/basalt_070_qwen435ba3b_up_to_1099_toks_struct/
- **191** t3_1yfxpi9 (2026-12-09) https://v.redd.it/tnkj21gn4c6i1
- **190** award_free_regret_2 (2026-12-09) https://www.the-independent.com/tech/microsoft-ai-warning-own-language-neutralise-b3098921.html
- **176** t3_1ye01cb (2026-12-10) https://v.redd.it/uqawp4auzu5i1
- **174** t3_1ye01cb (2026-12-09) https://v.redd.it/uqawp4auzu5i1
- **168** t3_1yg8ryg (2026-12-10) https://i.redd.it/bwon2z94le6i1.gif
- **166** t3_1yeplac (2026-12-10) https://v.redd.it/4hvggqkja16i1
- **164** t3_1yeplac (2026-12-09) https://v.redd.it/4hvggqkja16i1
- **164** t3_1ygw4bt (2026-12-10) https://www.reddit.com/gallery/1ygw4bt
- **158** t3_1yg38fp (2026-12-09) https://www.reddit.com/gallery/1yg38fp
- **153** t3_1yg5f7l (2026-12-09) https://www.reddit.com/r/LocalLLaMA/comments/1yg5f7l/huggingface_trending_models_are_infested_with/
- **144** t3_1yfnzdz (2026-12-10) https://v.redd.it/vu7wcjyeb96i1
- **141** t3_1ygxdha (2026-12-10) https://www.reddit.com/gallery/1ygxdha
- **134** t3_1ygctvo (2026-12-09) https://v.redd.it/ki58l8h4hf6i1
- **134** t3_1yguu47 (2026-12-10) https://v.redd.it/isreawlu6k6i1
- **119** t3_1yek6wo (2026-12-10) https://v.redd.it/y6x2w4tn306i1
- **118** t3_1yek6wo (2026-12-09) https://v.redd.it/y6x2w4tn306i1
- **116** t3_1ygpnpg (2026-12-10) https://kohsukeide.github.io/blog/posts/weight-edit-files/
- **116** t3_1yfef3z (2026-12-10) https://v.redd.it/nw9dprl4b76i1
- **114** t3_1yfef3z (2026-12-09) https://v.redd.it/nw9dprl4b76i1
- **114** t3_1yfu7tv (2026-12-09) https://v.redd.it/0c3pj6pfcb6i1
- **112** t3_1ygm0ac (2026-12-09) https://v.redd.it/ktonrh2j5i6i1
- **110** t3_1yfsp42 (2026-12-10) https://v.redd.it/f6jvdav3va6i1
- **106** t3_1ycq1qh (2026-12-10) https://huggingface.co/Qwen/Qwen4-35B-A3B
- **104** t3_1ycq1qh (2026-12-09) https://huggingface.co/Qwen/Qwen4-35B-A3B
- **104** t3_1ygjkau (2026-12-09) https://www.reddit.com/gallery/1ygjkau
- **100** t3_1ygsmv6 (2026-12-10) https://v.redd.it/58zad64sxj6i1
- **96** t3_1yfsp42 (2026-12-09) https://v.redd.it/f6jvdav3va6i1
- **94** t3_1ygvr9w (2026-12-10) https://www.reddit.com/gallery/1ygvr9w
- **93** t3_1ydoqjp (2026-12-09) https://www.reddit.com/r/StableDiffusion/comments/1ydoqjp/introducing_xeiron_a_new_quantization_method_that/
- **93** t3_1ydoqjp (2026-12-10) https://www.reddit.com/r/StableDiffusion/comments/1ydoqjp/introducing_xeiron_a_new_quantization_method_that/
- **88** t3_1ygv90w (2026-12-10) https://i.redd.it/ssdb7oh88j6i1.png
- **88** t3_1ydhjr6 (2026-12-10) https://v.redd.it/nqbg7ht4qq5i1
- **87** t3_1ygrmg7 (2026-12-10) https://www.bielik.ai/en/blog/bielik-11b-v32-reliable-tool-use-adjustable-reasoning-and-a-built-in-decision-model
- **85** t3_1yg6j2k (2026-12-09) https://v.redd.it/vmcswis34e6i1
- **85** t3_1yf6q0q (2026-12-10) https://www.reddit.com/gallery/1yf6q0q
- **84** t3_1ybzbaf (2026-12-09) https://v.redd.it/qo3msvf8md5i1
- **84** t3_1yewawi (2026-12-09) https://v.redd.it/t6cv2ze1236i1
- **84** t3_1yf6q0q (2026-12-09) https://www.reddit.com/gallery/1yf6q0q
- **84** t3_1ybzbaf (2026-12-10) https://v.redd.it/qo3msvf8md5i1
- **84** t3_1yewawi (2026-12-10) https://v.redd.it/t6cv2ze1236i1
- **79** t3_1yb01j6 (2026-12-09) https://www.reddit.com/gallery/1yb01j6
- **79** t3_1ycvrw2 (2026-12-09) https://i.redd.it/2a6zv4iy6l5i1.png
- **79** t3_1ydhjr6 (2026-12-09) https://v.redd.it/nqbg7ht4qq5i1
- **79** t3_1ycvrw2 (2026-12-10) https://i.redd.it/2a6zv4iy6l5i1.png
- **78** t3_1ygrvpw (2026-12-10) https://v.redd.it/zb07mg2zrj6i1
- **77** t3_1yfw2li (2026-12-10) https://v.redd.it/p9mq4rayvb6i1
- **76** t3_1yfw2li (2026-12-09) https://v.redd.it/p9mq4rayvb6i1
- **76** t3_1yd24a5 (2026-12-10) https://v.redd.it/pphdn4r2jm5i1
- **76** t3_1ydinfs (2026-12-10) https://v.redd.it/0jmbk3up0r5i1
- **75** t3_1yd24a5 (2026-12-09) https://v.redd.it/pphdn4r2jm5i1
- **75** t3_1yggu0k (2026-12-10) https://www.reddit.com/r/StableDiffusion/comments/1yggu0k/minimax_h3_how_are_you_guys_upscaling_videos/
- **73** t3_1ybdhs0 (2026-12-09) https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.47.0
- **73** t3_1yes2nj (2026-12-10) https://www.reddit.com/r/StableDiffusion/comments/1yes2nj/minimax_guide_is_the_hugest_unexplored_potential/
- **73** t3_1ygvn2q (2026-12-10) https://www.reddit.com/gallery/1ygvn2q
- **73** t3_1yfdn24 (2026-12-10) https://v.redd.it/wlsfdzgt376i1
- **72** t3_1yfzc9h (2026-12-09) https://www.reddit.com/gallery/1yfzc9h
- **72** t3_1ydinfs (2026-12-09) https://v.redd.it/0jmbk3up0r5i1
- **72** t3_1yguc6l (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1yguc6l/i_ported_strata_to_the_gtx_1080_ti_sm_61/
- **72** t3_1ydpidi (2026-12-10) https://v.redd.it/f1a03snrrr5i1
- **71** t3_1yes2nj (2026-12-09) https://www.reddit.com/r/StableDiffusion/comments/1yes2nj/minimax_guide_is_the_hugest_unexplored_potential/
- **71** t3_1ydpidi (2026-12-09) https://v.redd.it/f1a03snrrr5i1
- **71** t3_1yfdn24 (2026-12-09) https://v.redd.it/wlsfdzgt376i1
- **71** t3_1yg4y63 (2026-12-09) https://v.redd.it/rrdtm4bjsd6i1
- **71** t3_1ye3sjx (2026-12-10) https://v.redd.it/9jenjpwb1w5i1
- **69** t3_1ycr7i9 (2026-12-09) https://v.redd.it/454d2htdbk5i1
- **67** t3_1yft9dw (2026-12-09) https://v.redd.it/fgxnuzn6za6i1
- **66** t3_1yd6ctz (2026-12-09) https://www.reddit.com/r/comfyui/comments/1yd6ctz/i_benchmarked_every_8step_minimax_h3_merge_the/
- **65** t3_1ygc9fx (2026-12-10) https://v.redd.it/q3up40f2df6i1
- **61** t3_1ygddmn (2026-12-10) https://www.nytimes.com/2026/12/08/opinion/china-us-artificial-intelligence-cyberwarfare-encryption.html?unlocked_article_code=1.WlE.jp7Y.KX_K_D0OIuIE&smid=re-share
- **60** t3_1yfyx5u (2026-12-09) https://www.scientificamerican.com/article/anthropic-employee-claims-to-have-toppled-several-of-maths-most-famous-problems/
- **58** t3_1ygn31j (2026-12-10) https://i.redd.it/y6he7uojii6i1.png
- **55** t3_1yfxawl (2026-12-09) https://www.cnn.com/2026/12/08/tech/microsoft-ai-law?utm_medium=social&utm_campaign=missions&utm_source=reddit
- **54** t3_1yg9799 (2026-12-09) https://i.redd.it/guu71olhoe6i1.png
- **52** t3_1yed9jd (2026-12-09) https://v.redd.it/ljixzi57oy5i1
- **51** t3_1yggu0k (2026-12-09) https://www.reddit.com/r/StableDiffusion/comments/1yggu0k/minimax_h3_how_are_you_guys_upscaling_videos/
- **51** t3_1ygn0fe (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1ygn0fe/are_ai_safety_regulations_making_frontier_ai/

## HuggingFace trending models — 8

- PaddlePaddle/PaddleOCR-VL-1.8 (likes 696, downloads 41537) https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (likes 642, downloads 2935089) https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- jesdga/Qwen4-35B-A3B-Basalt (likes 511, downloads 2638902) https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- GensPI/Vidu-S3 (likes 472, downloads 0) https://huggingface.co/GensPI/Vidu-S3
- SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (likes 453, downloads 2251329) https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Nanbeige/Nanbeige4.3-3B (likes 451, downloads 8) https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GensPI/Vidu-S3 (likes 304, downloads 0) https://huggingface.co/GensPI/Vidu-S3
- CohereLabs/cohere-transcribe-2.0-nano (likes 235, downloads 2871) https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano

## HuggingFace top-download models — 0


## HuggingFace trending datasets — 4

- r3nzsec/air-ds-2026-001-artex-mizan-chain https://huggingface.co/datasets/r3nzsec/air-ds-2026-001-artex-mizan-chain
- ACERobotics/Kairos-Data https://huggingface.co/datasets/ACERobotics/Kairos-Data
- r3nzsec/air-ds-2026-001-artex-mizan-chain https://huggingface.co/datasets/r3nzsec/air-ds-2026-001-artex-mizan-chain
- weightspacelabs/theta-embeddings https://huggingface.co/datasets/weightspacelabs/theta-embeddings

## X accounts — 254

- Wed Sep 15 Nekodificador https://x.com/Nekodificador/status/1438140991014326273 — source: x/Nekodificador
- Wed Sep 11 MaxLiu09 https://x.com/MaxLiu09/status/1833919618169426285 — source: x/MaxLiu09
- Wed Oct 16 MaxLiu09 https://x.com/MaxLiu09/status/1846587660233834654 — source: x/MaxLiu09
- Wed Oct 02 akatz_ai https://x.com/akatz_ai/status/1841620459038679070 — source: x/akatz_ai
- Wed Oct 02 akatz_ai https://x.com/akatz_ai/status/1841335548385841339 — source: x/akatz_ai
- Wed Mar 05 MaxLiu09 https://x.com/MaxLiu09/status/1897237345625366738 — source: x/MaxLiu09
- Wed Jul 27 Nekodificador https://x.com/Nekodificador/status/1552325633933541383 — source: x/Nekodificador
- Wed Jan 15 MaxLiu09 https://x.com/MaxLiu09/status/1879509693728768432 — source: x/MaxLiu09
- Wed Jan 08 MaxLiu09 https://x.com/MaxLiu09/status/1877068560310079685 — source: x/MaxLiu09
- Wed Feb 28 Nekodificador https://x.com/Nekodificador/status/1762793259510677987 — source: x/Nekodificador
- Wed Apr 18 Nekodificador https://x.com/Nekodificador/status/986624052126208002 — source: x/Nekodificador
- Tue Nov 26 akatz_ai https://x.com/akatz_ai/status/1861336691891707953 — source: x/akatz_ai
- Tue Nov 05 Nekodificador https://x.com/Nekodificador/status/1191520710604275712 — source: x/Nekodificador
- Tue Jul 02 Nekodificador https://x.com/Nekodificador/status/1146152367810850817 — source: x/Nekodificador
- Tue Jan 21 MaxLiu09 https://x.com/MaxLiu09/status/1881565812550672576 — source: x/MaxLiu09
- Tue Feb 04 MaxLiu09 https://x.com/MaxLiu09/status/1886803757729767754 — source: x/MaxLiu09
- Tue Aug 27 akatz_ai https://x.com/akatz_ai/status/1828253870285623415 — source: x/akatz_ai
- Tue Aug 13 MaxLiu09 https://x.com/MaxLiu09/status/1823405213610639438 — source: x/MaxLiu09
- Tue Aug 13 MaxLiu09 https://x.com/MaxLiu09/status/1823363838831722729 — source: x/MaxLiu09
- Tue Aug 13 MaxLiu09 https://x.com/MaxLiu09/status/1823340308958007713 — source: x/MaxLiu09
- Thu Sep 26 akatz_ai https://x.com/akatz_ai/status/1839229009235783701 — source: x/akatz_ai
- Thu Nov 14 Nekodificador https://x.com/Nekodificador/status/1857157470776619422 — source: x/Nekodificador
- Thu Jan 16 MaxLiu09 https://x.com/MaxLiu09/status/1879935628978319680 — source: x/MaxLiu09
- Thu Jan 16 MaxLiu09 https://x.com/MaxLiu09/status/1879896119800664480 — source: x/MaxLiu09
- Thu Jan 09 MaxLiu09 https://x.com/MaxLiu09/status/1877378513835073619 — source: x/MaxLiu09
- Thu Jan 09 MaxLiu09 https://x.com/MaxLiu09/status/1877153914769781018 — source: x/MaxLiu09
- Sun Sep 01 MaxLiu09 https://x.com/MaxLiu09/status/1830065390983999763 — source: x/MaxLiu09
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1848126717082083438 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1848126701844177120 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847847985150873738 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847845208282583378 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847843216466301412 — source: x/akatz_ai
- Sun Nov 10 MaxLiu09 https://x.com/MaxLiu09/status/1855586336914157610 — source: x/MaxLiu09
- Sun May 12 Nekodificador https://x.com/Nekodificador/status/1127538810919763968 — source: x/Nekodificador
- Sun Feb 23 MaxLiu09 https://x.com/MaxLiu09/status/1893548672454910068 — source: x/MaxLiu09
- Sun Feb 09 MaxLiu09 https://x.com/MaxLiu09/status/1888604248285364308 — source: x/MaxLiu09
- Sun Aug 23 Nekodificador https://x.com/Nekodificador/status/1297604561780211712 — source: x/Nekodificador
- Sun Aug 04 MaxLiu09 https://x.com/MaxLiu09/status/1819914031911874805 — source: x/MaxLiu09
- Sat Sep 08 Nekodificador https://x.com/Nekodificador/status/1038413958208802816 — source: x/Nekodificador
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847513457253613768 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847484806436667822 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847443630027325529 — source: x/akatz_ai
- Sat Oct 12 akatz_ai https://x.com/akatz_ai/status/1845249823588426041 — source: x/akatz_ai
- Sat Mar 08 MaxLiu09 https://x.com/MaxLiu09/status/1898292979694997976 — source: x/MaxLiu09
- Sat Jul 21 Nekodificador https://x.com/Nekodificador/status/1020676141529657345 — source: x/Nekodificador
- Sat Aug 17 akatz_ai https://x.com/akatz_ai/status/1824899125525323893 — source: x/akatz_ai
- Sat Apr 05 MaxLiu09 https://x.com/MaxLiu09/status/1908371537540890950 — source: x/MaxLiu09
- Mon Sep 30 MaxLiu09 https://x.com/MaxLiu09/status/1840709441412632917 — source: x/MaxLiu09
- Mon Sep 09 Nekodificador https://x.com/Nekodificador/status/1171092200618414080 — source: x/Nekodificador
- Mon Oct 17 Nekodificador https://x.com/Nekodificador/status/788049671772143621 — source: x/Nekodificador
- Mon May 20 Nekodificador https://x.com/Nekodificador/status/1130433185848995840 — source: x/Nekodificador
- Mon May 02 Nekodificador https://x.com/Nekodificador/status/1521118421471084545 — source: x/Nekodificador
- Mon May 02 Nekodificador https://x.com/Nekodificador/status/1521109383685550080 — source: x/Nekodificador
- Mon May 02 Nekodificador https://x.com/Nekodificador/status/1521091715377029120 — source: x/Nekodificador
- Mon Mar 03 MaxLiu09 https://x.com/MaxLiu09/status/1896549105725522262 — source: x/MaxLiu09
- Mon Jun 19 Nekodificador https://x.com/Nekodificador/status/1670895914318278663 — source: x/Nekodificador
- Mon Jul 04 Nekodificador https://x.com/Nekodificador/status/749983501949165569 — source: x/Nekodificador
- Mon Jan 11 Nekodificador https://x.com/Nekodificador/status/1348726329982775297 — source: x/Nekodificador
- Mon Aug 15 Nekodificador https://x.com/Nekodificador/status/765197654250905600 — source: x/Nekodificador
- Mon Aug 12 MaxLiu09 https://x.com/MaxLiu09/status/1823039544624922992 — source: x/MaxLiu09
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847423650649031120 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847374689339142509 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847374687384527209 — source: x/akatz_ai
- Fri May 01 Nekodificador https://x.com/Nekodificador/status/1256213241191153667 — source: x/Nekodificador
- Fri Jul 29 Nekodificador https://x.com/Nekodificador/status/1552973438322622464 — source: x/Nekodificador
- Fri Jan 10 MaxLiu09 https://x.com/MaxLiu09/status/1877576877017030998 — source: x/MaxLiu09
- 2026-11-27 PixelAigc https://x.com/PixelAigc/status/2126169825525526963 — source: x/PixelAigc
- 2026-11-27 PixelAigc https://x.com/PixelAigc/status/2126169171730002046 — source: x/PixelAigc
- 2026-11-27 PixelAigc https://x.com/PixelAigc/status/2126159674592592098 — source: x/PixelAigc
- 2026-11-27 PixelAigc https://x.com/PixelAigc/status/2126111473214833082 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125975935719715303 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125940742518681943 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125940739293216834 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125933959242731952 — source: x/PixelAigc
- 2026-11-26 PixelAigc https://x.com/PixelAigc/status/2125881953362833544 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125738201088495946 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125738204263514516 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125617188895895693 — source: x/PixelAigc
- 2026-11-25 PixelAigc https://x.com/PixelAigc/status/2125536160969797839 — source: x/PixelAigc
- 2026-11-19 Machinedelusion https://x.com/Machinedelusion/status/2123540067629089236 — source: x/Machinedelusion
- 2026-11-19 Machinedelusion https://x.com/Machinedelusion/status/2123502318796566588 — source: x/Machinedelusion
- 2026-11-19 Machinedelusion https://x.com/Machinedelusion/status/2123463060103090213 — source: x/Machinedelusion
- 2026-11-11 MaxLiu09 https://x.com/MaxLiu09/status/2120393150120575107 — source: x/MaxLiu09
- 2026-11-11 MaxLiu09 https://x.com/MaxLiu09/status/2120373545213833301 — source: x/MaxLiu09
- 2026-11-09 MaxLiu09 https://x.com/MaxLiu09/status/2119630343745740951 — source: x/MaxLiu09
- 2026-11-09 MaxLiu09 https://x.com/MaxLiu09/status/2119626608873287770 — source: x/MaxLiu09
- 2026-11-09 MaxLiu09 https://x.com/MaxLiu09/status/2119612245504364772 — source: x/MaxLiu09
- 2026-11-09 MaxLiu09 https://x.com/MaxLiu09/status/2119608318343954937 — source: x/MaxLiu09
- 2026-11-07 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2119203791249498209 — source: x/BennyDaBall_OG
- 2026-11-07 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2119145738848579975 — source: x/BennyDaBall_OG
- 2026-11-07 MaxLiu09 https://x.com/MaxLiu09/status/2119110531529527604 — source: x/MaxLiu09
- 2026-11-06 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2118754456892215322 — source: x/BennyDaBall_OG
- 2026-11-06 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2118753451446354276 — source: x/BennyDaBall_OG
- 2026-11-05 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2118476702800281869 — source: x/BennyDaBall_OG
- 2026-11-05 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2118472181747220682 — source: x/BennyDaBall_OG
- 2026-10-27 SD_Tutorial https://x.com/SD_Tutorial/status/2114993194882806151 — source: x/SD_Tutorial
- 2026-09-03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095528015778164838 — source: x/GoogleDeepMind
- 2026-08-11 MiniMax_AI https://x.com/MiniMax_AI/status/2087326474114384381 — source: x/MiniMax_AI
- 2026-08-11 MiniMax_AI https://x.com/MiniMax_AI/status/2087084610547319058 — source: x/MiniMax_AI
- 2026-08-11 MiniMax_AI https://x.com/MiniMax_AI/status/2087012624831860798 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086940119324565748 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086724681219068006 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086685611835245038 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086685565722984842 — source: x/MiniMax_AI
- 2026-08-10 MiniMax_AI https://x.com/MiniMax_AI/status/2086678799329136969 — source: x/MiniMax_AI
- 2026-08-09 MiniMax_AI https://x.com/MiniMax_AI/status/2086253149308997637 — source: x/MiniMax_AI
- 2026-08-09 MiniMax_AI https://x.com/MiniMax_AI/status/2086253065657790895 — source: x/MiniMax_AI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2115860474533466477 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2117361804351328520 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118104527228583982 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118104539022909691 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118403948117643322 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118752259442184394 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118752271286907152 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118774852119405001 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118774863871816003 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2119528573539320147 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2119846927424713070 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2119847172401475966 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2119853717021511934 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2119862775971566041 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2120202226010583298 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2120220407496397211 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2120223082132754673 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2120236417536368841 — source: x/ComfyUI
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095528012791902536 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095528015778164838 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097325048109384166 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097325050919596469 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097756121582743931 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097756126829764886 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2098417966647808219 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099575049929802053 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099575262807478493 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099907440422830269 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099907447313899684 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2100586760036143330 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2100586763341222176 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2102781530867126505 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2102781533274734801 — source: x/GoogleDeepMind
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2097006566696444363 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2097397295348346895 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2097397434548937055 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2098064142947033474 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2098214090099556548 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2099381310733328784 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2099536367508402480 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2099642910853788051 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2100026646665568596 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2100348155955183861 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2100792780494889194 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2100800958729220505 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2100928718541853038 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2100930515058753830 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2102797754724757552 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2102993504041599271 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2104079819881517400 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2104256406786547800 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2105345755590644058 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2105352603542720675 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2105361931750306044 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2105372414557516212 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2105832011319648681 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2106117690041712697 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2106118482765213889 — source: x/MiniMax_AI
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2125940739293216834 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2125940742518681943 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2125975935719715303 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126111473214833082 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126159674592592098 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126169171730002046 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126169825525526963 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126230230994243659 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126310924399378826 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126337183523213467 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126444767408201820 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126475701213958548 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126482424498712733 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126521650976047266 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126620764170531304 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126650001451532394 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126650004421144813 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126690918132850895 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126822000673063378 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126839268672995424 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126861641174466895 — source: x/PixelAigc
- 2026-12-10 huggingface https://x.com/huggingface/status/1915081924302839984 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1915095241964626066 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1917583396085055665 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1917592519526998304 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1917593993891684416 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1930326752158425556 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1930343480573997189 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1938061024411951375 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1952808813213696216 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1956024223773663291 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1956062776134095262 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1958163027238223985 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1958163029331181683 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1965828375681142903 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1965829197903048794 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1973834043210018828 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1973834456902611195 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1986528919017955837 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1986530486756515948 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1988312855767294330 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1988313044443947260 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1989315723336749412 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1989386669636948321 — source: x/huggingface
- 2026-12-10 keyframe_art https://x.com/keyframe_art/status/2101360380350226835 — source: x/keyframe_art
- 2026-12-10 keyframe_art https://x.com/keyframe_art/status/2120758754878914774 — source: x/keyframe_art
- 2026-12-10 keyframe_art https://x.com/keyframe_art/status/2120758965118308411 — source: x/keyframe_art
- 2026-12-10 keyframe_art https://x.com/keyframe_art/status/2121248433713430569 — source: x/keyframe_art
- 2026-12-10 keyframe_art https://x.com/keyframe_art/status/2121436930500169801 — source: x/keyframe_art
- 2026-12-10 keyframe_art https://x.com/keyframe_art/status/2122194264579018837 — source: x/keyframe_art
- 2026-12-10 runwayml https://x.com/runwayml/status/2104988068289843602 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2104988070122815929 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105009229702799497 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105350241444929979 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105358708599619790 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105365494085951662 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105393365290512866 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105401636277637479 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105419393928929671 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105432353334325716 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105685396734853582 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105685398118879429 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105702239511982110 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105719931061113149 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2106022404707209297 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2106039692877762635 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2106057035884478609 — source: x/runwayml
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1928092716811895014 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1930093953853817119 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1931856980890509777 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1933271286228136346 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1933894189550547354 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1943556238089797772 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1948480817379864749 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1951131171955572790 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1957953981730439642 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1957987963956301922 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1962183996886167774 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1963255671660441911 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1963394202722865228 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1964352468944638466 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1964353136442696090 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1972498112657891541 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1972504285490663431 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1972865626399285693 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1972867543108084077 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1972909105754034181 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1973282500035436667 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1973287806605861241 — source: x/xieenze_jr

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

## 2026-12-11 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 57; hf trending: 8; hf downloads: 0; datasets: 7; civitai: 0; x: 367
# Weekly watch — 2026-12-11
Window: last 2 day(s) (2026-12-10 .. 2026-12-11)

## Reddit — 57 posts with 50+ upvotes

- **1013** t3_1yguy2b (2026-12-10) https://v.redd.it/qpbd7fmrdk6i1
- **776** t3_1ygmx0q (2026-12-10) https://v.redd.it/ndul5pqogi6i1
- **544** t3_1ygm0ac (2026-12-10) https://v.redd.it/ktonrh2j5i6i1
- **468** t3_1yg6iiq (2026-12-10) https://www.yahoo.com/news/politics/articles/19-23-senators-questioned-nvidia-184301002.html
- **353** t3_1ygtymg (2026-12-10) https://github.com/QwenLM/open-computer-use/pull/9/changes
- **306** t3_1ygv5tj (2026-12-10) https://www.reddit.com/gallery/1ygv5tj
- **285** t3_1yfmvfj (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1yfmvfj/qwen435b_q4_k_xl_first_impressions_with_heavy/
- **252** t3_1yf7f1y (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1yf7f1y/youve_been_on_this_sub_too_long/
- **237** t3_1ygype8 (2026-12-10) https://www.reddit.com/gallery/1ygype8
- **231** t3_1ygn8me (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1ygn8me/what_harness_are_you_folks_using_with_qwen_4/
- **224** t3_1yfyt51 (2026-12-10) https://weightspacelabs.ai/theta/
- **217** t3_1yf38ub (2026-12-10) https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- **209** t3_1yd8y76 (2026-12-10) https://www.reddit.com/gallery/1yd8y76
- **207** award_free_regret_2 (2026-12-10) https://www.the-independent.com/tech/microsoft-ai-warning-own-language-neutralise-b3098921.html
- **205** t3_1ycnndz (2026-12-10) https://www.reddit.com/gallery/1ycnndz
- **196** t3_1ye7p50 (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1ye7p50/whats_a_sidecar/
- **196** t3_1yf1dzw (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1yf1dzw/ngrams_are_very_compressible/
- **195** award_this_3 (2026-12-10) https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- **193** t3_1ygfp6u (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1ygfp6u/the_propaganda_coming_out_is_on_another_level/
- **192** award_obsessed_2 (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1ydxtgx/basalt_070_qwen435ba3b_up_to_1099_toks_struct/
- **176** t3_1ye01cb (2026-12-10) https://v.redd.it/uqawp4auzu5i1
- **168** t3_1yg8ryg (2026-12-10) https://i.redd.it/bwon2z94le6i1.gif
- **166** t3_1yeplac (2026-12-10) https://v.redd.it/4hvggqkja16i1
- **164** t3_1ygw4bt (2026-12-10) https://www.reddit.com/gallery/1ygw4bt
- **144** t3_1yfnzdz (2026-12-10) https://v.redd.it/vu7wcjyeb96i1
- **141** t3_1ygxdha (2026-12-10) https://www.reddit.com/gallery/1ygxdha
- **134** t3_1yguu47 (2026-12-10) https://v.redd.it/isreawlu6k6i1
- **119** t3_1yek6wo (2026-12-10) https://v.redd.it/y6x2w4tn306i1
- **116** t3_1ygpnpg (2026-12-10) https://kohsukeide.github.io/blog/posts/weight-edit-files/
- **116** t3_1yfef3z (2026-12-10) https://v.redd.it/nw9dprl4b76i1
- **110** t3_1yfsp42 (2026-12-10) https://v.redd.it/f6jvdav3va6i1
- **106** t3_1ycq1qh (2026-12-10) https://huggingface.co/Qwen/Qwen4-35B-A3B
- **100** t3_1ygsmv6 (2026-12-10) https://v.redd.it/58zad64sxj6i1
- **94** t3_1ygvr9w (2026-12-10) https://www.reddit.com/gallery/1ygvr9w
- **93** t3_1ydoqjp (2026-12-10) https://www.reddit.com/r/StableDiffusion/comments/1ydoqjp/introducing_xeiron_a_new_quantization_method_that/
- **88** t3_1ygv90w (2026-12-10) https://i.redd.it/ssdb7oh88j6i1.png
- **88** t3_1ydhjr6 (2026-12-10) https://v.redd.it/nqbg7ht4qq5i1
- **87** t3_1ygrmg7 (2026-12-10) https://www.bielik.ai/en/blog/bielik-11b-v32-reliable-tool-use-adjustable-reasoning-and-a-built-in-decision-model
- **85** t3_1yf6q0q (2026-12-10) https://www.reddit.com/gallery/1yf6q0q
- **84** t3_1ybzbaf (2026-12-10) https://v.redd.it/qo3msvf8md5i1
- **84** t3_1yewawi (2026-12-10) https://v.redd.it/t6cv2ze1236i1
- **79** t3_1ycvrw2 (2026-12-10) https://i.redd.it/2a6zv4iy6l5i1.png
- **78** t3_1ygrvpw (2026-12-10) https://v.redd.it/zb07mg2zrj6i1
- **77** t3_1yfw2li (2026-12-10) https://v.redd.it/p9mq4rayvb6i1
- **76** t3_1yd24a5 (2026-12-10) https://v.redd.it/pphdn4r2jm5i1
- **76** t3_1ydinfs (2026-12-10) https://v.redd.it/0jmbk3up0r5i1
- **75** t3_1yggu0k (2026-12-10) https://www.reddit.com/r/StableDiffusion/comments/1yggu0k/minimax_h3_how_are_you_guys_upscaling_videos/
- **73** t3_1yes2nj (2026-12-10) https://www.reddit.com/r/StableDiffusion/comments/1yes2nj/minimax_guide_is_the_hugest_unexplored_potential/
- **73** t3_1ygvn2q (2026-12-10) https://www.reddit.com/gallery/1ygvn2q
- **73** t3_1yfdn24 (2026-12-10) https://v.redd.it/wlsfdzgt376i1
- **72** t3_1yguc6l (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1yguc6l/i_ported_strata_to_the_gtx_1080_ti_sm_61/
- **72** t3_1ydpidi (2026-12-10) https://v.redd.it/f1a03snrrr5i1
- **71** t3_1ye3sjx (2026-12-10) https://v.redd.it/9jenjpwb1w5i1
- **65** t3_1ygc9fx (2026-12-10) https://v.redd.it/q3up40f2df6i1
- **61** t3_1ygddmn (2026-12-10) https://www.nytimes.com/2026/12/08/opinion/china-us-artificial-intelligence-cyberwarfare-encryption.html?unlocked_article_code=1.WlE.jp7Y.KX_K_D0OIuIE&smid=re-share
- **58** t3_1ygn31j (2026-12-10) https://i.redd.it/y6he7uojii6i1.png
- **51** t3_1ygn0fe (2026-12-10) https://www.reddit.com/r/LocalLLaMA/comments/1ygn0fe/are_ai_safety_regulations_making_frontier_ai/

## HuggingFace trending models — 8

- PaddlePaddle/PaddleOCR-VL-1.8 (likes 696, downloads 41537) https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (likes 642, downloads 2935089) https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- ideogram-ai/Ideogram-4.6-dev (likes 638, downloads 1481) https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- jesdga/Qwen4-35B-A3B-Basalt (likes 511, downloads 2638902) https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- ideogram-ai/Ideogram-4.6-dev (likes 503, downloads 1481) https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- GensPI/Vidu-S3 (likes 472, downloads 0) https://huggingface.co/GensPI/Vidu-S3
- Nanbeige/Nanbeige4.3-3B (likes 451, downloads 8) https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- ideogram-ai/Ideogram-4.6-dev-Comfy (likes 389, downloads 28623) https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy

## HuggingFace top-download models — 0


## HuggingFace trending datasets — 7

- ACERobotics/Kairos-Data https://huggingface.co/datasets/ACERobotics/Kairos-Data
- AmphionLive/EmiliaDuplex https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- markov-ai/cad-1000-hours https://huggingface.co/datasets/markov-ai/cad-1000-hours
- r3nzsec/air-ds-2026-001-artex-mizan-chain https://huggingface.co/datasets/r3nzsec/air-ds-2026-001-artex-mizan-chain
- weightspacelabs/theta-embeddings https://huggingface.co/datasets/weightspacelabs/theta-embeddings
- AmphionLive/EmiliaDuplex https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- markov-ai/cad-1000-hours https://huggingface.co/datasets/markov-ai/cad-1000-hours

## X accounts — 367

- Wed Sep 15 Nekodificador https://x.com/Nekodificador/status/1438140991014326273 — source: x/Nekodificador
- Wed Sep 11 MaxLiu09 https://x.com/MaxLiu09/status/1833919618169426285 — source: x/MaxLiu09
- Wed Oct 16 MaxLiu09 https://x.com/MaxLiu09/status/1846587660233834654 — source: x/MaxLiu09
- Wed Oct 02 akatz_ai https://x.com/akatz_ai/status/1841620459038679070 — source: x/akatz_ai
- Wed Oct 02 akatz_ai https://x.com/akatz_ai/status/1841335548385841339 — source: x/akatz_ai
- Wed Mar 12 xieenze_jr https://x.com/xieenze_jr/status/1899955899533234288 — source: x/xieenze_jr
- Wed Mar 12 xieenze_jr https://x.com/xieenze_jr/status/1899953252327927911 — source: x/xieenze_jr
- Wed Mar 05 MaxLiu09 https://x.com/MaxLiu09/status/1897237345625366738 — source: x/MaxLiu09
- Wed Jul 27 Nekodificador https://x.com/Nekodificador/status/1552325633933541383 — source: x/Nekodificador
- Wed Jan 15 MaxLiu09 https://x.com/MaxLiu09/status/1879509693728768432 — source: x/MaxLiu09
- Wed Jan 08 MaxLiu09 https://x.com/MaxLiu09/status/1877068560310079685 — source: x/MaxLiu09
- Wed Jan 01 xieenze_jr https://x.com/xieenze_jr/status/1874579288391073936 — source: x/xieenze_jr
- Wed Feb 28 Nekodificador https://x.com/Nekodificador/status/1762793259510677987 — source: x/Nekodificador
- Wed Dec 18 xieenze_jr https://x.com/xieenze_jr/status/1869253320956887527 — source: x/xieenze_jr
- Wed Apr 18 Nekodificador https://x.com/Nekodificador/status/986624052126208002 — source: x/Nekodificador
- Tue Nov 26 akatz_ai https://x.com/akatz_ai/status/1861336691891707953 — source: x/akatz_ai
- Tue Nov 05 Nekodificador https://x.com/Nekodificador/status/1191520710604275712 — source: x/Nekodificador
- Tue Jul 02 Nekodificador https://x.com/Nekodificador/status/1146152367810850817 — source: x/Nekodificador
- Tue Jan 21 MaxLiu09 https://x.com/MaxLiu09/status/1881565812550672576 — source: x/MaxLiu09
- Tue Feb 04 MaxLiu09 https://x.com/MaxLiu09/status/1886803757729767754 — source: x/MaxLiu09
- Tue Aug 27 akatz_ai https://x.com/akatz_ai/status/1828253870285623415 — source: x/akatz_ai
- Tue Aug 13 MaxLiu09 https://x.com/MaxLiu09/status/1823405213610639438 — source: x/MaxLiu09
- Tue Aug 13 MaxLiu09 https://x.com/MaxLiu09/status/1823363838831722729 — source: x/MaxLiu09
- Tue Aug 13 MaxLiu09 https://x.com/MaxLiu09/status/1823340308958007713 — source: x/MaxLiu09
- Thu Sep 26 akatz_ai https://x.com/akatz_ai/status/1839229009235783701 — source: x/akatz_ai
- Thu Nov 14 Nekodificador https://x.com/Nekodificador/status/1857157470776619422 — source: x/Nekodificador
- Thu Jan 16 MaxLiu09 https://x.com/MaxLiu09/status/1879935628978319680 — source: x/MaxLiu09
- Thu Jan 16 MaxLiu09 https://x.com/MaxLiu09/status/1879896119800664480 — source: x/MaxLiu09
- Thu Jan 09 MaxLiu09 https://x.com/MaxLiu09/status/1877378513835073619 — source: x/MaxLiu09
- Thu Jan 09 MaxLiu09 https://x.com/MaxLiu09/status/1877153914769781018 — source: x/MaxLiu09
- Thu Feb 06 xieenze_jr https://x.com/xieenze_jr/status/1887352208284340377 — source: x/xieenze_jr
- Sun Sep 01 MaxLiu09 https://x.com/MaxLiu09/status/1830065390983999763 — source: x/MaxLiu09
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1848126717082083438 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1848126701844177120 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847847985150873738 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847845208282583378 — source: x/akatz_ai
- Sun Oct 20 akatz_ai https://x.com/akatz_ai/status/1847843216466301412 — source: x/akatz_ai
- Sun Nov 10 MaxLiu09 https://x.com/MaxLiu09/status/1855586336914157610 — source: x/MaxLiu09
- Sun May 12 Nekodificador https://x.com/Nekodificador/status/1127538810919763968 — source: x/Nekodificador
- Sun Mar 30 xieenze_jr https://x.com/xieenze_jr/status/1906171381362184405 — source: x/xieenze_jr
- Sun Mar 16 xieenze_jr https://x.com/xieenze_jr/status/1901297375311794280 — source: x/xieenze_jr
- Sun Feb 23 MaxLiu09 https://x.com/MaxLiu09/status/1893548672454910068 — source: x/MaxLiu09
- Sun Feb 09 MaxLiu09 https://x.com/MaxLiu09/status/1888604248285364308 — source: x/MaxLiu09
- Sun Aug 23 Nekodificador https://x.com/Nekodificador/status/1297604561780211712 — source: x/Nekodificador
- Sun Aug 04 MaxLiu09 https://x.com/MaxLiu09/status/1819914031911874805 — source: x/MaxLiu09
- Sat Sep 08 Nekodificador https://x.com/Nekodificador/status/1038413958208802816 — source: x/Nekodificador
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847513457253613768 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847484806436667822 — source: x/akatz_ai
- Sat Oct 19 akatz_ai https://x.com/akatz_ai/status/1847443630027325529 — source: x/akatz_ai
- Sat Oct 12 akatz_ai https://x.com/akatz_ai/status/1845249823588426041 — source: x/akatz_ai
- Sat Mar 08 MaxLiu09 https://x.com/MaxLiu09/status/1898292979694997976 — source: x/MaxLiu09
- Sat Jul 21 Nekodificador https://x.com/Nekodificador/status/1020676141529657345 — source: x/Nekodificador
- Sat Feb 01 xieenze_jr https://x.com/xieenze_jr/status/1885510968664351094 — source: x/xieenze_jr
- Sat Feb 01 xieenze_jr https://x.com/xieenze_jr/status/1885510823767875799 — source: x/xieenze_jr
- Sat Aug 17 akatz_ai https://x.com/akatz_ai/status/1824899125525323893 — source: x/akatz_ai
- Sat Apr 05 MaxLiu09 https://x.com/MaxLiu09/status/1908371537540890950 — source: x/MaxLiu09
- Mon Sep 30 MaxLiu09 https://x.com/MaxLiu09/status/1840709441412632917 — source: x/MaxLiu09
- Mon Sep 09 Nekodificador https://x.com/Nekodificador/status/1171092200618414080 — source: x/Nekodificador
- Mon Oct 21 xieenze_jr https://x.com/xieenze_jr/status/1848473336747110703 — source: x/xieenze_jr
- Mon Oct 17 Nekodificador https://x.com/Nekodificador/status/788049671772143621 — source: x/Nekodificador
- Mon May 20 Nekodificador https://x.com/Nekodificador/status/1130433185848995840 — source: x/Nekodificador
- Mon May 02 Nekodificador https://x.com/Nekodificador/status/1521118421471084545 — source: x/Nekodificador
- Mon May 02 Nekodificador https://x.com/Nekodificador/status/1521109383685550080 — source: x/Nekodificador
- Mon May 02 Nekodificador https://x.com/Nekodificador/status/1521091715377029120 — source: x/Nekodificador
- Mon Mar 17 xieenze_jr https://x.com/xieenze_jr/status/1901547142394909001 — source: x/xieenze_jr
- Mon Mar 03 MaxLiu09 https://x.com/MaxLiu09/status/1896549105725522262 — source: x/MaxLiu09
- Mon Jun 19 Nekodificador https://x.com/Nekodificador/status/1670895914318278663 — source: x/Nekodificador
- Mon Jul 04 Nekodificador https://x.com/Nekodificador/status/749983501949165569 — source: x/Nekodificador
- Mon Jan 11 Nekodificador https://x.com/Nekodificador/status/1348726329982775297 — source: x/Nekodificador
- Mon Feb 10 xieenze_jr https://x.com/xieenze_jr/status/1889018111724278097 — source: x/xieenze_jr
- Mon Aug 15 Nekodificador https://x.com/Nekodificador/status/765197654250905600 — source: x/Nekodificador
- Mon Aug 12 MaxLiu09 https://x.com/MaxLiu09/status/1823039544624922992 — source: x/MaxLiu09
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847423650649031120 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847374689339142509 — source: x/akatz_ai
- Fri Oct 18 akatz_ai https://x.com/akatz_ai/status/1847374687384527209 — source: x/akatz_ai
- Fri May 01 Nekodificador https://x.com/Nekodificador/status/1256213241191153667 — source: x/Nekodificador
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900366024488399228 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900365626696519992 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900365018102984855 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900363966276395273 — source: x/xieenze_jr
- Fri Mar 08 xieenze_jr https://x.com/xieenze_jr/status/1765927709866172667 — source: x/xieenze_jr
- Fri Jul 29 Nekodificador https://x.com/Nekodificador/status/1552973438322622464 — source: x/Nekodificador
- Fri Jan 10 MaxLiu09 https://x.com/MaxLiu09/status/1877576877017030998 — source: x/MaxLiu09
- Fri Feb 07 xieenze_jr https://x.com/xieenze_jr/status/1887757682771193870 — source: x/xieenze_jr
- Fri Feb 07 xieenze_jr https://x.com/xieenze_jr/status/1887748907234398575 — source: x/xieenze_jr
- 2026-12-10 Alissonerdx https://x.com/Alissonerdx/status/2085441665544618107 — source: x/Alissonerdx
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112772568776339709 — source: x/BennyDaBall_OG
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112895595375395176 — source: x/BennyDaBall_OG
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112895798417424693 — source: x/BennyDaBall_OG
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112952884535218618 — source: x/BennyDaBall_OG
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112953309266907405 — source: x/BennyDaBall_OG
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113323686250106978 — source: x/BennyDaBall_OG
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113323892919931359 — source: x/BennyDaBall_OG
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113330378354094227 — source: x/BennyDaBall_OG
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113330516485386665 — source: x/BennyDaBall_OG
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113372714555580623 — source: x/BennyDaBall_OG
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113372887369605319 — source: x/BennyDaBall_OG
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113636652866314609 — source: x/BennyDaBall_OG
- 2026-12-10 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113637028491579508 — source: x/BennyDaBall_OG
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2115860474533466477 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2117361804351328520 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118104527228583982 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118104539022909691 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118403948117643322 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118752259442184394 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118752271286907152 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118774852119405001 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2118774863871816003 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2119528573539320147 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2119846927424713070 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2119847172401475966 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2119853717021511934 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2119862775971566041 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2120202226010583298 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2120220407496397211 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2120223082132754673 — source: x/ComfyUI
- 2026-12-10 ComfyUI https://x.com/ComfyUI/status/2120236417536368841 — source: x/ComfyUI
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095528012791902536 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095528015778164838 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097325048109384166 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097325050919596469 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097756121582743931 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097756126829764886 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2098417966647808219 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099575049929802053 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099575262807478493 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099907440422830269 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099907447313899684 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2100586760036143330 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2100586763341222176 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2102781530867126505 — source: x/GoogleDeepMind
- 2026-12-10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2102781533274734801 — source: x/GoogleDeepMind
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2118540292836176321 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2118622384186138635 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2118647293608136806 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2118667073786380773 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2118726671457296400 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2118734635173851399 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2118789946282844349 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2119060790263337353 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2119068129678807335 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2119075217134035090 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2119076958416101567 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2119110531529527604 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2119578315619254275 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2119608318343954937 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2119612245504364772 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2119620588209906049 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2119626608873287770 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2119629310969467053 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2119630343745740951 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2120287388375400467 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2120343613217657259 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2120373545213833301 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2120393150120575107 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2120465363427299563 — source: x/MaxLiu09
- 2026-12-10 MaxLiu09 https://x.com/MaxLiu09/status/2120487569179971889 — source: x/MaxLiu09
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2097006566696444363 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2097397295348346895 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2097397434548937055 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2098064142947033474 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2098214090099556548 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2099381310733328784 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2099536367508402480 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2099642910853788051 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2100026646665568596 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2100348155955183861 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2100792780494889194 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2100800958729220505 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2100928718541853038 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2100930515058753830 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2102797754724757552 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2102993504041599271 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2104079819881517400 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2104256406786547800 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2105345755590644058 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2105352603542720675 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2105361931750306044 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2105372414557516212 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2105832011319648681 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2106117690041712697 — source: x/MiniMax_AI
- 2026-12-10 MiniMax_AI https://x.com/MiniMax_AI/status/2106118482765213889 — source: x/MiniMax_AI
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2125940739293216834 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2125940742518681943 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2125975935719715303 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126111473214833082 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126159674592592098 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126169171730002046 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126169825525526963 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126230230994243659 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126310924399378826 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126337183523213467 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126444767408201820 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126475701213958548 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126482424498712733 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126521650976047266 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126620764170531304 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126650001451532394 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126650004421144813 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126690918132850895 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126822000673063378 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126839268672995424 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126861641174466895 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126869366138687638 — source: x/PixelAigc
- 2026-12-10 PixelAigc https://x.com/PixelAigc/status/2126890752961839520 — source: x/PixelAigc
- 2026-12-10 huggingface https://x.com/huggingface/status/1915081924302839984 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1915095241964626066 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1917583396085055665 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1917592519526998304 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1917593993891684416 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1930326752158425556 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1930343480573997189 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1938061024411951375 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1952808813213696216 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1956024223773663291 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1956062776134095262 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1958163027238223985 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1958163029331181683 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1965828375681142903 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1965829197903048794 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1973834043210018828 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1973834456902611195 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1986528919017955837 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1986530486756515948 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1988312855767294330 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1988313044443947260 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1989315723336749412 — source: x/huggingface
- 2026-12-10 huggingface https://x.com/huggingface/status/1989386669636948321 — source: x/huggingface
- 2026-12-10 keyframe_art https://x.com/keyframe_art/status/2101360380350226835 — source: x/keyframe_art
- 2026-12-10 keyframe_art https://x.com/keyframe_art/status/2120758754878914774 — source: x/keyframe_art
- 2026-12-10 keyframe_art https://x.com/keyframe_art/status/2120758965118308411 — source: x/keyframe_art
- 2026-12-10 keyframe_art https://x.com/keyframe_art/status/2121248433713430569 — source: x/keyframe_art
- 2026-12-10 keyframe_art https://x.com/keyframe_art/status/2121436930500169801 — source: x/keyframe_art
- 2026-12-10 keyframe_art https://x.com/keyframe_art/status/2122194264579018837 — source: x/keyframe_art
- 2026-12-10 runwayml https://x.com/runwayml/status/2104988068289843602 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2104988070122815929 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105009229702799497 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105350241444929979 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105358708599619790 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105365494085951662 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105393365290512866 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105401636277637479 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105419393928929671 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105432353334325716 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105685396734853582 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105685398118879429 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105702239511982110 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2105719931061113149 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2106022404707209297 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2106039692877762635 — source: x/runwayml
- 2026-12-10 runwayml https://x.com/runwayml/status/2106057035884478609 — source: x/runwayml
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1928092716811895014 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1930093953853817119 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1931856980890509777 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1933271286228136346 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1933894189550547354 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1943556238089797772 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1948480817379864749 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1951131171955572790 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1957953981730439642 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1957987963956301922 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1962183996886167774 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1963255671660441911 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1963394202722865228 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1964352468944638466 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1964353136442696090 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1972498112657891541 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1972504285490663431 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1972865626399285693 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1972867543108084077 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1972909105754034181 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1973282500035436667 — source: x/xieenze_jr
- 2026-12-10 xieenze_jr https://x.com/xieenze_jr/status/1973287806605861241 — source: x/xieenze_jr
- 2026-12-11 Alissonerdx https://x.com/Alissonerdx/status/2085441665544618107 — source: x/Alissonerdx
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112895595375395176 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112895798417424693 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112952884535218618 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112953309266907405 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113323686250106978 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113323892919931359 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113330378354094227 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113330516485386665 — source: x/BennyDaBall_OG
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2120249788050624629 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2120316330792595730 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2120316342620610911 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2120388939353862356 — source: x/ComfyUI
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2118726671457296400 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2118734635173851399 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2118789946282844349 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119060790263337353 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119068129678807335 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119075217134035090 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119076958416101567 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119110531529527604 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119578315619254275 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119608318343954937 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119612245504364772 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119620588209906049 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119626608873287770 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119629310969467053 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119630343745740951 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120287388375400467 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120343613217657259 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120373545213833301 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120393150120575107 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120465363427299563 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120487569179971889 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120493932232749092 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120495935151296903 — source: x/MaxLiu09
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2012162992972894666 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2054900232693973279 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2059980887769469050 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2060001887403815011 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2060368285687042063 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2060767654885859585 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2061800769226252721 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2061824335233364165 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2061836110062375065 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2062185152382476492 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2062244697733742840 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2062489222422933799 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2062519726736072958 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2064396193568784730 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2064396395964928084 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2064436794725462497 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2066930325507191187 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2066930773823787400 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2067256651694957014 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2067256818758209800 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2067553969648324842 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2067974451212247320 — source: x/Nekodificador
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2126869366138687638 — source: x/PixelAigc
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2126890752961839520 — source: x/PixelAigc
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2126976183011328378 — source: x/PixelAigc
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2127061555598811553 — source: x/PixelAigc
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2127061784901402686 — source: x/PixelAigc
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2127194093268975916 — source: x/PixelAigc
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2127222253347840431 — source: x/PixelAigc
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2024816932063756601 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2026184453484327020 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2026881787751002473 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2027102833171173777 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2027692156325101607 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2027692158627848375 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2028534114949951731 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2029934683316691213 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2030199507368182149 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031019448765689874 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031119835472736604 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031132109604270355 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031421162123870239 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031492548079006002 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031703137892094134 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031703140240892399 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2038711118831681993 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2038711121016979520 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2039663452458021212 — source: x/ReflctWillie
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1943568908398792761 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1946073937475146088 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1947359051861659708 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1947754678785347876 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1948599137286717652 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1949538690759565675 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1949898502688903593 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1950107847217258915 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1955064857545544151 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1962242998500237718 — source: x/akatz_ai

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

## 2026-12-12 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 0; hf trending: 7; hf downloads: 2; datasets: 4; civitai: 0; x: 317
# Weekly watch — 2026-12-12
Window: last 2 day(s) (2026-12-11 .. 2026-12-12)

## Reddit — 0 posts with 50+ upvotes

NONE CAPTURED in window — Reddit sources walled (see digest logs). Daily run retries automatically.

## HuggingFace trending models — 7

- ideogram-ai/Ideogram-4.6-dev (likes 638, downloads 1481) https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- CohereLabs/cohere-transcribe-2.0-nano (likes 461, downloads 14929) https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- CohereLabs/cohere-transcribe-2.0-nano (likes 432, downloads 14929) https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- sergiogmn/Qwen4-35B-A3B-Cyber-GGUF (likes 409, downloads 453036) https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- ideogram-ai/Ideogram-4.6-dev-Comfy (likes 389, downloads 28623) https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy
- google/magenta-realtime-3 (likes 374, downloads 10158) https://huggingface.co/google/magenta-realtime-3
- sergiogmn/Qwen4-35B-A3B-Cyber-GGUF (likes 362, downloads 453036) https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF

## HuggingFace top-download models — 2

- ai-coustics/quail-voice-focus (downloads 12219841) https://huggingface.co/ai-coustics/quail-voice-focus
- ai-coustics/quail-voice-focus (downloads 12219841) https://huggingface.co/ai-coustics/quail-voice-focus

## HuggingFace trending datasets — 4

- AmphionLive/EmiliaDuplex https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- harness-hub/UltraCyber https://huggingface.co/datasets/harness-hub/UltraCyber
- markov-ai/cad-1000-hours https://huggingface.co/datasets/markov-ai/cad-1000-hours
- harness-hub/UltraCyber https://huggingface.co/datasets/harness-hub/UltraCyber

## X accounts — 317

- Wed Mar 12 xieenze_jr https://x.com/xieenze_jr/status/1899955899533234288 — source: x/xieenze_jr
- Wed Mar 12 xieenze_jr https://x.com/xieenze_jr/status/1899953252327927911 — source: x/xieenze_jr
- Wed Jan 01 xieenze_jr https://x.com/xieenze_jr/status/1874579288391073936 — source: x/xieenze_jr
- Wed Dec 18 xieenze_jr https://x.com/xieenze_jr/status/1869253320956887527 — source: x/xieenze_jr
- Thu Feb 06 xieenze_jr https://x.com/xieenze_jr/status/1887352208284340377 — source: x/xieenze_jr
- Sun Mar 30 xieenze_jr https://x.com/xieenze_jr/status/1906171381362184405 — source: x/xieenze_jr
- Sun Mar 16 xieenze_jr https://x.com/xieenze_jr/status/1901297375311794280 — source: x/xieenze_jr
- Sat Feb 01 xieenze_jr https://x.com/xieenze_jr/status/1885510968664351094 — source: x/xieenze_jr
- Sat Feb 01 xieenze_jr https://x.com/xieenze_jr/status/1885510823767875799 — source: x/xieenze_jr
- Mon Oct 21 xieenze_jr https://x.com/xieenze_jr/status/1848473336747110703 — source: x/xieenze_jr
- Mon Mar 17 xieenze_jr https://x.com/xieenze_jr/status/1901547142394909001 — source: x/xieenze_jr
- Mon Feb 10 xieenze_jr https://x.com/xieenze_jr/status/1889018111724278097 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900366024488399228 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900365626696519992 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900365018102984855 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900363966276395273 — source: x/xieenze_jr
- Fri Mar 08 xieenze_jr https://x.com/xieenze_jr/status/1765927709866172667 — source: x/xieenze_jr
- Fri Feb 07 xieenze_jr https://x.com/xieenze_jr/status/1887757682771193870 — source: x/xieenze_jr
- Fri Feb 07 xieenze_jr https://x.com/xieenze_jr/status/1887748907234398575 — source: x/xieenze_jr
- 2026-12-11 Alissonerdx https://x.com/Alissonerdx/status/2085441665544618107 — source: x/Alissonerdx
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112895595375395176 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112895798417424693 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112952884535218618 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112953309266907405 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113323686250106978 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113323892919931359 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113330378354094227 — source: x/BennyDaBall_OG
- 2026-12-11 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113330516485386665 — source: x/BennyDaBall_OG
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2120249788050624629 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2120316330792595730 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2120316342620610911 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2120388939353862356 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2123963737627566560 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2123963749568823337 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2125001811908321629 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2125001823870492772 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2125088651885650106 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2125088663709401388 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2125288456356049065 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2125613015685009721 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2125613027517165832 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2125650790333251788 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2125790155240059164 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2126337786596991003 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2126337798450086139 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2126404921826349128 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2126404923529269395 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2126821103628906691 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2127424956221075622 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2127424968300630051 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2127825156840075302 — source: x/ComfyUI
- 2026-12-11 ComfyUI https://x.com/ComfyUI/status/2127828352899887363 — source: x/ComfyUI
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/1455327010302087173 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2118726671457296400 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2118734635173851399 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2118789946282844349 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119060790263337353 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119068129678807335 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119075217134035090 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119076958416101567 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119110531529527604 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119578315619254275 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119608318343954937 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119612245504364772 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119620588209906049 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119626608873287770 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119629310969467053 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2119630343745740951 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120287388375400467 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120343613217657259 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120373545213833301 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120393150120575107 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120465363427299563 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120487569179971889 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120493932232749092 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2120495935151296903 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2126531444709417104 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2126581164249080266 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2126586255333044427 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2126593293387768231 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2126594442887057784 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2126600340468363425 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2126602139724398859 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2126722791898521734 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2126734440957358324 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2126750255958098054 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2126956248675598623 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127004895773651236 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127035354972836115 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127062396602831286 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127291694706303398 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127329895214911557 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127347139449954482 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127411735502184769 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127460125287866480 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127461458783154672 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127513325236081120 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127618980013830235 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127627615435669969 — source: x/MaxLiu09
- 2026-12-11 MaxLiu09 https://x.com/MaxLiu09/status/2127981234106351926 — source: x/MaxLiu09
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2012162992972894666 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2052387309371207720 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2052766937013191002 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2054211546817978678 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2054222862769115240 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2054525884514595191 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2054843392660562097 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2054846662460297572 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2054900232693973279 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2054943276805885975 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2055277439362736530 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2056810760056254718 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2057062456522891451 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2059980887769469050 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2060001887403815011 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2060368285687042063 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2060767654885859585 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2061800769226252721 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2061824335233364165 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2061836110062375065 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2062185152382476492 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2062244697733742840 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2062489222422933799 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2062519726736072958 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2064396193568784730 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2064396395964928084 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2064436794725462497 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2066930325507191187 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2066930773823787400 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2067256651694957014 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2067256818758209800 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2067553969648324842 — source: x/Nekodificador
- 2026-12-11 Nekodificador https://x.com/Nekodificador/status/2067974451212247320 — source: x/Nekodificador
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2126869366138687638 — source: x/PixelAigc
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2126890752961839520 — source: x/PixelAigc
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2126976183011328378 — source: x/PixelAigc
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2127061555598811553 — source: x/PixelAigc
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2127061784901402686 — source: x/PixelAigc
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2127194093268975916 — source: x/PixelAigc
- 2026-12-11 PixelAigc https://x.com/PixelAigc/status/2127222253347840431 — source: x/PixelAigc
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2024816932063756601 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2026184453484327020 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2026881787751002473 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2027102833171173777 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2027692156325101607 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2027692158627848375 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2028534114949951731 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2029934683316691213 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2030199507368182149 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031019448765689874 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031119835472736604 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031132109604270355 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031421162123870239 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031492548079006002 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031703137892094134 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2031703140240892399 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2038711118831681993 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2038711121016979520 — source: x/ReflctWillie
- 2026-12-11 ReflctWillie https://x.com/ReflctWillie/status/2039663452458021212 — source: x/ReflctWillie
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1943568908398792761 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1946073937475146088 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1947359051861659708 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1947754678785347876 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1948599137286717652 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1949538690759565675 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1949898502688903593 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1950107847217258915 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1955064857545544151 — source: x/akatz_ai
- 2026-12-11 akatz_ai https://x.com/akatz_ai/status/1962242998500237718 — source: x/akatz_ai
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2089196033645461674 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2090851072617377977 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2092008802984001919 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2093391548289540596 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2094650860060164449 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2094653003689333183 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2096997324987969861 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2096997946210284006 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2097000082927399012 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2097006566696444363 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2097177725744316441 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2098131945649742266 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2098191215984529780 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2098337462431215812 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2098338319717609955 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2098342419150651623 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2098342914577563768 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2098403868522795013 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2099381310733328784 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2099395461253890346 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2101009602943098907 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2101135711760248879 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2104224593737072937 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2105197737621041237 — source: x/xieenze_jr
- 2026-12-11 xieenze_jr https://x.com/xieenze_jr/status/2105275178855137411 — source: x/xieenze_jr
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112772568776339709 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112895595375395176 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112895798417424693 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112952884535218618 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112953309266907405 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113323686250106978 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113323892919931359 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113330378354094227 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113330516485386665 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113372714555580623 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113372887369605319 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113636652866314609 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113637028491579508 — source: x/BennyDaBall_OG
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095528012791902536 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095528015778164838 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097325048109384166 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097325050919596469 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097756121582743931 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097756126829764886 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2098417966647808219 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099575049929802053 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099575262807478493 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099907440422830269 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099907447313899684 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2100586760036143330 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2100586763341222176 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2102781530867126505 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2102781533274734801 — source: x/GoogleDeepMind
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125309295881232796 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125424052068343834 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125433544160010291 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125463570205024675 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125468132408188929 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125468631903699297 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125676645843648543 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125697785366274189 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125714394797453578 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125758183197045075 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125795931916476485 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125942341903253726 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2126439170411290778 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2126456400578850976 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2126460309661524361 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2126468330425114948 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2126482958945010040 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2126502084849942751 — source: x/Machinedelusion
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130167940846915672 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130224719374750022 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130292453102260630 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130343496665928187 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130343638827733499 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130436886271570171 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130527740227211405 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130533418312061417 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130613696095252871 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130614398486016379 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130664549049110648 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130664973147783573 — source: x/PixelAigc
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2115719440235126870 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2119366481423311240 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2119712471795810419 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120179737695826420 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120533972988170305 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120636242635432261 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120796009697870157 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120797344463814874 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120801706170884353 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120805812826419446 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120908758834638885 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120922318688203042 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2121515158686384584 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2121516410786750721 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2121989382081310969 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2121990972112515173 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2121992147515973670 — source: x/SD_Tutorial
- 2026-12-12 huggingface https://x.com/huggingface/status/1915081924302839984 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1915095241964626066 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1917583396085055665 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1917592519526998304 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1917593993891684416 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1930326752158425556 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1930343480573997189 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1938061024411951375 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1952808813213696216 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1956024223773663291 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1956062776134095262 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1958163027238223985 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1958163029331181683 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1965828375681142903 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1965829197903048794 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1973834043210018828 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1973834456902611195 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1986528919017955837 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1986530486756515948 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1988312855767294330 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1988313044443947260 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1989315723336749412 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1989386669636948321 — source: x/huggingface
- 2026-12-12 rainisto https://x.com/rainisto/status/2097731256737730893 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2097775187743670462 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2097996339753701690 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2098483970245558781 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2098661650798698885 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2098663336229339235 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2098758077130428678 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2098758080481705992 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2099029379514830850 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2099029382878646330 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2100617923291140439 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2100985851391946758 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2100985856018276846 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2101254215913877713 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2101280082102821045 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2102042136044576836 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2102630622426546349 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2102630813351211379 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2103560596809724069 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2103560600366301373 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2104092334392525025 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2104094538713165832 — source: x/rainisto
- 2026-12-12 xieenze_jr https://x.com/xieenze_jr/status/1974992348808663240 — source: x/xieenze_jr
- 2026-12-12 xieenze_jr https://x.com/xieenze_jr/status/1975624827261362408 — source: x/xieenze_jr
- 2026-12-12 xieenze_jr https://x.com/xieenze_jr/status/1975628305761251427 — source: x/xieenze_jr

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

## 2026-12-13 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 0; hf trending: 3; hf downloads: 1; datasets: 1; civitai: 0; x: 123
# Weekly watch — 2026-12-13
Window: last 2 day(s) (2026-12-12 .. 2026-12-12)

## Reddit — 0 posts with 50+ upvotes

NONE CAPTURED in window — Reddit sources walled (see digest logs). Daily run retries automatically.

## HuggingFace trending models — 3

- CohereLabs/cohere-transcribe-2.0-nano (likes 461, downloads 14929) https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- sergiogmn/Qwen4-35B-A3B-Cyber-GGUF (likes 409, downloads 453036) https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- google/magenta-realtime-3 (likes 374, downloads 10158) https://huggingface.co/google/magenta-realtime-3

## HuggingFace top-download models — 1

- ai-coustics/quail-voice-focus (downloads 12219841) https://huggingface.co/ai-coustics/quail-voice-focus

## HuggingFace trending datasets — 1

- harness-hub/UltraCyber https://huggingface.co/datasets/harness-hub/UltraCyber

## X accounts — 123

- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112772568776339709 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112895595375395176 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112895798417424693 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112952884535218618 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112953309266907405 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113323686250106978 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113323892919931359 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113330378354094227 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113330516485386665 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113372714555580623 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113372887369605319 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113636652866314609 — source: x/BennyDaBall_OG
- 2026-12-12 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113637028491579508 — source: x/BennyDaBall_OG
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095528012791902536 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2095528015778164838 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097325048109384166 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097325050919596469 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097756121582743931 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2097756126829764886 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2098417966647808219 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099575049929802053 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099575262807478493 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099907440422830269 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2099907447313899684 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2100586760036143330 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2100586763341222176 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2102781530867126505 — source: x/GoogleDeepMind
- 2026-12-12 GoogleDeepMind https://x.com/GoogleDeepMind/status/2102781533274734801 — source: x/GoogleDeepMind
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125309295881232796 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125424052068343834 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125433544160010291 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125463570205024675 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125468132408188929 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125468631903699297 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125676645843648543 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125697785366274189 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125714394797453578 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125758183197045075 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125795931916476485 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2125942341903253726 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2126439170411290778 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2126456400578850976 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2126460309661524361 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2126468330425114948 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2126482958945010040 — source: x/Machinedelusion
- 2026-12-12 Machinedelusion https://x.com/Machinedelusion/status/2126502084849942751 — source: x/Machinedelusion
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130167940846915672 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130224719374750022 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130292453102260630 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130343496665928187 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130343638827733499 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130436886271570171 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130527740227211405 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130533418312061417 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130613696095252871 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130614398486016379 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130664549049110648 — source: x/PixelAigc
- 2026-12-12 PixelAigc https://x.com/PixelAigc/status/2130664973147783573 — source: x/PixelAigc
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2115719440235126870 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2119366481423311240 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2119712471795810419 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120179737695826420 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120533972988170305 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120636242635432261 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120796009697870157 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120797344463814874 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120801706170884353 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120805812826419446 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120908758834638885 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2120922318688203042 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2121515158686384584 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2121516410786750721 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2121989382081310969 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2121990972112515173 — source: x/SD_Tutorial
- 2026-12-12 SD_Tutorial https://x.com/SD_Tutorial/status/2121992147515973670 — source: x/SD_Tutorial
- 2026-12-12 huggingface https://x.com/huggingface/status/1915081924302839984 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1915095241964626066 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1917583396085055665 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1917592519526998304 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1917593993891684416 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1930326752158425556 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1930343480573997189 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1938061024411951375 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1952808813213696216 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1956024223773663291 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1956062776134095262 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1958163027238223985 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1958163029331181683 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1965828375681142903 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1965829197903048794 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1973834043210018828 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1973834456902611195 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1986528919017955837 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1986530486756515948 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1988312855767294330 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1988313044443947260 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1989315723336749412 — source: x/huggingface
- 2026-12-12 huggingface https://x.com/huggingface/status/1989386669636948321 — source: x/huggingface
- 2026-12-12 rainisto https://x.com/rainisto/status/2097731256737730893 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2097775187743670462 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2097996339753701690 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2098483970245558781 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2098661650798698885 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2098663336229339235 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2098758077130428678 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2098758080481705992 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2099029379514830850 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2099029382878646330 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2100617923291140439 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2100985851391946758 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2100985856018276846 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2101254215913877713 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2101280082102821045 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2102042136044576836 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2102630622426546349 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2102630813351211379 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2103560596809724069 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2103560600366301373 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2104092334392525025 — source: x/rainisto
- 2026-12-12 rainisto https://x.com/rainisto/status/2104094538713165832 — source: x/rainisto
- 2026-12-12 xieenze_jr https://x.com/xieenze_jr/status/1974992348808663240 — source: x/xieenze_jr
- 2026-12-12 xieenze_jr https://x.com/xieenze_jr/status/1975624827261362408 — source: x/xieenze_jr
- 2026-12-12 xieenze_jr https://x.com/xieenze_jr/status/1975628305761251427 — source: x/xieenze_jr

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

## 2026-12-14 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 0; hf trending: 9; hf downloads: 1; datasets: 2; civitai: 0; x: 307
- lab watch: written D:\models\vsCodeMcp\utilities\..\rag\news\lab_watch_2026-12-14.md (fresh items: 47)
# Weekly watch — 2026-12-14
Window: last 2 day(s) (2026-12-13 .. 2026-12-14)

## Reddit — 0 posts with 50+ upvotes

NONE CAPTURED in window — Reddit sources walled (see digest logs). Daily run retries automatically.

## HuggingFace trending models — 9

- CohereLabs/cohere-transcribe-2.0-nano (likes 482, downloads 18006) https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- ACE-Music/ACE-Music-V1-Flash (likes 442, downloads 1251) https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- weightspacelabs/theta-3B (likes 435, downloads 4009) https://huggingface.co/weightspacelabs/theta-3B
- sergiogmn/Qwen4-35B-A3B-Cyber-GGUF (likes 433, downloads 681873) https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- BILGEM-AI/Bilge-9B-base (likes 404, downloads 3366) https://huggingface.co/BILGEM-AI/Bilge-9B-base
- google/magenta-realtime-3 (likes 399, downloads 12992) https://huggingface.co/google/magenta-realtime-3
- facebook/universal-brain-base (likes 331, downloads 27627) https://huggingface.co/facebook/universal-brain-base
- ukisai/Swift-Qwen4-35B-A3B (likes 305, downloads 829) https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- thinkingmachines/Inkling-2-Mini-Base (likes 218, downloads 828) https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base

## HuggingFace top-download models — 1

- ai-coustics/quail-voice-focus (downloads 12653474) https://huggingface.co/ai-coustics/quail-voice-focus

## HuggingFace trending datasets — 2

- harness-hub/UltraCyber https://huggingface.co/datasets/harness-hub/UltraCyber
- markov-ai/cad-1000-hours https://huggingface.co/datasets/markov-ai/cad-1000-hours

## X accounts — 307

- Wed Sep 18 SD_Tutorial https://x.com/SD_Tutorial/status/1836313282845573281 — source: x/SD_Tutorial
- Wed Sep 11 MaxLiu09 https://x.com/MaxLiu09/status/1833919618169426285 — source: x/MaxLiu09
- Wed Sep 03 Machinedelusion https://x.com/Machinedelusion/status/1963030969918640637 — source: x/Machinedelusion
- Wed Oct 16 MaxLiu09 https://x.com/MaxLiu09/status/1846587660233834654 — source: x/MaxLiu09
- Wed Nov 25 runwayml https://x.com/runwayml/status/2125690978115985783 — source: x/runwayml
- Wed Nov 25 runwayml https://x.com/runwayml/status/2125690965952475281 — source: x/runwayml
- Wed Nov 25 runwayml https://x.com/runwayml/status/2125623232254345407 — source: x/runwayml
- Wed Nov 23 rainisto https://x.com/rainisto/status/1595411295708250113 — source: x/rainisto
- Wed Nov 11 runwayml https://x.com/runwayml/status/2120533081182577116 — source: x/runwayml
- Wed May 29 Machinedelusion https://x.com/Machinedelusion/status/1795671259361181866 — source: x/Machinedelusion
- Wed May 17 huggingface https://x.com/huggingface/status/1658846950958018560 — source: x/huggingface
- Wed May 12 huggingface https://x.com/huggingface/status/1392503426978881536 — source: x/huggingface
- Wed May 10 huggingface https://x.com/huggingface/status/1656334778407297027 — source: x/huggingface
- Wed Mar 31 huggingface https://x.com/huggingface/status/1377273424641466370 — source: x/huggingface
- Wed Mar 29 huggingface https://x.com/huggingface/status/1641029818635493382 — source: x/huggingface
- Wed Mar 05 MaxLiu09 https://x.com/MaxLiu09/status/1897237345625366738 — source: x/MaxLiu09
- Wed Jun 05 Machinedelusion https://x.com/Machinedelusion/status/1798341624168358147 — source: x/Machinedelusion
- Wed Jun 05 Machinedelusion https://x.com/Machinedelusion/status/1798174245857775938 — source: x/Machinedelusion
- Wed Jul 24 SD_Tutorial https://x.com/SD_Tutorial/status/1816030835180724367 — source: x/SD_Tutorial
- Wed Jul 19 huggingface https://x.com/huggingface/status/1681758402995798016 — source: x/huggingface
- Wed Jan 15 MaxLiu09 https://x.com/MaxLiu09/status/1879509693728768432 — source: x/MaxLiu09
- Wed Jan 08 MaxLiu09 https://x.com/MaxLiu09/status/1877068560310079685 — source: x/MaxLiu09
- Wed Feb 05 rainisto https://x.com/rainisto/status/1887017268803997763 — source: x/rainisto
- Wed Dec 21 rainisto https://x.com/rainisto/status/1605609728314429440 — source: x/rainisto
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130759360255025466 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130758474397261981 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130723592057028619 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130723529385816193 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130716699557249193 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130716642913210793 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130715655951274493 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130712151606313453 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130708995627507861 — source: x/ComfyUI
- Wed Dec 09 runwayml https://x.com/runwayml/status/2130702498222723465 — source: x/runwayml
- Wed Dec 09 GoogleDeepMind https://x.com/GoogleDeepMind/status/2130701692882534741 — source: x/GoogleDeepMind
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130686499096318060 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130686487251603911 — source: x/ComfyUI
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128248771276341728 — source: x/GoogleDeepMind
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128176062198661539 — source: x/GoogleDeepMind
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128176059686248660 — source: x/GoogleDeepMind
- Wed Dec 02 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128087112587370863 — source: x/GoogleDeepMind
- Wed Aug 17 rainisto https://x.com/rainisto/status/1559851212899581953 — source: x/rainisto
- Wed Aug 14 Machinedelusion https://x.com/Machinedelusion/status/1823856367129780742 — source: x/Machinedelusion
- Tue Sep 20 huggingface https://x.com/huggingface/status/1572160942611333121 — source: x/huggingface
- Tue Sep 03 SD_Tutorial https://x.com/SD_Tutorial/status/1831000043752665225 — source: x/SD_Tutorial
- Tue Oct 25 rainisto https://x.com/rainisto/status/1584879548529020929 — source: x/rainisto
- Tue Nov 24 runwayml https://x.com/runwayml/status/2125246332642427088 — source: x/runwayml
- Tue Nov 24 runwayml https://x.com/runwayml/status/2125237413287190634 — source: x/runwayml
- Tue Nov 24 runwayml https://x.com/runwayml/status/2125232481448382496 — source: x/runwayml
- Tue Nov 01 rainisto https://x.com/rainisto/status/1587355512001134592 — source: x/rainisto
- Tue Mar 25 rainisto https://x.com/rainisto/status/1904620022816780517 — source: x/rainisto
- Tue Mar 25 Machinedelusion https://x.com/Machinedelusion/status/1904459587488563393 — source: x/Machinedelusion
- Tue Jul 23 Machinedelusion https://x.com/Machinedelusion/status/1815780013263990788 — source: x/Machinedelusion
- Tue Jan 21 MaxLiu09 https://x.com/MaxLiu09/status/1881565812550672576 — source: x/MaxLiu09
- Tue Feb 25 rainisto https://x.com/rainisto/status/1894459724331929979 — source: x/rainisto
- Tue Feb 04 MaxLiu09 https://x.com/MaxLiu09/status/1886803757729767754 — source: x/MaxLiu09
- Tue Dec 26 SD_Tutorial https://x.com/SD_Tutorial/status/1739747772704936210 — source: x/SD_Tutorial
- Tue Dec 08 runwayml https://x.com/runwayml/status/2130350896899035367 — source: x/runwayml
- Tue Dec 08 runwayml https://x.com/runwayml/status/2130350898752704809 — source: x/runwayml
- Tue Dec 08 GoogleDeepMind https://x.com/GoogleDeepMind/status/2130347351772684374 — source: x/GoogleDeepMind
- Tue Dec 08 GoogleDeepMind https://x.com/GoogleDeepMind/status/2130347348953845824 — source: x/GoogleDeepMind
- Tue Dec 08 runwayml https://x.com/runwayml/status/2130322590061482184 — source: x/runwayml
- Tue Dec 08 runwayml https://x.com/runwayml/status/2130322578162241685 — source: x/runwayml
- Tue Dec 08 GoogleDeepMind https://x.com/GoogleDeepMind/status/2130303646441107949 — source: x/GoogleDeepMind
- Tue Dec 01 runwayml https://x.com/runwayml/status/2127909639291560125 — source: x/runwayml
- Tue Dec 01 runwayml https://x.com/runwayml/status/2127909636233888212 — source: x/runwayml
- Tue Dec 01 runwayml https://x.com/runwayml/status/2127798209011707936 — source: x/runwayml
- Tue Dec 01 runwayml https://x.com/runwayml/status/2127798197129281615 — source: x/runwayml
- Tue Aug 13 MaxLiu09 https://x.com/MaxLiu09/status/1823405213610639438 — source: x/MaxLiu09
- Tue Aug 13 MaxLiu09 https://x.com/MaxLiu09/status/1823363838831722729 — source: x/MaxLiu09
- Tue Aug 13 MaxLiu09 https://x.com/MaxLiu09/status/1823340308958007713 — source: x/MaxLiu09
- Tue Aug 12 Machinedelusion https://x.com/Machinedelusion/status/1955377488122744839 — source: x/Machinedelusion
- Tue Aug 11 huggingface https://x.com/huggingface/status/1293240692924452864 — source: x/huggingface
- Thu Sep 28 huggingface https://x.com/huggingface/status/1707462309805977877 — source: x/huggingface
- Thu Sep 12 rainisto https://x.com/rainisto/status/1834144098334196167 — source: x/rainisto
- Thu Oct 05 rainisto https://x.com/rainisto/status/1709901053053854097 — source: x/rainisto
- Thu Nov 26 runwayml https://x.com/runwayml/status/2126044598921286103 — source: x/runwayml
- Thu Nov 26 runwayml https://x.com/runwayml/status/2126037285548527647 — source: x/runwayml
- Thu Nov 19 huggingface https://x.com/huggingface/status/1329247231669653506 — source: x/huggingface
- Thu Nov 17 Machinedelusion https://x.com/Machinedelusion/status/1593326111705931779 — source: x/Machinedelusion
- Thu May 14 huggingface https://x.com/huggingface/status/1260942644286537728 — source: x/huggingface
- Thu May 12 huggingface https://x.com/huggingface/status/1524783489593360385 — source: x/huggingface
- Thu Mar 21 Machinedelusion https://x.com/Machinedelusion/status/1770643322790715536 — source: x/Machinedelusion
- Thu Mar 11 huggingface https://x.com/huggingface/status/1370031155261607936 — source: x/huggingface
- Thu Mar 07 SD_Tutorial https://x.com/SD_Tutorial/status/1765640773771366484 — source: x/SD_Tutorial
- Thu Jan 16 MaxLiu09 https://x.com/MaxLiu09/status/1879935628978319680 — source: x/MaxLiu09
- Thu Jan 16 MaxLiu09 https://x.com/MaxLiu09/status/1879896119800664480 — source: x/MaxLiu09
- Thu Jan 09 MaxLiu09 https://x.com/MaxLiu09/status/1877378513835073619 — source: x/MaxLiu09
- Thu Jan 09 MaxLiu09 https://x.com/MaxLiu09/status/1877153914769781018 — source: x/MaxLiu09
- Thu Feb 27 Machinedelusion https://x.com/Machinedelusion/status/1894904886686257521 — source: x/Machinedelusion
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131173445891490194 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131173033503334422 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131172234509373799 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131117189650587951 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131117115398885560 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131086604412350485 — source: x/ComfyUI
- Thu Dec 10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2131074198902648924 — source: x/GoogleDeepMind
- Thu Dec 10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2131074195765227562 — source: x/GoogleDeepMind
- Thu Dec 10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2131026655019942115 — source: x/GoogleDeepMind
- Thu Dec 10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2131026649286156715 — source: x/GoogleDeepMind
- Thu Dec 10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2131026651496476765 — source: x/GoogleDeepMind
- Thu Dec 10 GoogleDeepMind https://x.com/GoogleDeepMind/status/2131026645905551768 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128562411980423406 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128562410038399436 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128537845342130452 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128536778009108496 — source: x/GoogleDeepMind
- Thu Dec 03 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128281145846399263 — source: x/GoogleDeepMind
- Thu Aug 22 Machinedelusion https://x.com/Machinedelusion/status/1826757096710570213 — source: x/Machinedelusion
- Thu Aug 15 Machinedelusion https://x.com/Machinedelusion/status/1824138204834140431 — source: x/Machinedelusion
- Thu Apr 20 huggingface https://x.com/huggingface/status/1649102507837210641 — source: x/huggingface
- Thu Apr 18 SD_Tutorial https://x.com/SD_Tutorial/status/1780894618126778815 — source: x/SD_Tutorial
- Thu Apr 09 huggingface https://x.com/huggingface/status/1248269342896197635 — source: x/huggingface
- Thu Apr 04 SD_Tutorial https://x.com/SD_Tutorial/status/1775797055837069451 — source: x/SD_Tutorial
- Sun Sep 01 MaxLiu09 https://x.com/MaxLiu09/status/1830065390983999763 — source: x/MaxLiu09
- Sun Oct 16 rainisto https://x.com/rainisto/status/1581702751452508160 — source: x/rainisto
- Sun Oct 01 Machinedelusion https://x.com/Machinedelusion/status/1708381472120578514 — source: x/Machinedelusion
- Sun Nov 17 Machinedelusion https://x.com/Machinedelusion/status/1858113087091433858 — source: x/Machinedelusion
- Sun Nov 10 MaxLiu09 https://x.com/MaxLiu09/status/1855586336914157610 — source: x/MaxLiu09
- Sun Nov 07 rainisto https://x.com/rainisto/status/1457460619863527430 — source: x/rainisto
- Sun Nov 02 Machinedelusion https://x.com/Machinedelusion/status/1984860284541157852 — source: x/Machinedelusion
- Sun May 05 SD_Tutorial https://x.com/SD_Tutorial/status/1787150769524748710 — source: x/SD_Tutorial
- Sun Jul 07 Machinedelusion https://x.com/Machinedelusion/status/1809885928435122238 — source: x/Machinedelusion
- Sun Jul 07 SD_Tutorial https://x.com/SD_Tutorial/status/1809860015274226094 — source: x/SD_Tutorial
- Sun Jan 08 rainisto https://x.com/rainisto/status/1612227073363386368 — source: x/rainisto
- Sun Feb 23 MaxLiu09 https://x.com/MaxLiu09/status/1893548672454910068 — source: x/MaxLiu09
- Sun Feb 09 MaxLiu09 https://x.com/MaxLiu09/status/1888604248285364308 — source: x/MaxLiu09
- Sun Aug 21 Machinedelusion https://x.com/Machinedelusion/status/1561493901420142592 — source: x/Machinedelusion
- Sun Aug 04 MaxLiu09 https://x.com/MaxLiu09/status/1819914031911874805 — source: x/MaxLiu09
- Sun Apr 14 SD_Tutorial https://x.com/SD_Tutorial/status/1779577486197899339 — source: x/SD_Tutorial
- Sat Oct 07 Machinedelusion https://x.com/Machinedelusion/status/1710604448840745419 — source: x/Machinedelusion
- Sat Nov 30 rainisto https://x.com/rainisto/status/1862922415275159730 — source: x/rainisto
- Sat Nov 23 rainisto https://x.com/rainisto/status/1860284587974213699 — source: x/rainisto
- Sat Nov 01 Machinedelusion https://x.com/Machinedelusion/status/1984590760600354999 — source: x/Machinedelusion
- Sat May 04 SD_Tutorial https://x.com/SD_Tutorial/status/1786656890060935311 — source: x/SD_Tutorial
- Sat Mar 08 MaxLiu09 https://x.com/MaxLiu09/status/1898292979694997976 — source: x/MaxLiu09
- Sat Mar 02 SD_Tutorial https://x.com/SD_Tutorial/status/1763955260890980663 — source: x/SD_Tutorial
- Sat Jun 29 SD_Tutorial https://x.com/SD_Tutorial/status/1806980345855984059 — source: x/SD_Tutorial
- Sat Jun 15 SD_Tutorial https://x.com/SD_Tutorial/status/1801978512481411327 — source: x/SD_Tutorial
- Sat Jul 09 rainisto https://x.com/rainisto/status/1545836794440290304 — source: x/rainisto
- Sat Jan 27 SD_Tutorial https://x.com/SD_Tutorial/status/1751306222618497178 — source: x/SD_Tutorial
- Sat Jan 27 SD_Tutorial https://x.com/SD_Tutorial/status/1751175255262171204 — source: x/SD_Tutorial
- Sat Jan 13 SD_Tutorial https://x.com/SD_Tutorial/status/1746085013299319016 — source: x/SD_Tutorial
- Sat Feb 03 rainisto https://x.com/rainisto/status/1753754640171126905 — source: x/rainisto
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131825116694688074 — source: x/ComfyUI
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131823190586576922 — source: x/ComfyUI
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131542926970998788 — source: x/ComfyUI
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131542862789787965 — source: x/ComfyUI
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131542841403019409 — source: x/ComfyUI
- Sat Aug 03 SD_Tutorial https://x.com/SD_Tutorial/status/1819614008036806992 — source: x/SD_Tutorial
- Sat Apr 05 MaxLiu09 https://x.com/MaxLiu09/status/1908371537540890950 — source: x/MaxLiu09
- Mon Sep 30 MaxLiu09 https://x.com/MaxLiu09/status/1840709441412632917 — source: x/MaxLiu09
- Mon Sep 25 Machinedelusion https://x.com/Machinedelusion/status/1706244542922686826 — source: x/Machinedelusion
- Mon Sep 16 SD_Tutorial https://x.com/SD_Tutorial/status/1835719701172756592 — source: x/SD_Tutorial
- Mon Nov 30 GoogleDeepMind https://x.com/GoogleDeepMind/status/2127447570523820439 — source: x/GoogleDeepMind
- Mon Nov 30 runwayml https://x.com/runwayml/status/2127446067298152802 — source: x/runwayml
- Mon Nov 23 runwayml https://x.com/runwayml/status/2124894381249585505 — source: x/runwayml
- Mon Nov 23 runwayml https://x.com/runwayml/status/2124872610655994348 — source: x/runwayml
- Mon Nov 23 runwayml https://x.com/runwayml/status/2124857197129560355 — source: x/runwayml
- Mon Nov 18 rainisto https://x.com/rainisto/status/1858381959254188537 — source: x/rainisto
- Mon May 15 huggingface https://x.com/huggingface/status/1658054038879870977 — source: x/huggingface
- Mon May 09 huggingface https://x.com/huggingface/status/1523660456061116416 — source: x/huggingface
- Mon Mar 11 SD_Tutorial https://x.com/SD_Tutorial/status/1767117952074080402 — source: x/SD_Tutorial
- Mon Mar 03 MaxLiu09 https://x.com/MaxLiu09/status/1896549105725522262 — source: x/MaxLiu09
- Mon Jun 17 rainisto https://x.com/rainisto/status/1802706250393678156 — source: x/rainisto
- Mon Jun 14 huggingface https://x.com/huggingface/status/1404467270332583936 — source: x/huggingface
- Mon Jun 09 rainisto https://x.com/rainisto/status/1932108597493948661 — source: x/rainisto
- Mon Jul 22 Machinedelusion https://x.com/Machinedelusion/status/1815480411402977494 — source: x/Machinedelusion
- Mon Jul 15 SD_Tutorial https://x.com/SD_Tutorial/status/1812873026675048662 — source: x/SD_Tutorial
- Mon Jul 08 SD_Tutorial https://x.com/SD_Tutorial/status/1810402970246484066 — source: x/SD_Tutorial
- Mon Feb 08 huggingface https://x.com/huggingface/status/1358842776000098304 — source: x/huggingface
- Mon Dec 23 Machinedelusion https://x.com/Machinedelusion/status/1871270382592045365 — source: x/Machinedelusion
- Mon Dec 12 rainisto https://x.com/rainisto/status/1602232675493978113 — source: x/rainisto
- Mon Dec 07 rainisto https://x.com/rainisto/status/2130054147307434373 — source: x/rainisto
- Mon Dec 07 GoogleDeepMind https://x.com/GoogleDeepMind/status/2129983040265113608 — source: x/GoogleDeepMind
- Mon Dec 07 runwayml https://x.com/runwayml/status/2129970329221222599 — source: x/runwayml
- Mon Dec 07 runwayml https://x.com/runwayml/status/2129970317103960224 — source: x/runwayml
- Mon Aug 28 huggingface https://x.com/huggingface/status/1696090134309974362 — source: x/huggingface
- Mon Aug 15 rainisto https://x.com/rainisto/status/1559107726420152320 — source: x/rainisto
- Mon Aug 12 MaxLiu09 https://x.com/MaxLiu09/status/1823039544624922992 — source: x/MaxLiu09
- Mon Apr 21 rainisto https://x.com/rainisto/status/1914337433182744878 — source: x/rainisto
- Fri Sep 16 rainisto https://x.com/rainisto/status/1570791805180088323 — source: x/rainisto
- Fri May 22 huggingface https://x.com/huggingface/status/1263850138595987457 — source: x/huggingface
- Fri May 10 SD_Tutorial https://x.com/SD_Tutorial/status/1789008373750321400 — source: x/SD_Tutorial
- Fri Jun 21 Machinedelusion https://x.com/Machinedelusion/status/1803959435150397769 — source: x/Machinedelusion
- Fri Jan 10 MaxLiu09 https://x.com/MaxLiu09/status/1877576877017030998 — source: x/MaxLiu09
- Fri Feb 14 huggingface https://x.com/huggingface/status/1228419396932177922 — source: x/huggingface
- Fri Dec 11 ComfyUI https://x.com/ComfyUI/status/2131480887388680352 — source: x/ComfyUI
- Fri Dec 11 ComfyUI https://x.com/ComfyUI/status/2131464554517537022 — source: x/ComfyUI
- Fri Dec 11 ComfyUI https://x.com/ComfyUI/status/2131464439291617548 — source: x/ComfyUI
- Fri Dec 11 GoogleDeepMind https://x.com/GoogleDeepMind/status/2131403865073274908 — source: x/GoogleDeepMind
- Fri Dec 04 GoogleDeepMind https://x.com/GoogleDeepMind/status/2128949248779833491 — source: x/GoogleDeepMind
- Fri Aug 23 Machinedelusion https://x.com/Machinedelusion/status/1827060227969314887 — source: x/Machinedelusion
- Fri Apr 12 SD_Tutorial https://x.com/SD_Tutorial/status/1778691095410696585 — source: x/SD_Tutorial
- Fri Apr 05 SD_Tutorial https://x.com/SD_Tutorial/status/1776349038348238968 — source: x/SD_Tutorial
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112772568776339709 — source: x/BennyDaBall_OG
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112895595375395176 — source: x/BennyDaBall_OG
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112895798417424693 — source: x/BennyDaBall_OG
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112952884535218618 — source: x/BennyDaBall_OG
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112953309266907405 — source: x/BennyDaBall_OG
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113323686250106978 — source: x/BennyDaBall_OG
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113323892919931359 — source: x/BennyDaBall_OG
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113330378354094227 — source: x/BennyDaBall_OG
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113330516485386665 — source: x/BennyDaBall_OG
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113372714555580623 — source: x/BennyDaBall_OG
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113372887369605319 — source: x/BennyDaBall_OG
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113636652866314609 — source: x/BennyDaBall_OG
- 2026-12-13 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113637028491579508 — source: x/BennyDaBall_OG
- 2026-12-13 ComfyUI https://x.com/ComfyUI/status/2120249788050624629 — source: x/ComfyUI
- 2026-12-13 ComfyUI https://x.com/ComfyUI/status/2120316330792595730 — source: x/ComfyUI
- 2026-12-13 ComfyUI https://x.com/ComfyUI/status/2120316342620610911 — source: x/ComfyUI
- 2026-12-13 ComfyUI https://x.com/ComfyUI/status/2120388939353862356 — source: x/ComfyUI
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2120493932232749092 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2120560878919778535 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2120688743111971293 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2120876571829662014 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2120894881774346482 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2120900208536273089 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2120906480400695563 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2121199711055172041 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2121200579724947966 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2121201461711581350 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2121203856755282324 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2121204163782811901 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2121215843753509132 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2121231742342410728 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2121241254604456346 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2121474905351114839 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2121503231771840964 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2121955270519886234 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2122089818540892484 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2122143332092760337 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2122190202810908825 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2122659198437830720 — source: x/MaxLiu09
- 2026-12-13 MaxLiu09 https://x.com/MaxLiu09/status/2122707078196424877 — source: x/MaxLiu09
- 2026-12-13 PixelAigc https://x.com/PixelAigc/status/2127194093268975916 — source: x/PixelAigc
- 2026-12-13 PixelAigc https://x.com/PixelAigc/status/2127222253347840431 — source: x/PixelAigc
- 2026-12-13 PixelAigc https://x.com/PixelAigc/status/2127245183045840903 — source: x/PixelAigc
- 2026-12-13 PixelAigc https://x.com/PixelAigc/status/2127245186422198694 — source: x/PixelAigc
- 2026-12-13 PixelAigc https://x.com/PixelAigc/status/2127298145277415697 — source: x/PixelAigc
- 2026-12-13 PixelAigc https://x.com/PixelAigc/status/2127310336940523528 — source: x/PixelAigc
- 2026-12-13 PixelAigc https://x.com/PixelAigc/status/2127321360523567116 — source: x/PixelAigc
- 2026-12-13 PixelAigc https://x.com/PixelAigc/status/2127340532741644393 — source: x/PixelAigc
- 2026-12-13 ReflctWillie https://x.com/ReflctWillie/status/2045951178035618175 — source: x/ReflctWillie
- 2026-12-13 ReflctWillie https://x.com/ReflctWillie/status/2045951180044701766 — source: x/ReflctWillie
- 2026-12-13 xieenze_jr https://x.com/xieenze_jr/status/1974992348808663240 — source: x/xieenze_jr
- 2026-12-13 xieenze_jr https://x.com/xieenze_jr/status/1975624827261362408 — source: x/xieenze_jr
- 2026-12-13 xieenze_jr https://x.com/xieenze_jr/status/1975628305761251427 — source: x/xieenze_jr
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112772568776339709 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113372714555580623 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113372887369605319 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113636652866314609 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113637028491579508 — source: x/BennyDaBall_OG
- 2026-12-14 ComfyUI https://x.com/ComfyUI/status/2120249788050624629 — source: x/ComfyUI
- 2026-12-14 ComfyUI https://x.com/ComfyUI/status/2120316330792595730 — source: x/ComfyUI
- 2026-12-14 ComfyUI https://x.com/ComfyUI/status/2120316342620610911 — source: x/ComfyUI
- 2026-12-14 ComfyUI https://x.com/ComfyUI/status/2120388939353862356 — source: x/ComfyUI
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120493932232749092 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120560878919778535 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120688743111971293 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120876571829662014 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120894881774346482 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120900208536273089 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120906480400695563 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121199711055172041 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121200579724947966 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121201461711581350 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121203856755282324 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121204163782811901 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121215843753509132 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121231742342410728 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121241254604456346 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121474905351114839 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121503231771840964 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121955270519886234 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2122089818540892484 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2122143332092760337 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2122190202810908825 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2122659198437830720 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2122707078196424877 — source: x/MaxLiu09
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2031031865977590166 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2048844399203783125 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2048878733272965120 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2050970566421631275 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2051016745549185376 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2051296715781619829 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2051302324904001867 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2052010860835422241 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2052387309371207720 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2052766937013191002 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2054211546817978678 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2054222862769115240 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2054525884514595191 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2054843392660562097 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2054846662460297572 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2054943276805885975 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2055277439362736530 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2056810760056254718 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2057062456522891451 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2057798998816067774 — source: x/Nekodificador
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2127402186879668619 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2127402191417917653 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2127553298538639381 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2127553301554356379 — source: x/PixelAigc
- 2026-12-14 ReflctWillie https://x.com/ReflctWillie/status/2045951178035618175 — source: x/ReflctWillie
- 2026-12-14 ReflctWillie https://x.com/ReflctWillie/status/2045951180044701766 — source: x/ReflctWillie
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/1938663116147216715 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/1940106563148292575 — source: x/akatz_ai

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

weekly lab diff — cutoff 2026-12-07

======================================================================
[Qwen] top by lastModified: <<< FRESH
   *NEW* Qwen/Qwen4-35B-A3B-FP8  dl=196379  2026-12-08
   *NEW* Qwen/Qwen4-35B-A3B  dl=290818  2026-12-08
         Qwen/Qwen2-VL-2B-Instruct  dl=896378  2026-11-20
         Qwen/Qwen3.6-27B  dl=1593521  2026-11-20
         Qwen/Qwen3.5-27B  dl=1427330  2026-11-20
======================================================================
[MiniMaxAI] top by lastModified:
         MiniMaxAI/MiniMax-H3  dl=5971605  2026-11-24
         MiniMaxAI/MiniMax-M2  dl=96501  2026-11-19
         MiniMaxAI/MiniMax-M2.1  dl=13759  2026-11-19
         MiniMaxAI/MiniMax-M2.5  dl=126863  2026-11-19
         MiniMaxAI/MiniMax-M3  dl=395252  2026-11-19
======================================================================
[black-forest-labs] top by lastModified:
         black-forest-labs/flung-8b  dl=6390  2026-12-04
         black-forest-labs/FLUX.1-schnell  dl=289581  2026-11-19
         black-forest-labs/FLUX.1-schnell-onnx  dl=0  2026-11-19
         black-forest-labs/FLUX.1-dev  dl=283067  2026-11-19
         black-forest-labs/FLUX.1-Fill-dev  dl=45542  2026-11-19
======================================================================
[meta-llama] top by lastModified:
         meta-llama/Prompt-Guard-86M  dl=29919  2025-11-12
         meta-llama/Meta-Llama-3-8B-Instruct  dl=558685  2025-06-18
         meta-llama/Meta-Llama-3-70B-Instruct  dl=41740  2025-06-18
         meta-llama/Llama-4-Maverick-17B-128E-Instruct  dl=21604  2025-05-22
         meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8  dl=5053  2025-05-22
======================================================================
[stabilityai] top by lastModified: <<< FRESH
   *NEW* stabilityai/stable-diffusion-3-medium-diffusers  dl=15773  2026-12-10
   *NEW* stabilityai/stable-diffusion-3-medium  dl=2304  2026-12-10
   *NEW* stabilityai/stable-diffusion-3.5-medium  dl=126469  2026-12-10
   *NEW* stabilityai/stable-diffusion-3.5-large-turbo  dl=2181  2026-12-10
   *NEW* stabilityai/stable-diffusion-3.5-large  dl=43840  2026-12-10
======================================================================
[mistralai] top by lastModified:
         mistralai/Mistral-Multimodal-Embed-1B  dl=18839  2026-12-01
         mistralai/Voxtral-Mini-4B-Realtime-Arabic  dl=3658  2026-12-01
         mistralai/Mistral-Small-4-119B-2603-eagle  dl=538  2026-11-24
         mistralai/Leanstral-2603  dl=197  2026-11-24
         mistralai/Leanstral-1.5-119B-A6B  dl=1052  2026-11-24
======================================================================
[deepseek-ai] top by lastModified:
         deepseek-ai/DeepSeek-V4.1-Flash-1017  dl=508849  2026-11-10
         deepseek-ai/DeepSeek-V4.1-Flash  dl=480395  2026-10-16
         deepseek-ai/DeepSeek-V4-Flash-Vision-Exp  dl=27410  2026-09-01
         deepseek-ai/DeepSeek-V4-Pro-0813  dl=40146  2026-08-13
         deepseek-ai/DeepSeek-V4-Flash-0731  dl=842875  2026-08-01
======================================================================
[facebook] top by lastModified: <<< FRESH
   *NEW* facebook/grog3d  dl=572  2026-12-11
   *NEW* facebook/surround  dl=0  2026-12-11
   *NEW* facebook/universal-brain-base  dl=35262  2026-12-09
   *NEW* facebook/universal-brain-small  dl=4200  2026-12-09
   *NEW* facebook/universal-brain-tiny  dl=15247  2026-12-09
======================================================================
[fishaudio] top by lastModified:
         fishaudio/drama-3  dl=133769  2026-10-29
         fishaudio/drama-3-int4  dl=11790  2026-10-14
         fishaudio/s2-pro  dl=51680  2026-03-11
         fishaudio/s1-mini  dl=2684  2026-02-06
         fishaudio/fish-speech-1.5  dl=6847  2025-03-25
======================================================================
[Comfy-Org] top by lastModified: <<< FRESH
   *NEW* Comfy-Org/Direct3D-v3  dl=13226  2026-12-12
   *NEW* Comfy-Org/ACE-Music-V1-Flash  dl=19178  2026-12-11
   *NEW* Comfy-Org/SenseNova-Realita  dl=2959  2026-12-10
   *NEW* Comfy-Org/PAN2  dl=131283  2026-12-10
   *NEW* Comfy-Org/Qwen3-VL  dl=1241371  2026-12-09
======================================================================
[Lightricks] top by lastModified:
         Lightricks/LTX-2.5-Diffusers  dl=49381  2026-11-30
         Lightricks/LTX-2.5-Pre-Trained  dl=231  2026-11-26
         Lightricks/LTX-2.3-22b-IC-LoRA-Deblur  dl=2107  2026-11-26
         Lightricks/LTX-2.5-22b-IC-LoRA-Colorization  dl=158215  2026-11-26
         Lightricks/LTX-2.3-22b-IC-LoRA-Clean-Plate  dl=4498  2026-11-26
======================================================================
[meituan-longcat] top by lastModified: <<< FRESH
   *NEW* meituan-longcat/LongCat-AudioDiT2-AR-2.5B  dl=0  2026-12-09
   *NEW* meituan-longcat/LongCat-AudioDiT2-NAR-3.5B  dl=0  2026-12-09
   *NEW* meituan-longcat/VGR-Searcher-9B  dl=45  2026-12-08
   *NEW* meituan-longcat/VGR-Searcher-9B-SFT  dl=45  2026-12-08
         meituan-longcat/LongCat-Video-Avatar-1.6  dl=12097  2026-11-13
======================================================================
[Wan-AI] top by lastModified:
         Wan-AI/Wan2.2-Animate-2-14B-Diffusers  dl=31442  2026-08-13
         Wan-AI/Wan2.2-Animate-2-14B-Distilled-Diffusers  dl=16906  2026-08-13
         Wan-AI/Wan2.2-Animate-2-14B  dl=0  2026-08-09
         Wan-AI/Wan-Dancer-14B  dl=5003  2026-07-17
         Wan-AI/Wan2.2-Animate-14B-Diffusers  dl=3269  2025-11-13
======================================================================
[google] top by lastModified: <<< FRESH
   *NEW* google/datagemma-rig-27b-it  dl=69  2026-12-11
   *NEW* google/datagemma-rag-27b-it  dl=84  2026-12-11
   *NEW* google/gnm-v3  dl=0  2026-12-09
   *NEW* google/magenta-realtime-3  dl=14969  2026-12-07
   *NEW* google/magenta-realtime-2  dl=41084  2026-12-07
======================================================================
[tencent] top by lastModified: <<< FRESH
   *NEW* tencent/WeMM-Embedding-Omni-9B-FP8  dl=2207  2026-12-11
   *NEW* tencent/WeMM-Embedding-Omni-9B  dl=1684  2026-12-11
   *NEW* tencent/WeMM-Embedding-Omni-5B-FP8  dl=133  2026-12-11
   *NEW* tencent/WeMM-Embedding-Omni-5B  dl=1114  2026-12-11
   *NEW* tencent/WeMM-Embedding-Omni-3B-FP8  dl=111  2026-12-11
======================================================================
[nvidia] top by lastModified: <<< FRESH
   *NEW* nvidia/diffusiongemma-26B-A4B-it-NVFP4-SoloSpec  dl=67  2026-12-13
   *NEW* nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-SoloSpec  dl=74  2026-12-13
   *NEW* nvidia/Qwen3.8-27B-SoloSpec  dl=201  2026-12-13
   *NEW* nvidia/Halos-Safety-Reasoner  dl=2112  2026-12-12
   *NEW* nvidia/EgoHand-v2-EA  dl=0  2026-12-11

## 2026-12-15 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 0; hf trending: 6; hf downloads: 2; datasets: 1; civitai: 0; x: 266
# Weekly watch — 2026-12-15
Window: last 2 day(s) (2026-12-14 .. 2026-12-15)

## Reddit — 0 posts with 50+ upvotes

NONE CAPTURED in window — Reddit sources walled (see digest logs). Daily run retries automatically.

## HuggingFace trending models — 6

- deepseek-ai/DeepSeek-V4.1-Flash-1214 (likes 1970, downloads 0) https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- weightspacelabs/theta-3B (likes 435, downloads 4009) https://huggingface.co/weightspacelabs/theta-3B
- BILGEM-AI/Bilge-9B-base (likes 404, downloads 3366) https://huggingface.co/BILGEM-AI/Bilge-9B-base
- SteelmanLabs/Dexter-1-0.8B (likes 351, downloads 1250) https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Cloudflare/clef-2 (likes 325, downloads 1537) https://huggingface.co/Cloudflare/clef-2
- Cloudflare/clef-2 (likes 264, downloads 853) https://huggingface.co/Cloudflare/clef-2

## HuggingFace top-download models — 2

- Alibaba-NLP/gte-multilingual-base (downloads 13273163) https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Alibaba-NLP/gte-multilingual-base (downloads 13273163) https://huggingface.co/Alibaba-NLP/gte-multilingual-base

## HuggingFace trending datasets — 1

- actava/verticalexploit https://huggingface.co/datasets/actava/verticalexploit

## X accounts — 266

- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130759360255025466 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130758474397261981 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130723592057028619 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130723529385816193 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130716699557249193 — source: x/ComfyUI
- Tue Dec 15 ComfyUI https://x.com/ComfyUI/status/2132638380584505736 — source: x/ComfyUI
- Tue Dec 15 ComfyUI https://x.com/ComfyUI/status/2132638112048394451 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131173445891490194 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131173033503334422 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131172234509373799 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131117189650587951 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131117115398885560 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131086604412350485 — source: x/ComfyUI
- Sun Dec 13 ComfyUI https://x.com/ComfyUI/status/2131968397277900839 — source: x/ComfyUI
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131825116694688074 — source: x/ComfyUI
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131823190586576922 — source: x/ComfyUI
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131542926970998788 — source: x/ComfyUI
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131542862789787965 — source: x/ComfyUI
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131542841403019409 — source: x/ComfyUI
- Mon Dec 14 ComfyUI https://x.com/ComfyUI/status/2132524090548486342 — source: x/ComfyUI
- Mon Dec 14 ComfyUI https://x.com/ComfyUI/status/2132524078762541427 — source: x/ComfyUI
- Mon Dec 14 ComfyUI https://x.com/ComfyUI/status/2132388206884925643 — source: x/ComfyUI
- Fri Dec 11 ComfyUI https://x.com/ComfyUI/status/2131480887388680352 — source: x/ComfyUI
- Fri Dec 11 ComfyUI https://x.com/ComfyUI/status/2131464554517537022 — source: x/ComfyUI
- Fri Dec 11 ComfyUI https://x.com/ComfyUI/status/2131464439291617548 — source: x/ComfyUI
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2112772568776339709 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113372714555580623 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113372887369605319 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113636652866314609 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2113637028491579508 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2114108014986661972 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2114353922835890661 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2114391362921709777 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2114482374448980275 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2114482650648076684 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2114758163803033673 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2114761103205073011 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2114761261523022332 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115077058011312470 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115077142551613888 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115084654877266141 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115084757239300291 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115445573587251655 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115446191345246707 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115473556217749885 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115476072556814586 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115507252438368291 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115507322072019088 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115833227386458219 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115833575735984397 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115874694427512982 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2115876640945299943 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2116169886791545247 — source: x/BennyDaBall_OG
- 2026-12-14 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2116178173041782983 — source: x/BennyDaBall_OG
- 2026-12-14 ComfyUI https://x.com/ComfyUI/status/2120249788050624629 — source: x/ComfyUI
- 2026-12-14 ComfyUI https://x.com/ComfyUI/status/2120316330792595730 — source: x/ComfyUI
- 2026-12-14 ComfyUI https://x.com/ComfyUI/status/2120316342620610911 — source: x/ComfyUI
- 2026-12-14 ComfyUI https://x.com/ComfyUI/status/2120388939353862356 — source: x/ComfyUI
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120493932232749092 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120560878919778535 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120688743111971293 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120876571829662014 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120894881774346482 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120900208536273089 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2120906480400695563 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121199711055172041 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121200579724947966 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121201461711581350 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121203856755282324 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121204163782811901 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121215843753509132 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121231742342410728 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121241254604456346 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121474905351114839 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121503231771840964 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2121955270519886234 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2122089818540892484 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2122143332092760337 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2122190202810908825 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2122659198437830720 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2122707078196424877 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126133597073821942 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126170176626499822 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126179655329906799 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126389768267419793 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126529083698008505 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126531444709417104 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126567024403091872 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126570465926000710 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126571539193847849 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126573765459095810 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126581164249080266 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126586255333044427 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126593293387768231 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126594442887057784 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126600340468363425 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126602139724398859 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126750255958098054 — source: x/MaxLiu09
- 2026-12-14 MaxLiu09 https://x.com/MaxLiu09/status/2126956248675598623 — source: x/MaxLiu09
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2031031865977590166 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2048844399203783125 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2048878733272965120 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2050970566421631275 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2051016745549185376 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2051296715781619829 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2051302324904001867 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2052010860835422241 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2052387309371207720 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2052766937013191002 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2054211546817978678 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2054222862769115240 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2054525884514595191 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2054843392660562097 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2054846662460297572 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2054943276805885975 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2055277439362736530 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2056810760056254718 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2057062456522891451 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2057798998816067774 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2107068313008476609 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2107104897565151396 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2107786717293896060 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2107799440689971235 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2108553838093558111 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2108584450531774974 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2110371352142324163 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2110751201105256925 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2110913438293647789 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2111043830476607511 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2112548930948866432 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2112587573621399633 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2113284289098022983 — source: x/Nekodificador
- 2026-12-14 Nekodificador https://x.com/Nekodificador/status/2113295017087476019 — source: x/Nekodificador
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2127402186879668619 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2127402191417917653 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2127553298538639381 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2127553301554356379 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2129379077337596413 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2129509561300369426 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2129556430994674147 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2129559215916437744 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2129578353275375864 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2129578999219204142 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2129726522563191288 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2129825819170373873 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2129941322005905801 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2129942044210848103 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2129954983546065151 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2129963818218557735 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2130064486493036971 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2130070851089543234 — source: x/PixelAigc
- 2026-12-14 PixelAigc https://x.com/PixelAigc/status/2130074188174242099 — source: x/PixelAigc
- 2026-12-14 ReflctWillie https://x.com/ReflctWillie/status/2045951178035618175 — source: x/ReflctWillie
- 2026-12-14 ReflctWillie https://x.com/ReflctWillie/status/2045951180044701766 — source: x/ReflctWillie
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/1938663116147216715 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/1940106563148292575 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2095955937811181760 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2095956098415267929 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2096063637266067863 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2096520424112738513 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2096691928595358205 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2096745595675496579 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2096754625047388451 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2097087490490323440 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2097172275057533402 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2097394956457623964 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2097406645060186606 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2097412632194277645 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2097807443275452690 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2097847727388606511 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2097864332797440236 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2098497348783771947 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2098497579025928446 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2098972339664994316 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2099396304153801150 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2099596394227024051 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2099664945097146374 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2099750091972378631 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2100435365215834273 — source: x/akatz_ai
- 2026-12-14 akatz_ai https://x.com/akatz_ai/status/2100711285260460385 — source: x/akatz_ai
- 2026-12-14 diodiogod https://x.com/diodiogod/status/602773488990957568 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/603461026823045122 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/603518339982315522 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/603518392528556032 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/603595203321049089 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/603598267444658176 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/603913556120088576 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/604201281050181632 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/604201743530885120 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/604244392883290113 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/604246662404390912 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/604607124363042817 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/604607474637762560 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/604706482051911680 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/604876511863144448 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/604964009628950528 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/605003949536468992 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/605985585568686081 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/606006326313877504 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/606007929221713920 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/606052021897035776 — source: x/diodiogod
- 2026-12-14 diodiogod https://x.com/diodiogod/status/606326719323074560 — source: x/diodiogod
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/1993637743960670709 — source: x/xieenze_jr
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/2033579332858241455 — source: x/xieenze_jr
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/2033617732147810782 — source: x/xieenze_jr
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/2033828396183011764 — source: x/xieenze_jr
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/2039049400190939426 — source: x/xieenze_jr
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/2039282497167466657 — source: x/xieenze_jr
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/2039296941641572563 — source: x/xieenze_jr
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/2041547072261050802 — source: x/xieenze_jr
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/2045011455372927269 — source: x/xieenze_jr
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/2045011628073390509 — source: x/xieenze_jr
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/2045012529999655074 — source: x/xieenze_jr
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/2049381471669080209 — source: x/xieenze_jr
- 2026-12-14 xieenze_jr https://x.com/xieenze_jr/status/2049515120687018024 — source: x/xieenze_jr
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2109312715026047253 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2109312964989722699 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2109430579427217810 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2110083887510499795 — source: x/BennyDaBall_OG
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2118002398711210191 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2118647293608136806 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2118667073786380773 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2118734635173851399 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119060790263337353 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119068129678807335 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119075217134035090 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119076958416101567 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119110531529527604 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119560017624158265 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119608318343954937 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119612245504364772 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119626608873287770 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119630343745740951 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2120373545213833301 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2120393150120575107 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2120465363427299563 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2120487569179971889 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2120493932232749092 — source: x/MaxLiu09
- 2026-12-15 MiniMax_AI https://x.com/MiniMax_AI/status/2095228354211594543 — source: x/MiniMax_AI
- 2026-12-15 MiniMax_AI https://x.com/MiniMax_AI/status/2095493950765441431 — source: x/MiniMax_AI
- 2026-12-15 MiniMax_AI https://x.com/MiniMax_AI/status/2095950026463646134 — source: x/MiniMax_AI
- 2026-12-15 MiniMax_AI https://x.com/MiniMax_AI/status/2095951439780774370 — source: x/MiniMax_AI
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1848126704403034167 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1855115378461950389 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1880884303640555563 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1881083149914083818 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1881473681995841954 — source: x/akatz_ai
- 2026-12-15 diodiogod https://x.com/diodiogod/status/596659777830195201 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/596917984892821504 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/596995999010136064 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/597061099825967105 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/597061522733412352 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/597096387566637056 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/597276313267740672 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/597627329293094912 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/597828593834528768 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/598080214778839040 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/598529215198167042 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/598744668201857024 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/599112436247961600 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/599271136614977537 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/599271441020813312 — source: x/diodiogod
- 2026-12-15 xieenze_jr https://x.com/xieenze_jr/status/1874579288391073936 — source: x/xieenze_jr
- 2026-12-15 xieenze_jr https://x.com/xieenze_jr/status/1885510823767875799 — source: x/xieenze_jr
- 2026-12-15 xieenze_jr https://x.com/xieenze_jr/status/1885510968664351094 — source: x/xieenze_jr
- 2026-12-15 xieenze_jr https://x.com/xieenze_jr/status/1887757682771193870 — source: x/xieenze_jr

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

## 2026-12-16 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 162; hf trending: 6; hf downloads: 1; datasets: 4; civitai: 0; x: 287
# Weekly watch — 2026-12-16
Window: last 2 day(s) (2026-12-15 .. 2026-12-16)

## Reddit — 162 posts with 50+ upvotes

- **1618** t3_1yklrpj (2026-12-16) https://thehill.com/policy/technology/6231677-trump-approves-ai-chip-sales/
- **1425** t3_1yl0nu6 (2026-12-15) https://i.redd.it/h094x3pltl7i1.png
- **1293** t3_1ylirh7 (2026-12-16) https://www.reddit.com/r/LocalLLaMA/comments/1ylirh7/guys_for_the_love_of_god_stop_advertising_running/
- **1040** t3_1yl94k0 (2026-12-16) https://v.redd.it/r3dn80nmyn7i1
- **695** award_hehehe_2 (2026-12-15) https://v.redd.it/y0i5ck0hdk7i1
- **641** t3_1yjbkpv (2026-12-16) https://www.reddit.com/r/LocalLLaMA/comments/1yjbkpv/qwen4_you_can_use_a_higher_quant_engram_table/
- **640** t3_1yjbkpv (2026-12-15) https://www.reddit.com/r/LocalLLaMA/comments/1yjbkpv/qwen4_you_can_use_a_higher_quant_engram_table/
- **626** t3_1yh9xmn (2026-12-15) https://www.reddit.com/r/LocalLLaMA/comments/1yh9xmn/organized_effort_to_track_you_new_bill_to/
- **625** t3_1yh9xmn (2026-12-16) https://www.reddit.com/r/LocalLLaMA/comments/1yh9xmn/organized_effort_to_track_you_new_bill_to/
- **540** award_obsessed_2 (2026-12-16) https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- **539** award_obsessed_2 (2026-12-15) https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- **498** t3_1yj0t8e (2026-12-16) https://v.redd.it/8dt8ypycu37i1
- **496** t3_1yj0t8e (2026-12-15) https://v.redd.it/8dt8ypycu37i1
- **493** t3_1yl7m4d (2026-12-16) https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- **483** t3_1yl3npa (2026-12-15) https://openai.com/index/meet-skydive/
- **468** t3_1ykpncg (2026-12-16) https://www.reddit.com/gallery/1ykpncg
- **446** t3_1ykpncg (2026-12-15) https://www.reddit.com/gallery/1ykpncg
- **431** t3_1ygtymg (2026-12-16) https://github.com/QwenLM/open-computer-use/pull/9/changes
- **430** t3_1ygtymg (2026-12-15) https://github.com/QwenLM/open-computer-use/pull/9/changes
- **428** t3_1ygype8 (2026-12-15) https://www.reddit.com/gallery/1ygype8
- **427** t3_1ygype8 (2026-12-16) https://www.reddit.com/gallery/1ygype8
- **408** t3_1yhtn02 (2026-12-16) https://i.redd.it/nk2i71mprs6i1.png
- **401** t3_1yhtn02 (2026-12-15) https://i.redd.it/nk2i71mprs6i1.png
- **375** t3_1ylj5qa (2026-12-16) https://i.redd.it/36geg9zzsq7i1.png
- **364** t3_1yl4k5l (2026-12-16) https://i.redd.it/da4vc9gipm7i1.png
- **360** t3_1ylo3cm (2026-12-16) https://i.redd.it/k97f2qgxrr7i1.png
- **356** t3_1yja32n (2026-12-16) https://www.youtube.com/watch?v=FoSIZ9z7I1A
- **356** t3_1yjt0ix (2026-12-16) https://v.redd.it/pfrrfc5c6b7i1
- **355** t3_1yja32n (2026-12-15) https://www.youtube.com/watch?v=FoSIZ9z7I1A
- **350** t3_1yjt0ix (2026-12-15) https://v.redd.it/pfrrfc5c6b7i1
- **335** t3_1yklfnc (2026-12-16) https://www.tomshardware.com/pc-components/gpus/devs-open-source-program-lets-nvidia-and-amd-gpus-share-vram-directly-in-one-pc-rtx-3080-and-radeon-rx-6800-xt-train-an-ai-model-20-percent-faster-by-skipping-system-ram-using-vramshare
- **324** t3_1yhmm1n (2026-12-15) https://allenai.org/blog/google-cloud-neurips
- **323** t3_1yhmm1n (2026-12-16) https://allenai.org/blog/google-cloud-neurips
- **319** t3_1yljrqm (2026-12-16) https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- **317** t3_1yklfnc (2026-12-15) https://www.tomshardware.com/pc-components/gpus/devs-open-source-program-lets-nvidia-and-amd-gpus-share-vram-directly-in-one-pc-rtx-3080-and-radeon-rx-6800-xt-train-an-ai-model-20-percent-faster-by-skipping-system-ram-using-vramshare
- **317** t3_1yko8qo (2026-12-16) https://www.reddit.com/r/LocalLLaMA/comments/1yko8qo/deepseek_v41_flash_1214_is_out_and_i_just_found/
- **312** t3_1yl7m4d (2026-12-15) https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- **310** t3_1yl80od (2026-12-16) https://www.reddit.com/r/LocalLLaMA/comments/1yl80od/ddr5_is_more_valuable_than_gold/
- **307** t3_1yko8qo (2026-12-15) https://www.reddit.com/r/LocalLLaMA/comments/1yko8qo/deepseek_v41_flash_1214_is_out_and_i_just_found/
- **274** t3_1yi2kql (2026-12-16) /r/PiCodingAgent/comments/1yhvuzr/pi_191_what_did_i_just_see_pi_displaying_a_full/
- **273** t3_1yi2kql (2026-12-15) /r/PiCodingAgent/comments/1yhvuzr/pi_191_what_did_i_just_see_pi_displaying_a_full/
- **269** t3_1yl3e8b (2026-12-15) https://i.redd.it/y2q6i1lqgm7i1.png
- **258** t3_1yh2eqf (2026-12-16) https://news.mit.edu/2026/designing-deep-learning-models-require-less-memory-power-when-deployed-1209
- **255** t3_1yl3pcx (2026-12-16) https://www.reddit.com/r/LocalLLaMA/comments/1yl3pcx/have_you_cleaned_your_tv_yet/
- **254** t3_1yh2eqf (2026-12-15) https://news.mit.edu/2026/designing-deep-learning-models-require-less-memory-power-when-deployed-1209
- **243** t3_1yl4k5l (2026-12-15) https://i.redd.it/da4vc9gipm7i1.png
- **242** t3_1ygxb0l (2026-12-15) https://huggingface.co/google/magenta-realtime-3
- **242** t3_1ygxb0l (2026-12-16) https://huggingface.co/google/magenta-realtime-3
- **238** t3_1yfyt51 (2026-12-15) https://weightspacelabs.ai/theta/
- **232** t3_1ylecqr (2026-12-16) https://v.redd.it/5taozhawnp7i1
- **230** t3_1yjlw7z (2026-12-15) https://nexustrade.io/blog/aurora-r1-open-source-trading-ai-20261210
- **230** t3_1yjlw7z (2026-12-16) https://nexustrade.io/blog/aurora-r1-open-source-trading-ai-20261210
- **229** t3_1yjxw5c (2026-12-15) https://www.reddit.com/r/LocalLLaMA/comments/1yjxw5c/qfn_is_2027s_model_of_the_year/
- **229** t3_1yjxw5c (2026-12-16) https://www.reddit.com/r/LocalLLaMA/comments/1yjxw5c/qfn_is_2027s_model_of_the_year/
- **228** t3_1ygfp6u (2026-12-15) https://www.reddit.com/r/LocalLLaMA/comments/1ygfp6u/the_propaganda_coming_out_is_on_another_level/
- **228** t3_1ygfp6u (2026-12-16) https://www.reddit.com/r/LocalLLaMA/comments/1ygfp6u/the_propaganda_coming_out_is_on_another_level/
- **220** t3_1yh8a8y (2026-12-16) https://v.redd.it/3d9obvz69n6i1
- **218** t3_1yh8a8y (2026-12-15) https://v.redd.it/3d9obvz69n6i1
- **216** t3_1ykzedu (2026-12-16) https://v.redd.it/uwjv5qvckl7i1
- **214** award_this_3 (2026-12-16) https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- **213** award_this_3 (2026-12-15) https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- **210** t3_1yjk804 (2026-12-15) https://i.redd.it/gphuz1mom87i1.png
- **210** t3_1yjk804 (2026-12-16) https://i.redd.it/gphuz1mom87i1.png
- **208** t3_1yl0llo (2026-12-16) https://www.reddit.com/r/LocalLLaMA/comments/1yl0llo/aa_still_has_no_benchmark_for_deepseek_v41_flash/
- **207** t3_1yj6e78 (2026-12-15) https://huggingface.co/bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF
- **207** t3_1yj6e78 (2026-12-16) https://huggingface.co/bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF
- **204** t3_1yhbj16 (2026-12-16) https://www.reddit.com/r/LocalLLaMA/comments/1yhbj16/qwen435b_is_good_at_reverse_engineering/
- **202** t3_1yhbj16 (2026-12-15) https://www.reddit.com/r/LocalLLaMA/comments/1yhbj16/qwen435b_is_good_at_reverse_engineering/
- **196** t3_1ylob9j (2026-12-16) https://i.redd.it/ccr78q4jtr7i1.png
- **190** t3_1yhoehw (2026-12-15) https://www.reddit.com/r/StableDiffusion/comments/1yhoehw/ideogram_46_dev_ama_with_ideogram_ceo_and_head_of/
- **190** t3_1yhoehw (2026-12-16) https://www.reddit.com/r/StableDiffusion/comments/1yhoehw/ideogram_46_dev_ama_with_ideogram_ceo_and_head_of/
- **188** t3_1yl80od (2026-12-15) https://www.reddit.com/r/LocalLLaMA/comments/1yl80od/ddr5_is_more_valuable_than_gold/
- **185** t3_1yjwlkb (2026-12-16) https://i.redd.it/j84iajrmac7i1.png
- **185** t3_1ylr91i (2026-12-16) https://i.redd.it/bzq2vq52fs7i1.png
- **184** t3_1ykycbj (2026-12-15) https://i.redd.it/h9k8sfhdcl7i1.jpeg
- **183** t3_1yh4tgh (2026-12-15) https://www.reddit.com/r/LocalLLaMA/comments/1yh4tgh/is_this_current_consensus_qfn_qwen4_qwen38/
- **183** t3_1yjwlkb (2026-12-15) https://i.redd.it/j84iajrmac7i1.png
- **180** t3_1yjrtbf (2026-12-15) https://v.redd.it/fn4xkuisya7i1
- **180** t3_1ykw1yc (2026-12-15) https://v.redd.it/0hka9ytosk7i1
- **178** t3_1yl3pcx (2026-12-15) https://www.reddit.com/r/LocalLLaMA/comments/1yl3pcx/have_you_cleaned_your_tv_yet/
- **178** t3_1ykxf6o (2026-12-16) https://v.redd.it/1beueffi5l7i1
- **176** t3_1ykzedu (2026-12-15) https://v.redd.it/uwjv5qvckl7i1
- **167** t3_1ygsmv6 (2026-12-16) https://v.redd.it/58zad64sxj6i1
- **166** t3_1yl0llo (2026-12-15) https://www.reddit.com/r/LocalLLaMA/comments/1yl0llo/aa_still_has_no_benchmark_for_deepseek_v41_flash/
- **166** award_free_heartwarming (2026-12-16) https://v.redd.it/ch8pszul4y6i1
- **164** t3_1ykwz3q (2026-12-15) https://v.redd.it/4qkhbznr1l7i1
- **163** award_free_heartwarming (2026-12-15) https://v.redd.it/ch8pszul4y6i1
- **162** t3_1yhe5ub (2026-12-15) https://www.reddit.com/gallery/1yhe5ub
- **162** t3_1yhe5ub (2026-12-16) https://www.reddit.com/gallery/1yhe5ub
- **160** t3_1yi893k (2026-12-15) https://www.reddit.com/gallery/1yi893k
- **160** t3_1yi893k (2026-12-16) https://www.reddit.com/gallery/1yi893k
- **156** t3_1yhrpc1 (2026-12-16) https://www.youtube.com/watch?v=oD85kYLJ5LA
- **154** t3_1yhrpc1 (2026-12-15) https://www.youtube.com/watch?v=oD85kYLJ5LA
- **153** award_wow_2 (2026-12-15) https://v.redd.it/uoyigaro177i1
- **153** award_wow_2 (2026-12-16) https://v.redd.it/uoyigaro177i1
- **152** t3_1ykssh5 (2026-12-15) https://v.redd.it/1j213muk8k7i1
- **152** t3_1yj65y0 (2026-12-16) https://v.redd.it/1amrloq0857i1
- **146** t3_1yj7s0v (2026-12-16) https://v.redd.it/dr7fym9bo57i1
- **140** t3_1yhdhkb (2026-12-15) https://www.reddit.com/gallery/1yhdhkb
- **140** t3_1yj7s0v (2026-12-15) https://v.redd.it/dr7fym9bo57i1
- **140** t3_1yhdhkb (2026-12-16) https://www.reddit.com/gallery/1yhdhkb
- **136** t3_1yj65y0 (2026-12-15) https://v.redd.it/1amrloq0857i1
- **134** t3_1yigrrl (2026-12-16) https://www.reddit.com/r/StableDiffusion/comments/1yigrrl/acemusic_v1_flash_released/
- **132** t3_1yigrrl (2026-12-15) https://www.reddit.com/r/StableDiffusion/comments/1yigrrl/acemusic_v1_flash_released/
- **128** t3_1ylefzd (2026-12-16) https://www.reddit.com/gallery/1ylefzd
- **125** t3_1ylslrz (2026-12-16) https://v.redd.it/vky4n9f8ps7i1
- **124** t3_1yl2q50 (2026-12-15) https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/
- **112** t3_1yj2fan (2026-12-16) https://www.reddit.com/gallery/1yj2fan
- **111** t3_1yjm854 (2026-12-16) https://v.redd.it/ftmk7lf4797i1
- **110** t3_1yj2fan (2026-12-15) https://www.reddit.com/gallery/1yj2fan
- **110** t3_1yjm854 (2026-12-15) https://v.redd.it/ftmk7lf4797i1
- **108** t3_1yijeea (2026-12-15) https://v.redd.it/2xvlxm5a9z6i1
- **108** t3_1yijeea (2026-12-16) https://v.redd.it/2xvlxm5a9z6i1
- **106** t3_1yio6l3 (2026-12-15) https://v.redd.it/8enosfl7907i1
- **106** t3_1yio6l3 (2026-12-16) https://v.redd.it/8enosfl7907i1
- **103** t3_1ykjjxr (2026-12-15) https://v.redd.it/rj13vtmu2i7i1
- **103** t3_1ykzflf (2026-12-16) https://v.redd.it/wxon63mrkl7i1
- **103** award_sipping_tea_2 (2026-12-16) https://v.redd.it/ocxmjg52qn7i1
- **101** t3_1yhw6q2 (2026-12-16) https://v.redd.it/cuv11nwdct6i1
- **100** t3_1yhw6q2 (2026-12-15) https://v.redd.it/cuv11nwdct6i1
- **99** t3_1ykvyx0 (2026-12-16) https://www.reddit.com/gallery/1ykvyx0
- **95** t3_1yh0fdl (2026-12-15) https://github.com/shootthesound/Fizgig
- **95** t3_1yh0fdl (2026-12-16) https://github.com/shootthesound/Fizgig
- **95** t3_1yh295c (2026-12-16) https://v.redd.it/syo5jzc3xl6i1
- **94** t3_1ygyoju (2026-12-15) https://www.reddit.com/r/StableDiffusion/comments/1ygyoju/seed_hunter_35_official_release/
- **94** t3_1yh295c (2026-12-15) https://v.redd.it/syo5jzc3xl6i1
- **94** t3_1ygxcjj (2026-12-16) https://huggingface.co/google/magenta-realtime-3
- **94** t3_1ygyoju (2026-12-16) https://www.reddit.com/r/StableDiffusion/comments/1ygyoju/seed_hunter_35_official_release/
- **94** t3_1ykyn6y (2026-12-16) https://www.reddit.com/gallery/1ykyn6y
- **93** t3_1ygxgeu (2026-12-15) https://v.redd.it/volygc1lvk6i1
- **93** t3_1ygxgeu (2026-12-16) https://v.redd.it/volygc1lvk6i1
- **92** t3_1ygxcjj (2026-12-15) https://huggingface.co/google/magenta-realtime-3
- **91** t3_1yh6ok1 (2026-12-15) https://www.reddit.com/gallery/1yh6ok1
- **91** t3_1yk5ahq (2026-12-15) https://v.redd.it/kpebpqb36e7i1
- **91** t3_1yjinnt (2026-12-16) https://v.redd.it/oisj9aw7887i1
- **90** t3_1yjinnt (2026-12-15) https://v.redd.it/oisj9aw7887i1
- **89** t3_1ykvyx0 (2026-12-15) https://www.reddit.com/gallery/1ykvyx0
- **89** t3_1yht7i6 (2026-12-16) https://v.redd.it/orjvoathos6i1
- **87** t3_1yj2v2l (2026-12-16) https://v.redd.it/y4knrf6rh47i1
- **85** t3_1yj2v2l (2026-12-15) https://v.redd.it/y4knrf6rh47i1
- **84** t3_1yhtt4e (2026-12-16) https://v.redd.it/1nbtif71ts6i1
- **82** t3_1yht7i6 (2026-12-15) https://v.redd.it/orjvoathos6i1
- **82** t3_1yhtt4e (2026-12-15) https://v.redd.it/1nbtif71ts6i1
- **77** t3_1yk5wc0 (2026-12-15) https://i.redd.it/4v8py9xfbe7i1.png
- **76** t3_1ykzxo0 (2026-12-15) https://www.gov.uk/government/news/cma-orders-meta-to-allow-rival-ai-agents-access-to-whatsapp
- **73** t3_1yle5fr (2026-12-16) https://v.redd.it/hojptj1plp7i1
- **72** t3_1yji3b6 (2026-12-15) https://v.redd.it/djdoh0pu287i1
- **72** t3_1yjohc5 (2026-12-15) https://v.redd.it/bvrthpvfv97i1
- **72** t3_1yji3b6 (2026-12-16) https://v.redd.it/djdoh0pu287i1
- **72** t3_1yjohc5 (2026-12-16) https://v.redd.it/bvrthpvfv97i1
- **70** t3_1yhf54a (2026-12-16) https://v.redd.it/3ggunvfpgp6i1
- **67** t3_1yhf54a (2026-12-15) https://v.redd.it/3ggunvfpgp6i1
- **63** t3_1ylcldy (2026-12-16) https://www.reddit.com/gallery/1ylcldy
- **60** t3_1ykts0j (2026-12-15) https://v.redd.it/87jn9te3fk7i1
- **60** t3_1ylofbk (2026-12-16) https://v.redd.it/kvj3671err7i1
- **55** t3_1yk9xsj (2026-12-15) https://v.redd.it/mv5qxyyh8f7i1
- **53** t3_1ykxdjd (2026-12-15) https://www.reddit.com/r/LocalLLaMA/comments/1ykxdjd/deepseekv41flash1214_unified_flare_core_3_4_rtx/
- **53** t3_1yg04ne (2026-12-15) https://v.redd.it/dxvj6uv3uc6i1
- **52** t3_1yl2vhl (2026-12-16) https://www.reddit.com/gallery/1yl2vhl
- **51** t3_1yk0m1b (2026-12-15) https://v.redd.it/508ysdcz5d7i1
- **50** t3_1yihoqk (2026-12-15) https://v.redd.it/d8kp6fyrwy6i1
- **50** t3_1yihoqk (2026-12-16) https://v.redd.it/d8kp6fyrwy6i1

## HuggingFace trending models — 6

- deepseek-ai/DeepSeek-V4.1-Flash-1214 (likes 1970, downloads 0) https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- facebook/grog3d (likes 406, downloads 746) https://huggingface.co/facebook/grog3d
- SteelmanLabs/Dexter-1-0.8B (likes 351, downloads 1250) https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- facebook/grog3d (likes 347, downloads 746) https://huggingface.co/facebook/grog3d
- Cloudflare/clef-2 (likes 325, downloads 1537) https://huggingface.co/Cloudflare/clef-2
- unsloth/DeepSeek-V4.1-Flash-1214-GGUF (likes 243, downloads 32508) https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF

## HuggingFace top-download models — 1

- Alibaba-NLP/gte-multilingual-base (downloads 13273163) https://huggingface.co/Alibaba-NLP/gte-multilingual-base

## HuggingFace trending datasets — 4

- DSFFGFG456/fable-5-coding-and-debugging-traces https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- actava/verticalexploit https://huggingface.co/datasets/actava/verticalexploit
- DSFFGFG456/fable-5-coding-and-debugging-traces https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- biglam/europeana-newspaper-photographs https://huggingface.co/datasets/biglam/europeana-newspaper-photographs

## X accounts — 287

- Wed Sep 11 MaxLiu09 https://x.com/MaxLiu09/status/1833919618169426285 — source: x/MaxLiu09
- Wed Sep 11 PixelAigc https://x.com/PixelAigc/status/1833741631146823745 — source: x/PixelAigc
- Wed Oct 16 MaxLiu09 https://x.com/MaxLiu09/status/1846587660233834654 — source: x/MaxLiu09
- Wed Oct 09 PixelAigc https://x.com/PixelAigc/status/1844158538656235605 — source: x/PixelAigc
- Wed Oct 09 PixelAigc https://x.com/PixelAigc/status/1844044863408644144 — source: x/PixelAigc
- Wed Oct 09 PixelAigc https://x.com/PixelAigc/status/1844041227374825845 — source: x/PixelAigc
- Wed Oct 09 PixelAigc https://x.com/PixelAigc/status/1844015639251533884 — source: x/PixelAigc
- Wed Oct 09 PixelAigc https://x.com/PixelAigc/status/1843886878224986219 — source: x/PixelAigc
- Wed Oct 09 PixelAigc https://x.com/PixelAigc/status/1843844728573571216 — source: x/PixelAigc
- Wed Mar 12 xieenze_jr https://x.com/xieenze_jr/status/1899955899533234288 — source: x/xieenze_jr
- Wed Mar 12 xieenze_jr https://x.com/xieenze_jr/status/1899953252327927911 — source: x/xieenze_jr
- Wed Mar 05 MaxLiu09 https://x.com/MaxLiu09/status/1897237345625366738 — source: x/MaxLiu09
- Wed Jan 15 MaxLiu09 https://x.com/MaxLiu09/status/1879509693728768432 — source: x/MaxLiu09
- Wed Jan 08 MaxLiu09 https://x.com/MaxLiu09/status/1877068560310079685 — source: x/MaxLiu09
- Wed Dec 18 xieenze_jr https://x.com/xieenze_jr/status/1869253320956887527 — source: x/xieenze_jr
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130759360255025466 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130758474397261981 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130723592057028619 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130723529385816193 — source: x/ComfyUI
- Wed Dec 09 ComfyUI https://x.com/ComfyUI/status/2130716699557249193 — source: x/ComfyUI
- Wed Aug 28 PixelAigc https://x.com/PixelAigc/status/1828771621819294095 — source: x/PixelAigc
- Wed Aug 21 PixelAigc https://x.com/PixelAigc/status/1826217852304765160 — source: x/PixelAigc
- Wed Aug 14 PixelAigc https://x.com/PixelAigc/status/1823695383153008656 — source: x/PixelAigc
- Wed Aug 14 PixelAigc https://x.com/PixelAigc/status/1823671074216927609 — source: x/PixelAigc
- Tue Sep 17 PixelAigc https://x.com/PixelAigc/status/1835986231244828757 — source: x/PixelAigc
- Tue Jan 21 MaxLiu09 https://x.com/MaxLiu09/status/1881565812550672576 — source: x/MaxLiu09
- Tue Feb 04 MaxLiu09 https://x.com/MaxLiu09/status/1886803757729767754 — source: x/MaxLiu09
- Tue Dec 15 ComfyUI https://x.com/ComfyUI/status/2132638380584505736 — source: x/ComfyUI
- Tue Dec 15 ComfyUI https://x.com/ComfyUI/status/2132638112048394451 — source: x/ComfyUI
- Tue Aug 13 MaxLiu09 https://x.com/MaxLiu09/status/1823405213610639438 — source: x/MaxLiu09
- Tue Aug 13 MaxLiu09 https://x.com/MaxLiu09/status/1823363838831722729 — source: x/MaxLiu09
- Tue Aug 13 MaxLiu09 https://x.com/MaxLiu09/status/1823340308958007713 — source: x/MaxLiu09
- Thu Sep 19 PixelAigc https://x.com/PixelAigc/status/1836759724932632593 — source: x/PixelAigc
- Thu Sep 12 PixelAigc https://x.com/PixelAigc/status/1834338800757281273 — source: x/PixelAigc
- Thu Oct 10 PixelAigc https://x.com/PixelAigc/status/1844381035972395233 — source: x/PixelAigc
- Thu Oct 10 PixelAigc https://x.com/PixelAigc/status/1844342960982458555 — source: x/PixelAigc
- Thu Oct 10 PixelAigc https://x.com/PixelAigc/status/1844183387403341873 — source: x/PixelAigc
- Thu Jul 18 PixelAigc https://x.com/PixelAigc/status/1813819075086385526 — source: x/PixelAigc
- Thu Jan 16 MaxLiu09 https://x.com/MaxLiu09/status/1879935628978319680 — source: x/MaxLiu09
- Thu Jan 16 MaxLiu09 https://x.com/MaxLiu09/status/1879896119800664480 — source: x/MaxLiu09
- Thu Jan 09 MaxLiu09 https://x.com/MaxLiu09/status/1877378513835073619 — source: x/MaxLiu09
- Thu Jan 09 MaxLiu09 https://x.com/MaxLiu09/status/1877153914769781018 — source: x/MaxLiu09
- Thu Feb 06 xieenze_jr https://x.com/xieenze_jr/status/1887352208284340377 — source: x/xieenze_jr
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131173445891490194 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131173033503334422 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131172234509373799 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131117189650587951 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131117115398885560 — source: x/ComfyUI
- Thu Dec 10 ComfyUI https://x.com/ComfyUI/status/2131086604412350485 — source: x/ComfyUI
- Sun Sep 01 PixelAigc https://x.com/PixelAigc/status/1830285067618484528 — source: x/PixelAigc
- Sun Sep 01 MaxLiu09 https://x.com/MaxLiu09/status/1830065390983999763 — source: x/MaxLiu09
- Sun Nov 10 MaxLiu09 https://x.com/MaxLiu09/status/1855586336914157610 — source: x/MaxLiu09
- Sun Mar 30 xieenze_jr https://x.com/xieenze_jr/status/1906171381362184405 — source: x/xieenze_jr
- Sun Mar 16 xieenze_jr https://x.com/xieenze_jr/status/1901297375311794280 — source: x/xieenze_jr
- Sun Feb 23 MaxLiu09 https://x.com/MaxLiu09/status/1893548672454910068 — source: x/MaxLiu09
- Sun Feb 09 MaxLiu09 https://x.com/MaxLiu09/status/1888604248285364308 — source: x/MaxLiu09
- Sun Dec 13 ComfyUI https://x.com/ComfyUI/status/2131968397277900839 — source: x/ComfyUI
- Sun Aug 04 MaxLiu09 https://x.com/MaxLiu09/status/1819914031911874805 — source: x/MaxLiu09
- Sat Mar 08 MaxLiu09 https://x.com/MaxLiu09/status/1898292979694997976 — source: x/MaxLiu09
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131825116694688074 — source: x/ComfyUI
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131823190586576922 — source: x/ComfyUI
- Sat Dec 12 PixelAigc https://x.com/PixelAigc/status/2131759851357524238 — source: x/PixelAigc
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131542926970998788 — source: x/ComfyUI
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131542862789787965 — source: x/ComfyUI
- Sat Dec 12 ComfyUI https://x.com/ComfyUI/status/2131542841403019409 — source: x/ComfyUI
- Sat Apr 05 MaxLiu09 https://x.com/MaxLiu09/status/1908371537540890950 — source: x/MaxLiu09
- Mon Sep 30 MaxLiu09 https://x.com/MaxLiu09/status/1840709441412632917 — source: x/MaxLiu09
- Mon Oct 21 xieenze_jr https://x.com/xieenze_jr/status/1848473336747110703 — source: x/xieenze_jr
- Mon Oct 21 PixelAigc https://x.com/PixelAigc/status/1848353228326662227 — source: x/PixelAigc
- Mon Mar 17 xieenze_jr https://x.com/xieenze_jr/status/1901547142394909001 — source: x/xieenze_jr
- Mon Mar 03 MaxLiu09 https://x.com/MaxLiu09/status/1896549105725522262 — source: x/MaxLiu09
- Mon Jul 29 PixelAigc https://x.com/PixelAigc/status/1817980348971806951 — source: x/PixelAigc
- Mon Jan 08 PixelAigc https://x.com/PixelAigc/status/1744258743800660290 — source: x/PixelAigc
- Mon Feb 10 xieenze_jr https://x.com/xieenze_jr/status/1889018111724278097 — source: x/xieenze_jr
- Mon Dec 14 ComfyUI https://x.com/ComfyUI/status/2132524090548486342 — source: x/ComfyUI
- Mon Dec 14 ComfyUI https://x.com/ComfyUI/status/2132524078762541427 — source: x/ComfyUI
- Mon Dec 14 ComfyUI https://x.com/ComfyUI/status/2132388206884925643 — source: x/ComfyUI
- Mon Aug 12 MaxLiu09 https://x.com/MaxLiu09/status/1823039544624922992 — source: x/MaxLiu09
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900366024488399228 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900365626696519992 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900365018102984855 — source: x/xieenze_jr
- Fri Mar 14 xieenze_jr https://x.com/xieenze_jr/status/1900363966276395273 — source: x/xieenze_jr
- Fri Mar 08 xieenze_jr https://x.com/xieenze_jr/status/1765927709866172667 — source: x/xieenze_jr
- Fri Jan 10 MaxLiu09 https://x.com/MaxLiu09/status/1877576877017030998 — source: x/MaxLiu09
- Fri Feb 07 xieenze_jr https://x.com/xieenze_jr/status/1887748907234398575 — source: x/xieenze_jr
- Fri Dec 11 ComfyUI https://x.com/ComfyUI/status/2131480887388680352 — source: x/ComfyUI
- Fri Dec 11 ComfyUI https://x.com/ComfyUI/status/2131464554517537022 — source: x/ComfyUI
- Fri Dec 11 ComfyUI https://x.com/ComfyUI/status/2131464439291617548 — source: x/ComfyUI
- Fri Aug 16 PixelAigc https://x.com/PixelAigc/status/1824422531836809567 — source: x/PixelAigc
- Fri Aug 16 PixelAigc https://x.com/PixelAigc/status/1824238854083399765 — source: x/PixelAigc
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2103492016210317407 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2104593804812796057 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106269474588602841 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106773046707040639 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106779362238300300 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106783410421186761 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2106797017984872693 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2107186529219096666 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2107587777131122993 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2107891812505456689 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108603136109633575 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108607868203381217 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108636439198191978 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108636660036784314 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108958846232527220 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108959650058047540 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2108978112914444410 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2109312715026047253 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2109312964989722699 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2109430579427217810 — source: x/BennyDaBall_OG
- 2026-12-15 BennyDaBall_OG https://x.com/BennyDaBall_OG/status/2110083887510499795 — source: x/BennyDaBall_OG
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2112265117924835409 — source: x/ComfyUI
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2112265129966661677 — source: x/ComfyUI
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2112334335726772392 — source: x/ComfyUI
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2112559565078491628 — source: x/ComfyUI
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2112559577099309165 — source: x/ComfyUI
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2112608199522287723 — source: x/ComfyUI
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2112608200902246419 — source: x/ComfyUI
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2112645504769413283 — source: x/ComfyUI
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2112652296790409309 — source: x/ComfyUI
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2112952361765511440 — source: x/ComfyUI
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2112981970166882490 — source: x/ComfyUI
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2112981971345514996 — source: x/ComfyUI
- 2026-12-15 ComfyUI https://x.com/ComfyUI/status/2113040726586274001 — source: x/ComfyUI
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2118002398711210191 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2118647293608136806 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2118667073786380773 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2118734635173851399 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119060790263337353 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119068129678807335 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119075217134035090 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119076958416101567 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119110531529527604 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119560017624158265 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119608318343954937 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119612245504364772 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119626608873287770 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2119630343745740951 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2120373545213833301 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2120393150120575107 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2120465363427299563 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2120487569179971889 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2120493932232749092 — source: x/MaxLiu09
- 2026-12-15 MaxLiu09 https://x.com/MaxLiu09/status/2120495935151296903 — source: x/MaxLiu09
- 2026-12-15 MiniMax_AI https://x.com/MiniMax_AI/status/2095228354211594543 — source: x/MiniMax_AI
- 2026-12-15 MiniMax_AI https://x.com/MiniMax_AI/status/2095493950765441431 — source: x/MiniMax_AI
- 2026-12-15 MiniMax_AI https://x.com/MiniMax_AI/status/2095950026463646134 — source: x/MiniMax_AI
- 2026-12-15 MiniMax_AI https://x.com/MiniMax_AI/status/2095951439780774370 — source: x/MiniMax_AI
- 2026-12-15 Nekodificador https://x.com/Nekodificador/status/2044108553036656932 — source: x/Nekodificador
- 2026-12-15 Nekodificador https://x.com/Nekodificador/status/2046886703974007071 — source: x/Nekodificador
- 2026-12-15 Nekodificador https://x.com/Nekodificador/status/2046932671696121869 — source: x/Nekodificador
- 2026-12-15 Nekodificador https://x.com/Nekodificador/status/2046939110405816548 — source: x/Nekodificador
- 2026-12-15 Nekodificador https://x.com/Nekodificador/status/2047281839606313291 — source: x/Nekodificador
- 2026-12-15 Nekodificador https://x.com/Nekodificador/status/2047633647759495219 — source: x/Nekodificador
- 2026-12-15 Nekodificador https://x.com/Nekodificador/status/2047735266941554985 — source: x/Nekodificador
- 2026-12-15 Nekodificador https://x.com/Nekodificador/status/2048734642744775164 — source: x/Nekodificador
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2013384119053431273 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2013574231314112532 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2013574235659354325 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2014252917952491828 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2014603586370732408 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2014684313347096644 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2014684316346057062 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2014994201289847005 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2015579921310187889 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2015943960867340356 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2016060290455216441 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2016284346387439681 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2016580626418426254 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2016650333494431859 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2017545670627103104 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2017691402143207433 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2018294554559135936 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2018294556891251009 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2018990337776382176 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2019376027127185492 — source: x/ReflctWillie
- 2026-12-15 ReflctWillie https://x.com/ReflctWillie/status/2019376029509513437 — source: x/ReflctWillie
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1826033917973143623 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1826034263948669081 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1827071901044531533 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1827071902592200925 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1828253872219107428 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1829613583510224959 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1829613584894267529 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1838335915544187321 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1838335916961882386 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1838740841025700321 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1838740842841776140 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1845249825069027830 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1848126704403034167 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1855115378461950389 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1880884303640555563 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1881083149914083818 — source: x/akatz_ai
- 2026-12-15 akatz_ai https://x.com/akatz_ai/status/1881473681995841954 — source: x/akatz_ai
- 2026-12-15 diodiogod https://x.com/diodiogod/status/596659777830195201 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/596917984892821504 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/596995999010136064 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/597061099825967105 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/597061522733412352 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/597096387566637056 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/597276313267740672 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/597627329293094912 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/597828593834528768 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/598080214778839040 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/598529215198167042 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/598744668201857024 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/599112436247961600 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/599271136614977537 — source: x/diodiogod
- 2026-12-15 diodiogod https://x.com/diodiogod/status/599271441020813312 — source: x/diodiogod
- 2026-12-15 xieenze_jr https://x.com/xieenze_jr/status/1874579288391073936 — source: x/xieenze_jr
- 2026-12-15 xieenze_jr https://x.com/xieenze_jr/status/1885510823767875799 — source: x/xieenze_jr
- 2026-12-15 xieenze_jr https://x.com/xieenze_jr/status/1885510968664351094 — source: x/xieenze_jr
- 2026-12-15 xieenze_jr https://x.com/xieenze_jr/status/1887757682771193870 — source: x/xieenze_jr
- 2026-12-16 ComfyUI https://x.com/ComfyUI/status/2113040726586274001 — source: x/ComfyUI
- 2026-12-16 MiniMax_AI https://x.com/MiniMax_AI/status/2091948930124947941 — source: x/MiniMax_AI
- 2026-12-16 MiniMax_AI https://x.com/MiniMax_AI/status/2092008802984001919 — source: x/MiniMax_AI
- 2026-12-16 MiniMax_AI https://x.com/MiniMax_AI/status/2092050619964285104 — source: x/MiniMax_AI
- 2026-12-16 MiniMax_AI https://x.com/MiniMax_AI/status/2095228354211594543 — source: x/MiniMax_AI
- 2026-12-16 MiniMax_AI https://x.com/MiniMax_AI/status/2095493950765441431 — source: x/MiniMax_AI
- 2026-12-16 MiniMax_AI https://x.com/MiniMax_AI/status/2095950026463646134 — source: x/MiniMax_AI
- 2026-12-16 MiniMax_AI https://x.com/MiniMax_AI/status/2095951439780774370 — source: x/MiniMax_AI
- 2026-12-16 Nekodificador https://x.com/Nekodificador/status/2044108553036656932 — source: x/Nekodificador
- 2026-12-16 Nekodificador https://x.com/Nekodificador/status/2046886703974007071 — source: x/Nekodificador
- 2026-12-16 Nekodificador https://x.com/Nekodificador/status/2046932671696121869 — source: x/Nekodificador
- 2026-12-16 Nekodificador https://x.com/Nekodificador/status/2046939110405816548 — source: x/Nekodificador
- 2026-12-16 Nekodificador https://x.com/Nekodificador/status/2047281839606313291 — source: x/Nekodificador
- 2026-12-16 Nekodificador https://x.com/Nekodificador/status/2047633647759495219 — source: x/Nekodificador
- 2026-12-16 Nekodificador https://x.com/Nekodificador/status/2047735266941554985 — source: x/Nekodificador
- 2026-12-16 Nekodificador https://x.com/Nekodificador/status/2048734642744775164 — source: x/Nekodificador
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2015579921310187889 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2015943960867340356 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2016060290455216441 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2016284346387439681 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2016580626418426254 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2016650333494431859 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2017545670627103104 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2017691402143207433 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2018294554559135936 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2018294556891251009 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2018990337776382176 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2019376027127185492 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2019376029509513437 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2020064412183543835 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2020413041050022200 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2020988532576473523 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2021161407069188219 — source: x/ReflctWillie
- 2026-12-16 ReflctWillie https://x.com/ReflctWillie/status/2023338494807167365 — source: x/ReflctWillie
- 2026-12-16 akatz_ai https://x.com/akatz_ai/status/1826033917973143623 — source: x/akatz_ai
- 2026-12-16 akatz_ai https://x.com/akatz_ai/status/1826034263948669081 — source: x/akatz_ai
- 2026-12-16 akatz_ai https://x.com/akatz_ai/status/1827071901044531533 — source: x/akatz_ai
- 2026-12-16 akatz_ai https://x.com/akatz_ai/status/1827071902592200925 — source: x/akatz_ai
- 2026-12-16 akatz_ai https://x.com/akatz_ai/status/1828253872219107428 — source: x/akatz_ai
- 2026-12-16 akatz_ai https://x.com/akatz_ai/status/1829613583510224959 — source: x/akatz_ai
- 2026-12-16 akatz_ai https://x.com/akatz_ai/status/1829613584894267529 — source: x/akatz_ai
- 2026-12-16 akatz_ai https://x.com/akatz_ai/status/1838335915544187321 — source: x/akatz_ai
- 2026-12-16 akatz_ai https://x.com/akatz_ai/status/1838335916961882386 — source: x/akatz_ai
- 2026-12-16 akatz_ai https://x.com/akatz_ai/status/1838740841025700321 — source: x/akatz_ai
- 2026-12-16 akatz_ai https://x.com/akatz_ai/status/1838740842841776140 — source: x/akatz_ai
- 2026-12-16 akatz_ai https://x.com/akatz_ai/status/1845249825069027830 — source: x/akatz_ai
- 2026-12-16 huggingface https://x.com/huggingface/status/1782806756365574563 — source: x/huggingface
- 2026-12-16 huggingface https://x.com/huggingface/status/1783112236552081784 — source: x/huggingface
- 2026-12-16 huggingface https://x.com/huggingface/status/1785624867473097157 — source: x/huggingface
- 2026-12-16 runwayml https://x.com/runwayml/status/2090807248402682101 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2090807260306112559 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2090861012488774008 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2090861024513872191 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2091872521318814183 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2091872533360574852 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2091967292276125714 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2091967294175896024 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2092013729940733969 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2092013741747663196 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2092310365279514644 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2092310382841078102 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2092670079070822579 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2092670091305656496 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2092970864916693498 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2092970877168280050 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2093344307021545601 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2093344319105327410 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2093396193577693366 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2093396226914029948 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2093437473343049902 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2093437490481050024 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2093726570641019284 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2094463070466646019 — source: x/runwayml
- 2026-12-16 runwayml https://x.com/runwayml/status/2094463072261784004 — source: x/runwayml

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

## 2026-12-18 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 0; hf trending: 0; hf downloads: 0; datasets: 0; civitai: 0; x: 0
# Weekly watch — 2026-12-18
Window: last 2 day(s) (n/a .. n/a)

## Reddit — 0 posts with 50+ upvotes

NONE CAPTURED in window — Reddit sources walled (see digest logs). Daily run retries automatically.

## HuggingFace trending models — 0


## HuggingFace top-download models — 0


## HuggingFace trending datasets — 0


## X accounts — 0

NONE CAPTURED (HTTP 429 engine-blocked — best-effort source).

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

## 2026-12-20 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 0; hf trending: 0; hf downloads: 0; datasets: 0; civitai: 0; x: 0
# Weekly watch — 2026-12-20
Window: last 2 day(s) (n/a .. n/a)

## Reddit — 0 posts with 50+ upvotes

NONE CAPTURED in window — Reddit sources walled (see digest logs). Daily run retries automatically.

## HuggingFace trending models — 0


## HuggingFace top-download models — 0


## HuggingFace trending datasets — 0


## X accounts — 0

NONE CAPTURED (HTTP 429 engine-blocked — best-effort source).

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

## 2026-12-21 (auto - VsCodeMcp-BatchDaily)
- community watch: reddit 50+: 0; hf trending: 0; hf downloads: 0; datasets: 0; civitai: 0; x: 0
- lab watch: written D:\models\vsCodeMcp\utilities\..\rag\news\lab_watch_2026-12-21.md (fresh items: 40)
# Weekly watch — 2026-12-21
Window: last 2 day(s) (n/a .. n/a)

## Reddit — 0 posts with 50+ upvotes

NONE CAPTURED in window — Reddit sources walled (see digest logs). Daily run retries automatically.

## HuggingFace trending models — 0


## HuggingFace top-download models — 0


## HuggingFace trending datasets — 0


## X accounts — 0

NONE CAPTURED (HTTP 429 engine-blocked — best-effort source).

## Civitai — 0 items (hot/newest/ComfyWorkflows/new LoRAs)

NONE CAPTURED this window.

weekly lab diff — cutoff 2026-12-14

======================================================================
[Qwen] top by lastModified:
         Qwen/Qwen4-35B-A3B-FP8  dl=449286  2026-12-08
         Qwen/Qwen4-35B-A3B  dl=439362  2026-12-08
         Qwen/Qwen2-VL-2B-Instruct  dl=888458  2026-11-20
         Qwen/Qwen3.6-27B  dl=1274524  2026-11-20
         Qwen/Qwen3.5-27B  dl=1394626  2026-11-20
======================================================================
[MiniMaxAI] top by lastModified:
         MiniMaxAI/MiniMax-H3  dl=6872977  2026-11-24
         MiniMaxAI/MiniMax-M2  dl=93141  2026-11-19
         MiniMaxAI/MiniMax-M2.1  dl=12086  2026-11-19
         MiniMaxAI/MiniMax-M2.5  dl=116878  2026-11-19
         MiniMaxAI/MiniMax-M3  dl=361207  2026-11-19
======================================================================
[black-forest-labs] top by lastModified:
         black-forest-labs/flung-8b  dl=8579  2026-12-04
         black-forest-labs/FLUX.1-schnell  dl=279000  2026-11-19
         black-forest-labs/FLUX.1-schnell-onnx  dl=0  2026-11-19
         black-forest-labs/FLUX.1-dev  dl=287349  2026-11-19
         black-forest-labs/FLUX.1-Fill-dev  dl=39177  2026-11-19
======================================================================
[meta-llama] top by lastModified:
         meta-llama/Prompt-Guard-86M  dl=41981  2025-11-12
         meta-llama/Meta-Llama-3-8B-Instruct  dl=538479  2025-06-18
         meta-llama/Meta-Llama-3-70B-Instruct  dl=29849  2025-06-18
         meta-llama/Llama-4-Maverick-17B-128E-Instruct  dl=19720  2025-05-22
         meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8  dl=5576  2025-05-22
======================================================================
[stabilityai] top by lastModified:
         stabilityai/stable-diffusion-3-medium-diffusers  dl=12310  2026-12-10
         stabilityai/stable-diffusion-3-medium  dl=2467  2026-12-10
         stabilityai/stable-diffusion-3.5-medium  dl=123945  2026-12-10
         stabilityai/stable-diffusion-3.5-large-turbo  dl=2013  2026-12-10
         stabilityai/stable-diffusion-3.5-large  dl=33555  2026-12-10
======================================================================
[mistralai] top by lastModified: <<< FRESH
   *NEW* mistralai/NemoChonk-Flash-422B-A24B-Preview  dl=5548  2026-12-18
   *NEW* mistralai/NemoChonk-Nano-95B-A7B-Preview  dl=20465  2026-12-18
   *NEW* mistralai/Voxtral-Mini-4B-Realtime-2602  dl=1444327  2026-12-16
         mistralai/Mistral-Multimodal-Embed-1B  dl=27087  2026-12-01
         mistralai/Voxtral-Mini-4B-Realtime-Arabic  dl=3851  2026-12-01
======================================================================
[deepseek-ai] top by lastModified: <<< FRESH
   *NEW* deepseek-ai/DeepSeek-V4.1-Flash-1214  dl=121760  2026-12-14
         deepseek-ai/DeepSeek-V4.1-Flash-1017  dl=461305  2026-11-10
         deepseek-ai/DeepSeek-V4.1-Flash  dl=439187  2026-10-16
         deepseek-ai/DeepSeek-V4-Flash-Vision-Exp  dl=30369  2026-09-01
         deepseek-ai/DeepSeek-V4-Pro-0813  dl=37832  2026-08-13
======================================================================
[facebook] top by lastModified: <<< FRESH
   *NEW* facebook/gslm2-6.5b  dl=16  2026-12-18
   *NEW* facebook/gslm2-1.2b  dl=13  2026-12-18
   *NEW* facebook/spidr-2.0  dl=33  2026-12-18
   *NEW* facebook/gslm2-90m  dl=12  2026-12-18
   *NEW* facebook/gslm2-300m  dl=11  2026-12-18
======================================================================
[fishaudio] top by lastModified: <<< FRESH
   *NEW* fishaudio/realtime1-mini-atd  dl=2176  2026-12-16
   *NEW* fishaudio/realtime1-mini-thinker  dl=2030  2026-12-14
         fishaudio/drama-3  dl=169659  2026-10-29
         fishaudio/drama-3-int4  dl=13260  2026-10-14
         fishaudio/s2-pro  dl=67466  2026-03-11
======================================================================
[Comfy-Org] top by lastModified: <<< FRESH
   *NEW* Comfy-Org/Comfy-Tatami  dl=417898  2026-12-17
   *NEW* Comfy-Org/SenseNova-U1  dl=361112  2026-12-15
         Comfy-Org/Direct3D-v3  dl=75293  2026-12-12
         Comfy-Org/ACE-Music-V1-Flash  dl=140420  2026-12-11
         Comfy-Org/SenseNova-Realita  dl=8113  2026-12-10
======================================================================
[Lightricks] top by lastModified:
         Lightricks/LTX-2.5-Diffusers  dl=51194  2026-11-30
         Lightricks/LTX-2.5-Pre-Trained  dl=238  2026-11-26
         Lightricks/LTX-2.3-22b-IC-LoRA-Deblur  dl=2053  2026-11-26
         Lightricks/LTX-2.5-22b-IC-LoRA-Colorization  dl=159319  2026-11-26
         Lightricks/LTX-2.3-22b-IC-LoRA-Clean-Plate  dl=5438  2026-11-26
======================================================================
[meituan-longcat] top by lastModified: <<< FRESH
   *NEW* meituan-longcat/LongCat-AudioDiT2-AR-2.5B  dl=0  2026-12-14
   *NEW* meituan-longcat/LongCat-AudioDiT2-NAR-3.5B  dl=0  2026-12-14
         meituan-longcat/VGR-Searcher-9B  dl=147  2026-12-08
         meituan-longcat/VGR-Searcher-9B-SFT  dl=162  2026-12-08
         meituan-longcat/LongCat-Video-Avatar-1.6  dl=12323  2026-11-13
======================================================================
[Wan-AI] top by lastModified:
         Wan-AI/Wan2.2-Animate-2-14B-Diffusers  dl=30448  2026-08-13
         Wan-AI/Wan2.2-Animate-2-14B-Distilled-Diffusers  dl=16628  2026-08-13
         Wan-AI/Wan2.2-Animate-2-14B  dl=0  2026-08-09
         Wan-AI/Wan-Dancer-14B  dl=11687  2026-07-17
         Wan-AI/Wan2.2-Animate-14B-Diffusers  dl=3127  2025-11-13
======================================================================
[google] top by lastModified: <<< FRESH
   *NEW* google/embeddinggemma-biomed  dl=1393  2026-12-17
   *NEW* google/glr-v4  dl=16989  2026-12-16
   *NEW* google/gmr-v4  dl=23814  2026-12-16
   *NEW* google/gnm-expression-mapper-v4  dl=1719  2026-12-16
   *NEW* google/gnm-v4  dl=0  2026-12-15
======================================================================
[tencent] top by lastModified: <<< FRESH
   *NEW* tencent/WeMM-Decision-27B  dl=35  2026-12-20
   *NEW* tencent/Qwen4-35B-A3B-DSpine2-b8  dl=3696  2026-12-18
   *NEW* tencent/LIVoice-Simul-4B  dl=211  2026-12-17
   *NEW* tencent/Qwen3-8B-DSpine-b16  dl=1066  2026-12-17
   *NEW* tencent/Qwen3.8-27B-DSpine-b16  dl=8918  2026-12-17
======================================================================
[nvidia] top by lastModified: <<< FRESH
   *NEW* nvidia/scenefields  dl=0  2026-12-20
   *NEW* nvidia/Nemotron-Labs-Cascade-3-30B-A3B  dl=4868  2026-12-19
   *NEW* nvidia/Cosmos3-H-Dreams  dl=14320  2026-12-18
   *NEW* nvidia/Alpamayo2-Edge-Robotics  dl=3994  2026-12-18
   *NEW* nvidia/Qwen4-35B-A3B-NVFP4  dl=10551  2026-12-17

