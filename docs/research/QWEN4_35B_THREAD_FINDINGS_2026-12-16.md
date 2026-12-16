# Qwen4-35B-A3B — r/LocalLLM thread findings + our-stack audit (2026-12-16)

Source: [r/LocalLLM "Qwen4 35b, HOLY SHIY, do NOT fall for this sh"](https://www.reddit.com/r/LocalLLM/comments/1ykqnlg/qwen4_35bholy_shiydo_not_fall_for_this_sh/) (u/Practical_Hat_3024, 2d old, 95 comments)
Fetched 12-16 21:2x IST via the standing tier ladder (websearch MCP → browser head → real-Brave CDP :9222 raw CDP — see fetch notes below).
Raw dump: `session_tmp\reddit_qwen4_dump.txt` · structured: `session_tmp\reddit_qwen4_data.json`

## 1. OP's claim (20 coding questions, same harness)

| Variant | Score |
|---|---|
| Swift-Qwen4-35B-A3B | **10/20** |
| GSQ-RCO Q3_XXS | 13/20 |
| Base Qwen4-35B-A3B Q4_XS (Unsloth) | 19/20 |
| Base Qwen4-35B-A3B Q4_XL | **20/20** |

"Thinks less AND gives worse output (qwen3.6-q3 level). The 10–20 tps boost is NOT worth it. Both fail instruction-following while the base doesn't."

## 2. Comment consensus (95 comments, themes)

**Swift is the main suspect (mixed-to-negative):**
- "Swift is fucking garbage." · "Swift found a way to make a model dumb and still pass the old tests." · "noticeably dumber, more reckless, harder to steer… probably the worst I've tried" · "Swift just bombed — but it bombed about 15% quicker on an M1 Max."
- Defenders: greenfield web-dev passes "functionally equivalent to Opus" (briefs written literally); GSQ-RCO IQ3_XXS "better than Q6 Unsloth"; GSQ Q2 XL "on par with Qwen3.8 27B at 2× speed, nailing tool calls"; 512k-ctx GSQ RCO run.
- Recurring verdict: **Swift/GSQ results are config- and harness-dependent** — "gsq rco issues are based on bad engine configs, bad harness configs, and user skill level."

**Settings beat quants (the loudest, most repeated theme):**
- "Qwen is better at lower temperatures… the optimal is 0.2 to 0.3… 0.0 causes tie issues." (default temps "almost always way too high")
- Repetition-penalty **1.0–1.05** fixed malformed tool calls on GSQ-RCO_XXS (one user: zero issues after 1.05).
- Working Basalt v0.7.3 config shared (RTX 5060 Ti 16 GB → 180 t/s coding, ~480 t/s @8 concurrency): **temp 0.2, top-p 0.95, top-k 20, min-p 0, rep-pen 1.0, seed 42, reasoning-effort high, thinking-loop-tokens 256, KV int8, spec 8 + dflash2 drafter**.
- DMTP speculative decoding: "~15% faster on paper, ~20% worse in practice" (one measured report).
- INT8 KV ≈ NVFP4 KV quality (measured equal by one user).

**Quant-size camp:**
- "The gap between q8 and q4 is massive" vs "99.9% of the time you're better off with the official [Unsloth] quant" vs "APEX quants if you need size" vs "wouldn't go below IQ4 under 120B."
- "Most small quants advertise <2% capability loss while it's ~50%" (hyperbolic, but the direction: low quants need MORE reasoning for same quality).

**Harness matters:**
- "If you're using a jinja chat template, you're missing a very important piece: the dynamic tokenizer" (Strata-class engines).
- "If you want quality output from local models, start by giving it quality input" — literal briefs, brainstorm → plan → review → implement → adversarial review (2 independent clean-context reviewers).
- Qwen4 is A3B MoE (3B active): "shouldn't be compared to models orders of magnitude more capable by design" (27B active); "Qwen3.8 and qwen4 tend to overthink and do great with a reasoning budget."

**Positives on the base model:** Q5_K_XL "mid-2025 cloud flagship locally at 53 tok/s"; GPQA Diamond 86.9%; Manchester email-trap + office/workflow benches "edging Claude Opus 4.8"; 512k-ctx Unsloth Q4_K_S on 7900 XTX "roughly on par with Qwen 3.8 27B."

## 3. OUR stack audit (12-16, measured)

Live now: **heretic Qwen3.8-27B Q4_K_M @8108** (PID 11848, 260k ctx, q8 KV, draft-mtp n-max 4, jinja). **No Qwen4 server is currently UP** (8110/8112 down).

| Route | File | Size | State | Thread verdict |
|---|---|---|---|---|
| `qwen4-basalt` @8112 (DSH default model id) | `C:\models\qwen\qwen4\Swift-Qwen4-35B-A3B-NVFP4.basalt` (ukisai, sha-verified, 12-12) | 32.8 GB | ready (bat `start_basalt_8112.bat`) | **the 10/20 variant** |
| @8112 old-base alt | `C:\models\qwen\qwen4\Qwen4-35B-A3B-NVFP4.basalt` | 43.0 GB | ready (bat `start_basalt_8112_qwen4_old.bat`) | **the 19–20/20 variant** |
| `qwen4-uncensored` @8110 | `D:\models\qwen\qwen4\Qwen4-35B-A3B-Heretic-Q5_K_M.gguf` | ~20 GB expected | **FILE MISSING — 12-05 download (pwsh-298/299/300) never completed; only MTP draft (1.2 GB) + mmproj (861 MB) landed. The bat will ERROR on start.** | uncensored Q5 (fine class) |

Config deltas that match the thread's findings:
- `start_qwen4_8110.bat`: **`--temp 1.0 --top-p 0.95 --top-k 20`** → temp 1.0 is exactly what the thread says is too high (0.2–0.3 band) — plausible contributor to "poor on small AND large tasks" if this route is used.
- `qwen4-basalt` route: thinking ladder off/low/medium/high/xhigh exposed in DSH (12-12); reasoning-effort high default. **If the ladder is left at off/low, large tasks under-reason** — the thread's "do your reasoning" point.
- Engine: we run a main-branch basalt build (`D:\basalt\basalt-main`); v0.7.3 installed separately (`D:\basalt\basalt-v0.7.3-windows-x64`) — the thread's happy users are on v0.7.3.
- Basalt ships 12 community run configs for our exact model (`docs/community/runs/qwen4-35b-a3b/`): NVFP4 + int8 KV + DFlash-2 drafter, e.g. RTX 5090 run = 15.4k t/s prefill, 890 t/s decode, 72–97% draft acceptance.

## 4. Candidate fixes (mechanical, author picks per D367)

1. **A/B the two @8112 packs** (Swift vs old 43 GB base) on a fixed 5–10 task suite (small + large + tool-call) — the exact OP comparison, on OUR harness. One model at a time (32 GB VRAM).
2. **Temp 1.0 → 0.2–0.3** in `start_qwen4_8110.bat` (if that route is restored) — thread-consistent, zero cost.
3. **Restore the missing @8110 LLM file** (re-download Heretic Q5_K_M) if the uncensored route is wanted again — 12-05 download was never finished.
4. **Use the thinking ladder deliberately**: small tasks = off/low, large/agentic = high/xhigh (already wired in DSH).
5. **Keep the A3B ceiling in mind**: for depth tasks, heretic-27B @8108 or Gemma4-31B @8106 are the stronger tools; Qwen4's niche = fast iteration/drafts/agentic plumbing.
6. (Optional) Try the shared working Basalt config values (temp 0.2, rep-pen 1.0, thinking-loop-tokens 256) on @8112.

## 5. Fetch-tier log (12-16, D202-compliant)

- websearch MCP `get-single-web-page-content`: FAIL (axios + browser extraction both failed — host DNS was down).
- **Network finding:** direct WAN dead (all DNS resolvers time out, TCP 443 to 1.1.1.1 times out); **egress proxy 127.0.0.1:8888 UP** (reddit HTTP 200); **Tailscale interface Up** = the user's real path.
- Playwright head via proxy (`utilities\reddit_proxy_fetch.py`, new): passed the JS challenge shell → **network-policy "whoa there pardner"** (profile-independent IP×fingerprint wall, known 11-23).
- Playwright `connect_over_cdp` to user's Brave :9222: WS connects but setup hangs >180 s (Playwright×Brave-159 mismatch; don't retry this path).
- **WINNER: raw CDP over the ALREADY-OPEN post tab** (`utilities\reddit_cdp_tab.py`, new) — websocket-client `create_connection` + `Runtime.evaluate`, zero new tabs, zero automation fingerprint. 100 comment elements → 95 bodies extracted.
- New reusable helpers (both in `utilities\`): `reddit_proxy_fetch.py`, `reddit_cdp_comments.py`, `reddit_cdp_tab.py`.

## 6. PACK FORENSICS + ULTIMATE SETUP (verified 12-16 21:3x, BASALTMF headers parsed)

**`.basalt` = basalt's own container** (magic `BASALTMF` v2, 64 KiB header of 128-byte section entries; authoritative `include/basalt/core/model_format.hpp`). One file = weights + tokenizer + MTP drafter + vision projector + GGUF metadata (incl. sampling defaults). Parsed with `session_tmp\parse_basalt.py`.

| | **BASE pack** (46.18 GB) | **SWIFT pack** (34.38 GB) |
|---|---|---|
| experts (NVFP4, same in both) | 18.12 GB | 18.12 GB |
| non-expert weights (`gguf` section) | **24.80 GB** — F32×244, **BF16×404**, **Q6_K×250**, Q8_0×3 | **12.06 GB** — token_embd **Q8_0**, per_layer_embd **IQ4_NL** (lower precision) |
| i8/fp8 side sections | none (uses `hc8` 0.38 GB) | `dense_i8` 1.42 GB + `head_i8` 0.55 GB + `hc_fp8` 0.35 GB |
| MTP drafter | 0.30 GB (+dflash2 0.79 GB) | 0.27 GB (+dflash2 0.55 GB) |
| vision/mmproj | 0.90 GB | 0.90 GB |
| arch / blocks / ctx | qwen4exp / 40 / **1,048,576** | qwen4exp / 40 / 1,048,576 |
| **baked sampling defaults** | **temp 1.0**, top-p 0.95, top-k 20 | **temp 1.0**, top-p 0.95, top-k 20 |
| engine required | basalt-main (12-05 build; reads `hc8`) | **basalt v0.7.3** (reads hc_fp8/dense_i8/head_i8; 12-05 build FAILS on it) |

**Key clarifications (author confusion, answered):**
- **Basalt = the ENGINE (runtime), NOT the quant.** The quant is **NVFP4** (NVIDIA 4-bit float) = the "4-bit" class. So "basalt q4" = Basalt engine + NVFP4. That's exactly what both our packs are.
- **"Stick with Unsloth" is a GGUF/llama.cpp-world statement** (Unsloth's dynamic Q4_K_XL/Q5_K quants are top-tier there). It does NOT describe our Basalt/NVFP4 route. We are NOT using Unsloth for Qwen4 — we're using NVFP4 packs on the Basalt engine. Our Qwen3.8-27B (heretic @8108) IS an Unsloth-style GGUF (Q4_K_M).
- **Qwen4-35B-A3B = MoE, ~3B ACTIVE params/token** (35B total, routed experts). Qwen3.8-27B = DENSE, 27B active/token. So on raw reasoning depth the dense 27B is structurally "deeper" per token; Qwen4's wins are SPEED + long-context (1M) + tool-calling + efficiency. Community "Qwen4 > 3.8" is about base-quant + those axes, not "3B-active MoE out-thinks 27B-dense."
- **"Qwen4 27B" does not exist (as of our data).** The 27B is Qwen3.8 (prior gen, dense). Qwen4 line = 35B-A3B (MoE). Don't wait for a "Qwen4 27B Unsloth Q4/NVFP4" — the dense model we have today is Qwen3.8-27B.

**Why Qwen4 felt worse than Qwen3.8-27B (data-backed, our stack):**
1. **Our `qwen4-basalt` @8112 route DEFAULTS to the SWIFT pack** = the lower-precision, "thinner" variant the community flags as weaker on instruction-following (10/20 vs base 19-20/20). The higher-precision BASE pack is on disk but only the A/B "old" side.
2. **Both packs bake temp 1.0**, and the live bat sets NO temperature override → the engine samples at temp 1.0 (more random/variance). Thread's working configs use **temp 0.2**; community: Qwen "better at lower temperature," default "almost always way too high."
3. Architecture ceiling (A3B active) — expected on hard-reasoning tasks; use the dense 27B for those.

**THE ULTIMATE SETUP (concrete, on-disk, zero new downloads):**
- **Daily Qwen4 @8112:** run the **BASE pack** (46.18 GB) via `D:\basalt\start_basalt_8112_qwen4_old.bat` (engine = basalt-main 12-05, which reads its `hc8` section) + add **`--temperature 0.2`** (and optionally `--repetition-penalty 1.05`) to the `basalt.exe serve` line. Keep `--kv int8 --max-context 262144 --vision dynamic --reasoning-effort high`.
  - (If you specifically want the SWIFT pack for speed: it needs `start_basalt_8112.bat` + v0.7.3 engine, and ALSO add `--temperature 0.2` — but expect the community's "faster but weaker" tradeoff.)
- **Deep-reasoning tasks:** keep **heretic Qwen3.8-27B Q4_K_M @8108** (27B active, the deeper thinker).
- **Routing (the real "ultimate"):** one brain per job class — Qwen4-BASE for high-volume agentic/JSON/long-context (speed + 1M ctx + tools); heretic-27B for "why is this wrong" debugging. This is the D436 swap pattern we already run.
- **Per-task thinking ladder:** small = off/low, agentic/large = high/xhigh (DSH picker, already wired).
- **No separate build download needed** for the quality fix — the BASE pack is already on disk (sha-verified). The only optional download is an Unsloth GGUF Q4_K_XL base pack *if* we later want the llama.cpp/Unsloth track for A/B; not required.

**Verify the temp flag actually takes effect** (one-line test after author starts the base bat): `curl -s 127.0.0.1:8112/v1/models` then a 20-token completion and check `serve` startup log lists `temperature 0.2` in its sampling items (`serve/server.py` prints `sampling_items(sampling_defaults)`).

## 7. "Better than Qwen4 on basalt?" — catalog + measured community runs (12-16 21:4x)

**Author decisions this turn:** Swift ditched permanently · stay on basalt · wants "beast mode, high quality, not garbage qwen4".

**Basalt v0.7.3 model catalog** (`docs/models/models.json`): Qwen3.8-27B (dense, NVFP4 QUASAR-QAT/NVIDIA + DFlash2 or UBTree drafter) · Qwen3.8-Flash-Next (MoE, NVFP4+Q6_K / QAD / FP4-Local / EXL3) · DeepSeek-V4.1-Flash (MoE, 1M ctx) · Hy4-flash (MoE, 1M) · GLM-5.3-Flash (MoE, 1M) · Gemma-4-26B-A4B/31B/12B · ERNIE-5.5-Flash · Inkling-2-Mini · Qwen3.6-35B-A3B. Pack hosts: HF `jesdga/<Model>-Basalt`.

**Measured runs on an IDENTICAL machine (RTX 5090 32 GB + 64 GB RAM, community run 11-19, same preset):**

| Model (quant) | Decode t/s | Structured/JSON t/s | Prose t/s | Prefill-16k t/s | Draft accept |
|---|---|---|---|---|---|
| **Qwen3.8-27B (NVFP4 QAT, DFlash2)** | **575** | **958** | 226 | **18.7k** | 33–86% |
| Qwen3.8-Flash-Next (IQ3_XXS) | 535 | 682 | 319 | 10.4k | 62–94% |
| Qwen4-35B-A3B (NVFP4, dflash2) — ours | 890 | ~890-class | — | 15.4k | 72–97% |

**Read:** Qwen4-35B-A3B is the fastest raw decoder (890 t/s) but the SHALLOWEST (3B active/token). **Qwen3.8-27B dense is the quality ceiling** (27B active/token) AND is the fastest structured-output model (958 t/s — our core workload = ComfyUI JSON/workflow surgery) while staying 575 t/s decode on a 5090. Flash-Next = the MoE "next" (most community-validated basalt model: 174 runs), 535 t/s.

**Recommendation (labeled):** Qwen3.8-27B dense (NVFP4 QAT) as the beast-mode brain — the depth the author says Qwen4 never reaches, at basalt speed, with the best JSON numbers. Alt: Flash-Next. Zero-download fallback: Qwen4 base + `--temperature 0.2`.

## 8. QWEN4 QUALITY LADDER — "is NVFP4 the best we can run? can't we run Q6/better?" (12-16 21:5x, official basalt docs)

Source: `D:\basalt\basalt-v0.7.3-windows-x64\docs\models\qwen4-35b-a3b.md` + `docs\precision\qwen4-35b-a3b.md` (measured on RTX 5090, KLD vs BF16 — lower = closer to full precision).

| Tier (Qwen4-35B-A3B) | Experts | Dense | KLD mean | Top-1 | Notes |
|---|---|---|---:|---:|---|
| Swift (current default, ditched) | NVFP4 18.1 GB | int8 rows | ~0.08+ | ~93% | 34.4 GB |
| **BASE pack (on disk, 46.2 GB)** | NVFP4 | **Q6_K/BF16** | **0.0711** | 93.7% | code-only KLD **0.0144** / top-1 97.63% (code is the NVFP4 strength); chat 0.097 |
| **MXFP8 (8-bit)** — prebuilt `Qwen4-35B-A3B-MXFP8.basalt` (HF `jesdga/Qwen4-35B-A3B-Basalt`) | MXFP8 | Q8_0 | **0.0390** | 95.37% | "closer to BF16 … and slower"; official |
| **Q8_0 (8-bit)** — convert (Unsloth UD-Q8_K_XL GGUF or BF16) | Q8_0 | Q8_0 | **0.0345** | 95.69% | 48.6 GB; prompt read 18.4K vs 31.2K t/s (40% slower) |
| Unsloth UD-Q8_K_XL on llama.cpp | Q8_0 | BF16 | 0.0330 | 95.78% | off-basalt reference |

- **Fit on 5090 32 GB + 64 GB RAM: YES** — basalt officially runs Qwen4 on 16 GB cards with experts spilled to RAM ("adaptive swaps place the ones a conversation uses"); MXFP8/Q8_0 experts (~30-37 GB) split VRAM+RAM on our 64 GB; n-gram table (10.7-20.3 GB) stays on NVMe via `--ple-io direct` (default).
- **Official 5090 speeds (NVFP4 pack, DFlash2):** conversation 445 t/s · **structured 1,080 t/s (beats Qwen3.8-27B dense's 958)** · prompt 16K = 32.7K t/s · **1M context: all experts in VRAM with `--kv nvfp4`; deep decode @1M = 288 t/s** → Qwen4 = long-context king of the basalt catalog on our HW (27B/Gemma cap at 262K).
- **Project context (author re-confirmed 22:0x):** Gemma-4-31B Q6 = WRITING lane (not a brain candidate) · brain must do long context + coding + coordination · Qwen4 newer-trained, beats 3.8 on graphics/three.js/GUI.
- **Guarantee check (honest):** NO guarantee 3.8-27B beats Qwen4 at coding/coordination — thread coding suite favors Qwen4-base (19-20/20); Qwen4 code KLD 0.0144; structured faster (1,080 vs 958 t/s). 27B = depth lane only (27B active/token); author already has it via llama.cpp (heretic, ~20-40 t/s).
- **Author decision pending (D367):** quant tier for the Qwen4 brain: (a) **MXFP8 8-bit [quality-first, prebuilt, ~40 GB download]** (b) base NVFP4+Q6_K [speed-first, zero download] (c) Q8_0 [max quality, needs convert] — all with `--temperature 0.2` + thinking ladder.
