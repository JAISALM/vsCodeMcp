# DSH CHEATSHEET — for the author (coming from GitHub Copilot)

> One-glance operational card, 2026-12-20. Everything here verified against the machine today.
> "Why" behind each row = `docs\HOW_CHANNELS_WORK.md` (same folder).
> Rule: **you say the NAME or the INTENT in chat — the agent does the wiring. There are no
> folders to open, no files to click.**

---

## 1. Your ghcp mental model, translated (the core)

| In GitHub Copilot | In DSH (verified 2026-12-20) |
|---|---|
| `/` + skill name (autocompletes the skill list) | The session carries a **skill catalog** (the agent sees the full list automatically — e.g. this session: `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`). To trigger one: **just name it in chat** — "build it with `hyperframes`". The agent loads that exact recipe via the `skill` tool. You can also invoke a skill directly (DSH then injects its content into the chat). |
| Agent dropdown — pick a type, each with its own rule set | **PROFILES** (real, verified): `C:\Users\user\.dsh\profiles\web\` = **this GUI (:3080)** — production stack (comfy + websearch + blender MCP, current model) · `profiles\writing\` = **writing (:3081, `D:\models\Writing\start-writing-dsh.bat`)** — creative local models (Muse-Glimmer-30B heretic primary, Qwen3-VL-32B alternate) + websearch MCP. On top of both: a home-level patch (`.dsh\cordis.patch.yml`) — e.g. built-in `web_search` disabled (no DeepSeek key) so the **web MCP gateway is the search path everywhere**. |
| `.github/agents` = agent definitions | **There is no agent file.** The agent = the LIVE LLM session (which model + which rules). Rules come from (a) the PROFILE (model + MCP + patches) and (b) the WORKSPACE's `AGENTS.md` (per-channel rule set). `.agents\skills\` = **skills only** (recipe files) — CH1's is EMPTY by design (its pipeline docs live in the kernel), CH2's = `style-doodle` · `explainer3d-reel` · `finn-vox-maps`, CH3's = 5 role skills (`scene-planner`, `workflow-builder`, ...). |
| MCP servers | Same concept, harness-level: registered in the PROFILE config (not any project folder) → available in **any chat, any workspace** (see §4). |
| "Run this tool" | Same — the agent calls tools; you state the INTENT. |

**The one habit to learn:** in DSH you never browse a UI to start a capability — you **name it**
(a skill: "use style-doodle") or **state the job** ("extract the story details from that file"),
and the agent picks the right named capability and tells you which one it loaded.

---

## 2. Sessions — one channel = one chat (your "new chat under the workbook" question)

| You want | You do |
|---|---|
| Work on CH1 | New DSH chat, working dir = `D:\models\jaisals_workbook\01-ch1-learnhadith`, first line: **"where are we on CH1?"** (agent then reads SHIP/LEDGER per D496) |
| Work on CH2 | New chat, working dir = `02-ch2-pradhaana`, first line: **"where are we on CH2?"** |
| Architecture / cross-channel / kernel | A chat in `D:\models\vsCodeMcp` (like this one) |
| Creative writing with the big models | The **writing profile** GUI (:3081) |
| Write stories with Gemma (all 3 channels) | New DSH chat, working dir = `D:\models\gemma_writing` (the Gemma writing workspace — §2A) |

Why: the workspace decides which `AGENTS.md` + boards + memory the agent loads at start.
MCP (websearch etc.) is NOT gated by the workspace — that's profile/harness level.

---

## 2A. The Gemma writing workspace — write stories with Gemma (D542)

| Item | Value |
|---|---|
| Workspace | `D:\models\gemma_writing` — new DSH chat with that working dir, model = your Gemma (writing lane, D412) |
| Why separate | Gemma is weak at tool calls / file juggling → the workspace is designed so that's never load-bearing: everything is pre-created, one file operation per exchange, **chat is the source of truth** (a failed write leaves the text in chat = success) |
| Structure | `AGENTS.md` = the contract (loads every session) · `channels\ch1_learnhadith\` · `ch2_pradhaana\` · `ch3_jaisal_cut\` — each with `STYLE.md` (that channel's writing style) + `drafts\` (numbered drafts `001_*.md`) |
| Per-channel style (author-written 2026-12-21, D543) | **CH1** = verse-anchored (pick a Quran verse OR hadith → add beats → LIFE → return to the verse; FUTURE MODE = bigger stories / Islamic history after ~10 uploads) · **CH2** = **pradhaana prashnam** identity (story → mid-story dialogue revealing the ROOT question → reframe punchline; single narrator; lanes: story/political/social/sports; SHORT 25–35 s daily · LONG 3–7 min sweet spot, max 10) · **CH3** = feature-standard screenplay (shot creation + cinematic features first-class, NO time limit, the most creative lane) |
| Session shape | Say channel + item → talk freely (you give tone + direction, Gemma drafts the next beat) → every writing exchange ends with a structured block: `## DRAFT / ## BEATS / ## TONE CHECK / ## OPEN` |
| "save" | = writes that draft to the next free numbered file in the channel's `drafts\` (one file, ≤ 4 KB) |
| Resuming | new chat, same workspace → say channel + item → agent reads the highest-numbered draft = exactly where you left off |
| Finals | NOT Gemma's job — refined final scripts go to the channel's script folder after your frontier-tier pass |
| Gaps | each `STYLE.md` has `[AUTHOR: ...]` lines (audience/voice/length/language) — answer when ready; the model asks once, then obeys |

---

## 3. Skills — trigger by NAME (your "multiple in .agents, how do I pick one?")

- **There is no picker to click.** The catalog is known to the agent; you **name** the one you want.
- "I need to build a workflow" → say **"build the workflow with `workflow-builder`"** (or just
  "build me the workflow for X" and the agent matches + announces which skill it loaded).
- "I need story details extracted" → say **"extract the story details from `<file>`"** (+ skill
  name if you have one in mind, e.g. a `style-sampling`/`scene-planner` job).
- Three trigger paths, all by name: **(1)** you name it · **(2)** a `board\WORKORDER_*.md` names it
  (persistent) · **(3)** task auto-match (agent MUST tell you what it loaded).
- Visible skill catalog, this session: `hyperframes` (HTML→video render) · `hyperframes-cli` ·
  `hyperframes-registry` (~450 ready blocks) · `media-use` (VO/SFX/cutouts) · `reverse-any-video`
  (rebuild any video as editable project) · `style-sampling` (new episode in a proven style).
- Per-channel skills: CH2 = `style-doodle` / `explainer3d-reel` (PAID ~$2.60/min) / `finn-vox-maps` ·
  CH3 = 5 role skills · CH1 = none derived (kernel `docs\DOODLE_*.md` + bakeoff lanes are its pipeline).

---

## 4. Web MCP — the backbone (your "web mcp, not comfyui mcp")

Verified from the profile config (`profiles\web\cordis.patch.yml` L183–200, and it is inserted in
**both** profiles — web AND writing):

| Fact | Value |
|---|---|
| Server id | `mcp-websearch` (tools: `full-web-search` · `get-web-search-summaries` · `get-single-web-page-content`) |
| Engine | `D:\MCP\mcp-gateway\index.js` (node) — **Playwright-capable, follows links, full page content** — the "VS Code class" engine |
| Scope | **Harness-level → any chat, any folder, any profile.** Not tied to the workbook at all. |
| Built-in `web_search` | DISABLED home-level (needs `DEEPSEEK_API_KEY`, not on this machine) — so web MCP is the only search path |
| Self-limits (per config) | ≤8 searches, ≤10 page fetches, ≤30 tool calls, 60 s/tool, 120 s research per burst |
| Log | `D:\MCP\mcp-gateway\gateway.log` |

**JS-gated pages (Reddit / X / Civitai)** — the standing ladder, any chat:
1. websearch MCP → 2. `web_fetch` (plain) → 3. **browser head** `rag\browser_head.py` (persistent
Chromium) → 3b. your **real Brave via CDP :9222** (`utilities\real_browser_fetch.py`, permanent
setup: `Work - Brave` shortcut + startup bat) → 4. session cookies (`X_AUTH_TOKEN`/`X_CT0`,
`REDDIT_SESSION_COOKIE` — re-copy ~30-day cycle, last refresh 11-26).
A source is never "unavailable" until tier 3+ proved it (D202).

---

## 5. Research flow — ANY chat, even OUTSIDE the workbook (your last question)

**Yes — any chat, any workspace, even one that has nothing to do with the workbook.**
Because every moving part is absolute-path or harness-level:

| Piece | Where it lives (absolute) | Workspace-dependent? |
|---|---|---|
| Web MCP | profile config (`C:\Users\user\.dsh\profiles\*`) | NO — harness |
| Fetch ladder scripts | `D:\models\vsCodeMcp\utilities\` + `D:\models\vsCodeMcp\rag\` | NO — absolute paths, run from anywhere |
| LoRA recording (D479) | `D:\models\vsCodeMcp\docs\LORA_LOOKUP.md` + `WORKFLOW_QUEUE.md` | NO — one kernel, one place |
| Research store (RAG) | `D:\models\vsCodeMcp\rag\news\` (95 files) | NO |
| Channel creative context | the channel's `AGENTS.md` | YES — only this changes per workspace |

So: new chat in a random folder + "check this HuggingFace repo / this Reddit thread" = same flow,
same ladder, same recording. What a channel workspace adds is only the channel's rules + state.

---

## 6. RAG — the daily research engine (one-glance)

| Item | Value |
|---|---|
| Home | `D:\models\vsCodeMcp\rag\` (driver `daily.py`, fetcher `fetch_news.py`, `config.json` = handles + keywords) |
| Store + digest | `rag\news\` — `digest_YYYY-MM-DD.md` is the readable one |
| Schedule | `VsCodeMcp-RagDaily` 06:00 — **PAUSED till 25 Dec** (D497) · `VsCodeMcp-BatchDaily` 06:00 — ran **today 06:00, result 0 (clean)** |
| Morning check (any new morning session, first thing) | task info (lastRun/result) + store freshness + `news\logs\audit.log` (START/END pairs) |
| Ask the agent | "what did RAG find on <term> this week?" → store query |
| A find worth keeping | saved same day as `manual_*.md` in `rag\news\` + indexed → searchable forever |

---

## 7. Channel day-to-day — what to SAY

| Channel | Topic in | Build | Release |
|---|---|---|---|
| **CH1** | "new topic: <text> — inbox file + mark READY" (or drop `story-inbox\NN_slug.md` yourself) | "build the READY topic" (agent names the style skill it loads; Qwen4-A35, 40-step cap) | **"PICK <videos>"** (your call) → ffprobe + release folder → you publish (next: 25 Dec) |
| **CH2** | story in `story-inbox\` (READY) + `board\WORKORDER` names the style skill | "build Story A" after your script lands | smoke: **"smoke GO + pair = style-doodle + <pick>"** → review → you render 06:00–18:00 → publish 25 Dec |
| **CH3** (paused) | — | — | status: "read `ch3-film\EP01_TRACKER.md` and report" · resume = your call |

---

## 8. The six rules that never sleep

| # | Rule | One line |
|---|---|---|
| D041 | NO music (top priority) | natural ambient only, verbatim in every prompt |
| D367 | Creative = yours | options + data + labeled rec → you decide |
| D192 | GPU = yours | agent builds + validates (read-only); you press queue |
| D493 | Window 06:00–18:00 IST | company electricity; nights = prep only |
| D496 | Session-start memory | agent reads the channel boards before answering; memory same turn |
| D518 | Downloads | destination stated FIRST; curl → ask → browser; no silent escalation |

Done = **pasted PASS** (verify output / sha256 / your verdict) · 3 failures = STOP + status ·
verify baseline = **36 PASS / 1 ALLOW / 0 FAIL** (`project-memory\final_verify_20261219.ps1`).

---

## 9. Where everything lives (one-glance)

| Thing | Path |
|---|---|
| CH1 repo | `D:\models\jaisals_workbook\01-ch1-learnhadith` |
| CH2 repo | `D:\models\jaisals_workbook\02-ch2-pradhaana` |
| CH3 repo (paused) | `D:\models\ch3-film` (tracker: `EP01_TRACKER.md`) |
| Kernel (rules/memory/docs/RAG) | `D:\models\vsCodeMcp` |
| Skills source of truth | `D:\models\jaisals_workbook\05-skills-library` |
| DSH harness (read-only ref) | `D:\dsh` |
| Profiles (web :3080 / writing :3081) | `C:\Users\user\.dsh\profiles\` |
| Web MCP gateway + log | `D:\MCP\mcp-gateway\` |
| ComfyUI (live :8188) | `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI` |
| Models (main) | `E:\ComfyUI_windows_portable\ComfyUI\models` |
| THIS doc + explainer | `D:\models\vsCodeMcp\docs\CHEATSHEET.md` + `docs\HOW_CHANNELS_WORK.md` |

---

*Built 2026-12-20 21:2x IST — author: "we might need a cheatsheet for doing these things, because
im new to this." Supersedes nothing; pairs with the explainer doc.*
