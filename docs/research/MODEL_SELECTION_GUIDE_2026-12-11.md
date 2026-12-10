# Model Selection Guide — 5090 32GB + 64GB RAM (2026-12-11)

Research doc for the author's "which model do I keep" question. Sources: the
r/LocalLLM benchmark post (1y4dxn4, fetched via real-browser CDP), the benchmark
repo's raw data (`adithyanraj03/Qwen-3.8-Local-Benchmark` — scores, reliability,
speed CSVs), official Qwen HF cards/configs (fetched live 12-11), the author's own
bake-offs (D382/D384, D412) and memory-file history (D225, T955, D388, D192).

---

## 1. What the Reddit benchmark actually measured

**Post:** "Benchmarked 7 local Qwen3.8 builds (27B dense vs 125B Flash MoE) on 54
real tasks, fully autonomous on a single 5090" — u/TieCommercial2963, ~16 days old.
**Same hardware as the author:** RTX 5090 + 64 GB RAM.

- 10 builds (7 original + M9/M10 added later), 54 tasks, 486 runs, 6d 3h.
- Harness: OpenCode CLI headless, autonomous (45-min cap, 90 for biggest builds).
  Author's own caveat: OpenCode ≈ 50% pass rate vs DSH Creator ≈ 63% — **treat the
  scores as a FLOOR**, not a ceiling.
- Engines: 27B dense on NInfer (MTP / DFlash2), Flash MoE on Strata, M9 on Basalt.
  All KV int8, vision on.

### Final standings (mean score / SD / sub-6 scores / capped)

| Build | What it is | Mean | SD | <6 | Capped |
|---|---|---|---|---|---|
| **M4** | Flash-Next 125B, Orca uncensored, 4-bit **GPTQ** (Strata) | **8.98** | 0.75 | **0** | 4 |
| M7 | Flash-Next GPTQ, 512K-ctx variant | 8.89 | 0.85 | 1 | 3 |
| **M9** | Flash-Next **official NVFP4 (Basalt)** | 8.86 | 0.75 | **0** | **0** |
| M10 | Flash-Next stock IQ3_S (Strata) | 8.60 | 0.78 | **0** | **0** |
| M6 | Flash-Next IQ3_XXS (fastest, control vector) | 8.37 | 1.45 | 5 | 4 |
| M1 | 27B dense NVFP4 | 8.22 | 1.41 | 4 | 2 |
| M5 | Flash-Next stock NVFP4 (Strata) | 8.19 | 1.31 | 4 | 2 |
| M2 | 27B Orca uncensored NVFP4 (MTP) | 8.07 | 1.48 | 5 | 8 |
| M3 | 27B thinkingcap heretic NVFP4 | 8.06 | 1.44 | 6 | 3 |

### The post's takeaways (verified against the CSVs)

1. **Flash MoE wins overall — "not close on games/3D."** 27B dense "still very good
   for plain code and writing."
2. **GPTQ re-quant (M4/M7) is the pick** — same 63.3 GiB + speed as stock, but a
   third of ModelOpt's expert error, lower answer KL, better results than plain 4-bit.
3. **IQ3_XXS (M6) is fastest (~104-131 tok/s decode) but "when it fails it fails
   hard"** — confirmed in reliability.csv: 5 sub-6 scores, worst 3.75.
4. **Longer context ≠ smarter** — M7 (512K) ≈ M4 (250K) in score.
5. **27B's hidden strength: long-horizon instruction following** — "give it an
   instruction at the start and it still follows it after 20-30 full context
   compactions at 262k." (Matches the author's own D382 bake-off concern.)
6. **Consistency gap:** Flash builds SD 0.75-0.85 with ZERO sub-6 scores (M4/M9/M10);
   27B dense SD 1.4+ with 4-6 sub-6 scores. For unattended agentic work,
   consistency > peak score.

### Speed data (speed.csv, 131K-context rows, decode tok/s)

| Build | Decode @131K | Prefill TTFT @131K | Load time |
|---|---|---|---|
| M1 (27B NVFP4, NInfer) | ~123-125 | ~37s | 18-37s |
| M2 (27B Orca MTP) | ~104-117 | ~40s | 55s |
| M4 (Flash GPTQ 4-bit, Strata) | ~61-64 | ~23-27s | **210s** |
| M5 (Flash NVFP4 stock, Strata) | ~52-54 | ~40s | 125-137s |
| M6 (Flash IQ3_XXS) | ~123-131 | ~21-24s | 119s |
| M7 (Flash GPTQ 512K) | ~67-70 | ~18-21s | 210s |
| **M9 (Flash NVFP4, BASALT)** | **~98-118** | **~1-6s** | 4.4s* |
| M10 (Flash IQ3_S) | ~111-128 | ~52-88s (cold) | 48s |

*M9's 4.4s load had a "switch failed" note in the author's log — treat with care.
**Key engine finding: same model class, Basalt engine ≈ 98-118 tok/s vs Strata
60-72 tok/s.** The author already runs Basalt (D428v6) for Qwen4-35B-A3B.

---

## 2. Decoding the numbers the author heard ("120B / n-gram / 50GB / 6B active")

The author asked about "qwen flash next with 120B parameter knowledge and n gram of
50GB, but active parameters will be only 6b?" — all four numbers decode (config
fetched live from HF `Qwen/Qwen3.8-Flash-Next/config.json`):

| What he heard | What it actually is |
|---|---|
| "120B parameters" | Flash-Next = **~125B total** (benchmark's number). ~120B of it is the 512-expert MoE block (512 × 3 × 2560 × 640 × 48 layers ≈ 120.8B). |
| "n gram" | Flash-Next carries an **n-gram embedding table** (`ngram_vocab_size_base: 20,000,000`, bigram/trigram, `heads_per_ngram: 8`) — a knowledge lookup table. **The author's own Qwen4-35B-A3B has the same trick**: official card says "35B with 3B activated, **plus 20B n-gram embedding** and 2B MTP" (10M bigram/trigram entries at layer 2). Qwen's own words: n-gram embeddings "improve model quality **without extra compute**" — it's memory, not FLOPs. |
| "50GB" | **IQ3-class quant** of the 125B model (~3bp × 125B ≈ 47-50 GB — the M6/IQ3_XXS class). The 4-bit GPTQ pack (M4) = **63.3 GiB**. |
| "6B active" | Plausible: 10-of-512 experts routed per token ≈ 2.4B + shared expert + attention + embeddings ≈ **~4-6B active compute**. (D225's own config math said 10-12B with a wider counting; either way it's a "small-active" MoE.) |

**The architecture family matters:** Flash-Next (`qwen4_exp`) and Qwen4-35B-A3B
(`qwen4_moe`) are the **same Qwen4 architecture generation** — hybrid
linear-attention (Gated DeltaNet) + sparse/full attention, n-gram embeddings, MTP,
vision tower. The HF card for Qwen4-35B-A3B says it outright: "Since the release of
Qwen3.8-Flash-Next, the community has embraced the Qwen4 architecture... Building
on **the same architecture and training techniques**, the Qwen4 open model series is
now on its way." And the 35B-A3B card's highlight list includes exactly the
categories Flash won in the benchmark: "**stronger performance in coding for visual
and creative deliverables, such as frontend development, 3D modeling, and game
development**."

---

## 3. Qwen4-35B-A3B (the author's current brain) — official specs

From `Qwen/Qwen4-35B-A3B` HF card (released 2026-12-03; FP8 variant 12-08; MTP
module updated 12-07 for speed):

- **35B total, 3B activated** + 20B n-gram embedding + 2B MTP. 40 layers.
- Layout: 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)).
- 256 experts, **8 routed + 1 shared active**, expert intermediate 512.
- **Native 1,048,576-token context** (1M) — hybrid linear+sparse attention keeps
  cache footprint small.
- Vision encoder (image-text-to-text) — mmproj works (author's :8112 setup).
- Marketing claims verified relevant to the author: long-horizon agentic
  capabilities, visual/creative coding (frontend, 3D, games), token efficiency
  (fewer rounds, more concise thinking, better-separated effort levels).
- Author's file: `C:\models\qwen\qwen4\Qwen4-35B-A3B-NVFP4.basalt` (43 GB, Basalt
  engine, KV int8, 262K ctx, vision dynamic — D428v6).
- **Author's own bake-off (D382/D384): Qwen4-35B-A3B beat Qwen3.8-27B on the Thames
  agentic video task — "much much better."**

GGUF tier reference (D437, if ever needed on llama.cpp ≥ b13077): UD-Q4_K_M 35.2 GB
(PLE→RAM offload) / UD-IQ4_XS 32.0 / UD-IQ2_XS 24.5.

---

## 4. Fit math on THIS machine (32 GB VRAM + 64 GB RAM, ComfyUI co-resident)

| Model class | Weights | VRAM-resident? | RAM pressure | Coexists with ComfyUI? |
|---|---|---|---|---|
| 27B dense Q4_K_M (heretic) | 15.8 GB | **Yes, fully** (~16 GB + KV) | Low | **Yes** — leaves ~16 GB VRAM headroom |
| Qwen4-35B-A3B NVFP4 (current) | 43 GB | No — Basalt streams/RAM-holds the rest | Moderate | Yes-ish (author runs it daily; D388 "one model at a time") |
| Flash-Next IQ3_XXS | ~50 GB | No | **High** | Risky — T955 precedent: RAM contention collapsed Qwen prefill to ~10 tok/s |
| Flash-Next 4-bit GPTQ (M4) | 63.3 GiB | No | **Very high** (64 GB RAM ≈ full) | **No** — zero headroom for ComfyUI/LayerGen; 210s load |
| Gemma4-31B Q5 (writer) | 20.2 GB | Yes | Low | Yes (writer lane, :8105) |

The author's documented failure modes that decide this:
- **D192:** agent never queues ComfyUI jobs — GPU is shared, no VRAM-release mechanism.
- **T955(d):** LayerGen split-cache stole Qwen's RAM → prefill ~10 tok/s. A 50-63 GB
  LLM pack + ComfyUI/LayerGen on 64 GB RAM = that failure returns structurally.
- **D388:** "one model at a time, 32 GB VRAM" — swap bats exist precisely for this.
- **SSD rule (D411):** frequent models on D/E SSD; cold/archive on F (HDD).

---

## 5. Qwen4-27B — status check (verified 2026-12-11)

- **NOT released.** HF `author=Qwen&search=Qwen4` returns only `Qwen4-35B-A3B`
  (12-03) + `Qwen4-35B-A3B-FP8` (12-08). lab_watch 12-07 agrees.
- The 35B-A3B card: "the Qwen4 open model series **is now on its way**" — the dense
  27B-class sibling is the expected next drop. The benchmark author: "qwen 4 27B is
  on the horizon... i'll run the same suite on qwen 4 27B once it drops."
- D225 (author, pre-Qwen4): "im waiting for qwen 4 27B model, which will be the
  correct upgrade for our setup" — that policy predates the author acquiring
  Qwen4-35B-A3B and running the D384 bake-off (which V2 won).

**Will Qwen4-27B be "more better in coding and computational work"?**
- vs Qwen3.8-27B (heretic): almost certainly yes — the Qwen4 architecture generation
  gains (long-horizon agentic, visual/creative coding, token efficiency) are the
  same ones that made the author's own 35B-A3B beat 27B in D384.
- vs Flash-Next 125B: **not automatically.** The benchmark's pattern is big-MoE >
  27B-dense overall (especially 3D/games/creative), with 27B-dense strong at plain
  code/writing + long-horizon following. A dense 27B will likely be the better
  ALWAYS-ON brain (VRAM-resident, ComfyUI-friendly) without being the smartest
  option on hard creative tasks. The bake-off decides.

---

## 6. The spec-reading guide (what the author asked for)

How to read a model listing before downloading 40 GB:

1. **Name grammar — `35B-A3B`:** first number = total stored params (knowledge);
   `A` number = active params per token (compute → speed). MoE = big knowledge,
   small compute. Dense (no `-AxB`) = all params active: slower per token, deeper
   per-token processing.
2. **N-gram / PLE numbers** ("plus 20B n-gram embedding"): knowledge lookup tables —
   they add MEMORY and quality, not compute. This is why "120B knowledge" ≠
   "120B compute." Don't panic at total-param counts on MoE cards.
3. **Quant → size:** params × bits/8. Q4_K_M ≈ 4.5bp, NVFP4 ≈ 4.25bp, IQ3_XXS ≈
   3bp. 125B × ~4bp ≈ 63 GiB; 125B × ~3bp ≈ 50 GB. **IQ3 and below = quality
   cliff** — benchmark: "when it fails it fails hard" (M6: 5 sub-6 scores).
4. **Fit math:** weights + KV cache + vision tower vs 32 GB VRAM. Weights > VRAM →
   the engine RAM-offloads (Basalt/Strata/NInfer/Colibri) → load time (210s for the
   63 GiB pack!), prefill under contention, and **RAM pressure that fights
   ComfyUI/LayerGen on 64 GB**. Weights ≤ ~20 GB → fully VRAM-resident, coexists.
5. **Context:** native 1M (Qwen4) vs 262K (Flash-Next). Benchmark finding: longer
   context did NOT make models smarter (M7 ≈ M4). KV cache at long ctx = RAM.
6. **MTP/draft heads:** 2-3× decode speedup (author's MTP 27B ≈ 170 tok/s class;
   Qwen4 MTP updated 12-07).
7. **Engine changes everything:** same Flash-Next class = 60-72 tok/s on Strata
   vs 98-118 tok/s on Basalt (M9). Check engine support BEFORE buying a quant.
8. **Reliability spread:** for unattended agentic work, prefer low score-SD + zero
   sub-6 runs (Flash GPTQ/NVFP4: SD 0.75, zero sub-6) over higher-variance builds.
9. **Abliterated/heretic variants:** remove refusal direction; quality impact
   varies by base (author's D367/D368 history with 27B heretic).
10. **Vision (mmproj):** needed for the ComfyUI image-analysis lane; check the card
    says image-text-to-text and the engine takes --mmproj.

---

## 7. Lane map — recommendation (RECOMMENDATION, author decides — D367)

| Lane | Keep | Why |
|---|---|---|
| **Daily brain** (agents, ComfyUI workflow building, coding, daily ops) | **Qwen4-35B-A3B NVFP4 basalt (:8112)** — already installed | Author's OWN bake-off winner (D384 "much much better"); same Qwen4 architecture as Flash-Next with the visual/creative-coding gains the benchmark rewards; 3B active = fast; 43 GB file already on C: SSD; Basalt engine = the fast path (M9 evidence). |
| **Analysis / long-horizon lane** | **Qwen3.8-27B Heretic RVN-Q4_K_M-mtp (:8108)** | Benchmark's praised 27B trait = long-horizon instruction following; 15.8 GB = fully VRAM-resident → coexists with ComfyUI; mmproj vision for image analysis. |
| **Creative writing** | **Gemma4-31B-it-Q5_K_M (:8105)** | D412 A/B winner ("clear margin"); Q6_K upgrade pending author's A/B — unchanged. |
| **Coding bake-off** | Inkling-2-Mini UD-Q8_K_XL (:8104) | Already staged for the coding/reasoning comparison (D392). |
| **Flash-Next 125B** | **NOT the daily brain — park (D225 stance holds)** | 50-63 GB pack + ComfyUI/LayerGen on 64 GB RAM = the T955 RAM-fight returns structurally; 210s loads; IQ3 quality cliff; and the author ALREADY has the same-architecture Qwen4-35B-A3B that won his own bake-off. **If** he wants to sample the games/3D edge: dedicated session, ComfyUI closed, M9-style official NVFP4 on Basalt (the 98-118 tok/s path) — one evening, then decide. |
| **Qwen4-27B (when it drops)** | **Bake-off gate (D382 protocol)** | If it matches/beats basalt-35B on the author's tasks → it becomes the always-on VRAM-friendly brain (dense 27B ≈ 15-20 GB quant = full VRAM residency + ComfyUI coexistence + Qwen4-gen gains). Until then: watch (lab watch already covers HF Qwen org). |

**One-line answer:** keep Qwen4-35B-A3B basalt as the daily brain, keep 27B heretic
as the VRAM-light analysis lane, keep Gemma4-31B for writing, park Flash-Next 125B
(RAM contention + you already own its architecture sibling), and bake-off Qwen4-27B
against basalt-35B when it drops — the spec guide in §6 is how to judge any future
drop in 5 minutes.

---

## 8. Three.js / 3D-rendering category deep-dive (added 2026-12-11, author ask)

Author's observation: "qwen 3.8 is not that good at [three.js] and i tried using
qwen 4, and it was better." Both halves are backed by data.

### 8.1 The benchmark's Three.js tasks (5 of the 54) — Qwen3.8 builds only

Per-task overall scores from `scores.csv` (M1–M3 = 27B dense quants; M4–M10 =
Flash-Next 125B MoE, the same Qwen4 architecture family as the author's 35B-A3B):

| Task | M1 27B | M2 27B-Orca | M3 27B-heretic | M4 Flash-GPTQ | M9 Flash-Basalt | M10 IQ3_S |
|---|---|---|---|---|---|---|
| N12 3D sneaker configurator | 7.33 *loaf-shaped shoe* | 7.0 *blob shoe* | 7.0 *balloon shoe* | **8.89** | 8.44 | 8.0 |
| P1 GTA-style city (walkable) | 7.33 *reversed controls, no collisions* | 7.78 | 6.44 *glitchy* | **8.67** | 7.56 | 7.78 |
| P4 Subway zombie FPS | 6.56 *enemies = pile of boxes* | 6.56 | **4.0 TypeError breaks game** | **8.11** | 7.56 | 7.0 |
| P6 Watch-brand site w/ 3D hero | 7.56 *poor watch model* | 6.33 *strap through dial* | 6.44 | **9.56** | 8.89 | 8.67 |
| X16 Isometric voxel pagoda garden | 8.89 | 7.11 *cropped pagoda* | 8.67 *hidden pond* | **9.78** | 8.44 | 8.67 |
| **Three.js average** | **7.53** | **6.96** | **6.51** | **9.00** | **8.18** | **8.02** |

Shaders are worse — N11 raymarched GLSL landscape: 27B dense = **3.89 / 4.44 /
5.56** (terrain holes, streak artefacts, camera inside terrain) vs Flash GPTQ
**9.33**, M7 9.22, M9 8.89. The 27B dense class collapses on GLSL.

**Failure patterns of 27B dense on Three.js (recurring):** weak procedural
geometry (loaf/blob shoes, box-pile enemies, poor watch model), broken controls
(reversed, no collisions), physics glitches. It can produce the scene, but the
3D modelling sense and interaction correctness are where it drops points.

### 8.2 Qwen4-35B-A3B is NOT in that benchmark — but the author has direct A/B evidence

The benchmark covers Qwen3.8 builds only (the author will rerun when Qwen4-27B
drops). The author's own evidence stack for Qwen4 on Three.js:

1. **D382/D384 Thames bake-off (2026-12-06) = a Remotion+Three.js A/B.** Same
   story, same stack: V1 = Qwen3.8-27B brain, V2 = Qwen4-35B-A3B brain. Author's
   verdict (D384): **"V2 WINS: much much better"** — 3 verifier rounds to SHIP,
   all seven V1 defects fixed, authenticity checklist 12/15.
2. **Gear City find (author-logged, EXPERIMENTS 2026-12-08):** r/LocalLLM
   `1yfl493` "Qwen4-35B is insane" — single-file Three.js Gear City built in
   ~5 min + follow-up pass + real-time mp4 capture.
3. **Official Qwen4-35B-A3B card:** "stronger performance in coding for visual
   and creative deliverables, such as frontend development, **3D modeling, and
   game development**" — the exact category.
4. **Author's own trial (2026-12-11):** Qwen4 better than 3.8 on his Three.js work.

### 8.3 The category verdict

"Qwen 3.8 is not good at Three.js" is really "**27B-dense Qwen3.8** is not good
at Three.js" — the architecture generation matters more than the version label:
the Flash-Next builds (Qwen4 arch) average 8.0–9.0 on the same tasks where the
27B dense averages 6.5–7.5, and the author's own same-stack A/B put
Qwen4-35B-A3B ("much much better") above the 27B. For Three.js/3D/creative-
coding work, the Qwen4-family brain (his :8112 basalt) is the right lane —
consistent with the D433 recommendation.

---

## 9. Channel-specific: Qwen4-35B-A3B vs QFN for channels 1 & 2 (added 2026-12-11, author ask)

**The channels' dependency (from the MDs):**
- **Channel 1 (learnhadithAndQuranDaily)** — D397 visual-language mandate: stick-figure
  staging, real motion, aesthetics; author's ORDER (ARCHITECTURE_CH1_LEARNHADITH.md
  v2 §7): *"we need qwen 4 model for better 3d and 2d animation … lets give all the
  rendering duties to qwen4 model"* — the 6:42 film was BUILT in a Qwen4 session
  (HyperFrames 2.5D lane, `d_visual_6_42.mp4`).
- **Channel 2 (pradhaana_prashnam)** — author spec (PRADHAANA_PRASHNAM.md, T956):
  *"create 3d or 2.5d animation stories … satire, political and sometimes cinematic"*;
  shares ①'s 2D/3D skills (CHANNELS_PLAN.md).
- **The two analyses both ride the 3D lane:** NeDO (cloth physics engine — *"if the
  movie grows a HyperFrames/Three.js/Blender 3D lane, this is the cloth engine"*) +
  ReaVideoBreakdown (film QA loop). Both assume the 3D/creative-coding lane is viable.

**CORRECTION (2026-12-11, author: "this answer is wrong … check google/forums"):**
a DIRECT community head-to-head DOES exist — r/LocalLLM, ~2 days before this doc,
run on **DeepSeek Harness** (the author's own harness). Found via Google through the
CDP tier (the websearch MCP engine was down). The shared 54-task benchmark indeed
did NOT contain Qwen4-35B-A3B — but the community ran its own A/B since.

**Head-to-head #1 — "Qwen 4 35B vs Qwen3.8 Flash Next on real work" (r/LocalLLM,
~2 days old, 100+ comments):**
- Setup: Ryzen 7900X + 128 GB DDR5 + dual Radeon AI PRO R9700 (32 GB each, TP=2),
  262k ctx, **DeepSeek Harness**. Qwen4-35B-A3B = 58 GB iq8r-df2 quant; QFN = 122 GB
  fp8-iq4r-moe quant.
- **Speed/tokens:** Qwen4 finished in **54 min @ 276 t/s, 13M total tokens (32:1
  in:out)**; QFN **105 min @ 196 t/s, 35M tokens (67:1)**.
- **Judge overall: Qwen4 7.8 vs QFN 7.4.** Category scores (Qwen4 / QFN):
  code quality **8.0 / 7.0** · **UI quality 8.5 / 5.5** · overall implementation
  **8.5 / 7.5** · **reliability 8.0 / 5.5** · security 6.5 / **8.0** · documentation
  8.0 / **9.0** · resource efficiency 6.5 / **8.5**.
- **Agent behavior:** Qwen4 more direct, NOT "toolcall trigger happy"; QFN made extra
  tool calls to re-check past open items and produced the WORSE UI in this test.
- Poster **switched to Qwen4-35B-A3B as daily driver** (faster, fewer tokens, fewer
  useless tool calls). Commenters: strong specs/roadmaps matter heavily; Qwen4 works
  well as an implementation worker alongside frontier models.

**Head-to-head #2 — "Qwen4 is NOT equal to Flash Next" (r/LocalLLM, ~3 days old,
340+ comments) — the honest counterpoint:**
- Poster: Qwen4-35B-A3B falls short of QFN (and even the 27B tier) on **language
  skills, understanding user intent, raw capability**; one user reported Qwen4
  accuracy 10–15% lower on their tasks.
- Where Qwen4 shines: **faster inference + cleaner SWE output** ("neat code and
  decent tests rather than a slop factory").
- Takeaway offered: for QFN/27B-reliant agentic coders, stick and wait for later
  Qwen4 releases. BUT other testers in a coding/agent harness **preferred Qwen4**
  (faster, less trigger-happy). "Next" was a preview of the Qwen4 architecture, not
  a direct equivalent.

**Official benchmark deltas (LLM Stats + Qwen's own cards, via Google 12-11):**
- QFN outperforms in **1** benchmark (GPQA — knowledge/reasoning).
- Qwen4-35B-A3B better in **2**: **DeepSWE 1.1 (61.8 vs 58.7)** + **NL2Repo** —
  software-engineering benchmarks; "within a point or two on professional agent tasks."
- Hardware (canitrun.dev): Qwen4 Q4_K_M = **26.7 GB** vs QFN Q4_K_M = **88.2 GB**.
- Werkbank forum: Qwen4-35B-A3B placed **second behind QFN** — caveat: "Flash Next
  has ten passes, everything else three; all at xhigh."
- HF blog (12-04): Qwen4-35B-A3B = ~35B main + ~3.8B active + ~20.5B PLE (~56B
  total), native text/image/**video** understanding, 1M ctx, reasoning_effort
  (xhigh/high/low/off), MTP drafter.

**Verdict for channels 1 & 2 (3D/2.5D animation, UI/visual coding, daily iteration):**
**Qwen4-35B-A3B is the best choice.** The deciding category — **UI quality 8.5 vs
5.5** — plus reliability 8.0 vs 5.5 and implementation 8.5 vs 7.5 are exactly the
channel-work categories; Qwen4 is ~2× faster and burns ~⅓ the tokens (daily 40-second
content = fast fix→verify loops); and at 26.7 GB (Q4_K_M) it fits the author's 5090
32GB alongside ComfyUI, where QFN's 88.2 GB pack is a RAM-fight. **QFN's wins (GPQA
knowledge, security, documentation, "raw capability/intent") are real but are NOT the
channel categories** — they matter for the research/writing lanes. The "NOT equal"
thread is the honest counterweight: for knowledge-heavy reasoning and user-intent
nuance, QFN still leads; Qwen4 is the implementation worker, QFN the deeper reasoner.
This matches the author's own evidence (D384 Thames Remotion+Three.js "much much
better", 6:42 film built in a Qwen4 session, Gear City) and his D397 order ("give all
the rendering duties to qwen4 model").

### 8.4 How to SEE the comparison (two routes)

- **Zero-cost (browser):** the live report has PLAYABLE demos of every Three.js
  run — the author can play M1/M2/M3 (27B) vs M4/M9 (Flash) side by side:
  https://adithyanraj03.github.io/Qwen-3.8-Local-Benchmark/ (task cards N12/P1/
  P4/P6/X16 carry live windows + recordings).
- **Local bake-off (D382 protocol):** the benchmark's task prompts are public.
  P1 verbatim: "Build a GTA-style city I can walk around and explore — one
  self-contained HTML file, Three.js r128 from cdnjs, everything procedural, no
  assets. A city grid with roads, sidewalks, buildings, trees, cars and
  pedestrians walking around. Third-person character: WASD to walk, mouse to
  look, shift to sprint. Day/night cycle. Make it look good — no placeholder
  cubes, no default UI. Write the whole thing in one pass. No clarifying
  questions." Run the same prompt on :8112 (Qwen4 basalt) and :8108 (27B
  heretic) — one model at a time (swap bats, author action per D388) — score
  visual / prompt-following / output / creativity / code like the benchmark.