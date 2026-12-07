# DEEPDIVE STANDARD REPORT (Phase 1 template — T926/T927, 2026-12-07)

Every deep-dive produces ONE file: `rag\deepdive\YYYY-MM-DD_<slug>.md` in this exact
shape. The sections are the CONTRACT between the agent and the author — no section
may be skipped; an empty section is written as "n/a — <why>".

```markdown
# DEEPDIVE — <slug> (<YYYY-MM-DD HH:MM IST>)

Source item: <# from digest> · <title>
Origin: <https://…> (store file: rag\news\<path>)
Precheck: session_doctor → ALL GREEN   (or: RED lines + fix applied, degraded tiers named per D202)
Tier used per source:
  <origin>            → <tier: plain HTTP / engine / stealth head :9223 / real Brave CDP :9222>
  <linked resource>   → <tier>
Fetch budget: <n>/10 fetches, depth <d>/2   (D202: wall encountered at <tier> → logged, next tier named)

## (i) WHAT IT MEANT
3–5 lines. What this post/release/tool actually is. No fluff, no marketing echo.

## (ii) WHAT'S IN IT
| Artifact | Type (workflow/model/paper/page/asset) | Exact URL | Size (if known) | Format |
|---|---|---|---|---|
| … | | | | |

Comments signal: <1–3 lines — what the comment section added: file links, gotchas,
usage notes, author replies. If the comments added nothing: say so.>

## (iii) USEFULNESS (our lanes — facts, not recommendations)
- Movie (H3 / Jaisal pipeline): <concrete use or n/a>
- 4 channels (① hadith ② pradhana ③ football ④ Jaisal Cut): <concrete use or n/a>
- Ad-making / other: <concrete use or n/a>

## (iv) DOWNLOAD PLAN (per artifact — the AUTHOR picks the method, D192/D367)
| Artifact | Suggested method | Exact command | Status check |
|---|---|---|---|
| <small, one-click> | browser | <url> | — |
| <large> | curl resume | `curl -L -C - -o <dest>\<file> <url>` | `Get-Item <dest>\<file> | Select-Object Length` vs `curl -sI <url> | findstr /i content-length` |

After download (author or agent-on-GO): `Get-FileHash <file> -Algorithm SHA256` →
record hash + final size here, then one memory line in CURRENT_TASK.md + commit (D131).

## VERDICT + NEXT (author)
GO / NO-GO per artifact: …
```

---

## APPENDIX A — PRECHECK + TIER CHEAT-SHEET (step 0, never re-derive)

**Run first, always:** `& "C:\Program Files\Python310\python.exe" D:\models\vsCodeMcp\utilities\session_doctor.py`
→ GREEN/RED table + per-RED FIX recipe. Cheap by design (no browser-head probes — D202 pacing).

**Fetch ladder per source (D202 standing order — highest that works, lowest that's needed):**
1. Plain HTTP API (requests, unauth or session cookie).
2. Engine — `websearch` MCP (playwright, randomized headers; the "VS Code" class).
3. Stealth head — `rag\browser_head.py` / `stealth_post_fetch.py` (own anonymous profile, :9223).
4. Real browser CDP — `utilities\real_browser_fetch.py` via the author's Brave on :9222
   (login-walled surfaces; D278/D279).

**Session recipes (2 minutes each, never silent — D256 lesson):**
- **X** (auth_token + ct0): Brave on an x.com page → F12 → Application → Cookies → `https://x.com`
  → copy `auth_token` (≈40 chars) + `ct0` (≈160 chars) → `setx X_AUTH_TOKEN …` / `setx X_CT0 …`
  (user-level env; sessions last ~30 days; both `x_browser_fetch.py` and the registry fallback read them).
- **Reddit**: cookie valid to 2027-04-04 (JWT exp verified 11-17) — no action until expiry.
  IP-wall handling = ladder above (do NOT probe `.json` in a loop while walled).
- **Civitai**: browser head (tier 3) — model page SSR carries the author link; no auth needed.
- **Brave CDP :9222 down**: close ALL Brave windows once → relaunch the "Work - Brave" shortcut
  (carries `--remote-debugging-port=9222`) — or the Startup `BraveCDP.bat` at next logon.
- **Brain routes**: `D:\models\qwen\swap_to_{heretic,qwen}.bat` (author action — kills the live server).

**Traverse budget (anti-rabbit-hole, T927):** depth ≤ 2 · ≤ 10 fetches · first whole-IP wall =
stop that branch + log it + name the next tier (D202) · every followed link recorded in (ii).

## APPENDIX B — NUMBERED SELECTION FORMAT (author picks, T927)

The digest's DEEP-DIVE tail lists qualifying items as a NUMBERED list:

```
DEEP-DIVE CANDIDATES (today's digest, 2026-12-08) — reply with the numbers to deep-dive (or "none")
  1*  <title> — <one-line why> — <source link>        (new today · H3/workflow keyword · external link)
  2   <title> — <one-line why> — <source link>
  3*  <title> — <one-line why> — <source link>
…
(* = machine-recommended: scored on H3/ComfyUI/workflow/LoRA/model/continuity keywords +
   carries a link + not already deep-dived. The author may pick any numbers, starred or not.)
```

State: `rag\state\deepdive_done.json` = {id: date} — never re-offer a deep-dived item.
