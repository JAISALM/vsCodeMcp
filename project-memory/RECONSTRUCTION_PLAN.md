# RECONSTRUCTION PLAN — one phase at a time (created 2026-12-07 22:45 IST, T926; v2 22:5x, T927)

**Author instruction (T926, verbatim core):** "FIRST OF ALL WE NEED TO RECONSTRUCT THE WORKFLOW AND IMPROVE THE
EFFICIENCY OF OUR PROJECT BECAUSE THE CURRENT SETUP HASN'T DELIVERED ANYTHING IN MONTHS. LETS KEEP THE POINTS IN
A FILE AND WE WILL USE FEW ITERATIONS TO WORK ON THAT ALONE AND THEN I WILL BACK TO THE S1 TRACK… WE HAVE 4
CHANNELS SETUP BUT 0 UPLOADS TILL NOW… RAG MISSES THE THINGS… I NEED AN AGENT WHICH WILL DO THIS [deep-dive spec]…
LETS DO THIS ONE ALONE, AND THEN WE WILL DO THINGS ONE BY ONE."

**Author additions (T927, 2026-12-07 22:48 IST):** (1) discovery should also ride TRENDING / MOST-LIKED LAST
24 HOURS, not just creator names; (2) after the RAG report the LLM must ASK, and the USER PICKS which numbered
items to explore further ("we should check further on 1, 4, 6, 7, 8") → that selection TRIGGERS the deep-dive
agent; (3) a SEPARATE setup for updating cookies/sessions so RAG + the agent NEVER fail at the fetch stage —
"failure only on days when network and LLM are down"; (4) clarify the LLM/workspace architecture (which LLM
drives this, DSH vs VS Code, "whatever model is selected in the dropdown is used, right?").

**Rule of engagement:** ONE phase at a time. A phase closes only when its deliverable is ON DISK + committed
(D131). No phase drift. S1 parked with full state (Phase 0) — resuming needs zero re-discovery.

---

## PHASE 0 — S1 track (PAUSED, fully resumable — state verified in memory 2026-12-07)

- **Final file:** `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\motion\test_h3_race3_S1_pika_flex.json`
  - prompt node 138 = **3952 chars** (station standard), **WIRED to r2v (link 279)**, verified by read-back ·
    **8 groups** · clean 40-node layout · seed randomize · duration a=10 (243 frames) · refs
    `QWEN21_JAISAL_00007.png` (P1) + `jaisal_face_ref.png` (P2)
  - **validate = 0 errors / 0 warnings, 39/40 converted** (40th = UI-only note — expected)
  - continuation rig (14 nodes, S1→S2→S3) labeled INERT for clip 1
- **Author's 3 parked decisions (D367):** duration 5/10/15 · keep/remove continuity rig · RUN + JUDGE
- **Handoff (unchanged):** close stale tabs → fresh tab → 2-line check → ONE CLICK → 10–20 min → judge against
  `test_h3_race_15s_00001_.mp4` → finalize only on a pass (+15–25 min)
- **Resume point:** this file + `CURRENT_TASK.md` T924/T925 (commit `3eb2580`) + `docs\RUN_QUEUE.md` Batch 2

## PHASE 1 (NOW) — RAG effectiveness: the DEEP-DIVE AGENT

### 1.1 What RAG is + why it misses (measured)

Pipeline (verified in code, T927): `fetch_news.py` tiers → `rag\news\<date>\*.md` (1 item = 1 file) → chunk →
embed (all-MiniLM-L6-v2, CPU) → FAISS-cpu (`news.faiss`) → digest appended at `fetch_news.py:1084-1086`
(`digest_<date>.md`) → `daily.py` (audit markers, single-instance guard) → 06:00/17:30 Windows tasks.
Query = `rag\.venv\Scripts\python.exe rag\query.py "<keywords>"`.

**Root causes of the misses:** (1) RAG = broad discovery only — never full post + comments, never follows links,
never synthesizes. (2) **No review loop** — digest written ≠ looked at (author T926). (3) Unknown creators
surface only when the author finds them by hand.

**TRENDING CORRECTION (verified in code, T927 — already a tier, no new tier needed):**
"most-liked last 24 h" discovery EXISTS: Reddit `top.json?t=day` FIRST per tracked sub (fetch_news.py:124-135,
falls back t=week), then HF `trendingScore` models/datasets (fetch_news.py:639-641). X's trending endpoint is
login-walled → X stays handles + 18 keywords (the author's RGBMoCap lesson). What's missing = the SELECTION
LOOP + DEEP-DIVE (this phase), not discovery.

### 1.2 Architecture facts (author Q T927 — answered, 2026-12-07)

1. **The fetch pipeline uses NO LLM.** Pure Python (requests/playwright/CDP) in Windows-task context. It fails
   only on network/browser/cookie breakage — never on model availability.
2. **The agent layer (triage, deep-dive, synthesis) = the DSH session's LLM** = whatever model the chat
   dropdown currently selects (right now: Qwen3.8-27B Heretic @8108). There is NO model pinning in the pipeline
   and none needed — author's understanding confirmed: the selected dropdown model is the brain, and if it's
   down the agent step is visibly unavailable (chat can't act) while fetch keeps accumulating the store; the
   deep-dive runs in ANY later session with a model up. Brain swap = `D:\models\qwen\swap_to_{heretic,qwen}.bat`.
3. **DSH vs VS Code:** stay on DSH — it is the agent surface (MCP tools, subagents, reminders, skills all live
   here). The repo (files + git) IS the project. No migration. (VS Code/Copilot predates the setup; the repo
   name is historical.)

### 1.3 The DEEP-DIVE AGENT — stage contract (author's spec + industrialization)

```
A  DISCOVERY  (autonomous, 06:00/17:30 — EXISTING, unchanged: tiers → store → index → digest)
   ➕ the digest ends with a DEEP-DIVE section: qualifying items as a NUMBERED list (1..N, no cap —
      author's model), each with one-line why + source link; machine "recommended" star on the top
      hits (score = H3/ComfyUI/workflow/LoRA/model/continuity keywords + external link + not yet
      deep-dived). State: rag\state\deepdive_done.json (never re-offer).
B  GATE (human — the "ask the owner" step, via the existing 06:00/17:30 session reminders, UPDATES DONE T927)
   agent runs session_doctor FIRST, then presents the numbered list and ASKS: which numbers to deep-dive?
   (author's T927: "the user has to choose and the LLM has to ask, which topic we need to explore further")
C  DEEP-DIVE (agent, author-triggered — runs in-session or as a subagent)
   STEP 0  PRECHECK (author's T927 point 3): session_doctor → GREEN/RED + recipes; cookie refresh recipes
           are 2-minute DevTools copies (X), never silent degradation (D256).
   STEP 1  FETCH: best tier per source from the D202 ladder (plain HTTP → engine → stealth head :9223 →
           real Brave CDP :9222). FULL post + COMMENT SECTION (where the links/notes live).
   STEP 2  TRAVERSE: all links in post + comments (Civitai/HF/Pastebin/Patreon/GitHub/Drive/Ko-fi) →
           classify → fetch each via its tier. BUDGET: depth ≤ 2, ≤ 10 fetches, wall = log + name next tier.
   STEP 3  SYNTHESIZE → rag\deepdive\YYYY-MM-DD_<slug>.md in the STANDARD shape (TEMPLATE.md):
           (i) what it meant · (ii) what's in it (exact URLs + sizes + comments signal)
           (iii) usefulness per our lanes (movie / 4 channels / ad-making)
           (iv) download plan per artifact: browser one-click (small) vs curl -L -C - resume (large)
           + status-check command + sha256 after.
   STEP 4  PERSIST: commit (D131) + RAG-index the report → future sessions query it.
           "did this countless times, documented nowhere" dies structurally.
D  DECIDE (author, per artifact — D192/D367): browser or curl · GO / NO-GO
E  ACT: download → sha256 verify → store → memory line + commit
```

**"Separate setup for cookies" (T927 point 3) = `utilities\session_doctor.py` (BUILT + LIVE-TESTED T927):**
one command → GREEN/RED table over network · X cookies (presence/shape) · Reddit cookie (JWT exp, local decode)
· Brave CDP :9222 · stealth :9223 · brain routes (8108/8100/8106/8107/8110/8112 /health) + a FIX recipe under
every RED. Cheap by design (local checks only — no head probes, no Reddit JSON spam, D202 pacing). Wired as
STEP 0 of every deep-dive + pre-step of the 06:00/17:30 reminders; the proven RAG bat is NOT touched (D291).

### 1.4 Phase-1 status

| Deliverable | State |
|---|---|
| Standard report + precheck/tier cheat-sheet + numbered-selection format | ✅ `rag\deepdive\TEMPLATE.md` (T927) |
| Session/cookie health layer (the "never fail at fetch" setup) | ✅ `utilities\session_doctor.py` — live-tested T927 |
| 06:00/17:30 reminders = doctor pre-step + numbered-list gate + "ask which numbers" | ✅ updated (T927) |
| Numbered DEEP-DIVE tail in the digest writer (fetch_news.py:1084+ plug-in) | ⏳ iteration 2 |
| **First live end-to-end deep-dive on an author-chosen post** (the test artifact) | ⏳ iteration 2 |

## PHASE 2 — CHANNELS (author re-scoped 2026-12-07 23:3x, T928 — ONE at a time, ① FIRST)

**Author calls (T928, verbatim core):** ① = "the fully automated channel… first one [we] can have
constant uploads" — agent looks at "the current state of world, india political conditions etc and
the islamic calendar"; "pick quranic verse or hadith or anything which is relevant to the current
world"; "lets not assertive… give comfort to the affected people, especially… palestinian kids, assam
indian muslims… find quran verse which is giving strength… our whole purpose is giving comfort to the
people who are having bad day"; "on top of that we can have hadith, and islamic history… pick
interesting stories, and deliver it better with the animation"; "2d or 3d… instead of keeping things
in simple vector manner"; "if the story needs a longer version… we can build comfyui workflow… anime
lora's… minimax workflow… which will be cool". ② = "can work with authors script… same skills / items
on both the channels". ③ = "shelve this channel… more manual effort than we thought… automating a
tactical football channel is sound impractical… proper plan after a month". ④ = "solely for movie
projects". "shall we build one by one? i dont want to bombard with all the tasks."

**Lane order:** ① now → ② after → ③ frozen → ④ = the S1/film lane (Phase 0).

### 2.1 Channel ① agent — stage contract

```
A  CONTEXT SCAN (daily, agent — subagent allowed for depth)
   inputs: (i)  today's RAG digest (world + India news — the existing 06:00/17:30 store feeds the
                scenario beat — CHANNELS_PLAN.md, one news fetch, two lenses)
           (ii) Islamic calendar: hijri date + upcoming events — AGENT VERIFIES from a hijri source,
                never guesses. Standing context 12-07: today ≈ RAJAB 1449 (sacred month, days remain);
                next major hook = ISRA & MI'RAJ, 27 Rajab ≈ early Jan 2027 = special-episode candidate
           (iii) author's optional steer (his voice wins always)
   output: the DAY'S CONTEXT = 2–4 context tags (e.g. hardship, palestine, comfort) + a one-line
           "why today" — the lens the pool is scored against (author T929: "explain in the given
           context which the user selected that day")
A2 LEDGER GATE (utilities\lesson_ledger.py — the "interval program", T929):
   pool = data\lesson\corpus.json (37 seed items: 20 verses / 10 hadiths / 3 stories / 4 calendar
           hooks — ALL flagged reviewed:false = AUTHOR'S REVIEW QUEUE, D367)
   hard gates = exact-repeat interval (verse 30d / hadith 45d / story 60d / calendar 21d) +
           SAME-SURAH OVERLAP (author's case: explained 7:25-28 → 7:23-27 later OK only if ≥ 14d)
   soft = same-surah disjoint −0.5 · same-context within 7d −1.0  (KNOBS in one place, tunable)
   SELFTEST 8/8 PASS 12-07 — incl. his exact overlap case (21d = allowed / 5d = blocked)
   truth = data\lesson\ledger.jsonl (a versioned TABLE in the repo — git + 22:30 MdDailyCommit →
           GitHub = the backup; seeded with the shipped ubu episode, bukhari:1, 2026-11-25)
B  SELECT (AUTHOR — D367): the agent presents THE BEST 5 (scored, each with its reason line) —
   **HE PICKS 1 FROM THOSE 5** (his words: "that's the selection i will do, not the entire quran
   or hadith"). He may name his own item outside the 5. The agent never picks.
C  SCRIPT (agent draft → author approves): 40 s, 4 beats per CHANNELS_PLAN.md spec
   (scenario 0–5 / THE WORD + exact source card 5–13 / explanation 13–32 / WARNING 32–40) · EN + ML ·
   D250 no recitation (narration of meaning only) · comfort-first, NON-ASSERTIVE · source cited exactly
D  PRODUCE (mechanical — agent runs, D367-exempt):
   base    = Template B engine (utilities\lesson_shorts_template_b.py — offline, 1080×1920@60, 7
             palettes rotate by weekday D244; per-episode content script lesson_shorts_<slug>.py —
             the ubu_al_amal pattern)
   freshness = author T929: "shuffle design on different days so that viewer get freshness in not
             only in topics but visual as well" → D244 weekday palette rotation (ALREADY LIVE) +
             WEEKLY layout/motion variant (engine already supports type/slide/fade + card positions)
   bake-off = 12-08 (author: "tomorrow we will pick one topic and try with different style and pick
             one"): after his pick from the 5, the SAME episode in 2–3 styles (Template B / hyperframes
             / Blender 3D) → his pick LOCKS the base style
   2D-rich = hyperframes skill (HTML→video: kinetic type, overlays, ~450 blocks — no 5090)
   3D hero = Blender MCP (live in this session)
   special = ComfyUI + anime LoRA / MiniMax H3 (the "cool" lane for longer stories; author runs — D192)
   audio   = Mode B ambient (ControlFoley, D041 no music) OR Voice Studio narration (D239) — per episode
   font    = GATE (open since D228): Arabic script needs a font in D:\models\vsCodeMcp\fonts\ (engine
             override path, lesson_shorts_template_b.py:63-67). VERIFIED 12-07: fonts\ = README only,
             NO arabic system font. Shipped ubu used romanized transliteration (safe default).
             Author call: fetch Amiri (SIL OFL, free) or stay romanized.
E  PACKAGE (agent): master 40 s + 2×20 s cuts + ffprobe verify (D240) → data\daily\<date>\ →
   author uploads (8 accounts — his action, D250 handle learnhadithAndQuranDaily)
```

**Verification (author: "we need to run it again to verify things") — DONE 12-07:**
- **RE-RUN PASS:** `lesson_shorts_ubu_al_amal.py` — 2880 frames @ 60 fps, EXIT 0,
  `data\refanim\ubu_al_amal.mp4` (1.64 MB, fresh 12-07 23:40). Engine + ffmpeg + fonts + encode =
  GREEN. The channel went silent 11-26 on SELECTION + UPLOAD, not the engine.
- **Ledger + interval rules + TOP-5 selector: BUILT + SELFTEST 8/8 PASS** (lesson_ledger.py; his
  exact overlap case 7:25-28→7:23-27 covered).
- Remaining human gates: B (his pick from the 5) · D audio + font + lane choices · E upload.

### 2.2 ARCHITECTURE VERDICT (author's question: "java interval program as api? hosted + db? free
hosting? what's overkill, what's overengineering?") — senior call, recorded D393:

| Layer | What | Verdict |
|---|---|---|
| **L0 TRUTH** | `data\lesson\ledger.jsonl` — a versioned TABLE (date/type/verse_ref/surah/ayah_from/ayah_to/source/context/title/file/status) in the repo; git + 22:30 → GitHub | **RIGHT-SIZED.** JSON = zero-decay format; ~1000 rows in 2 years = trivial; durability = the git pattern we already run (the 2026-10-14 wipe lesson) |
| **L1 RULES** | `lesson_ledger.py` — knobs + overlap math + scorer + TOP-5 + CSV export + self-test (stdlib only) | **The "interval program" he asked for** — rules are DATA + MATH, not language; portable as-is into the Java service |
| **L2 API (his Java) — BUILT 12-08 (D394)** | `services\lesson-api\` — Spring Boot **4.2.0** + JDK **25 LTS** (both verified on this machine), port 8090, thin REST over the same contract: `GET /api/candidates?context=&n=5` · `POST /api/episodes` · `GET /api/episodes?since=&type=&ref=` · `GET /api/stats` · `GET /api/episodes/export.csv` · `GET /health` | **Author's call (D394): "why cant u do it in java itself?"** — BUILT, not "optional later". `mvn test` **6/6 PASS** (parity w/ Python selftest) · REST smoke test GREEN (TOP-5 identical to Python CLI; live gate verified: POST 2:286 → drops from next TOP-5 with "same-context recent -1.0"). Runs: `mvn spring-boot:run` or `java -jar target\lesson-api.jar` (22.5 MB) |
| L3 access/deployment | **Tailscale = the deployment layer (D394, author's workstation angle)**: PC = always-on workstation; phone/laptop reach `:8090` + the DSH GUI over the tailnet — private, unlimited, zero free-tier limits | **Deployment, not architecture** — "lets always think from that angle" (author, standing design rule). Free cloud (Render/Railway/Fly) = fallback ONLY for PC-off days. Tailscale 1.106.4 install in progress this night (MSI 1603 in-session → setup .exe retry → worst case = author's 30 s click in the morning) |
| Overkill | **MongoDB** (fixed rows + a second service to run/host), microservices, queues, k8s | **CUT** — scale math: 365 episodes/yr → ~1000 rows in 2 years; even SQLite handles millions |
| Underkill | bare xlsx as the system (no schema, no concurrency with the agent, no history, merge hell) | **A view, never the truth** — CSV export provided for his eyes |

Longevity ("till life ends in sha allah"): durability = format stability + redundancy + ONE source
of truth. JSONL-in-git gives all three with zero new ops. If ever outgrown: JSONL → Postgres (same
SQL semantics) is a 1-week task at this scale — **buy reversibility, not scale you don't have.**

### 2.3 Ladder (unchanged — CAREER.md GOAL)
50+ total uploads + 5 Jaisal-Cut videos → Angular → job > 11 LPA by March 2027 (Eid al-Fitr).

## PHASE 3 (after 2) — workflow/efficiency reconstruction

- One FINAL per shot: every A/B loser gets `SUPERSEDED by X + verdict` in `docs\RUN_QUEUE.md` same turn.
- Memory consolidation (29 files → 7 live + `project-memory\archive\` + index) — author's word only (D367).
- Standards enforced, not re-decided: `WORKFLOW_BUILD_STANDARD.md` · `MINIMAX_H3_R2V_PROMPTING_GUIDE.md` ·
  D192/D367/D131/D041/D281 · H3 route table (PROJECT_STATE.md 2026-11-30) = single source of truth.

## STANDING (unchanged, all GREEN verified 2026-12-07)

RAG 06:00 (0) + RAG 17:30 (0) + Batch 06:00 (0) + MdDailyCommit 22:30 (0) + BraveCDP logon · D192 · D367 ·
D131 · D041 · D281 · local-first 5090, zero-credit · brain = Qwen3.8-27B Heretic @8108 (dropdown-selected;
no pinning) · writer = Gemma4-31B QAT @8106.
