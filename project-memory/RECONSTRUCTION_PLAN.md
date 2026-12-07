# RECONSTRUCTION PLAN — one phase at a time (created 2026-12-07 22:45 IST, T926)

**Author instruction (T926, verbatim core):** "FIRST OF ALL WE NEED TO RECONSTRUCT THE WORKFLOW AND IMPROVE THE
EFFICIENCY OF OUR PROJECT BECAUSE THE CURRENT SETUP HASN'T DELIVERED ANYTHING IN MONTHS. LETS KEEP THE POINTS IN
A FILE AND WE WILL USE FEW ITERATIONS TO WORK ON THAT ALONE AND THEN I WILL BACK TO THE S1 TRACK… WE HAVE 4
CHANNELS SETUP BUT 0 UPLOADS TILL NOW… RAG MISSES THE THINGS… I NEED AN AGENT WHICH WILL DO THIS [deep-dive spec]…
I HAVE APPLIED SIMPLE DESIGN, YOU CAN SUGGEST A BETTER [ONE]… LETS DO THIS ONE ALONE, AND THEN WE WILL DO THINGS
ONE BY ONE. WE HAVE A LOT OF THINGS TO COVER."

**Rule of engagement (this phase):** ONE phase at a time. A phase closes only when its deliverable is ON DISK +
committed (D131). No phase drift. S1 stays parked with its full state in memory (Phase 0 below) — resuming it
needs zero re-discovery.

---

## PHASE 0 — S1 track (PAUSED, fully resumable — state verified in memory 2026-12-07)

- **Final file:** `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\motion\test_h3_race3_S1_pika_flex.json`
  - prompt node 138 = **3952 chars** (author's station standard: Reference role + Features to follow exactly +
    targeted exclusion + 3-beat event curve + beat-synced soundscape + D041 verbatim), **WIRED to r2v (link 279)**,
    verified by file read-back
  - **8 native groups** + clean 40-node layout + seed randomize + duration a=10 (243 frames) + refs
    `QWEN21_JAISAL_00007.png` (P1 kit) + `jaisal_face_ref.png` (P2 face)
  - **validate_workflow = 0 errors / 0 warnings, 39/40 converted** (40th = UI-only MarkdownNote — expected)
  - continuation rig (14 nodes, S1→S2→S3 chain) in its own group, labeled INERT for clip 1
- **Author's 3 pending decisions (D367, his call):** duration 5 s / 10 s / 15 s · keep/remove continuation rig · RUN + JUDGE
- **Handoff (unchanged):** close stale tabs → fresh tab → 2-line check (prompt visible in READ ME group; REFS group
  shows P1 sheet + P2 face) → ONE CLICK → 10–20 min base pass → judge against `test_h3_race_15s_00001_.mp4` (his bar)
  → finalize only on a passing take (+15–25 min)
- **Resume point:** this file + `CURRENT_TASK.md` T924/T925 entry (commit `3eb2580`) + `docs\RUN_QUEUE.md` Batch 2
- **Blocked on author (unchanged):** `mediapipe_face_fp32.safetensors` · Malayalam WAV + word-exact transcript ·
  7 asset copies (Batch 5) · 6-shot final call

## PHASE 1 (NOW) — RAG effectiveness: the DEEP-DIVE AGENT

### 1.1 What RAG is, how it was built (fundamentals — the answer to "how did we build it")

Built 2026-10-25 (D194) to replace "load all MD at once". Pipeline, exactly:

```
FETCH TIERS (fetch_news.py)                STORE                     INDEX                    QUERY
X: 15 handles + 18 keywords    ─┐         rag\news\*.md  (1 item = 1 file)
Reddit: top + NEW + 6 search   ├──────────►  rag\news\logs\ (audit) ──► chunk (recursive split)
   terms, depth = stealth head  │           rag\news\logs\audit.log    → embed (all-MiniLM-L6-v2, CPU)
   :9223 or real Brave CDP      │           (START/END pairs)          → FAISS-cpu store (news.faiss)
   :9222                        │           skips.log (audited no-ops)      │
HF + Civitai + Reddit depth    ─┘                                             ▼
   (orchestrator: daily.py: audit markers, single-instance guard;
   bat: python -u unbuffered, ASCII+CRLF; triggers: 06:00 / 17:30 Windows tasks)
QUERY = rag\.venv\Scripts\python.exe rag\query.py "<keywords>"  → FAISS top-k over news + project MD
```

**Why it misses (measured root causes, not vibes):**
1. RAG = **broad discovery** (title + snippet, per-item caps, pacing limits). It never fetches the FULL post +
   comments, never follows links, never synthesizes usefulness. Those four = the **agent layer — missing**.
2. **No review loop:** digest written ≠ looked at. The details fetched are not looked afterwards (author T926).
3. Discovery set is fixed (handles + keywords in `rag\config.json`); unknown creators surface only when the author
   finds them by hand and saves them (the Ashmotv + ComfyReel pattern — worked, but manual).

**This is EXACTLY the classic RAG → Agentic RAG gap (verified against the author's link, HF agents-course Unit 2
"Building Agentic RAG Systems", 2026-12-07):** traditional RAG = single retrieval step + semantic similarity
(our current RAG); **Agentic RAG** = the agent autonomously formulates retrieval, critiques results, runs MULTIPLE
retrieval steps, then synthesizes (our missing layer). The author's 5-step spec below IS agentic RAG applied to
our source stack — the design is correct as given.

### 1.2 The DEEP-DIVE AGENT — stage contract (author's 5 steps + 4 industrialization additions)

Five stages, each with a fixed input/output contract (the "industrialized" part — a stage's output is the next
stage's input; no stage improvises):

```
A  DISCOVERY  (autonomous, 06:00/17:30 — EXISTING, unchanged)
   tiers → store → index → digest
   ➕ NEW (add-1): digest ENDS with a DEEP-DIVE SHORTLIST — max 5 items, machine-scored:
      (score = hits on H3/ComfyUI/workflow/LoRA/model/continuity/RGBMoCap keywords
       + carries an external link + not already deep-dived) + ONE line "why" per item.
      Attention budget: the author is asked about ≤5 items, never a 60-item list.

B  GATE (human — the "ask the owner" step, via existing 06:00/17:30 session reminders)
   ➕ NEW (add-2): reminder text extended: if the digest carries a shortlist → PRESENT IT
      (item + reason + source link) and ask: "deep-dive which of these? (Y/N/choose)".
      Cheapest gate possible: before work, not after.

C  DEEP-DIVE (agent, author-triggered — this is the new agent; runs in-session or as a subagent)
   STEP 0 ➕ NEW (add-3, PRECHECK): source session/cookie check with EXPLICIT failure surface —
      X: X_AUTH_TOKEN/X_CT0 set? stale? (stale = say so + the 2-min DevTools refresh recipe, never
      silent anonymous fallback — the D256 lesson) · Reddit: session cookie (valid to 2027-04-04) ·
      Civitai: browser head. Report the tier that will be used BEFORE fetching.
   STEP 1  FETCH (author's 2): best tier per source from the standing D202 ladder
      (plain HTTP → engine → stealth head :9223 → real Brave CDP :9222). Get the FULL post
      + the COMMENT SECTION (top comments = where the file links / usage notes live).
   STEP 2  TRAVERSE (author's 3): extract ALL links in post + comments (Civitai model page,
      HuggingFace repo, Pastebin, GitHub, Patreon, Drive, Ko-fi, Discord invite) → classify each
      (workflow / model / paper / page) → fetch each via its tier. BUDGET (add-4): depth ≤ 2,
      ≤ 10 fetches, stop on first whole-IP wall + log it (D202) — no rabbit holes, no silent loops.
   STEP 3  SYNTHESIZE (author's 4) — STANDARD REPORT, fixed format, written to
      `rag\deepdive\YYYY-MM-DD_<slug>.md`:
        (i)   WHAT IT MEANT — 3–5 lines, no fluff
        (ii)  WHAT'S IN IT — artifact list: name, exact URL, size where known, format
        (iii) USEFULNESS — mapped to OUR lanes explicitly: movie / 4 channels / ad-making
        (iv)  DOWNLOAD PLAN — per artifact: browser one-click (small) vs curl retryable (large):
              `curl -L -C - -o <dest> <url>`  (resume-safe)
              status: `Get-Item <dest> | Select-Object Length`  vs  `curl -sI <url> | findstr /i content-length`
              (the established RGBMoCap batch pattern: resume, sha256 verify, quota auto-retry)
   STEP 4  PERSIST (add-5, the "documented once = documented forever" close):
      report committed (D131) + added to the RAG index → any future session can query
      "deepdive <topic>" and find it. The "did this countless times, documented nowhere" loop is
      closed structurally, not by discipline.

D  DECIDE (author, per artifact — D192/D367): browser or curl · GO / NO-GO
E  ACT (author executes, or agent on explicit GO): download → sha256 verify → store → memory line
```

### 1.3 Phase-1 deliverables (close = all on disk + committed)
1. `rag\deepdive\` dir + the STANDARD REPORT template (section format above, verbatim skeleton).
2. Digest shortlist logic: `fetch_news.py` (or `daily.py`) appends the scored ≤5 shortlist + reasons to the
   digest tail; state file `rag\state\deepdive_done.json` (already-deep-dived ids, so it never re-asks).
3. Both DSH session reminders (06:00 / 17:30) updated via `schedule_update`: present shortlist + Y/N question.
4. PRECHECK + TIER-MAP cheat-sheet inside the template (cookie recipe per source, ladder per source) — so the
   agent never re-derives what D256/D278/D279 already proved.
5. **First live run:** author picks ONE real post (e.g., one he'd have found by hand this week) → full A→E chain
   end-to-end → the report is the test artifact.

## PHASE 2 (after 1) — 4 CHANNELS: 0 uploads → concrete delivery floor

- **State (author, 12/07 22:37):** 0 uploads across all 4 channels as of 12/07; ~1 h 45 min to 12/08.
- Lanes (from `docs\CHANNELS_PLAN.md` + CAREER.md): ① learnhadithAndQuranDaily = daily anchor (pipeline ready,
  most shippable) · ② pradhana_prashnam = news-driven (today's digest = raw material) · ③ Football Talkies =
  waiting BAR vs ATM (F2 Chelsea re-cut already CLOSED: P1 78.00 s + P2 77.87 s) · ④ Jaisal Cut = slow-burn film.
- **Floor proposal (author approves — D367):** ONE upload per channel per week, channel ① first (most ready);
  new fast path available this session = **hyperframes skill** (HTML→video: captions/overlays/title cards, ~450
  ready blocks) — channels ①②③ can ship without touching the 5090. Deadline ladder (CAREER.md): 50+ uploads +
  5 Jaisal-Cut videos → Angular → job > 11 LPA by March 2027.
- Concrete per-channel first-upload plan = its own iteration (one at a time, per author's order).

## PHASE 3 (after 2) — workflow/efficiency reconstruction

- One FINAL per shot: every A/B loser gets `SUPERSEDED by X + verdict` in `docs\RUN_QUEUE.md` same turn (mechanical).
- Memory consolidation (29 files → 7 live + `project-memory\archive\` with index) — author's word only (D367).
- Standards already in force and to be enforced, not re-decided: `WORKFLOW_BUILD_STANDARD.md` (10-item bar) ·
  `MINIMAX_H3_R2V_PROMPTING_GUIDE.md` (prompt shape) · D192/D367/D131/D041/D281.
- H3 route table stays the single source of truth for any base choice (PROJECT_STATE.md, 2026-11-30).

## STANDING (unchanged, all GREEN verified 2026-12-07)

RAG 06:00 (result 0) + RAG 17:30 (result 0) + Batch 06:00 (result 0) + MdDailyCommit 22:30 (result 0) +
BraveCDP logon tier · D192 (author runs) · D367 (no creative decisions) · D131 (same-turn commit) ·
D041 (no music, verbatim) · D281 (live tree = E:\comfyUi_latest) · local-first 5090, zero-credit ·
agent brain = Qwen3.8-27B Heretic @8108 · writer = Gemma4-31B QAT @8106.
