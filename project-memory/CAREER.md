# CAREER.md — the author's whole career plan, in one file (single shared source of truth)

**Created 2026-11-19 (D251).** In this repo the user is referred to as **the author**
(also **narrator**). His real name is deliberately NOT recorded here: the film
project's lead character "Jaisal" is based on him, and using his name in this repo
makes future AI-film sessions confuse the CHARACTER with the USER. Rule: film work =
character "Jaisal" (the on-screen lead, his story); the user = **author / narrator**.

**PURPOSE:** any chat — in any state, with no history — reads this file first and
understands ① who the author is, ② his actual levels, ③ his INTENTION behind his asks,
so prompts are never treated as isolated one-offs. This file is a **2-minute index +
state snapshot**. Deep detail lives in the pointer files at the bottom; when detail
changes, update the relevant pointer file AND the CURRENT STATE block below.

**MAINTENANCE RULE (agent):** whenever career state changes (application sent,
interview, decision, pivot, milestone, new project), update the `CURRENT STATE`
block in the SAME turn. This file must never lag reality.

---

## WHO

The author, 27, Kerala. BTech CS (GPA 7.61, Tier-3 college — not IIT). **5-year Java
developer** (Capgemini 3.3 yr + Infosys 1.1 yr, service-based). Codes with AI agents.
**Quit 2026-11-06 — with an Accenture offer in hand, DECLINED it** ("im not going
to settle") — a CALCULATED risk, 6.5 L already invested in the AI rig. Cash runway
~6–8 months (to April–June 2027). Prays 5×/day; "mediocrity is not accepted in
islam"; anchor phrase: "with the help of Allah".

**The trait:** "ambitious and lazy syndrome" — burst-type worker (hyperfocus on
what's interesting, low default otherwise). Plans must be designed **FLOOR +
SPRINTS**: a small non-negotiable daily floor carries the lazy phases; lock-in
sprints ride the bursts. The enemy is decision fatigue + no floor, not laziness.

## INTENTION — what his asks are really about

Every ask in this project maps to one of these four lives. Read the ask through
this lens before acting:

1. **The film (soul line):** the Jaisal project (two-timeline Kerala football film,
   his story), his-story short film, kids' cartoon, content backlog. Bespoke AI
   video (Krea2 refs → MiniMax H3). This is ALSO his interview portfolio — the
   pipeline is a real distributed system (model serving, VRAM management, job
   queues, orchestration). **One body of work, two payoffs: the film AND the job.**
2. **The content operation (new engine, from 2026-11-25):** 4 channels —
   ① learnhadithAndQuranDaily (EN+ML, daily 40 s hadith/Quran EXPLAINERS tied to
   current affairs, always-warning beat, NO recitation audio = copyright — D250)
   ② pradhana_prashnam (punchline-first issue explainers, news-scraper fed)
   ③ Football Talkies (tactical-lite shorts, XG/shot data) ④ Jaisal Cut (his art).
   "First one is for becoming better muslim, other two are for revenue."
3. **The job (deadline: remote offer > 11 LPA by March 2027):** Java + Spring +
   **Angular** + AI-pipeline-as-differentiator → GCC/Europe/US-remote.
4. **The daily habits:** Quran/Arabic from scratch (can't read the script yet)
   + body (pushup ladder). The salah rhythm PROVES his daily-consistency capacity.

## LEVELS — where the author actually is (be honest with these)

- **Java/Spring:** 5 yrs enterprise service work — strong "HOW", weak "WHY"
  (diagnosed 11-12: "i know the how, not the why" — senior interviews probe why).
- **DSA/LeetCode:** NEVER did LeetCode. Knows the basics; anti-pattern =
  "on the verge of completing the task rather than learning by it". Needs
  pattern-recognition (trigger → skeleton → new problem). Spine = **NeetCode 150**.
- **Frontend:** starting from zero. Track decided 11-12: **Angular** (job postings
  show Java+Angular; React = fallback for US/product). Project = the film-pipeline
  "guide UI" (Angular + Spring Boot over ComfyUI).
- **AI/LLM pipelines:** STRONG differentiator — he runs a real production rig
  (RTX 5090, ComfyUI, local Qwen, RAG news system, TTS app, 4-channel pipeline).
  Profile to sell: **"5-yr enterprise Java + hands-on AI pipeline builder."**
- **Arabic:** cannot read the script (learned before, forgot). Restarting from
  letters/joining → Juz Amma. 30–45 min/day.
- **Body:** 60 kg / 175 cm, lean. 20 max consecutive pushups (not a noob).
  Pushup ladder 20→100, 5 training days/wk (Mon+Thu fasting = off).
- **Consistency:** the "1 month on, 6 months off" pattern is the disease; the
  one-line daily check-in is the cure (the floor).

## CURRENT STATE — updated 2026-12-25 (deep-check day)

- **DEEP CHECK DONE (`docs/CAREER_ASSESSMENT_1225.md`, 12-25):** arsenal scored
  on money-fast / job-transfer / soul. Strongest income lever = **product-ads
  service** (H3 product replacement + Product Text Restore v1.2.0 verified
  12-25: CPU-only, MIT, 76 KB zip, SHA-256 published, queue F1 PARKED — demo
  reel = only gap). Strongest job asset = **RAG pipeline** (needs one clean
  public demo repo). LeetCode floor recommendation: **start 1/day NOW in
  parallel** (March 2027 deadline — DSA cannot wait for channels to "feel
  done"); Angular guide-UI sequenced after CH2 Ep1 (12-27). Ear fork PARKED;
  benchmark FROZEN; movie Jan 5 re-scoped to trailer/short. Author's chosen
  sequence otherwise kept.
- **RAG 12-25:** morning pass (pwsh-5) stalled silently in first tier
  (fetch_reddit, 5 CPU-s in 2 h, 32-byte log) — killed, restarted unbuffered
  (pwsh-14). Timeout wrap on first tier = pending fix, interviewable.
- **MOVIE DATE: Jan 5 -> Jan 10 proposed (author 12-25, UNCONFIRMED).** Guide
  written: `docs/MOVIE_PRODUCTION_GUIDE.md` (8 stages, one tool per stage).
  Verified: CH2 scripts ready, movie 6 scenes defined, LoRAs v3 LOCKED, H3
  EN audio-ref technique found live (`ref_audios` + `<Audio j>` — UNTESTED),
  TTS Suite = consistency fallback. NOT verified: movie `episode1/` script
  state, screenplay/design spec beyond CH2 Scene 1, A13 360 unrun. Gates:
  Ep1 ship 12-27, audio+360 gates 12-30, Jan 10 = trailer/short.

## CURRENT STATE — updated 2026-12-08 (00:3x)

- **CHANNEL ① ENGINE — JAVA DELIVERED (D393 + D394, 12-08 00:3x):** selection contract (TOP-5 → he picks 1) + ledger (his columns, git-versioned) + interval program now exist in **BOTH** languages: `utilities\lesson_ledger.py` (agent CLI, selftest 8/8) **and** `services\lesson-api\` — **Spring Boot 4.2.0 + JDK 25 LTS** (author: "why cant u do it in java itself?" — Java is his interview stack; the service is portfolio-grade and his to own). `mvn test` 6/6 PASS (incl. his overlap case), REST smoke test GREEN, TOP-5 parity with the Python CLI proven. **Workstation rule (author, standing design principle):** PC = always-on workstation controlled from phone/laptop — **Tailscale = deployment layer** (install in progress; worst case his 30 s click tomorrow) — "lets always think from that angle". Tomorrow (12-08 day): **he picks 1 from the live TOP-5 → STYLE BAKE-OFF (Template B / hyperframes / Blender 3D) → his pick locks the base → first ① upload (0→1).**

- **LEETCODE SEQUENCING (author, 12-08 07:0x, D395):** "not starting leetcode now ... once i set up the 2 channels running and we are working on the 3rd channel, i will start on the leetcode prep at that time, because otherwise i will be tangled with so many things and no real progress" → sequence: **① ①-live → ② running → ③ working → LeetCode 1/day + Angular → job > 11 LPA by March 2027**. "from today onwards i want to learn, im starting my engineering journey ... now its time to get serious" (31 days off since resignation) → continuous low-dose learning inside the real work, not a separate block yet.
- **TAILSCALE WORKSTATION LIVE (12-08 06:3x):** PC `workstation` (100.79.63.48) + phone `motorola-edge-50-neo` (100.67.226.92) both on his tailnet (console screenshot confirmed by him) · **phone → PC Java API PROVEN** (`http://100.79.63.48:8090/api/candidates` → his 5 responses on the phone) · `tailscale serve` (HTTPS GUI access) = his ONE remaining click (console activation link delivered) → then DSH GUI reachable from phone = the remote image-approval loop (D367: I show options, he picks).

## CURRENT STATE (2026-12-07 23:5x)

- **CHANNELS RE-SCOPED (author, T928, 12-07 23:3x):** **0 uploads across all 4 channels** as of 12-07.
  ① learnhadithAndQuranDaily = **THE daily automation anchor** ("the fully automated channel") —
  agent spec: world/India conditions + Islamic calendar → NON-ASSERTIVE COMFORT verse/hadith/interesting
  Islamic-history story (comfort to the affected — Palestinian kids, Assam Indian Muslims, people with a
  bad day); 2D/3D upgrade over "simple vector manner"; longer story = ComfyUI + anime LoRA + MiniMax
  ("which will be cool") — full stage contract = RECONSTRUCTION_PLAN.md §2.1.
  ② pradhana_prashnam = **author-script-driven** ("can work with author's script"), shares ①'s 2D/3D skills.
  ③ Football Talkies = **SHELVED** (manual effort > expected; tactical automation impractical — proper plan
  next month; F2 re-cut stays delivered+closed). ④ Jaisal Cut = **movie-only lane** (the S1/film track —
  RECONSTRUCTION_PLAN Phase 0). **Order: one channel at a time, ① first — no bombardment (author).**
- **CHANNEL STATUS verified 12-01 (agent):** Ch1 = videos built 11-25 + 11-26 only (idle since; upload + 8-account status UNVERIFIED — author to confirm) · Ch2 = 3-layer feed ran 11-22 → 12-01 (10 days of material) but first script unstructured (2.2 open since 11-19) · Ch3 = understat store never created (3.1 not done); Remotion football explainer 12-01 (D317) → "REACHABLE content" direction (2D flat). Pending author gates: Thames short verdict · Reddit post (he posts) · Ch1 upload/account confirmation.

- **12-01 RE-PRIORITIZATION (author): TWO-WEEK CHANNEL-STABILIZATION WINDOW before job-market prep** — "mind you i need to be back on the job market, so im giving 2 weeks time before start preparing myself for jobs, and leetcode .. insha allah im taking things slowly putting trust in allah." → ~2 weeks from 12-01 (→ ~12-15): content channels get stable (football / pradhana_prashnam / learnhadithAndQuranDaily — the D258 December 3-channel target); **then the job-market + LeetCode/NeetCode floor resumes** (JOB_PREP.md spine). His own pacing words recorded verbatim: "taking things slowly putting trust in allah" — the 2 weeks are HIS explicit buffer, not a slip.
- **GOAL RE-CONFIRMED + SEQUENCING MADE EXPLICIT (author, 11-23):** "i have to land a job by eid or ramzan 2027 … slow and steady. but before that i must upload atleast 50+ videos, complete 5 videos on jaisal cut". **The order is now: ① content deadline FIRST — 50+ total video uploads + 5 completed Jaisal-Cut videos → ② THEN Angular learning + interview-prep start "in upcoming days" → ③ job by Eid al-Fitr / Ramadan 2027** (Eid ≈ mid-March 2027, Ramadan starts ≈ 7 Feb — the Feb–March 2027 window; matches the existing "remote offer > 11 LPA by March 2027" target). Angular = the frontend track (confirmed again — his words: "i m going to learn angular"); he also notes a little TS exposure comes naturally from watching the agent's workflow-code (fine as a glimpse — NO TS study required for the workflows; see 11-23 answer: workflow understanding stays UI-level, TS comes WITH Angular later).
- **SELF-REPORTED SLIP (author, 14:22):** "today 11/22/2026 and we passed our deadline
  to create base structure of the movie project, we havent started leetcode either."
  Two floors missed: ① film base structure (deadline 11-22 — episode1 asset/structure
  pipeline) ② NeetCode 1-problem/day floor (was due from Sat 11-21). Protocol applies:
  measure the streak not the outcome, shrink to half size, keep the floor.
  **Re-baselined (proposed, author to confirm):** film base structure = ONE 2-h block
  11-23 (not a multi-day scope — the structure = episode1 dirs + anchor/kit/shot
  inventory + the asset-naming convention, ~2 h of organizing what already exists).
  LeetCode = TODAY 30 min, ONE problem (two-pointer), then the 1/day floor resumes
  11-23. Content work (D258) still starts 11-24 unchanged.
- **Content timeline (author, 13:35, D258):** pipelines READY (built 11-19) ·
  **work starts Tue 11-24** (the online day — S.4) · **first upload Wed 11-25
  or later** (Channel 1 launches) · **all 3 channels (1 daily · 2 pradhana · 3
  football) ready/uploading by DECEMBER** · **Jaisal Cut = cinema slow-burn**
  (growth + art/film-festival track, own timeline — NOT in the December
  3-channel target). 11-21→23 = job prep only (D252); RAG job keeps running →
  stores accumulate through the gap.

- **Schedule set (author, 11:55, D252):** **Thu 11-19 + Fri 11-20 = pipeline
  build only** ("build the pipeline for ourself" — no Java in mind).
  **Sat 11-21 onwards = all job prep** — NeetCode **1 problem/day MINIMUM** (the
  floor), rest of the spine per JOB_PREP.md.
- **Today (author, 08:00):** heading to the WRITER chat to continue the film script
  (episode 1 — new beat: "dogs dig the past"; all details ready there; workflows
  built side-wise as items land). Then working the open items list.
- **Interview-prep blockage (self-diagnosed, 08:00):** mental block on interview
  prep → deliberate **environment design**: uninstalled the phone distractions,
  letting boredom force the return to prep/study mode ("its me vs me,
  psychological"). Same principle as the 10-30 relapse rule (environment design,
  not willpower). Floor unchanged: **1 NeetCode problem + the check-in**.
- **Job:** jobless since 11-06. Execution Day 1 = 11-12. **REVISED (11-19,
  D252):** Thu 19 + Fri 20 = pipeline build only (no Java); **Sat 21 onwards =
  NeetCode 1 problem/day MINIMUM** + all job prep (Angular / Spring why-how /
  scaffold fold in from then on).
- **Content:** 4-channel plan live (docs/CHANNELS_PLAN.md, D246–D250). **Ubu
  al-Amal shipped** (40 s, palette C, 2×20 s cuts). Daily uploads from **11-25**
  (7 palettes = one per weekday). Eng-degree video = blocked on user's script text
  + graphics. Takwir reference = layout-only (recitation audio OUT — copyright).
  Awaiting: handle spelling (`Dialy`→`Daily`?), Gmail (user), Arabic font (or
  after 11-24), football first match, eng-degree inputs.
- **Film:** episode 1 script FINAL v3 (user-confirmed 11-18); workflow-prep gate
  done (D227); pending tasks in PENDING_ITEMS.md.
- **Open items (single sheet: `docs\OPEN_ITEMS.md`, D254):** languages RESOLVED —
  channel 1 = EN+ML (8 accounts), football = **EN only**, pradhana = **ML** (needs
  a Kerala/Malayalam daily news source in the RAG job — agent). Remaining: Gmail
  (author) → 8-account bios · first football match (author) · day-2 topic (agent,
  11-20) · eng-degree script text + beat graphics (author) · Arabic font (11-24) ·
  X cookie refresh (11-27) · GCC relocation-OK vs remote-only (job).
- **Funds:** runway to ~April–June 2027 — covers the March target + the April–May
  hiring peak. "The bar is OUT-EARN the Accenture offer, not recover the 6.5 L."

## THE RULES (his own + standing)

- **CONTINUITY IS KEY** — "the most beloved deeds are the constant ones, even if
  small." Daily fixed blocks, small but constant.
- **Results lag input** — measure "did I do today's one thing?", not outcomes.
- **FRUSTRATION PROTOCOL** (standing instruction — surface proactively): when he
  sounds frustrated/discouraged, run the protocol: ① measure the STREAK, not the
  outcome ② "the day doesn't start from zero" ③ results lag input ④ shrink to
  half size, keep the floor ⑤ anchor: istighfar + "with the help of Allah"
  ⑥ "you're a burst worker — a lazy-phase valley, not a failure." Full text:
  LIFE_PLAN.md.
- **Body clock:** in bed by ~10:30 PM → 7 hrs → wake ~4 AM (fix the ONSET, not the
  wake). Fajr + Mon/Thu fast = the natural anchors.
- **Once a system is set up → it becomes maintenance** ("once i setup pipeline i
  can just guide") — the design goal for every project here.

## POINTERS (deep detail)

| File | What |
|---|---|
| `project-memory\LIFE_PLAN.md` | 4 pillars, cash, why he quit, trait, rules, frustration protocol, body clock, timeline, daily skeleton |
| `project-memory\JOB_PREP.md` | stack decision, 12-book triage (spine/multipliers/reference), Angular course decision, Spring why-how exercise, GCC/Europe reality, week-by-week plan |
| `project-memory\PENDING_ITEMS.md` | film-pipeline pending tasks (the morning 2 h) |
| `docs\CHANNELS_PLAN.md` | the 4-channel content operation (pipelines, formats, data sources) |
| `docs\GOAL_BRIEF_4CHANNELS.md` | self-contained brief of the content vision (for external LLM consultation) |
| `project-memory\DECISIONS.md` | D-registry (search D-numbers for context) |
