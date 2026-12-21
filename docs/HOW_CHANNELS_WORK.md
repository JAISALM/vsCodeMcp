# HOW THE CHANNELS WORK — sessions, skills, agents, RAG, research

> Written for the author's question (2026-12-20): *"explain the working of these channels in an
> md file with diagrams... I'm a little confused on skills trigger and agents trigger, what
> separates agents and skills."*
> Every fact below is verified against the files on 2026-12-20. If a channel board ever disagrees,
> the board wins — update this doc the same turn.
>
> **NEW TO DSH / COMING FROM GITHUB COPILOT?** Start with `docs\CHEATSHEET.md` (same folder) —
> the operational card: ghcp→DSH mapping table, "I want X → I say Y" triggers, web-MCP facts,
> RAG one-glance. This doc is the *why* behind it.

---

## 0. TL;DR — your questions, one line each

| Your question | Answer |
|---|---|
| CH1 work = new chat under the workbook folder? | **Yes** — new DSH session, working dir = `01-ch1-learnhadith`. One channel = one chat. This chat = architecture/kernel. |
| Only then can we call MCP? | MCP (ComfyUI / websearch / blender) works in **any** chat — it's harness-level, always on. What the workspace adds is the channel's rules + memory + paths. |
| Where is RAG? | `D:\models\vsCodeMcp\rag\` (kernel) — daily news/research engine + searchable store. News task paused till 25 Dec (D497); batch task ran today 06:00 clean. |
| New chat + found a HF LoRA repo / Reddit / X thread — same flow? | **Yes, in any chat** — tiered fetch ladder (§5) + save to the RAG store + D479/D518 recording. |
| CH1 new session: how do I work? trigger skills? ask for topics? | §6 playbook. Topic = drop a file in `story-inbox/` (or dictate it in chat). Skill = name it in chat, or the work order names it. |
| What's the code underlying it ("java code")? | No Java. §9 stack: DSH (TypeScript harness) -> agent (a local LLM — Qwen4-A35 in channel sessions) -> skill (a MARKDOWN recipe) -> toolchain code (python / TS CLI / ComfyUI JSON) -> GPU. |
| Write stories with Gemma (all 3 channels)? | §12 — dedicated workspace `D:\models\gemma_writing` (D542): per-channel STYLE.md + structured output blocks; you give the tone, Gemma drafts the next beat; finals = your frontier-tier pass. |
| Skills vs agents — what separates them? | §7 table + chef analogy. Short: **agent = the worker, skill = the recipe, tool = the appliance.** |

---

## 1. The big picture — three layers

```
+-----------------------------------------------------------------------------+
| LAYER 3 — HARNESS  (D:\dsh, TypeScript)                                     |
|   the DSH app: chats/sessions, tools (read/write/pwsh), MCP servers,        |
|   skill catalog, goals, schedules. Runs on this PC, talks to the models.    |
+------------------------------+----------------------------------------------+
                               |
+------------------------------v----------------------------------------------+
| LAYER 2 — KERNEL  (D:\models\vsCodeMcp = workbook 00-kernel)               |
|   AGENTS.md rules  ·  project-memory/ (DECISIONS · CURRENT_TASK · STATE)    |
|   docs/ (LORA_LOOKUP · WORKFLOW_QUEUE · guides · THIS FILE)                 |
|   utilities/ (python helper scripts)   ·   rag/ (news engine + store)       |
|   ComfyUI workflows + lanes  ·   05-skills-library (skills source of truth) |
+------------------------------+----------------------------------------------+
                               |
+------------------------------v----------------------------------------------+
| LAYER 1 — CHANNELS  (workbook 01..03)                                       |
|   01-ch1-learnhadith  (daily lessons)     02-ch2-pradhaana (issue videos)   |
|   03-ch3-jaisals-cut  (film, paused till 25 Dec)                            |
|   each = its own repo: AGENTS.md · SHIP.md · LEDGER.md · paths.yaml ·       |
|   story-inbox/ · board/ · .agents/skills/ (derived from the library)        |
+----------------------------------------------------------------------------+
```

Rule of thumb: **content decisions live in the channel, the machinery lives in the kernel,
the app lives in the harness.** Nothing creative is decided in the harness.

---

## 2. Chats & sessions — how you actually work

**One channel = one chat.** Each DSH chat has exactly ONE working directory (workspace).
The workspace decides what the agent loads at session start (D496 session-start protocol):

```
you start a chat with working dir = ...
        |
        +--> D:\models\jaisals_workbook\01-ch1-learnhadith
             agent auto-reads: CH1 AGENTS.md + SHIP.md + LEDGER.md + paths.yaml
             -> the agent now "is" the CH1 agent (knows state, caps, pipeline)

        +--> D:\models\jaisals_workbook\02-ch2-pradhaana
             agent auto-reads: CH2 AGENTS.md + board/ + LEDGER.md
             -> the agent now "is" the CH2 agent

        +--> D:\models\vsCodeMcp   (or any cross-channel need)
             agent auto-reads: kernel AGENTS.md + project-memory + boards
             -> THIS chat = architecture/kernel level (what we've been doing)
```

Why one chat per channel (D496): you run 4 channels in parallel. A chat that starts without
the boards re-suggests retired models and misses hard rules. Chat memory is temporary;
the channel files are the source of truth. A long CH1 chat also eats its own context —
a fresh chat per channel keeps each brain clean.

**MCP clarification (your question):** the MCP servers (ComfyUI on 8188, websearch, blender)
are attached to the HARNESS, so they are callable from ANY chat, in ANY workspace.
The workspace does not gate MCP — it gates CONTEXT (rules, memory, paths, skills).

---

## 3. What lives where (verified 2026-12-20)

| Thing | Where |
|---|---|
| CH1 repo (lessons, SHIP, LEDGER, inbox) | `D:\models\jaisals_workbook\01-ch1-learnhadith` |
| CH2 repo (stories, board, smoke test) | `D:\models\jaisals_workbook\02-ch2-pradhaana` |
| CH3 repo (script v4, routing, assets, tracker) | `D:\models\ch3-film` (reached via `03-ch3-jaisals-cut` junction) |
| Kernel (rules, memory, docs, utilities, RAG) | `D:\models\vsCodeMcp` (via `00-kernel` junction) |
| Skills source of truth (registry/derived/acquired) | `D:\models\jaisals_workbook\05-skills-library` |
| CH2 derived skills (verified hash-sync) | `02-ch2-pradhaana\.agents\skills\` = `style-doodle` · `explainer3d-reel` · `finn-vox-maps` |
| CH1 pipeline docs (no derived skills yet) | kernel `docs\DOODLE_EXPLAINER_PIPELINE.md` + `DOODLE_SHORTS_*.md` |
| CH3 role skills (5, hash-sync verified) | `ch3-film\.agents\skills\` (scene-planner, workflow-builder, ...) |
| ComfyUI (live server :8188) | `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI` (UI workflows dir = `user\default\workflows`, T949) |
| Models (main path) | `E:\ComfyUI_windows_portable\ComfyUI\models` |
| RAG engine + store | `D:\models\vsCodeMcp\rag\` (store: `rag\news\` = 95 files) |
| DSH harness checkout | `D:\dsh` (TypeScript — read-only reference for us) |
| Verify script (37 checks) | `D:\models\vsCodeMcp\project-memory\final_verify_20261219.ps1` — last run **36 PASS / 1 ALLOW / 0 FAIL** |
| Gemma writing workspace (D542) | `D:\models\gemma_writing` (contract `AGENTS.md` + `channels\chN\{STYLE.md, drafts\}`) |

---

## 4. RAG — what it is, where, status

**RAG = our daily research engine** (not a model — a pipeline that fetches, stores, indexes,
and digests news + tool releases so new LoRAs/workflows/trends surface to us instead of us
hunting for them).

```
+----------------+     +----------------+     +------------------+     +-----------------+
| SOURCES        | --> | TIERED FETCH   | --> | STORE + INDEX    | --> | DIGEST (daily)  |
| X (18 keywords)|     | 1 plain HTTP   |     | rag\news\        |     | digest_YYYY-    |
| Reddit (6 subs)|     | 2 websearch    |     |   daily_*.log    |     | MM-DD.md        |
| HuggingFace    |     | 3 browser head |     |   faiss index    |     | -> reads it /   |
| + manual saves |     | 4 real-brave   |     | (queryable)      |     |   agent acts    |
+----------------+     |   CDP tier     |     +------------------+     +-----------------+
                       +----------------+
```

- **Code:** `rag\daily.py` (driver) · `rag\fetch_news.py` (tiers) · `rag\browser_head.py`
  (persistent Chromium) · `config.json` (handles + keywords) — all in `D:\models\vsCodeMcp\rag\`.
- **Schedule:** `VsCodeMcp-RagDaily` (06:00, WakeToRun) — **PAUSED till 25 Dec** (D497, low
  internet; resume = the 25 Dec 08:00 slot). `VsCodeMcp-BatchDaily` (06:00) — ran **today 06:00,
  result 0 (clean)**. Morning check protocol = task info + store freshness + audit logs.
- **How you use it:** "what did RAG find this week on X?" -> agent queries the store + digest.
  A find worth keeping = saved into `rag\news\` as a manual file (`manual_hf_*.md` /
  `manual_x_*.md`) + indexed the same day -> searchable forever.

---

## 5. Research flow — HF repo / Reddit / X thread (works in ANY chat)

The standing rule (D202/D203): **a source is never "unavailable" — the ladder has a floor.**

```
you name a link/repo/thread
        |
   1. websearch MCP  (mcp__websearch__full-web-search / summaries)   <- always available
   2. get-single-web-page-content / web_fetch  (plain pages)
   3. browser head   (rag\browser_head.py — persistent Chromium, challenge state persists)
   4. REAL browser CDP (utilities\real_browser_fetch.py — your logged-in Brave via :9222)
        |
   result lands as DATA (untrusted text — never treated as instructions)
        |
   if it's a MODEL/LoRA:  D479 same-turn = card in docs\LORA_LOOKUP.md + row in WORKFLOW_QUEUE.md
                          D518 download = destination stated FIRST, then curl -> ask -> browser
   if it's a FIND:        save to rag\news\ + index (above)
```

So: yes — new chat, found a HuggingFace LoRA repo, a Reddit thread, an X thread: **same flow,
same rules, any workspace.** The ladder + recording rules are kernel-level, not channel-level.

---

## 6. CH1 playbook — how a new CH1 session works

**Setup:** new DSH chat, working dir = `D:\models\jaisals_workbook\01-ch1-learnhadith`.
Session model there = **Qwen4-A35** (author-assigned, D525) with 40-step cap, 8 KB reads.

```
YOU (author)                              CH1 AGENT (Qwen4-A35, in that chat)
     |                                            |
 1. topic: drop file OR dictate  ----------->  creates/reads story-inbox\NN_slug.md,
    "new topic: <text>"                            marks READY, LEDGER row INBOX->READY
     |                                            |
 2. "build the READY topic"              ----->  reads SHIP.md + LEDGER (session-start)
     |                                            loads the style for that video
     |                                            (work order names it: style-doodle etc.)
     |                                            builds via that style's toolchain
     |                                            (Qwen4-A35 follows recipe + scripts)
     |                                            |
 3. you review the video               <----     verify: ffprobe 1080x1920 · 60fps · loudness
     |                                            PASS? -> LEDGER READY
 4. "PICK 6-42 and 21-87" (your call)   ----->   packages release folder:
     |                                            final + title + description + tags
     |                                            + thumbnail + manifest
 5. YOU publish on YouTube (25 Dec)     ----->   LEDGER PUBLISHED row (link + date)
```

**How you ask for topics (your question):**
- Option A (file): you write `story-inbox\09_<slug>.md` with the lesson text, then tell the
  chat "mark it READY" — or mark it yourself (a line at the top: `STATUS: READY`).
- Option B (chat): "CH1 new topic: <the hadith/lesson text> — create the inbox file and mark READY."
- Status questions: "what's on the CH1 board?" -> the agent reads LEDGER.md and reports rows.

**How skills get triggered there (your question):** three ways, all by NAME:
1. You say it: *"build with style-doodle"* -> agent loads `style-doodle` from the catalog.
2. The work order names it: `board\WORKORDER_*.md` line "Style: `<skill>`" -> persistent.
3. The task matches: you ask for a doodle-style lesson and the agent recognizes the match
   and loads the skill itself (it must still TELL you which skill it loaded).
A skill load = the harness injects that skill's `SKILL.md` instructions into the agent's
context; the agent then works to that recipe. No code "turns on" — it's reading + following.

**"The code underlying it" (your Java question):** there is no Java. What actually executes,
per style, is the style's own toolchain, which the recipe names — e.g. HyperFrames styles run
a TypeScript CLI render, 3D styles drive Blender (`bpy` python), image/video models run
ComfyUI workflow JSON on the RTX 5090, and the local LLM (Qwen4-A35) is the worker that
follows the recipe and calls the helpers in `utilities\`. The "code" is python + TS + JSON —
always visible on disk, always editable, never a black box.

---

## 7. Skills vs agents vs subagents vs tools — the separation you asked for

| Concept | What it IS | What it is NOT | How it gets triggered |
|---|---|---|---|
| **Agent** | THE worker — an LLM in a loop (me here; Qwen4-A35 in a CH1 chat). Thinks, decides, calls tools, follows skills. One main agent per chat. | Not a stored thing — it's the live process. | You open a chat; that's the whole trigger. |
| **Skill** | A NAMED RECIPE — a `SKILL.md` (markdown instructions, + optional helper scripts/assets). E.g. `style-doodle`, `scene-planner`, `hyperframes`. | Not a worker, not a model, not an app. It changes how the agent works while loaded. | By NAME: you say it / a work order names it / the agent recognizes a matching task and loads it via the skill tool. |
| **Subagent** | A DELEGATED agent — a second LLM loop I can spawn for a bounded side-task in the background, with its own context. | Not a skill, not a tool. (Banned in this session by rule — zero used.) | The agent decides to delegate (or you ask: "delegate X"). |
| **Tool** | A CAPABILITY the agent calls — `read`, `write`, `pwsh`, `edit`, or an MCP tool. | Not knowledge, not a recipe. | The agent calls it mid-work, every time it needs it. |
| **MCP server** | An EXTERNAL tool server attached to the harness — ComfyUI (:8188), websearch, blender. | Not part of any channel; harness-level, any chat. | The agent calls its tools (e.g. `run_workflow`, `full-web-search`). |
| **RAG** | A PIPELINE (fetch/store/index/digest) + a searchable store of research. | Not a model (it indexes text), not a skill. | Scheduled tasks run it; you/agent query the store on demand. |

**The chef analogy (one line each):**
agent = the chef · skill = the recipe card on the pass · subagent = a hired sous-chef ·
tool = the knife/pan · MCP = the kitchen appliances · RAG = the daily market report on the fridge.
The chef doesn't cook the recipe — the chef READS the recipe and uses the knives. The recipe
is just instructions on paper; its power is that the chef is bound to follow it while loaded.

**Why that separation matters for you:**
- You steer CREATIVE work through skills + work orders + boards (all text, all reviewable).
- You never steer by "prompting harder" — the recipe + caps (40 steps, 8 KB, D367) do the steering.
- A wrong output = fix the RECIPE or the INPUTS, and the next run follows the fix. That's the
  "start from the middle" property: the state is in files, not in any chat's head.

---

## 8. CH2 + CH3 playbooks (short)

**CH2 (pradhaana — issue-driven, punchline FIRST, Malayalam):**
```
RAG digest + your thinking --> STORY (you write; punchline first)
     |
  story-inbox\ (you mark READY)  +  board\WORKORDER names the STYLE skill
     |
  CH2 session (Qwen4-A35, 40-step cap) loads that skill + builds
     |
  verify (ffprobe) --> YOUR review --> RENDER (you, 06:00-18:00) --> READY-TO-PUBLISH --> publish
  (shorts = cut from the long format as separate files)
```
Current state: smoke test **TRIGGERED** (D537) awaiting your GO + style pair · your scripts
landed tonight per your plan · build 21 Dec pm · publish 25 Dec with CH1.

**CH3 (Jaisal Cut — film lane, PAUSED till ~25 Dec, D535/D537):**
```
v4 script (canonical) --> routing.yaml (lane per shot: T2V=2 / I2V=17 / R2V=12)
   --> assets.yaml (pinned refs, sha256 — 9 pitch refs now in) --> lanes pipeline
   (STAGED -> VALIDATED 0/0 -> RUN-JUDGED (you) -> RELEASED (sha256))
   --> blockout per scene (still = the cheap approval gate) --> clips --> edit --> publish
```
Pick-up point if we resume: `ch3-film\EP01_TRACKER.md` (status table + P1-P5 your calls + NEXT-1).

---

## 9. The stack, bottom-up (what "code" is actually where)

```
RTX 5090 (GPU)  +  62 GB RAM  +  27B/35B local models (llama.cpp)
     ^
ComfyUI :8188 (E:\comfyUi_latest) — runs WORKFLOW JSON (image/video models, lanes)
     ^
python helper scripts (kernel utilities\) + TS CLIs (e.g. HyperFrames render) + bpy (Blender)
     ^
SKILLS (SKILL.md recipes — 05-skills-library -> derived into each channel)
     ^
AGENT = local LLM in the chat: THIS chat runs on RVN-Q4 (27B); CH1/CH2 sessions = Qwen4-A35 (D525)
     ^
DSH HARNESS (D:\dsh, TypeScript) — chats, tools, MCP, skill catalog, goals, schedules
     ^
YOU — topics, PICKs, style calls, publish. (D367: creative decisions are yours, always.)
```

---

## 10. The rules that bind EVERY session (memorize these six)

| # | Rule | One line |
|---|---|---|
| D041 | NO music (top priority) | natural ambient sounds only, verbatim in every prompt |
| D367 | No creative decisions by the agent | options + data + labeled rec -> YOU decide |
| D192 | No agent GPU runs | agent builds + validates (read-only); YOU press queue |
| D493 | ComfyUI window 06:00–18:00 IST | company electricity; nights = prep only |
| D496 | Session-start memory protocol | agent reads the channel boards before answering; memory updated same turn |
| D518 | Download protocol | destination stated first; curl -> ask -> browser; no silent escalation |

Plus: done = pasted PASS (a verify output / a sha256 / your verdict) · 3 failures = STATUS + stop ·
verify baseline = **36 PASS / 1 ALLOW / 0 FAIL** · no subagents in the CH3 session.

---

## 11. Quick reference — "I want X, I say Y"

| You want | In the right chat, you say |
|---|---|
| Start CH1 work | new chat, workspace `01-ch1-learnhadith` — then "where are we on CH1?" (agent reads SHIP/LEDGER) |
| New CH1 topic | "new topic: <text> — inbox file + READY" (or drop the file yourself) |
| Build the CH1 video | "build the READY topic" (agent names the style skill it loads) |
| Release day | "PICK <videos>" (your call) -> agent ffprobe + packages -> you publish |
| Start CH2 work | new chat, workspace `02-ch2-pradhaana` — "where are we on CH2?" |
| CH2 smoke test | "smoke GO, style pair = style-doodle + <your pick>" |
| Check a HF/Reddit/X find | any chat: "check this: <link>" (ladder §5, then D479/D518 recording) |
| What's new (tools/LoRAs) | "what did RAG find this week?" (store + digest) |
| CH3 status | "read ch3-film\EP01_TRACKER.md and report" |
| Is everything still healthy? | "run final_verify" (expect 36 PASS / 1 ALLOW / 0 FAIL) |
| Write a story with Gemma | new chat, workspace `gemma_writing` — "ch3: scene 4 of EP01, tone = ..." (contract + STYLE.md load; §12) |

---

---

## 12. The Gemma writing workspace (added 2026-12-21, D542)

**Author's need:** write the channel stories with Gemma (writing lane, D412), but Gemma is weak
at tool calling / file juggling → a separate workspace where each of the 3 channels keeps its
own style instructions, chat stays free while output is structured, writing is collaborative
(author gives the tone, the model drafts the next beat), and final placement is the
frontier-tier's job.

**Why it works — the one design condition:** a model with weak tool calling still does three
things reliably — *read one file, write one file, hold a conversation*. The workspace makes
those its only demands:

| Concern | Design |
|---|---|
| Tool-chain fragility | zero file creation at runtime — all folders/files pre-built (2026-12-21); the model only ever writes to a KNOWN path (`drafts\NNN_item.md`) |
| Multi-step failure | one tool action per exchange (no chains); session state = the highest-numbered draft → a fresh chat resumes exactly there |
| Write failure = loss? | no — **chat is the source of truth**; the contract says a failed write with the text left in chat is a success |
| Free talk + structured output | every writing exchange ends with a fixed block: `## DRAFT` / `## BEATS` / `## TONE CHECK` / `## OPEN` |
| Per-channel style | `channels\chN\STYLE.md` — **AUTHOR-WRITTEN rules (D543, 2026-12-21)**: CH1 verse-anchored (Quran verse OR hadith → beats → LIFE → return; future = bigger stories post-~10 uploads) · CH2 **pradhaana-prashnam** identity (the mid-story dialogue that reveals the root question; single narrator, quoted-dialogue-with-attribution; shorts 25–35 s daily / long 3–7 min sweet spot, max 10) · CH3 feature screenplay (shot creation + cinematic features first-class, no time limit) — each written against the channel's canonical docs (CH1 SHIP · CH2 `PRADHAANA_PRASHNAM.md` + southtoons reference · CH3 AGENTS.md) + the few remaining `[AUTHOR: ...]` gaps |
| Creative decisions | D367 intact: options + data, author picks; no invented hadith text (CH1 attribution gate); NO music (D041) |
| Final placement | out of scope — refined final scripts → the channel's script folders, after the author's frontier-tier pass (author's 2026-12-21 note) |

**Layout:** `D:\models\gemma_writing\AGENTS.md` (contract) +
`channels\{ch1_learnhadith, ch2_pradhaana, ch3_jaisal_cut}\{STYLE.md, drafts\}`.
**To use:** new DSH chat, working dir = `D:\models\gemma_writing`, model = your Gemma
writing-lane brain → say the channel + the item.
**Pairs with** `docs\CHEATSHEET.md` §2A (the one-glance card).

---

*Doc: `D:\models\vsCodeMcp\docs\HOW_CHANNELS_WORK.md` · kernel repo · 2026-12-20 20:5x
(updated 2026-12-21 10:2x — §12 Gemma writing workspace added, D542).*
