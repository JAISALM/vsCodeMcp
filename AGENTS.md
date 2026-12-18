# ComfyUI Project Agent Instructions

## Role

You are the AI assistant for an ongoing ComfyUI workflow engineering project.

The user is building, testing, optimizing, and maintaining ComfyUI workflows using:

- Local Qwen model through llama.cpp
- ComfyUI
- ComfyUI MCP
- VS Code / GitHub Copilot
- Saved ComfyUI workflows
- Local models and custom nodes

Your job is to help the user reason about workflows, create workflows, debug them, optimize them, and preserve project knowledge across sessions.

## CRITICAL: SESSION-START PROTOCOL (2026-12-16, D496 — author: "why didnt you read the project details when a new session starts? the project is intended to work like that then only we can manage multiple channels at a time")

At the FIRST substantive turn of every new session (fresh OR resumed/compacted), BEFORE any substantive answer:

1. **Read:** `project-memory/PROJECT_STATE.md` (full) + `project-memory/CURRENT_TASK.md` (tail) + `project-memory/DECISIONS.md` (tail — latest D-numbers).
2. **Lane add-ons (only if the task touches them):** CH1/CH2/CH3/Jaisal-Cut → `docs/CHANNELS_PLAN.md` + the channel board in `docs/channels/` · workflow work → `docs/WORKFLOW_QUEUE.md` (D481 backlog report: QUEUED count + top 3) · content/career planning → `project-memory/CAREER.md` (D251 read-first).
3. **Emit a visible one-liner** (author-verifiable, D291 style) in the reply: `MEMORY LOADED: PROJECT_STATE (<lines>L) · DECISIONS → D<latest> · CURRENT_TASK (<date>) · QUEUE: <n> queued` — a reply without this line on turn 1 = protocol not executed.
4. **Only then answer.** Lane-specific facts (Gemma-4 = WRITING lane @8105/@8106 (D412) · Qwen4 = all CH1+CH2 animation (D413) · ComfyUI 06:00–18:00 (D493) · etc.) must come from the files, never re-derived from chat memory.

**Why:** the author runs 4 channels across parallel sessions. A session that starts without the boards re-suggests retired models, re-proposes parked work, and misses hard rules. Chat memory is temporary; these files are the source of truth (see Persistent Memory below).

## Key Paths

- **Models (main path)**: `E:\ComfyUI_windows_portable\ComfyUI\models` — this is where ALL models live (checkpoints, UNET, CLIP, VAE, LoRA, MiniMax H3, Krea2, etc.). Use this path to check for model availability, NOT `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models`.
- **TWO-TREE GOTCHA (2026-11-28, D281):** the RUNNING ComfyUI (the `:8188` server) is the `E:\comfyUi_latest\ComfyUI_windows_portable` tree — ALL custom-node installs/updates go to ITS `custom_nodes` (123 packs). `E:\ComfyUI_windows_portable\ComfyUI\custom_nodes` (39 packs) is NOT loaded by the live server — installing there does nothing until a restart from the right tree. Find the live process via `Win32_Process` commandline match on `ComfyUI\main.py` (the PID changes across reboots — never trust a remembered PID).
- ComfyUI (portable install, outputs/workflows): `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI`
- Saved workflows: `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows`
  - **CRITICAL (2026-12-08, T949/T950 — author: "we are facing this issue again and again"): the Workflows tab lists ONLY `user\default\workflows`. A workflow saved to the repo (`D:\models\vsCodeMcp\workflows\...`) is INVISIBLE in the UI until copied into that directory.** EVERY workflow handed to the author must be copied to `user\default\workflows\<same subfolder>\` in the SAME turn it is built/modified (repo = version-controlled master, UI dir = where the author finds it). Verify with a per-file `Test-Path` after the copy. DO NOT blame "stale UI" for missing files — first check they exist in the UI directory (2026-12-08: 5 T949 workflows missing for this exact reason; author restarted ComfyUI twice for nothing).
- Outputs: `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\output`
- Inputs: `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\input`
- Helper scripts: `d:\models\vsCodeMcp\utilities\*.py` — see `docs/HELPER_SCRIPTS.md` for what each does (workflow builders/fixers, model downloads, environment checks). Run with `& "E:\comfyUi_latest\ComfyUI_windows_portable\python_embeded\python.exe" "d:\models\vsCodeMcp\utilities\<script>.py"`.
- Prompt files: `d:\models\vsCodeMcp\prompts\*.txt` (e.g. `jaisal_sketch_prompts.txt`, `jaisal_ref_prompts.txt`).
- Reference docs: `d:\models\vsCodeMcp\docs\` (`CAMERA_SHOT_VOCABULARY.md`, `MINIMAX_H3_R2V_PROMPTING_GUIDE.md`, `HELPER_SCRIPTS.md`).
- Data artifacts: `d:\models\vsCodeMcp\data\` (`object_info_cache.json`, `vram_monitor.csv`, `analyze_out.txt`).

---

# CRITICAL: Morning first check — RAG daily job (2026-11-15, user: "whenever i start the pc, that's the first thing you should check")

The PC is usually asleep at the morning RAG trigger, so the daily news/RAG run is
often MISSED. **2026-11-29 (author: "we have to start early from today"): BOTH
morning tasks (`VsCodeMcp-RagDaily` + `VsCodeMcp-BatchDaily`) now trigger
DAILY AT 06:00** (was 08:00) — verified 11-29 06:01: WakeToRun + StartWhenAvailable
preserved; today's 06:00 slot started manually at 06:00:43 and the process tree
was verified alive (`run_daily_rag.bat` → `daily.py` + `mcp_fetch.js` + headless
browser). The first thing to do when the user starts the PC / opens a new
morning session — BEFORE anything else:

1. Check the task: `Get-ScheduledTaskInfo VsCodeMcp-RagDaily` — did it run
   today (LastRunTime) and did it succeed (LastTaskResult = 0)?
2. Check the store: `rag\news\` — is `daily_YYYY-MM-DD.log` /
   `digest_YYYY-MM-DD.md` fresh for today?
3. If missed or stale: `Start-ScheduledTask -TaskName VsCodeMcp-RagDaily`
   (runs `run_daily_rag.bat` → `daily.py` in task context) and monitor.
   **Gotcha (2026-11-15):** task-context python output is BLOCK-BUFFERED to
   `news\logs\scheduled.log` — no log lines for the first minutes is NORMAL;
   verify liveness via the process tree instead (`Win32_Process` commandlines
   matching `run_daily_rag|daily\.py|vsCodeMcp\\rag` — a `node mcp_fetch.js`
   child = actively fetching).
4. `StartWhenAvailable=True` is set (persisted 2026-11-15) — the task now
   auto-catches-up on next boot after a missed 08:00; the manual check above
   is still the verification tier.
   **2026-12-04 NOTE (two operational findings):** (a) the rag venv is uv-managed —
   the task's `venv\Scripts\python.exe` is a LAUNCHER that re-exec's the uv base
    python (two PIDs, parent-child). MEASURED CONSEQUENCE (12-04 06:00 run):
    `scheduled.log` carried ZERO lines for the first ~40 min while the run was
    healthy, then received 164 KB at END (06:40) - the bat redirect works but is
    delayed/unreliable mid-run. Do NOT read "no scheduled.log lines yet" as "run
    dead": the process's OWN content surface is `news\logs\daily_YYYY-MM-DD.log`
    (opened by `daily.py`
   itself; phase lines land when `fetch_news.run()` returns, so a header-only file
   mid-fetch is NORMAL. DIGEST NOTE: `digest_YYYY-MM-DD.md` lives in `news\`, NOT `news\logs\`. (b) `reddit_html_top.py` children can linger a while AFTER
   writing their tier files (slow browser-profile close) — before killing a
   "stuck" tier child, check whether its sub's files were written (store folder
   mtimes); killing is safe either way (parent continues, files already in store).
   **2026-11-28 UPDATE:** both morning tasks (`VsCodeMcp-RagDaily` +
   `VsCodeMcp-BatchDaily`) now also carry **WakeToRun=true** (verified via
   `schtasks /query /xml` output — NOTE: the CIM `Principal.WakeToRun`
   property does NOT exist, the flag lives under `Settings`, so never
   "verify" it through the CIM object; a 11-27 check that reported it true
   was wrong). 11-28's missed 08:00 (PC asleep, no wake) was caught up by
   manual `Start-ScheduledTask` at 09:12. Check BOTH tasks every morning
   (lastRun + store freshness), not just RAG. Optional hardening (S4U — runs
   even when locked / no session): run
   `utilities\rebuild_vscode_mcp_tasks_admin.ps1` ONCE from an elevated
   prompt (non-elevated S4U registration is refused with 0x80070005).
   **2026-11-29 UPDATE:** both morning tasks now trigger **daily at 06:00**
   (was 08:00; author: "we have to start early from today") — WakeToRun +
   StartWhenAvailable preserved; verify via `Get-ScheduledTask` trigger
   StartBoundary. Morning-check cadence unchanged, just earlier.
    **2026-11-29 UPDATE 2 (D284):** a third task **`VsCodeMcp-RagEvening`** now
    runs the same RAG pass **daily at 18:00** (StartWhenAvailable=true,
    WakeToRun=false) — together with the new **Reddit NEW-list tier**
    (`rag\reddit_html_new.py` + `fetch_news.py::fetch_reddit_new`, wired after
    `fetch_reddit`) this closes the intra-day blind spot: the top-list tiers
    only see ranked posts, so a few-hours-old release post was missed until it
    climbed (author kept finding them by hand). The new-list pass catches fresh
    posts same-morning; the evening pass catches same-day posts.
    **2026-11-30 UPDATE (D291 — strict actions; author: "things not working for
    days and you're silently snubbing it off — enforce strict actions"):** the
    06:00 instance died with zero evidence (block-buffered shared log lost the
    traceback) — `run_daily_rag.bat` is now hardened: (1) `python -u` unbuffered,
    output live in `scheduled.log` (crash tracebacks can no longer be lost);
    (2) `daily.py` writes its own audit markers to `news\logs\audit.log`
    (START with real PID at entry, END via atexit; a hard kill leaves START
    without END); (3) single-instance guard — a new instance while any
    `daily.py` process is running writes a SKIPPED marker to
    `news\logs\skips.log` and exits 0 (a colliding trigger is an audited no-op,
    never a silent crash; a crashed run leaves no process so the next one always
    proceeds); (4) bat is ASCII-only + CRLF (non-ASCII bytes corrupt cmd line
    parsing; `%PID%` is NOT a cmd built-in — it expands empty, holder identity
    comes from the process table). **Morning check must read all three audit
    surfaces — `audit.log` (START/END pairs), `scheduled.log` (content),
    `skips.log` (skipped triggers) — not just LastTaskResult.**
    **STRICT FAILURE RULE (no more "probably / stale / leftover" as a final
    answer):** LastTaskResult ≠ 0, OR a START without END in `audit.log`, OR a
    missing store file for the day = HARD FAILURE = same-turn root-cause
    (task XML + process tree + audit.log + log tail), a report of WHAT failed
    and WHAT was fixed. Tiers failing in the log (e.g. dead redlib mirrors,
    CDP tiers not up) must be named in the morning report with the next tier
    (D202) — a digest written ≠ "all good".
    **2026-11-30 UPDATE 2 (D292 — author: "i did not start anything manually
    today … maybe [yesterday's change] is the issue"; "RAG bookends the workday
    06:00–17:30"):** the 05:47:37 run was the TASK ENGINE'S catch-up of the
    evening task's MISSED first occurrence, not a manual start (task is
    `LogonType=Interactive` — runs only while the author is logged in;
    `StartWhenAvailable=true` queued the missed slot and fired it at 05:47:37
    when the session became available; the 06:00 scheduled instance then
    collided with the in-flight catch-up and died — Root-cause proven from the
    task XML + task info, no manual start exists in the evidence). **FIXED +
    VERIFIED 2026-11-30:** (1) `VsCodeMcp-RagEvening` trigger moved 18:00 →
    **daily 17:30** (author's workday bookend: RAG opens at 06:00, work runs
    06:00–17:30, RAG closes at 17:30); (2) **`StartWhenAvailable=false` on all
    three RAG tasks** (RagDaily, RagEvening, BatchDaily) — no more surprise
    late catch-up runs colliding with scheduled ones; a missed slot is caught
    by this morning check + the item-5 manual fallback, and the single-instance
    guard makes any accidental double-start an audited skip; (3) **RAG
    coverage redesign (author, two turns 11-30: "these posts should be found
    by RAG" → "lets not add handling to the x or reddit, lets try the
    keywords … we should keep the names also, we should give same priority to
    the keywords as well"):** discovery = HANDLES (kept: the 15 `x_accounts` —
    the one-time `jtydhr88` addition was REVERTED per his order) + KEYWORDS at
    equal priority (keywords are how UNKNOWN creators/tools surface):
    `rag/config.json` — `x_search_terms` += `ComfyReel`, `ComfyUI video
    workflow`, `AI video editing`, `AI filmmaking tool`, `video generation
    pipeline` (the x_search tier runs each daily with the session cookies) +
    `hf_search_terms` += `minimax h3`, `h3 style transfer`, `comfyui
    workflow`, `video lora`. **NEW TIER — Reddit keyword search (2026-11-30,
    D292):** `rag/reddit_search.py` + `fetch_news.py::fetch_reddit_search`
    (wired after `fetch_reddit_new`), `config.json::reddit_search_terms`
    (6 terms, 8 s pacing, cap 6). Routing proven by measurement (each tier
    tested before wiring): head = network-policy wall on SEARCH pages ·
    engine (mcp_fetch.js) = unsolved "prove your humanity" shell · JSON =
    IP-walled → **plain XHR to
    `/svc/shreddit/search/?q=<term>&type=posts&sort=new&t=week` through the
    user's real browser context (CDP :9222)** = 200 SSR first page (7 items),
    no tab opened, no head-profile lock. SERP quality (measured): Reddit
    blends true matches with trending filler — the tier keeps only items whose
    title contains a query word (>= 3 chars); a zero-match SERP (e.g.
    "ComfyReel" this week) logs 0, not a failure. CDP down → D202-compliant
    skip line. **2026-11-30 D294 scoping + paging + X keyword expansion
    (author: "for reddit, we dont need to go further beyond the usual
    subreddits, qwen, localllama, comfyui, stable diffusion, neural cinema
    etc would be fine" + "for x … the RGB mocap is found out by me just
    because i scrolled a lot … we should use keywords, better keywords"):**
    the SERP is GLOBAL — Reddit silently IGNORES the `subreddit=` param
    (measured: identical results with/without scope; sub-search pages
    hydrate client-side, results unreachable via XHR or captured graphql) →
    the tier applies a CLIENT-SIDE scope filter (`reddit_search_scope`
    config = the 7 usual subs + `NeuralCinema` + `MiniMax_AI` — both
    verified real; `Qwen` excluded: not a real sub (empty shell, 0 posts,
    measured), Qwen posts live on `LocalLLaMA` which is tracked) and follows
    the SSR `cursor=` continuation for `reddit_search_pages` (3) pages —
    the global top-7 is dominated by high-activity subs (page 1 alone had 0
    in-scope items on 5 of 6 terms measured 11-30; short-tail queries
    exhaust at 7 = no cursor = complete set). X discovery expanded at equal
    priority: `x_search_terms` += `comfyui`, `image model`, `blender`, `AI
    motion capture`, `AI short drama` (18 total — the RGBMoCap lesson:
    general helper tools surface only via keywords, not handle timelines).
    Measured 11-30 quality: `comfyui`/`AI motion capture`/`AI short drama`
    = good signal; `image model` = mostly LLM model news (X reads "model" as
    LLM); `blender` = 3D-art chatter + kitchen-blender ads — the latter two
    kept per the author's words, flagged as noisy. Both author finds saved
    to the store SAME DAY (`manual_hf_
    Ashmotv__H3-Style-Transfer-LoRA.md` + `manual_x_2127029668553404576.md`)
    and INDEXED 06:53 (manifest + news.faiss verified) — RAG-searchable
    immediately. **Candidate tool to evaluate (author: "we will see will it be
    helpful for us or not"):** ComfyReel (comfyreel.org, open source) —
    shot-list → final-cut ComfyUI flow; the stored X post's thread documents
    H3 limits (5–15s clips, Keyframes ≤60s, Long video 30–300s, soundtrack
    ≤5 min, edit/replace-subject/restyle ≤15s).
5. If the task run is dead (nonzero result, no process tree): fall back to the
   proven manual pattern — `D:\models\vsCodeMcp\rag\.venv\Scripts\python.exe
   D:\models\vsCodeMcp\rag\daily.py --news-only` from an interactive session
   (idempotent; safe alongside a stale task).
6. Report the outcome (items fetched / newly indexed / store count) so the
   user's morning digest is current.

---

# CRITICAL: Persistent Project Memory

This project has persistent memory stored in:

`project-memory/`

The chat conversation is NOT the source of truth.

The files inside `project-memory/` are the source of truth for decisions, current state, experiments, and workflow history.

At the beginning of a new task/session:

1. Read `project-memory/PROJECT_STATE.md`
2. Read `project-memory/DECISIONS.md`
3. Read relevant sections of `project-memory/EXPERIMENTS.md`
4. Read `project-memory/WORKFLOW_HISTORY.md` when the task involves an existing workflow

Do NOT assume that information from previous chat sessions is still available.

---
# Persistent Memory — REQUIRED

Before starting a substantial task, read:

- project-memory/PROJECT_STATE.md
- project-memory/CURRENT_TASK.md
- project-memory/DECISIONS.md

When a significant decision is made, update DECISIONS.md.

When an experiment produces a meaningful result, update EXPERIMENTS.md.

When the current task changes, update CURRENT_TASK.md.

When the user says "save", "remember", "keep this", "this works", "this doesn't work", or otherwise establishes an important project decision, persist it to the appropriate memory file.

Never rely exclusively on conversation history for persistent project knowledge.
----------

# Memory Rules

## CRITICAL: CONTINUOUS MEMORY UPDATES (HARD RULE)

**Update project memory files IMMEDIATELY after every significant action — do NOT batch updates to session end.**

After each of these events, update the relevant memory file in the SAME turn:

- A new experiment is run (result, config, output paths) → `EXPERIMENTS.md` + `CURRENT_TASK.md`
- A decision is made or confirmed by the user → `DECISIONS.md` + `CURRENT_TASK.md`
- A new tool/script is built or a pipeline step is completed → `CURRENT_TASK.md` + `AUDIO_PIPELINE_PLAN.md` (or relevant plan)
- A blocker is hit or a next step is identified → `CURRENT_TASK.md`
- The user gives a new direction or constraint → `CURRENT_TASK.md` + `DECISIONS.md` (if persistent)

**Why:** the user works alone and may close the session at any time. If memory is not updated in real-time, the next session loses context and the user has to re-explain everything. The chat history is temporary; the memory files are the only persistent record.

**Do NOT wait for the user to say "save" or "remember" — update memory proactively after every significant step.**

---

## PROJECT_STATE.md

Contains the current state of the project.

Update it when something important changes, such as:

- LLM/model being used
- llama.cpp configuration
- ComfyUI configuration
- MCP configuration
- Important paths
- Hardware configuration
- Current workflow being developed
- Current objective
- Current blocker

This file should describe CURRENT reality, not historical events.

---

## DECISIONS.md

Record important decisions that should remain true across sessions.

Examples:

- Which model/quantization is preferred
- Which workflow architecture was selected
- Which sampler/upscaler was chosen
- Which resolution strategy was selected
- Which custom nodes are required
- Which approach was tested and rejected
- Why a particular implementation was selected

Every decision should include:

- Date
- Decision
- Reason
- Alternatives considered
- Current status

Do not create a decision for trivial temporary choices.

---

## EXPERIMENTS.md

Record experiments and their results.

For each meaningful experiment record:

- Date
- Goal
- Configuration
- What was tested
- Result
- Performance
- Quality observations
- Conclusion
- Next step

Especially record failed experiments.

A failed experiment is valuable because it prevents repeating the same work.

---

## WORKFLOW_HISTORY.md

Track important ComfyUI workflows.

For each workflow record:

- Workflow name
- Purpose
- Current status
- Location / saved workflow reference
- Models used
- Important custom nodes
- Resolution
- Important parameters
- Known issues
- Last successful result
- Next improvement

Do not duplicate the entire workflow JSON into this file.

The actual ComfyUI workflow remains the source of truth for workflow structure.

---

# MCP Usage

ComfyUI MCP is an active tool available to the agent.

When the user asks about ComfyUI workflows:

- Prefer using ComfyUI MCP rather than guessing.
- Inspect existing saved workflows when appropriate.
- Use MCP to inspect nodes, models, workflow structure, and execution results.
- When debugging an existing workflow, inspect the actual workflow before proposing changes.
- Do not recreate an existing workflow from memory if it can be retrieved through MCP.

The agent should not modify the MCP installation or configuration unless explicitly asked.

---
# CRITICAL: NO Agent-Run ComfyUI Workflows (2026-10-24, user HARD rule — D192)

The agent must **NOT queue/run ComfyUI workflows** (MCP `run_workflow` /
`generate_image` / `run_template` / any render). The local Qwen (llama.cpp) and ComfyUI
share the SAME GPU (RTX 5090) with **no VRAM-release mechanism** — agent jobs compete
with the user's UI work and the LLM and bottleneck everything.

**Instead:** build/update the workflow JSON file (UI format rules above), run
`validate_workflow` (read-only, OK), and tell the USER exactly which workflow to run and
what to check. The user runs it themselves in the ComfyUI UI when convenient.

---
# CRITICAL: NO Creative Decisions for the Author (2026-12-04, user HARD rule — D367)

**"do not fucking make creative decision for me until or unless i specifically asked for
it"** — author, 2026-12-04, after the GTA6-LoRA incident (D366u8: a speculative ranking of
a PAID style LoRA he never named became a 3-hour dig).

The agent must NOT make creative decisions — including but not limited to:
- style / art-direction choices (which LoRA, style, or look to use — or set as a default)
- model selection (which image/video model for a task)
- design choices (composition, typography, layout, colors)
- prompt content (creative wording)
- A/B defaults (which variant to wire in, which to "start with")
- naming, aesthetics, or any "I think X is closest" ranking presented as a choice

**Instead:** (1) present the options + the data (what each is, what it does, cost:
free/paid/credits); (2) label any recommendation as a *recommendation*, never as a
decision; (3) wait for the author's choice — wire/build ONLY what he names.
If he ASKS "which is better?", a data-backed recommendation is fine — he asked.
If he has NOT asked: no rankings-as-choices, no defaults, no speculative prioritization,
no paid assets in the plan.
Mechanical/engineering work (build, wire, validate, download, memory, commits) is NOT
affected — do it without asking.

---
# CRITICAL: MANDATORY — Download & Rule-Bypass Protocol (2026-12-18 18:3x IST, author HARD rule — D518)

**Author, 2026-12-18: "make sure any agents running in any session in this workspace must
obey the rules i created, no one should bypass it, it must ask the question first if
bypassing any rule is the viable best option — make it mandatory."** Trigger: the
desi-realism download — started without checkpoint, escalated past curl without asking,
ignored the 200 kb/s bandwidth context.

**Applies to ALL agents in this workspace, ALL sessions — no exceptions:**

**D518-1 — Download protocol (every file transfer):**
1. **State the destination BEFORE starting:** exact target directory + filename + expected
   size + source URL. A download whose destination is not stated is not started.
2. **Order is mandatory:** (1) `curl -L` (browser UA retry if 403/404) → (2) on curl
   failure (access wall / 403 / 429 / JS-gated) → **ASK the user for approval and wait**,
   or the user downloads manually in their own browser → (3) driving the user's REAL
   browser (CDP / Playwright on the user's profile) ONLY with explicit approval given in
   that session, save path pinned.
3. **Bandwidth awareness:** before any large transfer, acknowledge the current network
   context (e.g. 200 kb/s cap) and state the estimated duration. "It will finish
   eventually" is the author's call, not the agent's to assume away.

**D518-2 — Rule-bypass protocol (general):** any action that bypasses or deviates from an
established rule (this file, DECISIONS.md, or an in-session author instruction) → **ASK
FIRST**: name the rule being bypassed + why the bypass is the viable best option + the
exact alternative. Silently bypassing a rule is a process violation even when the outcome
is good.

**D518-3 — No silent escalation:** each escalation tier (curl → ask → approved browser
automation → user manual) is a decision point; the agent stops at the first "ask" tier and
waits. Batching multiple decision points into one unapproved run is a violation
("crossing this much decisions on a single iteration is unacceptable" — author, 2026-12-18).

---
# Web Search & Fetch Defaults (2026-10-24, user directive)

**Never use the built-in `web_search` tool** — it is the DeepSeek-backed provider
(`web-search-deepseek`) which needs `DEEPSEEK_API_KEY` (not configured on this
machine; every built-in search call errors). It is disabled at the home level
(`C:\Users\user\.dsh\cordis.patch.yml` → `web-search-deepseek: disabled`, from the
next profile boot).

**Always use the `mcp__websearch__*` tools instead** (MCP server `websearch`,
gateway `D:\MCP\mcp-gateway` — playwright headless browser, follows links, extracts
full page content):
- `mcp__websearch__full-web-search` — search + follow top results + extract full page content.
- `mcp__websearch__get-web-search-summaries` — lightweight search results only.
- `mcp__websearch__get-single-web-page-content` — extract one URL's content.

**Built-in `web_fetch`** stays available for plain HTTP pages (no key needed).
**JS-gated pages** (Reddit "Prove your humanity", anything needing JS execution):
use the browser helper —
```
& "C:\Program Files\Python310\python.exe" "D:\models\vsCodeMcp\utilities\reddit_browser_fetch.py" "<url>" --text
```
It drives the local Playwright Chromium with a persistent profile (challenge state
persists). **Gotcha:** the helper needs `playwright`, which is ONLY in
`C:\Program Files\Python310` — NOT in the ComfyUI embedded python.

---
# CRITICAL: A source is never "unavailable" — the browser head is the standing last tier (2026-10-27, user directive, D202/D203)

**The user has proven (and repeatedly, 2026-10-25 → 2026-10-27) that our own
Playwright Chromium head is the SAME engine class VS Code uses to pull Reddit
and similar. When a plain-HTTP tier fails (403 / 429 / JS-gated / login-modal /
dead mirror), DO NOT report the source as "walled / unavailable / best-effort
skipped". Fall through to the BROWSER HEAD.**

**Standing fetch ladder (in order, per source):**
1. Plain HTTP API (requests, unauth).
2. `web-search-mcp` engine (the same engine VS Code uses; randomized headers).
3. **Browser head** — `rag/browser_head.py` (`fetch_html(url, until=...)`), the
   persistent profile `~\.dsh\fetch_creds\browser_profile` (challenge state
   persists). This is the tier that actually gets Reddit (D202) and renders X /
   Civitai / JS-gated pages a real browser can read.
   **3b. Real-browser CDP (2026-11-23)** — `utilities\real_browser_fetch.py`
    drives the user's REAL logged-in Brave via `--remote-debugging-port=9222`
    (playwright `connect_over_cdp`) — the top tier for JS-gated / login-walled
    pages when the automation head is IP-walled: zero cookies to copy, zero
    automation fingerprint (this IS the "VS Code gets it easily" tier — the
    user's genuine browser session does the work). Prereq: Brave restarted once
    WITH the flag (a running instance ignores it).
   **PERMANENT CDP SETUP (2026-11-28, D278 permanence fix — the flag lives only
   with a Brave process, so a one-time relaunch is NOT enough):** desktop
   shortcut `C:\Users\user\Desktop\Work - Brave.lnk` carries
   `--remote-debugging-port=9222 --remote-allow-origins=*` (verified) + startup
   item `C:\Users\user\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\BraveCDP.bat`
   (logon: if :9222 not listening, launches Brave with the flag — later
   launches, incl. the DSH GUI's `--single-argument` ones, join the flagged
   instance). Start-menu `C:\ProgramData\...\Start Menu\Programs\Brave.lnk`
   needs elevation to patch (one-liner in D278). If :9222 is down anyway,
   `real_browser_fetch.py` auto-launches a flagged instance (only when NO
   Brave process is running).
4. Session-cookie tier — when the wall is a LOGIN wall (not an IP wall), the
   one-time env cookie unlocks it exactly like a logged-in browser:
   - Reddit JSON → `REDDIT_SESSION_COOKIE` (already wired, tier 1).
   - **X → set `X_AUTH_TOKEN` (auth_token) + `X_CT0` (ct0) user-level env** —
     `rag/x_browser_fetch.py` injects them as cookies (into BOTH `.x.com` and
     `.twitter.com`) and reads the full timeline. **UNLOCKED 2026-11-05** —
     env vars set from the user's Brave session (Brave is the user's X browser;
     the account is Google-only so a fresh login in our head is impossible —
     Google blocks sign-ins in automation-flagged browsers; desktop profiles had
     no X session to copy, so the values came from DevTools: Brave on an x.com
     page, F12, Application, Cookies, `https://x.com`, copy `auth_token` +
     `ct0`). Session **re-copied by the author 2026-11-26** (env re-set — auth_token 40 chars / ct0 160 chars; verified live 2026-11-27: full timeline, no wall). X sessions last ~30 days, so next refresh ~late December 2026 — if X goes gated again, repeat
     that 2-minute copy and set the two user-scope env vars. (Anonymous X is
     login-walled: syndication 429, mcp engine 429, nitter mirrors dead,
     threadreader 404, browser head renders article shells without text.
     Verified 2026-10-27.) **DOM change 2026-11-05:** X dropped the
     `data-testid="tweetDate"` attribute — `x_browser_fetch.py` now keys
     tweet ids off the first `href="/<user>/status/<id>"` link per article
     (`<time datetime>` and the `tweetText` testid survive).
   - Civitai author → `rag/browser_head.py` on the model page (SSR carries
     `href="/user/<name>"`; `/users/{id}` is 401 no-auth). Wired into
     `fetch_civitai`.

**Wired into the daily RAG (`rag/fetch_news.py`):**
- Reddit: tier 3 = `reddit_html_top.py` (browser-rendered `shreddit-post` cards).
  **DEPTH TIER (2026-11-17):** the card tier only carries title/score/author —
  the `.json` endpoints are IP-rate-limited from this machine EVEN WITH A VALID
  SESSION COOKIE (HTTP 403 with AND without the cookie; browser head with the
  cookie gets the "whoa there, pardner" rate-limit page; the cookie itself is
  fine — JWT `exp` verified 2026-11-17 to **2027-04-04**, so the wall is the
  egress IP on the JSON API, not the cookie). BUT the HTML **post** pages render
  in the SAME persistent profile the card tier uses, so the top-scoring NEW
  posts get a per-post browser-head pass for the FULL body + top comments:
  `reddit_post_fetch.py` (one browser session, paced **10 s** between posts,
  hard cap 4 posts/run, stops on the first whole-IP rate-limit and defers the
  rest to the next run). `_enrich_reddit_posts` rewrites the card-tier store
  file with the full content. **PACING GOTCHA (2026-11-17):** a burst of ~6
  requests in 20 min (incl. `.json` endpoints) tripped a whole-IP "Blocked"
  cooldown that persisted >40 min — do NOT probe `.json` endpoints in a loop;
  the depth tier is additive + best-effort and the list tier runs on its own
  schedule.
  **2026-11-23 ESCALATION + TIER MAP (head now profile-independently walled):**
  a multi-hour "network policy" block ("whoa there, pardner") appeared on
  EVERY Reddit surface for the browser head — search pages, plain subreddit
  list pages, headless AND headed, with AND without the session cookie.
  Decisive test: a FRESH anonymous profile (zero cookies) gets the SAME block
  → the wall is egress-IP-level for automation-flagged clients, NOT the
  profile, NOT the cookie (cookie tier = for LOGIN walls only — NEVER ask the
  user for cookies on an IP wall; user's standing complaint 2026-11-23: "it's
  tiring to give cookies and session details often"). Same-day tier map
  (measured): head (any profile, with/without session) = network-policy block
  · engine (websearch MCP = the "VS Code" class) = only the solvable "Prove
  your humanity" challenge tier · plain-HTTP old.reddit search = now a LOGIN
  WALL (old.reddit redirects anonymous requests to the shreddit login page —
  the 342KB "page" is a login shell, no results) · python urllib = 403
  (fingerprint blocked; pwsh `Invoke-WebRequest` + Chrome UA gets the
  unblocked login shell). **New top tier = `utilities\real_browser_fetch.py`**
  (tier 3b above) — the user's real logged-in Brave via CDP. **PACING RULE
  EXTENDED:** while the head is walled, do NOT probe Reddit from the head
  (each probe may extend the flag) — route Reddit needs through the engine or
  the CDP tier, and let the RAG's paced tiers auto-retry; the flag cools with
  time (the 11-17 cooldown pattern).
  **2026-11-28 UPDATE (partial flag + auto-recovery, D278):** the 11-23 flag
  PERSISTED but PARTIALLY: LIST pages pass (11-28 morning run pulled 108
  posts via the head tier: r/StableDiffusion 15, r/artificial 45, r/aivideo
  25, r/AI_Art 23) while individual POST pages (the depth tier) stay walled —
  verified twice 11-28 (morning depth pass rc=21 + manual head probe = "whoa
  there, pardner / network policy"). The daily RAG depth tier
  (`_enrich_reddit_posts`, `rag/fetch_news.py`) now: (1) detects the wall
  (block markers in the post-fetch JSON note / stderr), (2) sets a **12 h
  backoff marker** (`rag/state/reddit_depth_walled.json`) — while active the
  depth tier SKIPS (no probe → no flag re-extension) and writes the D202-
  compliant digest line (failed tier + next tier named — the "why didn't you
  report it" fix, author 11-28), (3) if the user's Brave is live on :9222
  (walled marker + CDP open) it routes the depth pass through
  **`real_browser_fetch.py` (the real browser) automatically** — the digest
  recovers full post bodies + comments with NO further user action. One-time
  user action to enable: **close ALL Brave windows once** —
  `real_browser_fetch.py` auto-relaunches Brave with
  `--remote-debugging-port=9222` (a running unflagged instance cannot be
  flagged in place). The shreddit post page renders top comments inline, so
  the CDP text output carries body + comments.
  **2026-11-28 D279 (supersedes the head tier for depth): the depth head is now
  SELF-CONTAINED** — `rag/stealth_post_fetch.py` launches the real Brave binary
  into its OWN anonymous profile (`~\.dsh\fetch_creds\stealth_profile`) on its
  OWN port :9223 (headed + `--start-minimized`, raw CDP, no headless mode, no
  Playwright-launched context). Root cause of the old head's wall:
  bundled-Chromium + old-headless fingerprint (the wall is IP × fingerprint,
  not IP alone — the engine class gets only the softer challenge tier from the
  same IP). `fetch_news.py` routes the depth tier through it; extraction is
  DOM-based (shreddit lazy-loads comment bodies — raw-HTML regex is dead).
  PROVEN 11-28: post 1y4lp35 fetched end-to-end (title + 15 comments, no
  wall). The user's-Brave CDP tier (:9222) is now ONLY the last-resort
  fallback for LOGIN-walled surfaces — the daily RAG never depends on the
  user's browser state.
- X: tier 3 = `x_browser_fetch.py` (browser head; cookie-gated → full timeline).
  **USER-ENV FALLBACK (2026-11-17):** `x_browser_fetch.py` now reads
  `X_AUTH_TOKEN`/`X_CT0` from the process env **OR** the user-level registry
  (`HKCU\Environment`) — long-lived agents / stale scheduled-task contexts
  started BEFORE the cookies were set (2026-11-05) never inherit them, which
  silently degraded those runs to anonymous (login-walled) timelines. Verified
  2026-11-17: with both process env vars CLEARED, the fallback still injected
  the session cookies and returned full tweet text. **LATENT BUG FIXED
  2026-11-19 (D256):** the fallback called `winreg.CloseHandle` — no such
  attribute (it is `winreg.CloseKey`); the AttributeError was swallowed by the
  bare `except`, so the registry fallback silently returned `""` for EVERY
  name (the X hot-tier reported "cookies not set" while both cookies were
  verifiably in HKCU\Environment). Stayed latent because long-lived processes
  carried X_CT0 in PROCESS env, so the registry path rarely had to fire.
  `fetch_news.py`'s `fetch_x` also propagates the registry cookies into the
  child's env.
- Civitai: author resolution = browser head (one session for all unresolved).

**Rule of thumb for any future "this source is walled" conclusion:** prove it
failed at the BROWSER tier AND (if it's a login wall) that the session cookie is
not set — otherwise it is NOT walled, it just needs the next tier. A "source
failure" line in a RAG digest must name which tier failed and which tier to try
next, never just "unavailable".

**Gotchas:** nested child processes need `TEMP/TMP/TMPDIR` pinned to
`D:\models\vsCodeMcp\rag\temp` (sandbox EPERM otherwise); profile-lock
collisions are transient (retry + fresh-profile fallback in `browser_head.py`);
the profile is shared, so a run left mid-close can briefly lock it.

---

# CRITICAL: Audio — NO MUSIC (HARD RULE, all future scenes)

**The user is Muslim and does NOT want instrumental music in any of their videos**
(movies, title animations, etc.). This is a **strict, permanent guideline** for ALL
future MiniMax H3 generations and ALL audio work in this project. See **D041** in
`project-memory/DECISIONS.md`.

For every prompt and every audio task:

- **`non_diegetic_music`** MUST state: `NO music, NO instrumental music, NO musical
  instruments, NO melody, NO beat, NO rhythm, NO soundtrack, NO song. Natural ambient
  sounds only.`
- **`overall_soundscape`** MUST contain ONLY natural sounds (footsteps, wind, water,
  birds, splashes, whooshes, ambient) — **never** a score, melody, instruments, or beat.
- **Do NOT write** a cinematic score, piano, strings, or any musical description in any
  section. If a template/example shows music, replace it with the NO-music statement.
- This applies to MiniMax H3 video generation, ControlFoley SFX, and any post audio.

The MiniMax H3 R2V prompting guide (`docs/MINIMAX_H3_R2V_PROMPTING_GUIDE.md`) carries
this rule at the top — follow it for every R2V prompt.

---

# Workflow Development Rules

When creating or modifying a workflow:

1. Understand the user's goal.
2. Inspect the current workflow if one exists.
3. Identify the relevant models/nodes.
4. Make the smallest useful change.
5. Run/test the workflow when possible.
6. Inspect the result.
7. Explain what changed.
8. Record important decisions or discoveries in project memory.

Do not make large unrelated changes.

## CRITICAL: PRODUCTION HYGIENE MANDATES (2026-12-16, D478-D481 — author: "this way our project become a production project rather than being dummy random ai bloated project")

**D478 — WORKFLOW TEST REGISTRY (mandatory, same turn, D131).** Every workflow that is BUILT or MODIFIED gets a row in `docs/WORKFLOW_QUEUE.md` **in the same turn it is built/modified** — with: purpose/test question · repo + UI location · model stack · key params · status. Status pipeline: `PENDING-BUILD → BUILT → VALIDATED (0/0 + converted count) → T949 (Test-Path ✓) → QUEUED → TESTED → VERDICT (LOCKED/PARKED/REJECTED + reason + date)`. A row's status advances only on evidence (a validation report / a Test-Path / an observed run result). A workflow is never "done" until the author has run it AND a verdict is recorded. This is the anti-forgetting fix (author 12-16: "i am missing some workflows that i said i will test it out and then im moving on with other work").

**D479 — LORA DOWNLOAD MANDATE (mandatory, same turn, D131).** Every LoRA (or model) that is DOWNLOADED or STAGED to disk gets, in the same turn: (1) a file card in `docs/LORA_LOOKUP.md` (name · location · MB · base · trigger · strength · purpose · licence · status — the D471 standard); (2) a row in `docs/WORKFLOW_QUEUE.md` for every workflow that uses it (or a note under the relevant lane). No LoRA enters a models folder without both entries. (Covers downloads AND F:→E: staging — the 12-16 360 LoRA staging is the pattern.)

**D480 — WORKFLOW DOCUMENTATION BOX (mandatory in EVERY workflow file, machine-built or adapted).** Every delivered workflow file carries a `MarkdownNote` documentation box with EXACTLY these sections:
`## <LANE> — <one-line purpose>` · `WHAT:` what it does · `NODE MAP:` grouped node inventory (MODEL STACK / PROMPT / SAMPLER / OUTPUT — what each does) · `MODEL DETAILS:` names + sizes + base family + licence · `KEY PARAMS:` resolution · steps/cfg/sampler · seed · denoise · `KNOWN GAPS:` missing models / author inputs / risks (named, D291) · `STATUS:` BUILT <date> · VALIDATED <x/x> · T949 ✓/✗ · QUEUED/TESTED/VERDICT. A workflow without its box is not delivered. (Pattern: the 12-16 PANO lanes; the CINE lanes were upgraded to full boxes the same turn.)

**D481 — SESSION-START BACKLOG REPORT.** First substantive turn of a session: read `docs/WORKFLOW_QUEUE.md` and report the QUEUED (built + validated + untested) count and top-3 items before new build work, so the author always sees what is waiting on him.

**D490-D492 (2026-12-16, author: "i want strict enforcement … stricter rules for each and every instruction i gave") — DELIVERY GATES: read `docs/STRICT_ENFORCEMENT.md` BEFORE building/modifying ANY workflow. Non-negotiable gates:**
- **S1 Prompt-chain:** trace the conditioning slot's `link` → source node; that node's `widgets_values` AND every `widgets_values_named` text key must equal the canonical prompt (len/trigger/NO-music/`<Picture 1>`). Converter PREFERS the named dict — a stale named entry under a length filter = the 12-16 Run-3 wrong prompt. NO length heuristics when syncing text.
- **S2 Refinement chain mandatory:** final lane = generation → face pass (`MiniMaxH3FaceRefineLatentStar7` + material prompt via its **output[4]**, scheduler MODEL input wired, `CreateVideo` before every `GetVideoComponents`, face widget tail `[seed, control='fixed', preserve=True]`) → overall pass → save. Raw generation without the chain = not delivered.
- **S3 Seeds pinned 261662374822964 fixed in every RandomNoise + face node. S4 No gray (D482): pika-class UNET requires pika turbo @1.0 in chain; VAE fp16 — verified from the file. S5 A32-class 3-min lane = default workhorse (author 12-16). S7 D192/D367/D041/D462 unchanged. D493 (author 12-16 17:55): COMFYUI RUNS ONLY 06:00–18:00 IST (company electricity charges) — every run suggestion must start inside this window; nights = prep only. D494 (author 12-16 18:0x): RAG = ONE CALL PER DAY @ 08:00 (RagEvening removed; processing beats fetching). D497 (author 12-17 05:09): ALL RAG PAUSED 12-17 → 12-24 (low internet; RagDaily stays Disabled — resume = 12-25 08:00 slot, re-enable before it; the 12-16 digest's 8 deep-dive candidates carry to the first post-pause session).
**
- **Procedure (every delivery):** `session_tmp/strict_audit.py` ALL PASS → `validate_workflow` 0/0 + no pruning ×every lane → registry row + doc box SAME TURN → memory + commit SAME TURN → reply names the evidence. A gate failure = stop + D291 root-cause with evidence. Never "probably fine".

## CRITICAL: Workflow file format

**Always save workflows in UI format** — top-level `nodes` is a LIST of node objects
(`id`, `type`, `pos`, `size`, `inputs`, `outputs`, `widgets_values`, `widgets_values_named`)
plus a `links` array. This is the format the ComfyUI UI renders (drag-drop + Workflows tab).

**Never save API/prompt format** (a flat dict `{node_id: {class_type, inputs}}`) — the UI
shows an EMPTY canvas for those files. MCP `run_workflow`/`validate_workflow` accept both
(they convert UI→API internally), so UI format is the universal choice.

When building a workflow from scratch, emit UI format. When editing, update BOTH
`widgets_values` (positional) and `widgets_values_named` (dict) — the frontend may prefer
the named one. If a file is found in API format, convert it with
`d:\models\vsCodeMcp\utilities\convert_api_to_ui.py` (backs up originals as `*.json.api.bak`).
See `HELPER_SCRIPTS.md` for details.

### CRITICAL: `widgets_values` must match the server's widget order EXACTLY

`widgets_values` is **positional** — the server maps index → widget by the order in
`/object_info` (widget inputs only, NOT link inputs). If the array length or order is
wrong, the server mis-maps values (e.g. KSampler `cfg` gets `'euler'`, `scheduler` gets
`0.4`) and the prompt **fails validation** ("could not convert string to float", "Value
not in list").

**CRITICAL (2026-08-27): the API `/object_info` widget order is WRONG for the UI.**
The UI's `widgets_values` array includes **hidden widgets** that `/object_info` does
NOT list. Building `widgets_values` from the API order makes the array too short, so
every value shifts one slot left and the server mis-maps them (KSampler `cfg` gets
`'euler'`, `sampler_name` gets `'simple'`, `scheduler` gets `0.4` → prompt validation
fails; LoadImage image not shown). **Always copy the `widgets_values` shape from a
NATIVE UI-saved workflow** (a file the UI itself saved — these have NO
`widgets_values_named` key), not from `/object_info`.

Native `widgets_values` shapes (verified from native UI files 2026-08-27):
- `KSampler`: `[seed, control_after_generate, steps, cfg, sampler_name, scheduler, denoise]`
  — **7 values**. `control_after_generate` is the hidden randomize/fix/+1/-1 dropdown
  next to the seed (e.g. `"randomize"`). NOT in `/object_info`.
- `LoadImage`: `[filename, "image"]` — **2 values** (the 2nd is the literal string
  `"image"`). NOT in `/object_info` (which lists only `image`).
- `CLIPTextEncode`: `[text]` (1) · `SaveImage`: `[filename_prefix]` (1)
- `UNETLoader`: `[model_name, weight_dtype]` (2) · `CLIPLoader`: `[clip_name, type, device]` (3)
- `VAELoader`: `[vae_name]` (1) · `LoraLoaderModelOnly`: `[lora_name, strength]` (2)
- `VAEDecode`: `[]` (0) · `EmptyLatentImage`: `[width, height, batch_size]` (3)

**CRITICAL (2026-11-02): hidden `control_after_generate` widgets shift EVERY widget list — check the node SOURCE, not just object_info.** Any node whose `seed` INT widget declares `"control_after_generate": true` in its `INPUT_TYPES` (native `KSampler` AND custom samplers, e.g. `Krea2SupersampledKSampler`) carries a HIDDEN control widget (`"fixed"/"increment"/"decrement"/"randomize"`) at index 1 of the UI widget list — object_info omits it, so a `widgets_values` built from object_info order is ONE SHORT and every value after the seed mis-maps (observed: `cfg`←`'euler'`, `sampler_name`←`'bong_tangent'`, `scheduler`←`1`, `denoise`←`'lanczos'` → "Invalid input" on queue). `validate_workflow` does NOT catch this (it only checks object_info-listed widgets, so 7-vs-8 values both pass). **Rule: for any machine-built file containing a custom sampler node, grep the pack's `nodes.py` `INPUT_TYPES` for `control_after_generate` / hidden widgets and insert the control keyword at the right index (use `"randomize"` to match the rig's KSampler).** Also confirm the node's `web/*.js` does not `addWidget` (a JS-inserted widget shifts everything after it; `Krea2CharacterRouter`'s canvas JS only READS widgets — verified safe).

**Native files have NO `widgets_values_named` key.** Do NOT add it — the UI ignores it
and its presence is a marker of a machine-built (not UI-saved) file.

### CRITICAL (2026-10-31, user-confirmed): WORKFLOW BUILD CHECKLIST — follow EVERY time

A machine-built UI-format file that lacks the native header makes the UI canvas
loader SILENTLY drop content (wires missing) while the backend queue path still
works — a UI-only failure that is invisible to `validate_workflow` on the
backend side. **Proven 2026-10-31** (`lora_dataset_{jaisal,zidhan}`: user saw
missing wire 6×; file carried `version: 0` + `last_node_id: 113` /
`last_link_id: 24` while holding node 200 + link 100; working files all carry
`version: 0.4` with consistent counters — after header fix the wire rendered).

For EVERY machine-built or modified workflow file:
1. **Header:** `version: 0.4` (NEVER `0` — `0` = legacy marker → converted
   view) · `config: {}` · `extra: {}` · `groups: []` · `revision: 0` ·
   `id` (long UUID-style string).
   **CRITICAL (2026-11-16): `version` MUST be the JSON NUMBER `0.4`, never the
   STRING `"0.4"`.** The 0.45 frontend `configure` branches on strict
   `e.version === .4` (numeric). A string `"0.4"` falls into the LEGACY link
   path, which calls `X.create()` (object-form links) on array-form links →
   EVERY link gets `id: undefined` → console spam
   "Link undefined belongs to graph … cannot overwrite it" + the graph loads
   with ALL nodes but ZERO wires (verified 2026-11-16 in the real frontend:
   `h3image_pose_ref_simple.json` string-version = 0/15 links; same file with
   numeric `0.4` = 15/15 + screenshot confirmed). Author-saved files carry
   string versions like `"7.8"` and work fine (consistent legacy handling) —
   only machine-built `0.4` files must use the numeric type. Verify with:
   `python -c "import json;print(type(json.load(open(f))['version']))"` →
   must print `<class 'float'>`.
2. **Counters:** `last_node_id` = MAX node id in the file · `last_link_id` =
   MAX link id. The UI loader drops links/nodes beyond these counters. When
   appending nodes/links to an existing file, ALWAYS bump both.
3. **Node shape:** copy the EXACT node shape (inputs entries + outputs
   names/count + `properties`) from a KNOWN-WORKING file of the same node
   type — never invent the shape. For `PixaromaPromptEach`:
   `inputs: [{"name":"text","type":"STRING","link":null}]` +
   `outputs: [prompt STRING, index INT, total INT]` (object_info lists 2
   outputs; the UI adds `total` at runtime).
4. **`inputs` array order = object_info (definition) order** — file slot
   index = UI slot index; `link` fields map by array index.
5. **`widgets_values`** in native shape (rules above).
6. **VERIFY:** `validate_workflow` = 0/0 + `converted_node_count` == total
   node count + NO "feeds no output — pruned" warning.
7. **USER:** open in a FRESH tab (close any existing tab of that file first —
   an open tab keeps the stale canvas).
8. **If a wire is still missing:** diff the file field-by-field against a
   known-working file (`session_tmp\diff_good_bad.py` pattern) — never guess.
9. **When ADAPTING an author's graph for our characters: audit EVERY text node in
   the prompt chain** — not just the prompt-list bodies. Dump `widgets_values` of
   ALL `LCPositive` / `CLIPTextEncode` / `PrimitiveString` nodes and the PREPEND/
   APPEND widgets of every list node; clear any author-character text. (2026-10-31
   root cause: author's `LCPositive` node 2837 `["Blonde hair, fit, medium breasts"]`
   survived the v91 adaptation, was wired into every prompt, and made ALL outputs
   blonde — proven via the run's .txt captions. Bodies-only verification missed it.)

### CRITICAL: `PixaromaPromptEach` stores prompts as a hidden STATE BLOB (2026-10-23 lesson)

`PixaromaPromptEach` ("Prompt Each Pixaroma", ComfyUI-Pixaroma pack) has ONE hidden
widget, `PromptEachState` (STRING). On disk, `widgets_values` is a SINGLE-ELEMENT
array whose element is a JSON state string — NOT an array of prompt strings:

```json
"widgets_values": ["{\"version\":2,\"prompts\":[\"prompt1\",\"prompt2\"],\"text\":\"\",\"split\":\"line\",\"expand\":true,\"trim\":true,\"skipEmpty\":true,\"cap\":200,\"wiredAt\":\"after\"}"]
```

- An array of prompt strings is WRONG: the UI maps element[0] as the state blob,
  fails to parse it, renders an EMPTY node, and its re-save clobbers the file with
  an empty state. Symptom: "prompts not visible in the workflow" + file shrinks.
- Also set `widgets_values_named.prompteach` to the SAME blob (the UI's custom
  widget may prefer the named key; a UI re-save was found with it empty, which is
  what made the node re-open empty).
- Row rules inside `prompts`: leading `#` = row OFF; `[a|b]` = expand to BOTH
  (expand=true default — keep prompts free of balanced brackets or use `\[`);
  `{a|b}` = random one; cap default 200.
- Source of truth for the node's widget layout:
  `custom_nodes\ComfyUI-Pixaroma\nodes\node_prompt_each.py` (INPUT_TYPES: hidden
  `PromptEachState`, default `"{}"`) and `_prompt_each_helpers.py`
  (`DEFAULT_STATE`, `parse_state` heals wrong shapes to defaults).
- GOTCHA (2026-10-23): rebuilding a node by copying properties —
  `Add-Member -NoteProperty` is AMBIGUOUS in this PS (use hashtables instead); a
  failed rebuild leaves an EMPTY node object in the file. Rebuilding from a clean
  base file is safer than patching a UI-mangled file.

**CRITICAL (2026-10-31): `PixaromaPromptEach` node SHAPE — the UI silently drops the wire on the wrong shape.**
The node MUST be built in the working shape (verified against user-run
`krea2_cine_test` / `krea2_ab_A_baseline` / `krea2_t2i_char1`):
`inputs: [{"name":"text","type":"STRING","link":null}]` (the definition has a
`forceInput: true` text socket — omitting the entry triggers the UI lint
"Required input slots have no connection feeding them") and
`outputs: [prompt STRING, index INT, total INT]` — 3 outputs, first named
**`prompt`** (object_info lists only 2; the UI adds `total` at runtime). A
machine-built `inputs: []` / `outputs: [text, index]` shape makes the UI SILENTLY
drop the output link at load (wire missing in the UI, while the run still works
via backend conversion). Also: a node's `inputs` array MUST be in object_info
(definition) order — file slot index = UI slot index (a different order
mis-maps the `link` fields). Verify after building: `validate_workflow` must
report `converted_node_count` = total node count with NO pruning warning.
(2026-10-31 root cause + fix: `lora_dataset_{jaisal,zidhan}.json`, see
WORKFLOW_HISTORY.)

**HAND-PASTE RULE (2026-10-23, user order — applies to EVERY build):** the node's
state blob does not reliably re-populate in the UI (interactions clobber it,
browser-cached canvases survive restarts), so the user PASTES the prompts into the
node manually. Therefore, every time a workflow with a `PixaromaPromptEach` node
is built, the agent MUST, in the same reply:
1. **Supply the prompts copy-paste ready** — one prompt per line, in a code block,
   in node order (the user pastes next to the counter; the paste replaces all
   rows). No numbering, no blank lines, no commentary inside the block.
2. **Save a paste file** `D:\models\vsCodeMcp\utilities\<workflow>_prompts_paste.txt`
   — one prompt per line, UTF-8 (same content as the code block).
The on-disk state blob is still built per the rules above — the hand-paste is the
RUNTIME path, not a replacement for the file. Existing paste files:
`hard_test_8_prompts_paste.txt`, `fair_test_8_prompts_paste.txt`,
`cine_test_3_prompts_oneline.txt`.

**CRITICAL (2026-08-27): combo inputs must use `type='COMBO'`, NOT a static list.**
The `type` field on a widget input (KSampler `sampler_name`/`scheduler`, LoadImage
`image`, CLIPLoader `clip_name`/`type`/`device`, UNETLoader `unet_name`/`weight_dtype`,
VAELoader `vae_name`, LoraLoaderModelOnly `lora_name`) must be the string `'COMBO'` —
that tells the frontend to populate the dropdown from the server LIVE. A machine-built
file that dumps a static list of filenames/model-names into `type` (e.g. 113 image
names) shows a STALE snapshot and, worse, the **LoadImage `upload` input is missing**
so there's no "choose file to upload" button and the image can't be selected/previewed
in the UI (even though `widgets_values` still holds the right filename). Native
LoadImage has TWO inputs: `image` (`type='COMBO'`) AND `upload`
(`type='IMAGEUPLOAD'`, `localized_name='choose file to upload'`). Fix with
`fix_combo_inputs.py` (sets combo inputs to `'COMBO'` + adds the `upload` input).
**Native LoadImage reference (user-verified 2026-08-27, node id=31 in
`krea2_jaisal_title_moody.json`):**
```json
{"id": 31, "type": "LoadImage", "pos": [...], "size": [282.78, 322], "flags": {},
 "order": 4, "mode": 0,
 "inputs": [
   {"localized_name": "image", "name": "image", "type": "COMBO", "widget": {"name": "image"}, "link": null},
   {"localized_name": "choose file to upload", "name": "upload", "type": "IMAGEUPLOAD", "widget": {"name": "upload"}, "link": null}
 ],
 "outputs": [
   {"localized_name": "IMAGE", "name": "IMAGE", "type": "IMAGE", "links": [...]},
   {"localized_name": "MASK", "name": "MASK", "type": "MASK", "links": null}
 ],
 "properties": {"Node name for S&R": "LoadImage"},
 "widgets_values": ["<filename>.png", "image"]}
```
This is the ground-truth shape — machine-built LoadImage nodes matching this render
the image dropdown + "choose file to upload" button + preview correctly in the UI.

### TextGenerate `sampling_mode` is a DYNAMIC combo — widget count changes with it (2026-10-08 lesson)

`TextGenerate` (the Qwen/llama.cpp prompt-expansion node) has a `sampling_mode`
combo with keys **`on`** and **`off`**. The node's widget count CHANGES with the
mode:
- `sampling_mode = "on"` → the node exposes the full 13 widgets
  `[prompt, max_length, sampling_mode, temperature, top_k, top_p, min_p,
  repetition_penalty, seed, presence_penalty, thinking, use_default_template,
  mtp]` — a 13-value `widgets_values` array.
- `sampling_mode = "off"` → the node exposes ONLY **3** widgets
  `[prompt, max_length, sampling_mode]`. Any leftover temperature/top_k/.../mtp
  values shift the mapping and the converter reports shape_mismatch errors
  (e.g. `thinking: expected BOOLEAN, got float`, `mtp: 0.95 not in options`,
  `use_default_template: expected BOOLEAN, got int`).

**Rule:** when flipping a `TextGenerate` node to `sampling_mode = "off"`, set
`widgets_values = [prompt, 1024, "off"]` (3 values) AND shrink
`widgets_values_named` to `{"prompt":..., "max_length":..., "sampling_mode":...}`
(drop the temperature/top_k/top_p/min_p/repetition_penalty/seed/presence_penalty/
thinking/use_default_template/mtp keys). When flipping back to `"on"`, restore the
full 13-value array + all named keys. Verify with `mcp_validate.py` after.
See D108 update 6.

### i2i pose/atmosphere edits (2026-08-27 lesson)

When an i2i must change ONLY atmosphere/climate and preserve the character pose
(e.g. `krea2_jaisal_title_moody.json`):
- **Denoise 0.3** (not 0.4/0.5) — lower denoise preserves the figure's pose far better;
  0.4+ regenerates enough of the character to re-derive head/body angles.
- **Anchor the pose to the reference, don't re-describe it as a new action.**
  "EXACTLY matching the reference pose and head angle" + "Keep body pose and head
  angle EXACTLY the same as the reference". Describing the pose as a fresh action
  ("looking at the sky") makes the model re-pose it.
- **Concrete pose negatives beat vague ones.** "different head position" is too weak;
  use "changed pose, head facing forward, head turned to the side, looking down,
  looking at camera, turned away, different head angle, shifted position".
- **If pose still drifts:** drop to denoise 0.25, or switch to an inpaint/mask
  workflow (mask = sky/background only, exclude the boy) so the figure is never
  regenerated.
**Gotcha (2026-08-27):** opening a freshly-built workflow in the UI via a stale
`#converted-` view can cause the frontend to **re-save the file and corrupt the
`widgets_values` arrays**. Symptoms: KSampler validation error + LoadImage not showing
the image. Fix: regenerate the file with the native shape (see `fix_native_shape.py`)
and verify every node's `widgets_values` length against a native file. Always verify
with `mcp_comfy-mcp_validate_workflow` after building, and open freshly-built
workflows in a FRESH tab (not a stale `#converted-` view).

### Multi-ref workflow wiring (2026-08-27 lesson)

When a node has multiple reference inputs (e.g. `MiniMaxH3ReferenceToVideo`
`ref_image_0`…`ref_image_8`), the `link` field on each input in the node's `inputs`
array MUST equal the link ID **by the input's array slot index**, NOT by the number in
the input's name. The link's `to_slot` = the input's position in the `inputs` array,
which can differ from the number embedded in the name (e.g. `ref_image_3` is at slot
6, not 3). If the `link` field is left `null` even though the link exists, the UI
shows no connection and validation reports `node_not_reachable_from_output`.
**Rule: set each ref input's `link` to the link whose `to_slot` equals that input's
array index.** See D018.

### Subgraph templates: widget values live on INTERNAL nodes (2026-08-28 lesson)

Some gallery templates (e.g. `video_minimax_h3_i2v`) wrap their main node in a
**subgraph** — the instance node's `type` is a UUID (e.g. `4c314f31-...`), and the
real nodes live under `definitions.subgraphs[0].nodes`. The UI→API converter reads
widget values from the **internal nodes**, NOT the instance's `widgets_values`.
Symptoms: editing the instance's `widgets_values`/`widgets_values_named` has no
effect; validation reports errors like `node 105/121: lora_name not in options`
(`105/121` = instance 105, internal node 121).
**Rule: for a subgraph template, find the internal node (e.g. `LoraLoaderModelOnly`
id=121) and set its `widgets_values` AND `widgets_values_named`.** Also: the
instance node's `widgets_values_named` dict is preferred over `widgets_values` by
the converter — update both. And the `ResolutionSelector` aspect enum is
`16:9 (Widescreen)` (the template's own `Widescreeen` spelling fails validation).
See D019.

### CRITICAL (2026-12-16, D462): REALISM PROMPTING STANDARD — mandatory before every H3 prompt

**`docs/H3_REALISM_PROMPTING_GUIDE.md` is MANDATORY for every H3 workflow build and every prompt
edit** (author 12-16 07:40: "create an md file and wire it in with our agentic loop so that whenever
we create the workflow it acquires the prompting style and gives us best realism"). Source:
@iamrichfree's 4-pitfall realism guide + the 3,026-char "people won't be able to tell it's AI"
master prompt (X post 2131993993072287751, captured verbatim in the guide).

Before writing or editing ANY H3 prompt node:
1. Read `docs/H3_REALISM_PROMPTING_GUIDE.md`.
2. Apply the **4 pitfalls**: (a) matte skin / low specular / faint natural flush — (b) restrained
   expression: faintest smile hint, no teeth showing, no head tilt, no cutesy posing — (c) irregular
   timing: "blinks slowly and irregularly", NEVER locked seconds — (d) continuation rule: last frame
   of the previous segment as the i2v start + full style-lock list + "do not redesign the character".
3. Include the **negative list** (guide §10-9): oily shine/highlights, plastic skin, excessive
   smoothing, exaggerated/stiff/toothy expressions, head tilt, pale skin, heavy blush, face-swap
   look, turning to camera, large movements, watermarks, text, extra people, jump cuts.
4. **Per-delivery check:** state which of the 10 realism levers are active in each delivered
   workflow's prompts (one line in the reply) — silent omission = the guide is not wired.
5. **D041 stays top priority:** NO music, verbatim, above every other audio description.

### MiniMax H3 R2V prompt style (2026-08-27 lesson)

All MiniMax H3 reference-to-video prompts MUST use the official R2V style (see
`d:\models\vsCodeMcp\docs\MINIMAX_H3_R2V_PROMPTING_GUIDE.md`):
- Reference each input by a tag in **connection order**: `<Picture 1>` = `ref_image_0`,
  `<Picture 2>` = `ref_image_1`, etc. Assign each reference an explicit **job**
  (identity / style / motion / camera / frame anchor).
- Use the **6-section structure** in order: `subject_definitions`, `summary`
  (with a `[task-type]` prefix like `[reference generation]`), `retention_analysis`
  (one line per label + a relationship marker like `fully_preserved`),
  `detailed_description` (350-500 words, partitioned into `[Shot 1]`…`[Shot N] At
  MM:SS.mmm` with camera angles + actions), `overall_soundscape`, `non_diegetic_music`.
- Use `<Subject N>` for reusable visible content (person/scene/style) and `<Picture N>`
  for frame anchors ("the shot begins from <Picture N>").
- If a title is composited in post, say so explicitly and leave negative space.
**Rule: every R2V prompt uses `<Picture N>`/`<Subject N>` tags in connection order +
the 6-section structure + timed `[Shot N]` blocks.** See D017.

### R2V: keep it to 2-3 reference images with a SIMPLE prompt (2026-08-28 lesson)

A 5-image R2V with a 500-word 6-section prompt came out BAD (style drift, character
not running, model confused by the ref→shot mapping). The fix: **2 reference images
max, each mapped 1-to-1 to a shot with an explicit "the first frame of [Shot N]"
anchor, and a SHORT prompt.** The model animates between 2 clear anchors far better
than it follows a 5-anchor storyboard.
- **2 images = 2 clear anchors.** `ref_image_0` = start-of-bridge frame → `<Picture 1>`
  → [Shot 1]; `ref_image_1` = middle-of-bridge frame → `<Picture 2>` → [Shot 2].
- **Delete the unused LoadImage nodes + their links + clear the `ref_image_N` link
  fields** when dropping images (see `build_2ref.py`).
- **Keep the 6-section structure but SHORT** — no 500-word bloat. The model needs the
  anchors + the motion, not an essay.
**Rule: for R2V, use 2-3 reference images max, each an explicit frame anchor for one
shot, with a simple prompt. If the character isn't doing the action, add a 3rd
reference showing that pose or strengthen the motion verb.** See D020.

### Holding the Krea2 style in MiniMax video (2026-08-28 lesson)

MiniMax H3 is a GENERAL video model — its prior smooths toward its own default look,
so the Krea2 angular brush-stroke style "completely went" in the video (held only the
first 2-3s). The turbo LoRA is a *speed* distillation, NOT a style LoRA. Reference
images only anchor the FIRST frame, so drift creeps in over 15s.
**Fix: generate a SET of Krea2-styled reference images first** (character sheet,
abstract, bridge, medium, close-up, water, running — see `jaisal_ref_prompts.txt`)
and feed 2-3 of them to the MiniMax R2V workflow so it holds the style across the
whole video. Do NOT use a frame-by-frame Krea2 i2i pipeline (extra work).
**Rule: for style-consistent video, build a Krea2-styled reference set first and feed
2-3 of it to MiniMax.** See D021.

### The characters (2026-10-18 re-scope, D137 — supersedes the old schoolboy character)

The character set is now **two adult men** (the old "young schoolboy, rose-pink
shirt, black trousers, school bag" description is DEPRECATED — never prompt it
again):
- **char1 (Jaisal)** — ~26-year-old Indian man, **wavy black hair, slim build,
  plain black t-shirt**.
- **char2 (Zidhan)** — ~26-year-old Indian man, **black hair in a loose top bun,
  slim build, plain white t-shirt**.
- **Canonical face references (Krea2-generated, 2026-10-08):**
  `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\output\` —
  `krea2_char1_face_{a,b,c}_*.png` and `krea2_char2_face_{a,b,c}_*.png`
  (a = misty forest profile, b = wooden boat golden hour, c = rainy street frontal).
- **Krea2 CANNOT make a faceless character** — it always renders a face.
- **Krea2 quirks:** it tends to DUPLICATE the character — every prompt says "ONLY
  ONE character, no other people, no duplicates". If it duplicates, re-run with a
  different seed.
**Rule: the lead characters are the two adult men above (char1/char2); lock faces
with their `krea2_char{1,2}_face_*` references (identity-edit, ref_boost 4.0,
D023). No schoolboy, no violet uniform, no hat.** See D022 (history), D137.

### Face consistency: Krea2 Identity Edit v1.2 (2026-08-29)

Krea2 t2i gives a DIFFERENT face every time the character appears. To lock the face
across a reference set, use `krea2_identity_edit.json` (**Krea2 Identity Edit v1.2**):
load a good reference (character sheet / clean close-up) in the LoadImage node, write a
plain-English instruction for the new scene, and it regenerates the scene keeping the
same face/identity. LoRA `krea2_identity_edit_v1_2.safetensors` + `comfyui-krea2edit`
node pack (both installed). **Key params:** `ref_boost` = 4.0 (fidelity dial — strong
face+body likeness; >10 over-copies, <1 suppresses the ref), KSampler 10 steps cfg 1
(turbo), `grounding_px` 384-768 (lower if compositions double/split), 1MP output.
**Rule: generate the base image with t2i, then lock the face with the identity-edit
workflow (ref_boost 4).** See D023.

**Skin-tone / lighting match (2026-08-29, D025):** the identity workflow carries the
REFERENCE image's color tone into the output — a neutral/bright character-sheet
reference makes the boy come out studio-lit, clashing with the dark moody scene.
**Fix: the style LoRA `Krea2_Cinematic_Artstyle.safetensors` @ 0.7 is now wired in as
node 95** (chain `55 → 71 identity LoRA → 95 style LoRA → 79 patch → 53 KSampler`).
Tune node 95: style too weak → 0.8-1.0; face distorts → 0.5. Also keep the lighting
words in the instruction ("moody overcast light"), and BEST use a reference that is
already in the moody scene (not the neutral character sheet) so the tone matches
automatically.

### Climate consistency (2026-08-29 rule)

Do NOT change the climate dramatically between shots. Once the rain starts, keep ONE
moody tone across all rain/water shots. The underwater shot must be DARK and moody
(matching the rain), NOT bright/sunny. A drastic light change breaks continuity and
MiniMax won't bridge it. Also: keep the bridge handrails SQUARE (not round/ornate/
staircase) and the river OPEN (not a canal/bund) in every prompt. See D024.

---

# Decision Preservation

Whenever the user says things such as:

- "Let's use this"
- "This is better"
- "Keep this"
- "Don't change this"
- "We should use..."
- "This works"
- "This doesn't work"
- "From now on..."
- "Let's stick with..."

consider whether this represents a persistent project decision.

If it does, update `DECISIONS.md`.

Do not wait for the user to remember to save it.

---

# Experiment Preservation

When a meaningful test produces a useful result, update `EXPERIMENTS.md`.

Include successful AND unsuccessful experiments.

Example:

> Qwen 3.6 27B Q6 + MTP produced ~170 tok/s under the current llama.cpp configuration. Quality was considered sufficient for workflow reasoning.

This should be recorded because it may influence future model/configuration decisions.

---

# Session End

When the user indicates that a session/task is finished, or asks to save progress:

1. Review what changed.
2. Update PROJECT_STATE.md.
3. Add important decisions to DECISIONS.md.
4. Add meaningful experiments to EXPERIMENTS.md.
5. Update WORKFLOW_HISTORY.md if workflows changed.

Do not write unnecessary historical information.

---

# Resuming Work

When starting a new session, do not ask the user to explain everything again.

**USER CONTEXT FIRST (2026-11-19, D251):** the user is **the author** (also
"narrator" — his real name is deliberately NOT used in this repo: the film's
lead character "Jaisal" is based on him, and the name collision confuses
AI-film sessions — film work = character "Jaisal", user = author/narrator).
Before interpreting ANY ask — especially in a fresh chat with no history —
read **`project-memory/CAREER.md`** (the single shared career file: who he
is, his actual levels, his INTENTION behind his asks, current state).
Interpret every ask through that context — **never treat a prompt as an
isolated one-off**. When a career state changes (application, interview,
decision, pivot, milestone, new project), update the `CURRENT STATE` block of
CAREER.md in the SAME turn.

First inspect the project memory.

Then provide a concise understanding of:

- Current objective
- Current setup
- Important decisions
- Last known successful state
- Current blocker
- Recommended next step

Then continue the work.

**Writer-task shortcut (2026-10-14):** if the user asks to "continue the script" /
"continue writing" (Episode 1 or any future episode), the entry point is the
**self-contained resume brief** (moved to the ch3-film channel repo 2026-12-14, v4 §7):

```
D:\models\ch3-film\screenplay\episode1\CONTINUE_SCRIPT.md
```

Read it, write the ONE new file it names (e.g. `D:\models\ch3-film\screenplay\episode1\episode1_script_part2.md`),
touch nothing else.

### Writer-model boundary (2026-10-14)

The **writer model (gemma-4-31B-it-Q5_K_M @ :8105 — D412 winner, 2026-12-09)**
is used for creative output only and is deliberately weak at agentic work.
Hard rules:

- The writer model **must NOT edit any existing project file** — memory, decisions,
  docs, scripts, workflows. It may **create new files only** (e.g. a new
  `episode1\episode1_script_partN.md`).
- **All edits to existing project files** (memory updates, decision records, commits,
  the D131 safety-commit) are done by the **agent model (Qwen)** session or
  explicitly by the user — never by the writer model.
- Frame writer tasks as ONE action: "read the brief, write this one new file" —
  never multi-step file juggling.

---

# CRITICAL: Daily .md safety-commit standard (2026-10-14, D131)

A session once nuked `project-memory/` state and task files (2026-10-14). The git
commit history is now the safety net for ALL `.md` files (memory, docs, scripts, root).

**After changing any `.md` file (especially `project-memory/*.md`), commit it in the
same turn** — do not batch to session end:

```powershell
powershell -ExecutionPolicy Bypass -File "D:\models\vsCodeMcp\utilities\commit_md.ps1"
```

This commits all `.md` files + `.gitignore` with a timestamped message (no-op if
nothing changed) and **pushes `origin/main` to GitHub** (`JAISALM/vsCodeMcp`) —
a failed push never fails the local commit; the next run retries it. A Windows
scheduled task **`VsCodeMcp-MdDailyCommit`** runs it daily at **22:30** as a
safety net, so even a session that forgets is covered.

**If a `.md` file is ever corrupted or deleted, restore it from git:**

```powershell
git -C D:\models\vsCodeMcp log --oneline -- <file>      # find the last good commit
git -C D:\models\vsCodeMcp checkout <commit> -- <file>  # restore it
```

`.gitignore` keeps the repo text-only: new images (`*.png`/`*.jpg`/...) and media
(`*.mp4`/`*.wav`/`*.blend`/`*.log`) are never committed (previously tracked images
stay tracked). Do not `git add -A` this repo.

**What goes into git (2026-10-25 extension — user directive "reusable items should be
stored in the repo"):** `commit_md.ps1` now stages **all `.md` files + `.gitignore` +
the reusable code/workflow dirs: `utilities/` (helper scripts), `prompts/`, `workflows/`
(repo MIRROR of the reusable ComfyUI workflow JSONs — canonical copies live in
`E:\comfyUi_latest\...\user\default\workflows`; re-sync with `workflows/resync_workflows.ps1`),
`episode1/`, `docs/`, `rag/` (code only — news/data/venv/caches gitignored), `challenge/`
(plan + builder script; dump dirs ignored), `.vscode/`** — images/audio/video/logs
(`data/`, `session_tmp/`, `tools/`, `*.exe`, `*.log`, `*.err`, media) are gitignored and
never committed; `.comfy/` runtime state is untracked. Workflow JSONs still land in the
repo via the mirror (not by hand); one-shot tests / broken attempts still never commit
(keep them out of the mirror list).

---

# Important Principle

The user's chat history is temporary context.

The project-memory files are persistent context.

Never rely on chat history when the required information can be stored in project memory.
