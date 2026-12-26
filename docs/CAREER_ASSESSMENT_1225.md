# Career Assessment — deep check of the arsenal (2026-12-25)

**Trigger (author):** "i know im jobless right, i have to improve and make a living
and then i want to start preparing and get a better job ... i want proper side
income and a job in IT industry, because its not that stable now, thats why im
putting this much effort on side income."

**Method:** every item checked against evidence on disk (verified / unproven /
parked), scored on three axes only: **(A) money-fast** (can it pay in <30 days),
**(B) job-transfer** (does it make the March 2027 remote >11 LPA offer more
likely), **(C) soul/learning** (film, faith, craft — kept, but not confused with
income). Source of truth for who he is: `project-memory/CAREER.md`.
**Recommendations are labeled as recommendations — the author decides (D367).**

## 1. Reality check (from CAREER.md, unchanged)

- 27, BTech CS, **5 years Java** (Capgemini 3.3 yr + Infosys 1.1 yr). Quit
  2026-11-06 with an Accenture offer **declined**. Runway **6-8 months
  (Apr-Jun 2027)**. 6.5 L already sunk in the AI rig — sunk, do not chase.
- Target: **remote offer > 11 LPA by March 2027** (Java + Spring + Angular +
  AI-pipeline differentiator, GCC/Europe/US-remote). March = 1 month of buffer
  before runway ends. That buffer is the whole game.
- Gaps that actually decide interviews: **DSA never done** (NeetCode 150 spine
  named, not started) · **frontend from zero** (Angular chosen) · Java "how not
  why" (senior probes). Nothing in the video arsenal fixes these three.
- Trait: **burst worker** ("ambitious and lazy syndrome") → plans must be
  FLOOR + SPRINTS, not 8-hour blocks. The salah rhythm proves daily consistency
  capacity exists.

## 2. The arsenal, item by item

### A. MONEY-FAST (income in <30 days, local, no paid tools)

**A1. Product-advertisement service: H3 product replacement + Product Text
Restore + Screenweaver shot lists — STRONGEST LEVER, NOT YET PACKAGED.**
- Evidence: Product Text Restore v1.2.0 verified today — release zip 76,470 B,
  SHA-256 published, MIT, **CPU-only, no models, OpenCV only**, author-measured
  10/10 shots in 1:45 min / 7.8 GB peak. H3 pack v0.4.0 already installed
  (58 nodes). Screenweaver index built today (`docs/FILM_TECHNIQUES.md`).
- Why it pays: every video model melts small print on packaging. Local
  Kerala/Indian e-commerce brands need AI product videos *with legible print*.
  This combination (generate → restore print) is a service almost nobody local
  offers, and it runs on hardware he already owns. Zero new downloads needed.
- Gap (the only gap): **no demo, no price, no outreach.** A service is a reel,
  a rate card, and 20 messages. Nothing else.
- Verdict: build ONE demo reel this week (own product mock, 3 shots, restored
  print). Then price and send. This is the runway bridge.

**A2. Malayalam narration / voiceover services — REAL, ONE GATE AWAY.**
- Evidence: VoiceStudio 0.6.3 installed, MCP live :3900, generation PROVEN via
  backend, Claude narration spec received (9 chunks, speeds 0.66-0.72, bed
  recipe measured). Best take so far: plain-text clone, 0 gaps.
- Gap: two reference clips (author records after Juma) → clone → calibrate L01.
  After that, narration is a repeatable service: YouTube creators, explainer
  channels, dubbing. Same pipeline feeds CH1/CH2, so the work is not wasted.
- Verdict: do the recording gate; the rest is assembly.

**A3. Channels (CH1 Learn Hadith + CH2) — SLOW REVENUE, REAL AUTOMATION.**
- Evidence: CH1 Java engine delivered (Spring Boot 4.2 + JDK 25, mvn test 6/6,
  phone-proven via Tailscale). CH2 Ep1 in flight for 12-27. 0 uploads as of
  12-07 (now fixing). Ad revenue needs scale + months; do NOT count it in the
  runway math. Value = daily floor anchor + automation practice + proof of
  shipping.
- Verdict: ship daily, judge by streak, not by views.

### B. JOB-TRANSFER (March 2027 offer probability)

**B1. RAG news pipeline — STRONGEST JOB ASSET ALREADY BUILT.**
- Evidence: fetch tiers (HTTP → engine → browser head → real-browser CDP),
  scheduled tasks with audit logs + single-instance guard, FAISS indexing,
  X/Reddit/Civitai/HF sources, 30+ days of real runs. This IS a distributed
  ingestion system: fallbacks, pacing, rate-limit handling, auditability.
  (Today's stall proved the point the other way: first tier hung silently —
  a timeout wrap is now a concrete, interviewable fix.)
- Gap: it lives in a private workspace with no external-facing README, no
  clean demos. An interviewer cannot see it.
- Verdict (recommendation): extract ONE clean public demo from it — "multi-tier
  web fetch with fallbacks + audit log" — GitHub repo, README, 10-min setup.
  That single artifact sells "5-yr Java + hands-on AI pipeline builder" better
  than any claim. Do this after CH2 Ep1 ships (late Dec).

**B2. lesson-api (Java/Spring) — DONE, EXTEND WITH ANGULAR.**
- Evidence: mvn test 6/6 PASS, REST smoke GREEN, phone → PC API proven.
- Gap: no Angular frontend yet (the "guide UI" project is the plan). The
  why-depth (Spring internals) is still thin — interview prep, not code.
- Verdict: Angular guide-UI after Ep1. It is the Java+Angular+AI-pipeline
  story in ONE project — the exact profile CAREER.md names.

**B3. Claude plate/sprite compositor + CH2 chain — PORTFOLIO STORY, NOT A JOB
SKILL BY ITSELF.**
- A local, model-free compositor that animates plates + sprites + captions is a
  genuinely interesting engineering artifact ("I built a deterministic video
  compositor"). Useful in interviews as a *systems* story; does not replace
  DSA/Angular.
- Verdict: keep building through Ep1; document it as a system, not as art.

### C. SOUL / LEARNING (keep, never confuse with income)

**C1. The movie (Jan 5 target) — HONEST SCOPE CHECK.**
- Jan 5 is 11 days out. A full film is not reachable; a **trailer/short built
  on the CH2 chain** is. The movie's real job is portfolio centerpiece +
  personal meaning. Recommendation: aim Jan 5 = a 60-90 s trailer/short that
  proves the pipeline end-to-end, full film follows after the job lands.
- **C2. Qwen4 Streaming Ear — PARKED RESEARCH.** Downloaded byte-exact
  (4,758,446,288 B). Ear = audio INPUT only, English-trained, Malayalam
  unmeasured, fork build on 8113 untested. No income, no job signal yet.
  Keep the file; do not chase the fork until A1 demo + B1 demo exist.
- **C3. 17-block benchmark — FROZEN, DONE AS RESEARCH.** A/B both trash;
  value was style knowledge. Do not reopen until Ep1 ships.
- **C4. Screenweaver index — DONE, LOW COST.** Shot-list skill feeds A1 and
  B3. Tails marked honestly; fetch on demand.

## 3. The sequencing problem (honest flag)

CAREER.md sequence: channels live → LeetCode + Angular → job. With a March 2027
deadline, **DSA cannot wait for channels to be "running"** — channels will
never feel done. Recommendation (labeled): start the **LeetCode floor NOW, in
parallel**: 1 problem/day, 20 min, NeetCode 150 order. It costs nothing from
channel sprints and it is the only gap with no other fix. Angular stays sequenced
after Ep1 (the guide-UI project needs the pipeline stable first).

## 4. FLOOR + SPRINTS (fits the burst trait)

**Daily floor (non-negotiable, ~45 min):** LeetCode 1 (20 min) + Arabic
30-45 min + pushup ladder + 1 channel upload (CH1) or one Ep1 task.
**This week (sprint 1):** record 2 reference clips → calibrate L01 → build the
A1 product-ads demo reel (3 shots, restored print).
**Late Dec (sprint 2):** CH2 Ep1 ships 12-27 → B1 public RAG demo repo →
Angular guide-UI kickoff.
**January (sprint 3):** trailer/short (movie proof) + LeetCode 40+ problems
accumulated + applications start in earnest. Job target March 2027 stays real.

## 5. What NOT to do

- No paid tools/plans (author's standing rule) — A1/A2/B1 all run locally.
- No new big downloads before the A1 demo exists (bandwidth + focus).
- No reopening the benchmark or the Ear fork until Ep1 + A1 demo ship.
- No counting channel ad income in runway math.
- No 8-hour plan days. Floor first; sprints ride bursts.

## 6. Bottom line

He is not starting from zero: a proven Java service, a real ingestion system, a
working narration pipeline, and an H3 rig are already built. The missing pieces
are **packaging** (one demo reel, one public repo) and **the three interview
gaps** (DSA floor, Angular, Spring why). The product-ads demo is the fastest
cash bridge; the LeetCode floor is the highest-leverage job move. Everything
else is either soul work or research — valuable, but it must not eat the floor.
