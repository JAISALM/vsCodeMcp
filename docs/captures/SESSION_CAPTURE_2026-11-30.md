# Session Capture — 2026-11-30 (RAG discovery, HMR backends, ComfyReel, style-transfer LoRA)

**What this file is:** a single reference for everything decided/captured on 2026-11-30 that may be needed later but has no fixed "when" — RAG discovery config, RGBMoCap HMR backends, ComfyReel, the H3 style-transfer LoRA, and the pending items.

**As of 2026-11-30 ~08:00 IST.** The LIVE source of truth is `rag/config.json` (if it changed after this file, the config wins). Cross-references: `project-memory/DECISIONS.md` entries **D293** (keywords at equal priority + Reddit search tier), **D294** (Reddit scoping + paging + X keyword expansion), **D295** (HMR keep-both + completion follow-up), **D296** (X handle layer +3). Store items: `rag/news/2026-11-30/manual_*.md`.

---

## 1. RAG discovery configuration (what is tracked, and where)

**Model (D293, author's order):** discovery = HANDLES (one layer) + KEYWORDS (equal priority layer). "Handles are a layer; keywords are how UNKNOWN creators/tools surface" — the RGBMoCap lesson: a general helper tool was found only by manual scrolling, never by a famous person's timeline.

### 1.1 X handle layer — `rag/config.json::x_accounts` (18, after D296)
```
BennyDaBall_OG, xieenze_jr, PixelAigc, Alissonerdx, MaxLiu09, diodiogod,
akatz_ai, Nekodificador, ReflctWillie, ComfyUI, keyframe_art, MiniMax_AI,
runwayml, huggingface, GoogleDeepMind,
SD_Tutorial, Machinedelusion, rainisto          ← D296 (2026-11-30, author-added)
```
- The one-time `jtydhr88` addition (D292) was REVERTED by author order in D293 — then it turned out **jtydhr88 = the ComfyReel repo author** (see §4). It is NOT in the handle list; ComfyReel is tracked via the `ComfyReel` keyword term instead.
- History: the list runs per-account timelines through the X session-cookie tier (`X_AUTH_TOKEN`/`X_CT0` env, cookies re-copied 2026-11-26, ~30-day life → **next refresh ~late December 2026**).

### 1.2 X keyword layer — `rag/config.json::x_search_terms` (18, after D294)
```
blockout 3d, gaussian splatting, MiniMax H3, Seedance, AI short film,
character LoRA, Krea AI, previs AI,
ComfyReel, ComfyUI video workflow, AI video editing, AI filmmaking tool,
video generation pipeline,        ← D293
comfyui, image model, blender, AI motion capture, AI short drama   ← D294 (author-named)
```
Measured 2026-11-30 quality (live-tested each through `rag/x_search_fetch.py <term> --max 15`):
| Term | Verdict |
|---|---|
| `comfyui` | good — sampler tools, Seedream partner node, workflow posts |
| `AI motion capture` | good — the RGBMoCap gap class (laser AI-mocap device, studio mocap news) |
| `AI short drama` | very good — short-drama tooling + genre content |
| `image model` | NOISY — X reads "model" as LLM (DeepSeek/Kimi/Gemini/GPT comparisons). Kept per author's words; first drop candidate. |
| `blender` | NOISY — 3D-art chatter + Japanese gaming + a kitchen-blender ad. Kept per author's words; second drop candidate. |
- **How to add/test a term:** add to the config list, then live-test: `& "C:\Program Files\Python310\python.exe" D:\models\vsCodeMcp\rag\x_search_fetch.py "<term>" --max 15` (needs the X env cookies; head tier). The tier runs each term daily with the Latest tab, saves all new tweets to `news/<date>/x_search/<slug>/`.

### 1.3 HF keyword layer — `rag/config.json::hf_search_terms` (9)
Includes the D293 additions `minimax h3`, `h3 style transfer`, `comfyui workflow`, `video lora`. Proven to find the Ashmotv H3-Style-Transfer-LoRA repo (which the top-15 `minimax` relevance cut missed — a 5-day-old repo with 4.5k downloads).

### 1.4 Reddit — three tiers
1. **Top-list** (per-sub ranked, daily) · 2. **New-list** (per-sub today's, D284 evening tier) · 3. **Keyword search** (D292/D293 tier — closes the structural blind spot: a few-days-old post that is no longer hot AND not today's is invisible to both list tiers).
- Subreddits tracked (list tiers): `StableDiffusion, LocalLLaMA, ComfyUI, comfyui_workflows, artificial, aivideo, AI_Art` (7).
- Search terms (`reddit_search_terms`, 6): `ComfyReel, ComfyUI video workflow, AI video editing, MiniMax H3, character LoRA, AI short film`.

### 1.5 Reddit search tier mechanics (D294 — read this before touching it)
- **Transport:** plain XHR through the author's REAL Brave via CDP `:9222` — `ctx.request.get("https://www.reddit.com/svc/shreddit/search/?q=<term>&type=posts&sort=new&t=week")` (playwright `connect_over_cdp`, no tab opened, no DOM). Measured routing before wiring: head = network-policy wall on SEARCH pages · engine = unsolved "prove your humanity" shell · JSON API = IP-walled.
- **CDP liveness:** `:9222` must be live (Brave launched with `--remote-debugging-port=9222` — permanent setup via desktop shortcut + `BraveCDP.bat` startup item, D278). CDP down → the tier writes a D202-compliant skip line naming the next tier; the run continues.
- **The SERP is GLOBAL — the `subreddit=` query param is SILENTLY IGNORED** (measured 2026-11-30: identical 7-item results with/without scope, single- and multi-sub; sub-scoped search PAGES hydrate results client-side — 419 KB SSR shell with 0 anchors, results not in captured `/svc/` partials nor captured graphql calls). → **scoping is CLIENT-SIDE:**
- **Scope filter:** every SERP card's `href="/r/<sub>/comments/..."` carries its subreddit; `reddit_search.py::scope_filter` keeps only items whose sub ∈ `rag/config.json::reddit_search_scope`:
  ```
  StableDiffusion, LocalLLaMA, ComfyUI, comfyui_workflows, artificial, aivideo,
  AI_Art, NeuralCinema, MiniMax_AI
  ```
  - `NeuralCinema` + `MiniMax_AI` = D294 additions (author's "qwen, localllama, comfyui, stable diffusion, neural cinema etc"; MiniMax_AI = where the H3-4K find surfaced). Both verified real (SSR post tags present).
  - **`Qwen` is NOT a real subreddit** (measured: generic title shell, 0 posts on home AND top/week) — Qwen-related posts demonstrably live on `LocalLLaMA` (tracked), so nothing is lost.
  - Adjacent subs seen in SERPs but OUT of scope (author can add): `LLmManager`, `LocalLLM`, `singularity` (a Seedance post was dropped from scope by this).
- **Cursor paging** (`reddit_search_pages = 3`): each SERP page carries ~6–7 cards + an embedded `cursor=...` continuation (base64 state JSON). The global top-7 is dominated by high-activity subs — page 1 alone had **0 in-scope items on 5 of 6 terms** (measured). The tier follows the cursor up to 3 pages (4 s between pages, 8 s between terms). Short-tail queries exhaust at 7 (no cursor = complete set).
- **Relevance filter (second gate):** keeps only items whose title contains a query word ≥ 3 chars (the SERP blends true matches with trending filler).
- **Honest recall note (measured 2026-11-30):** scoped+paged dry run kept **2 items across all 6 terms** (both real: r/MiniMax_AI "MiniMax H3 at 4K, fully local" + r/artificial internal-model post). Precision = exactly the author's usual subs; recall is limited by the global ranking. The list tiers cover breadth; the search tier adds keyword precision. **Levers if recall disappoints:** more `reddit_search_pages` / more short-tail terms — never unscoped SERPs without the author's say-so.
- **Code locations:** `rag/reddit_search.py` (`fetch_serp` + `scope_filter` + `relevance_filter`, CLI for dry runs) · `rag/fetch_news.py::fetch_reddit_search` (wired after `fetch_reddit_new` in `run()`: fetch_reddit → fetch_reddit_new → fetch_reddit_search → fetch_hf → fetch_civitai → fetch_x → fetch_x_search → fetch_hf_search).
- **Dry-run pattern (no store writes):** `session_tmp/tier_paged_dryrun.py` (all 6 terms, paged+scoped).

### 1.6 Scheduling + audit (how all of this runs and proves itself)
- Tasks: `VsCodeMcp-RagDaily` 06:00 · `VsCodeMcp-BatchDaily` 06:00 · **`VsCodeMcp-RagEvening` 17:30** (D292 bookend — "RAG bookends the workday 06:00–17:30") · `VsCodeMcp-MdDailyCommit` 22:30. All `StartWhenAvailable=false` (D292 — no surprise catch-up runs).
- Audit surfaces (D291 strict stack): `rag/news/logs/audit.log` (START with real pid / END via atexit — a START without END = hard kill) · `scheduled.log` (unbuffered live content) · `skips.log` (single-instance guard skips). **A run is proven only by all three; a digest written ≠ "all good".**
- **Pending: the 17:30 bookend = FIRST LIVE RUN of everything from D293/D294/D296** (new X terms, scoped+paged Reddit tier, 3 new handles, HF terms). Audit after it fires.

---

## 2. RGBMoCap HMR backends (D295)

**App:** `D:\RGBMoCapInstaller\toyxyz_RGBMocap` (install at `D:\RGBMoCapInstaller`, app dir `toyxyz_RGBMocap`).

### 2.1 What's installed (armour COMPLETE — both keep-both candidates present)
| Backend | Files (verified on disk 2026-11-30) | Runtime |
|---|---|---|
| **ExMR** | `models\exmr\exmr.safetensors` (225 MB) + `models\exmr\sapiens2_1b_pose.safetensors` (5.8 GB — **Sapiens2-1B pose backbone**) | `runtime_exmr` (own python/torch/numpy/scipy/timm — installer-staged + verified) |
| **FlowHMR** | `models\flowhmr\flowhmr_latest.ckpt` (1.76 GB) + `flowhmr\sam\model.ckpt` (2 GB) + `mhr_model.pt` (664 MB) | `runtime_flow` |
| Also present | `gvhmr\gvhmr_siga24_release.ckpt` · `hmr2\epoch=10-step=25000.ckpt` (2.6 GB) · `gemx\*` (SOMA) · `footmr` · `handflow` (HaMeR) · `vitpose` · `pvanet.pt` (3.4 GB) | `runtime` (shared) + `runtime_gemx` |

### 2.2 Which one are we using — **ExMR is the DEFAULT** (proven from app code)
- `mocap\local_choices.py:8` → `DEFAULT_MODEL = 'exmr'`
- Every CLI command (`rec` / `correct` / `exp` / `inspect` / `check`) defaults `--model exmr`
- Selection falls back to exmr when a chosen model's runtime isn't ready (`local_choices.py:69`)
- → **our runs have been ExMR unless FlowHMR was explicitly picked in the UI.**
- Per-job selection = the model dropdown in the app; results land as project receipts (`flowhmr_results.pt` / `hmr4d_results.pt` for flow; `exmr_*` files for exmr — see `mocap/retarget/source.py`).

### 2.3 Topologies + capabilities
- **FlowHMR = SMPL-H** (body + fingers, no separate hand add-on; optional HaMeR finger refinement defaults OFF, uses ExMR hand crops; "slow, but the best overall motion quality in our tests" — app's own `model_guide.py`).
- **ExMR = SMPL-X** (body + hands + face).
- Background refinement available for exmr + flowhmr only (`camera_background.py`); paired source camera for exmr + gvhmr (`camera_reference.py`).

### 2.4 Which is "more good" — three-way evidence split
1. **App model guide (developers):** FlowHMR = best overall motion quality.
2. **Community poll** (X @taka23asuka, 2026-11-29, 10.6K views, 86 votes, FINAL): **ExMR 46.5% > FlowHMR 40.7% > GVHMR 12.8%** — test video = Spicy Soba's dance cover of "I Can Only See You" (TikTok).
3. **Author's own observation:** FlowHMR is "somewhat bulging the selection" (body-bulge artifact).
- Store copy: `rag/news/2026-11-30/manual_x_2126868243319345659.md` (indexed by the next ingest).

### 2.5 Policy (author, D295)
**Keep BOTH ExMR + FlowHMR; cross-check per scenario when a result is needed.** No default change — ExMR stays default. When we do the cross-check, weigh: the poll (community), the guide (developers), and the author's bulge observation.

---

## 3. H3 style-transfer LoRA (Ashmotv)

- **HF repo:** `Ashmotv/H3-Style-Transfer-LoRA` — base `MiniMaxAI/MiniMax-H3`, tags `ref2va` + `style-transfer` + `comfyui`, license `minimax-community-license`, 4,514 dl / 35 likes, created 2026-11-25. **Instance prompt: `Styl3_transf3r`** (in-prompt trigger).
- **Downloaded 2026-11-30 (both production files, integrity-verified: 416-tensor safetensors headers OK)** into `E:\ComfyUI_windows_portable\ComfyUI\models\loras\` (the MAIN loras dir where all H3 LoRAs live; the live server routes there via `extra_model_paths`):
  | File | Size | Rank |
  |---|---|---|
  | `Style_transfer_DS_step1080.safetensors` | 147.9 MB | 16 (standard H3 LoRA size) |
  | `Style_transfer_v1.1_AIToolkit_step1600.safetensors` | 37.0 MB | 4 (distilled variant — hence small) |
- **NOT pulled:** the two experimental merge variants (`experimental/Style_transfer_merge_balanced.safetensors`, `experimental/Style_transfer_merge_latetame2.safetensors`) + the 25 example videos — say the word.
- **How to use:** appears in the LoraLoader dropdown **after the ComfyUI restart** (pending — see §4). In an H3 pipeline: `LoraLoaderModelOnly` on the UNET (strength 1.0 for the DS version is the usual start; the rank-4 v1.1 may want a slightly higher strength since it carries less weight), and include the instance prompt `Styl3_transf3r` in the text prompt when the style should apply. Store copy: `rag/news/2026-11-30/manual_hf_Ashmotv__H3-Style-Transfer-LoRA.md` (indexed).
- **First real test:** an H3 clip through the DS LoRA — that's exactly what it is (ref2va style transfer on H3).

---

## 4. ComfyReel (cloned 2026-11-30, restart pending)

- **What it is** (README, 2026-11-30): a professional-grade **open-source infinite canvas** that runs INSIDE your own ComfyUI — scripts, characters, shots, clips, music, voices as nodes; smart-edit timeline (export MP4/Premiere/CapCut); 3D Director (mannequin blocking, phone-as-camera); ComfyReel Agent + MCP server (Claude Code/Codex/Qwen Code/DeepSeek Harness/any local MCP client can drive it). Runs on **our exact stack**: Qwen Image 2.1 for images, MiniMax H3 for video. Docs: `comfyreel.org` (full doc index at `/llms.txt`; getting-started at `/guides/getting-started`).
- **Repo:** `https://github.com/jtydhr88/ComfyReel` — **jtydhr88 = the X handle** whose ComfyReel thread surfaced the H3 limits (5–15 s clips, Keyframes ≤ 60 s, Long video 30–300 s, soundtrack ≤ 5 min; stored in `manual_x_2127029668553404576.md`). The handle was reverted from `x_accounts` in D293; ComfyReel is keyword-tracked (`ComfyReel` in both `x_search_terms` and `reddit_search_terms`).
- **CLONED 2026-11-30** into the LIVE tree: `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\custom_nodes\ComfyReel` (head `29fafcf "Rebuild dist"`).
- **Dependency:** only `cryptography` — **already present** in the live tree's embedded python (48.0.0 verified). Nothing else to install.
- **PENDING = the ComfyUI RESTART** (author's action — his UI session is live; agent never restarts/queues per D192). After restart: open `http://127.0.0.1:8188/comfyreel/`. First text-tool use auto-downloads ~95 MB of OFL/Apache fonts (with license files). Outputs land under `output/comfyreel/`.
- **Evaluation status:** author's D292 "we will see will it be helpful for us or not" — cloned, not yet evaluated. The natural first evaluation = a small Episode-1 scenario: outline → shot list → a few H3 shots → smart edit. (Agent builds the workflow JSON / prepares assets; the AUTHOR queues/queues-restart.)
- **Models it wants** (from `/guides/models`): Qwen Image 2.1 + MiniMax H3 (we have both); per-feature node packs are listed on the Models doc page — check that page when evaluating a specific feature (menus mark missing files by name).

---

## 5. Pending / owed (as of this capture, 2026-11-30 ~08:00)

| Item | Owner | Notes |
|---|---|---|
| **17:30 bookend run audit** | agent | FIRST live run of D293/D294/D296 changes — read `audit.log` (START/END) + `scheduled.log` after it fires; report per-tier yields |
| **ComfyUI restart** | author | activates ComfyReel (§4) + both style-transfer LoRAs in the dropdown (§3) |
| X cookie refresh | author (~2 min) | `X_AUTH_TOKEN`/`X_CT0` user env — re-copy from Brave DevTools when X goes gated; session re-copied 2026-11-26, ~30-day life → ~late Dec 2026 |
| Tier fixes after run | agent | redlib mirrors all 410 (refresh or drop tier) · stealth `:9223` "port never came up" repro |
| Author queues `rea_breakdown_jaisal_ref_test.json` | author | then agent reads the 3 ShowText nodes |
| `:8888` → ReaVideo `git pull` | agent | proxy was down earlier today; re-test then pull (Jaisal/Zidhan ref-rewrite test) |
| A/B compare env plates | author's hands | `ep1_env_{0001,0005,0013,0026,0028}` vs `h3i_env_{0001..0005}` |
| HMR scenario cross-check | author + agent | when a result is needed (D295 policy) — ExMR vs FlowHMR |
| ComfyReel evaluation | author + agent | after the restart (§4) |
| civitai 2924512 upscaler · PE-on round 2 (`qwen3.5_9b_w4a8_gptq` 6.8 GB) · `mediapipe_face_fp32.safetensors` · H3-Motion-Context v0.8 (2-clip test) · character phase ref slot (41–50) mode 0 + `<Picture N>` tags | carried | see CURRENT_TASK.md |
