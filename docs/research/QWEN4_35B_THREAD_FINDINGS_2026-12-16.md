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
