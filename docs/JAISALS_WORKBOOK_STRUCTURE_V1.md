# Jaisal's Workbook — AI Agent Workspace Architecture v1
### (Self-contained design brief — for second opinion from another model / architect)

> **STATUS (2026-12-19 20:45 IST): SUPERSEDED — merged final is v3.1.**
> Claude reviewed this and produced **v3.1 (final)** at `E:\minimax_workflow\JAISALS_WORKBOOK_PLAN_V3.md` (Part A = plan, Part B = self-contained reference for local models).
> Jaisal's key correction is v3.1 §6 (Episode Pack: 5 input files per episode; local model reads one at a time with digests — no frontier planning).
> DSH capabilities VERIFIED in v3.1 §10.5 (skills from `.agents/skills/` confirmed from DSH source; DSH-native invocation = skill name + argument, no user slash commands).
> This file stays as the v1 record; **v3.1 + §10.5 is the working document.**

---

## 0. WHO & WHY (read first — the design must serve this)

**Jaisal Mohammed** — solo creator-entrepreneur, building 3 YouTube channels with local AI agents:
- **CH1 LearnHadith** — Islamic lesson shorts (Malayalam/Arabic)
- **CH2 Pradhaana** — Malayalam explainer / doodle-style videos
- **CH3 The Jaisal Cut** — cinematic short film (Episode 1 in production; Krea2 images + MiniMax H3 video)

**Life context (design input, not flavor text):**
- Resigned from job; **zero revenue currently**.
- **3-month success window** — if the channels don't produce within ~3 months, he plans hijra (emigration). Faith in Islam/Allah is his anchor and is non-negotiable (Quran practice, prayer times).
- **ADHD**: everything looks interesting → starts many things, finishes nothing. Needs defaults, not decisions; capture, not chase.
- **Burnout signal (measured)**: one session alone = ~2.5B tokens, 18,364 agent steps, **zero shipped output**. The current system consumes time; it does not produce.
- Career goal: the repos themselves become his **AI-architecture portfolio** — when asked about his gap, he shows the system, not just the videos.

## 1. HARD CONSTRAINTS (the physics we design against)

| # | Constraint | Design consequence |
|---|---|---|
| C1 | Agents are **small local LLMs** (3B–27B active, Q4/MXFP8 quant, via DSH harness + ComfyUI MCP) | **Context budget is the #1 scarce resource.** 65KB instruction ceiling; measured: 77KB AGENTS.md → 12KB truncated, invisible to every agent. Rules must be small, top-of-file, and few. |
| C2 | Prose rules are followed **probabilistically** by small models (measured: same rules violated 3× in one session despite being written) | Rules need **forcing functions** (scripts that FAIL, not memory that hopes). Verification = CI, not ceremony. |
| C3 | One human, ADHD | The system must make the **right action the default path**. Minimize decisions. One active repo per day. |
| C4 | 3-month deadline | Every repo carries a **SHIP.md** — a visible, dated, shipped-output target. Activity ≠ output. |
| C5 | Reusability & shareability (currently: one giant unshareable dump repo) | Each repo must be **self-contained**: README + AGENTS.md + content. A stranger (or another model) opens one repo and understands it. |
| C6 | Faith & wellbeing are baselines, not extras | Personal plan = first-class repo with minimum daily floors small enough that ADHD can't skip them. |
| C7 | Security | Credentials never in repos. All repos private. |
| C8 | GPU is shared (RTX 5090: ComfyUI + local LLM + user UI) | Agent never queues GPU work (D192); runs happen in a fixed window 06:00–18:00 IST (D493). |

## 2. CURRENT STATE (the "trash can" — measured inventory)

**One workspace (`vsCodeMcp`), 35+ top-level dirs, ~9 GB:**
- `rag/` 2.4GB · `data/` 4GB · `repos/` (vendored: Henge, genobi, Imagination-Studio, h3-motion, H3-AudioRetake-studio, reshoot-4d) 1.8GB · `vendor/` 360MB · `session_tmp/` 1.4GB
- `docs/` 134 MD files (51MB) — CH1/CH2/CH3 content + shared guides + research, **mixed in one folder**
- `project-memory/` 31 files (2.6MB) — incl. CURRENT_TASK **699KB** + a 704KB stale duplicate; EXPERIMENTS 430KB; WORKFLOW_HISTORY 346KB
- `screenplay/` 40 files (3 duplicate "(1)" copies) · `Jaisal-intro/` 181MB · `challenge/` · `services/lesson-api`
- `workflows/` 177 files (repo mirror of the ComfyUI UI dir)
- **3 channel GitHub repos exist but are empty shells** (2 files each); all their content lives scattered in vsCodeMcp
- **10 known redundant files** (4× pipeline docs, 2× CURRENT_TASK, 3× architecture docs, 3× style-transfer docs…)
- Root clutter: 18 loose files incl. `account_credentials.txt` (security), 2 skill zips, 4 bat/bat-ish files

**Recurring failure mode (evidenced, not anecdotal):**
1. Agent writes/edits a file → claims "done" → **content stale** (prompt/image updates silently not applied)
2. Workflow delivered to repo but **not to the ComfyUI UI dir** → invisible to author (rule T949 written, never triggered)
3. **8-stage build loop** (Intake→Build→Validate→Critic→Run→Judge→Record) exists in a 20KB doc, 3 pointer-hops away → never executed
4. Character ground-truth section sits in the **truncated tail** of AGENTS.md → agents never see it
5. No output layer anywhere → 2.5B tokens of activity, nothing shipped

**Root-cause diagnosis (accepted):** rules live in the model's working memory; the models are too small and the instruction surface too large; nothing mechanical enforces the process; and there is **no delivery/output layer** — the system optimizes for knowing, not shipping.

## 3. THE PROPOSAL (validate, critique, or improve this)

**"Microservices for agents"** — decompose the trash can into small, purpose-owned repos under one parent folder.

**Decomposition principle (the AI-architecture core):**
> We do not decompose by process (that's what microservices do at runtime). We decompose by **the agent's context window** — the only real hardware budget a local LLM has. Each repo is sized so that a 3B–27B model can **hold its entire rule set in context** (AGENTS.md ≤ 10KB, Karpathy-style: short, numbered, blunt, no prose padding). Cross-repo access is **explicit path reference, read-only** — like importing a library, never like mutating another service's state.

**Parent folder (NOT a repo — just a mount point):**
```
D:\models\jaisals_workbook\
├── README.md                     ← MAP: what each repo is, when to open which, the one diagram
├── 00-core/                      ← THE CONSTITUTION (rules + standards + registries)
├── 01-toolkit/                   ← THE WORKBENCH (MCP, RAG, scrape, fetch — "other jobs" live here)
├── 02-channel-learnhadith/       ← CH1 (existing GitHub repo, fleshed out)
├── 03-channel-pradhaana/         ← CH2 (existing GitHub repo, fleshed out)
├── 04-channel-jaisal-cut/        ← CH3 (existing GitHub repo, fleshed out)
└── 05-personal/                  ← JAISAL MOHAMMED, the human (NEW repo — the 3-month plan)
```

### 00-core/ — shared library, rules & registries (read-mostly)
```
00-core/
├── AGENTS.md                     ≤ 8KB — THE 15 HARD RULES (all channels, Karpathy-style):
│                                 D192 no agent-runs · D367 no creative decisions · D478-481 registry/doc-box/queue
│                                 T949 UI-dir same-turn · D493 run window · D041 no music · D462 realism levers
│                                 D490-492 delivery gates · D518 download/bypass protocol · 8-LOOP (below) ·
│                                 memory protocol · "verify or it didn't happen"
├── LOOP.md                       THE 8-STAGE BUILD LOOP as a checklist + evidence requirements per stage
├── docs/
│   ├── WORKFLOW_BUILD_STANDARD.md   (ComfyUI file format: version:0.4 numeric, counters, widgets_values shapes)
│   ├── STRICT_ENFORCEMENT.md        (S1-S7 gates)
│   ├── H3_REALISM_PROMPTING_GUIDE.md (D462 — 4 pitfalls, 10 levers)
│   ├── MINIMAX_H3_R2V_PROMPTING_GUIDE.md (6-section R2V)
│   ├── KREA2_2PASS_WORKFLOW_GUIDE.md · CAMERA_SHOT_VOCABULARY.md · SHOT_LANGUAGE_CHEATSHEET.md
│   ├── FETCH_LADDER.md              (plain HTTP → engine → browser head → CDP real browser → session cookies)
│   └── DOWNLOAD_RULES.md            (D518: state destination first, curl→ask→browser, bandwidth)
├── scripts/
│   ├── verify_delivery.py       ← THE FORCING FUNCTION: checks UI-dir Test-Path, prompt content match,
│   │                             ref images, doc-box, version:0.4 (float!), counters, queue row → PASS/FAIL
│   ├── session_start.py         ← protocol runner: reads state files, prints the MEMORY LOADED line
│   └── weekly_review.py         ← collects SHIP.md deltas across repos → 05-personal/WEEKLY_REVIEW/
└── registry/
    ├── MODEL_REGISTRY.md        ← MODEL LOCKFILE: UNET/CLIP/VAE/LoRA name · path · size · base · trigger ·
    │                             strength · hash · status (LOCKED/PARKED) — the package.json of models
    └── LORA_LOOKUP.md           (34KB, deduped from docs/)
```

### 01-toolkit/ — the workbench (where "other jobs" happen, so channels stay clean)
```
01-toolkit/
├── AGENTS.md                     ≤ 6KB — toolbox rules: scrape→MD→store protocol (source · date · topic ·
│                                 channel tag), no creative work here, output goes to research_store/
├── rag/                          ← THE RAG SYSTEM (all channels' topics; bookends workday 06:00/17:30;
│                                   this is the anti-scrolling layer — the internet is fetched FOR him)
├── utilities/                    ← all Python helpers (761 files from vsCodeMcp; dedupe + README index)
├── browser/                      ← CDP setup, cookie runbooks (X auth_token/ct0 refresh, Reddit), stealth profiles
├── research_store/               ← SCRAPED OUTPUT: reddit/x/news MD files, organized /channel/ /topic/ /date/
│                                   (this is where his "pull latest details into MD for other jobs" lands)
├── services/                     ← generic services (NOT channel-owned APIs)
└── runs/                         ← batch_logs, job evidence
```

### 02 / 03 / 04 — channel repos (each = a self-contained product)
```
0X-channel-<name>/
├── AGENTS.md                     ≤ 10KB — (1) copy of the 15 hard rules from 00-core (small models follow
│                                 copies, not pointers) · (2) CHANNEL RULES (voice, audience, format) ·
│                                 (3) 8-LOOP reference · (4) SHIP pointer · (5) paths (UI dir, models dir)
├── SHIP.md                       ← THE OUTPUT LAYER: "This month we ship: <n> videos, first due <date>."
│                                   Updated every delivery. This is the ONLY metric that matters.
├── docs/                         ← channel-only docs (architecture, bibles, references, critiques)
├── workflows/                    ← episode/<n>/ subfolders + common/ (existing CH3 convention, keep)
├── prompts/                      ← channel prompt datasets (CH3: v91 datasets, character datasets)
├── content/                      ← channel assets (CH3: screenplay/, Jaisal-intro/, challenge/, movies/)
├── project-memory/               ← STATE (not code): CURRENT_TASK · DECISIONS · EXPERIMENTS · WORKFLOW_HISTORY
│                                   (channel-scoped — the 699KB global CURRENT_TASK dies)
└── evals/                        ← QUALITY LAYER: known-good scene set + scored runs + A/B ledger
                                    (CH3: scene4 backyard = eval case #1; "beard present? pose held? skin matte?")
```

### 05-personal/ — Jaisal Mohammed (NEW — the 3-month survival plan as a repo)
```
05-personal/
├── AGENTS.md                     ≤ 4KB — life rules: faith first (Quran/prayer are FLOORS, not tasks),
│                                 sleep floor, one active repo per day, capture→inbox (don't chase),
│                                 weekly review is mandatory, minimum daily output before any new interest
├── THREE_MONTH_PLAN.md           ← the deadline: what "success" means per channel by <date>, the hijra
│                                   decision criteria (explicit, measurable, not vibes), revenue targets
├── FAITH.md                      ← Quran plan sized for ADHD (e.g., 1 page/day + reflection line — small
│                                   enough to never skip; streaks, not goals)
├── CAREER.md                     ← LeetCode (1 problem/day floor), job-search state,
│                                   and THE PORTFOLIO STORY: "I designed an AI-agent workspace architecture
│                                   for 3 video channels — context-budget decomposition, rule enforcement as
│                                   CI, model registries, eval harnesses" (this IS the interview answer)
├── WEEKLY_REVIEW/                ← Sunday: what shipped (evidence links), what was parked, 1 active project
│                                   for next week, faith/health check — generated by 00-core/scripts/weekly_review.py
└── INBOX.md                      ← ADHD CAPTURE: every stray interest lands here in one line; triaged Sunday;
                                    nothing gets chased mid-flow
```

## 4. COMMON FACTORS — where they live (answers his 5)

| Factor | Lives in | Rule |
|---|---|---|
| **1. MCP (web fetch, playwright head, CDP)** | `01-toolkit/` (config + runbooks) + `00-core/docs/FETCH_LADDER.md` (the ladder rule) | Every channel AGENTS.md carries the 5-line ladder summary; deep config referenced by explicit path in toolkit |
| **2. RAG (all-channel topics, anti-scrolling)** | `01-toolkit/rag/` (one system, all channels' topics in config) | Bookends the workday (06:00 in, 17:30 out). No manual scrolling: if he wants it, it's either in RAG or it goes to INBOX for a RAG keyword |
| **3. Download rules / etiquette** | `00-core/docs/DOWNLOAD_RULES.md` (D518) | State destination BEFORE starting · curl → ASK → approved browser · bandwidth acknowledged first |
| **4. Commits (no more giant dumps)** | Per-repo, scoped: 00-core commits rules changes; 0X-channel commits channel content; 01-toolkit commits tools; 05-personal commits life | **Commit message standard:** `<area>: <what> — <evidence/ref>` (e.g., `ch3/scene4: prompt v2 — beard fix, run 00031 PASS`). Reusable = each repo readable standalone |
| **5. Skills every project needs** | `00-core/AGENTS.md` (15 rules) + `00-core/LOOP.md` (8-stage) + `01-toolkit/` (scrape/fetch work) | Copy the 15 rules into each channel AGENTS.md (redundancy is a FEATURE for small models — it's how libraries get inlined) |

## 5. WHAT WAS MISSING (the 10 gaps a FAANG-grade AI-architecture review would catch)

1. **No output/delivery layer** — the system optimized for knowing, not shipping. → `SHIP.md` per repo + weekly evidence (this is THE fix for "2.5B tokens, zero output").
2. **No eval/quality harness** — "does the boar scene hold?" is currently vibes. → `evals/` per channel: known-good case set + scored checklist + A/B ledger (EXPERIMENTS.md was a primitive of this; now it's structured).
3. **No model lockfile** — models/LoRAs are "dependencies" but unpinned/unhashable. → `00-core/registry/MODEL_REGISTRY.md` (name, path, hash, base, trigger, strength, LOCKED/PARKED status) — the `package-lock.json` of the GPU.
4. **No cost/effort observability** — 2.5B tokens unmeasured, unattributed. → weekly: tokens/time per repo vs output shipped. Kill or fix what doesn't produce.
5. **No state-vs-code separation** — 699KB CURRENT_TASK mixed with rules. → `project-memory/` = mutable state per repo; `docs/` = versioned knowledge; `content/` = assets; `evals/` = quality.
6. **Verification was prose, not CI** — "agent should remember to verify" is how small models fail. → `verify_delivery.py` is the test suite; a delivery without its PASS/FAIL output is a failed build.
7. **No personal layer** — the human was a runtime concern of the system, not a first-class component. → `05-personal/` repo (faith, 3-month plan, ADHD capture).
8. **Security hygiene** — `account_credentials.txt` in a git repo. → out of repos, into env/registry; all repos private.
9. **No ADRs (Architecture Decision Records)** — the "why" of decisions (why episode subfolders, why T18 stack, why drift90) is buried in chat. → each major decision gets a 10-line ADR in the owning repo (date, context, decision, alternatives, status). This is also the portfolio story.
10. **No "parked" discipline** — ADHD spawns 12 interests/week, 0 finished. → `INBOX.md` capture + Sunday triage; one active project per repo per day; "interesting" is a status, not an action.

## 6. THE 8-LOOP AS AGENT CI (the portfolio-grade framing)

The 8-stage build loop is not a checklist — it's a **pipeline with gates and evidence**, exactly like CI/CD:

```
Intake → Derived reqs (R1..Rn) → Capability sheet → Build → Static validate (0/0)
     → CRITIC (fresh context, reads the ACTUAL file, checks every R-item)
     → RUN + JUDGE (author runs, D192) → LIBRARIAN (record same turn)
```
- **Gate = script or evidence file, never memory.** Critic writes `session_tmp/build_evidence/<wf>.md` with per-requirement PASS/FAIL + the bytes it saw.
- **Delivery gate = `verify_delivery.py` PASS output pasted in the reply.** No output = not delivered.
- This is the sentence that sells the architecture: *"We treat LLM agent behavior as a pipeline — rules are small enough to fit the model's context, enforcement is mechanical, and every stage emits evidence."*

## 7. MIGRATION (from vsCodeMcp trash can → workbook)

| Step | Action | Exit criterion |
|---|---|---|
| 1 | `git status` clean + full backup zip of vsCodeMcp | backup verified |
| 2 | Create the 7 folders + 05-personal repo (local git) | tree exists |
| 3 | `git mv` CH1 content → 02; CH2 → 03; CH3 → 04 (screenplay, Jaisal-intro, challenge, prompts, workflows/movietest, memory) | each repo self-contained |
| 4 | Split shared docs into 00-core/docs + 01-toolkit; dedupe the 10 redundancies; move credentials out | root ≤ 10 files |
| 5 | Write 00-core AGENTS.md (≤8KB, Karpathy-style 15 rules) + LOOP.md + verify_delivery.py + session_start.py | scripts run, PASS/FAIL prints |
| 6 | Write each channel AGENTS.md (≤10KB: rules copy + channel rules + SHIP pointer) + SHIP.md (dated, shipped-output targets) | each ≤ 10KB verified by byte count |
| 7 | 05-personal: THREE_MONTH_PLAN + FAITH + CAREER + INBOX floors written | floors ≤ 3 items each |
| 8 | Commit per-repo (scoped messages); push channel repos; create new repos private | 7 clean commits |
| 9 | **vsCodeMcp stays on GitHub as the archive** — local folder read-only from then on | archive declared |
| 10 | First full-loop drill: run the 8-LOOP on ONE small task (e.g., scene4 beard re-prompt) end-to-end with all gates + evidence | evidence file exists = system proven |

## 8. OPEN QUESTIONS (for the second opinion — answer these)

1. Is **context-window decomposition** (vs process decomposition) the right primary axis for agent workspaces? Any known counter-examples?
2. **Copy vs pointer** for shared rules across repos (we chose copy for small-model reliability — is the drift risk acceptable for ≤8KB rules?).
3. **6 repos** (core, toolkit, 3 channels, personal) — right granularity, or should channels merge with core?
4. Should **evals/** be its own shared harness repo instead of per-channel folders?
5. Is **SHIP.md + weekly evidence** sufficient as the anti-burnout/anti-ADHD metric, or do we need a single global dashboard?
6. Model registry as **MD file vs machine-readable JSON/lockfile** (we chose MD+hash for agent readability — agree?).
7. What would a staff-level AI platform engineer add that we're still missing?

---
*Authored 2026-12-19 by Jaisal Mohammed + agent session (2,500M tokens of hard-won context). v1 for critique.*