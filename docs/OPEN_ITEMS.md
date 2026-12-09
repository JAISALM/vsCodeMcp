# OPEN ITEMS — single sheet (2026-11-19, D254: "lets prepare the items properly")

One authoritative list — per channel + shared, each item with an owner
(**author** = you, **agent** = us). Done items: strike through + date. This
replaces the scattered open-questions sections (they now point here).

## TIMELINE (D258 — author 11-19: "keep these pipelines ready … start the work from nov 24th … first uploads from november 25th or later … by december ready with 3 channels")

| When | What |
|---|---|
| Thu 11-19 + Fri 11-20 | pipeline build only (D252) — **DONE** (daily builder · pradhana 3-layer feed · football fetcher) |
| Sat 11-21 → Mon 11-23 | job prep only (NeetCode 1/day min — D252) · RAG job keeps running → stores ACCUMULATE (more pradhana material by 11-24) |
| Tue **11-24** | **CONTENT WORK STARTS** (also the online day — S.4; Arabic font + ControlFoley TC-V2A available — S.3) |
| Wed **11-25** or later | **FIRST UPLOAD** — Channel 1 launches (Ubu day built, C_amber) |
| **by December** | **all 3 channels (1 daily · 2 pradhana · 3 football) ready/uploading** |
| **Jaisal Cut** | **slow-burn, OWN timeline** — cinema + growth + art/film-festival if needed ("give some time") — NOT in the December 3-channel target |

## CHANNEL STATUS — verified 2026-12-01 (against the D258 "by December" date)

- **Ch1 learnhadithAndQuranDaily:** videos built for **11-25 + 11-26 only** (`data\daily\`) — idle since. Upload status + Gmail/8 accounts (1.1) unverified — **AUTHOR TO CONFIRM**.
- **Ch2 pradhana:** 3-layer feed ran **every day 11-22 → 12-01** (10 days of digests accumulated) · X cookies re-copied 11-26 ✓ — but **first script still unstructured (2.2 open since 11-19)**.
- **Ch3 football:** understat store **never created** (3.1 match pick never happened) · 12-01: Remotion football explainer rendered (D317) — author verdict "good simple items, not complex" → direction = **REACHABLE content** (2D flat, not 3D).
- **ACTIVE WINDOW (author 12-01 re-prioritization): 2-week channel-stabilization 12-01 → ~12-15** before job-market/LeetCode resumes. 50+ upload goal (11-23) = the measure of stabilization.

## Channel 1 — learnhadithAndQuranDaily

Handle = **@learnhadithAndQuranDaily** (FINAL, D253). Launch Wed 2026-11-25.

| # | Item | Owner | Status |
|---|---|---|---|
| 1.1 | Create the fresh Gmail → then 8 accounts (EN+ML × IG/YT/FB/X) | author | **12-08 (author): YT/IG/FB (EN+ML) READY · X account + both profile pictures PENDING (one by one — X first)** |
| 1.2 | Arabic calligraphy font into `fonts\` (or after 11-24 — D228) | author/agent | open |
| 1.3 | ~~Day-2 topic~~ **BUILT 11-26** (`data\daily\2026-11-26\`) — day-3+ NOT built (channel idle since) | agent | done 11-26 — resume on 12-01+ confirmation |
| 1.4 | Bio/profile copy for all 8 accounts (EN + ML) — once Gmail exists | agent | blocked on 1.1 |

## Channel 2 — pradhana_prashnam (ML — final, D254)

Tone: interesting Kerala news + social issues + simple-yet-effective humor.

| # | Item | Owner | Status |
|---|---|---|---|
| 2.1 | ~~Kerala/Malayalam daily news source~~ **BUILT + LIVE (2026-11-19, D255)**: `rag/fetch_kerala.py` (manorama/news18/keralakaumudi, 51 headlines verified) → `rag/pipelines/pradhana_kerala/` — wired into the daily job | agent | **done 11-19** |
| 2.2 | First script — **FORMULA NOW KNOWN (D257): simple solution to a problem people think about, that's NOT easy in practice** (domains: corruption/study/culture; evergreen, news = optional seasoning) | author → agent | **AUTHOR'S SCRIPT (12-09, D413: "i will write and deliver it to you") — agent picks it up at S3** |
| 2.3 | ~~Platform name spelling~~ **RESOLVED 12-09 (D413): `pradhaana_prashnam`** (author: "exact meaning of malayalam") | author | **done 12-09** |
| 2.4 | FB/IG session cookies for a FB/IG hot-tier (same 2-min DevTools copy as X: their `session`/auth cookies) — X hot-tier already live (D256, cookies **re-copied by author 2026-11-26** — verified live 11-27, X sessions last ~30 days → next refresh ~late Dec) | author | open (you, optional — X carries the "talk" layer until then) |

## Channel 3 — Malabar Baller (EN — final, D254) — **SHELVED 12-09 (author: "channel 3 is not football talkies… we abandoned that channel for now, and the channel name is malabar baller — focus on production items and deliverables")** — resume point: `session_tmp\channel3_reconstruct_brief_2026-12-09.md`

Animation = Layer-1 PIL tactics board from understat/fbref data (D253).

| # | Item | Owner | Status |
|---|---|---|---|
| 3.1 | First match pick (Madrid/Barça/CL) + 3-player narrative | author | open (you) |
| 3.2 | ~~XG/shot data fetch~~ **BUILDER BUILT (D255)**: `rag/fetch_football.py` (understat `--list/--league/--match` → `rag/pipelines/football/`); parsing verified on the first real match | agent | builder ready — run on 3.1 |
| 3.3 | PIL tactics-board renderer (pitch + dots + arrows + XG callouts) | agent | open (build alongside 3.1) |

## Channel 4 — Jaisal Cut

Your art lane — no agent pipeline beyond the existing Krea2/ComfyUI character
work (char1/char2, identity-edit v1.2). —

## Film — Episode 1 (Jaisal project)

| # | Item | Owner | Status |
|---|---|---|---|
| F.1 | Script continuation — "dogs dig the past" beat (writer chat) | author | in progress |
| F.2 | Per-beat workflows built side-wise as script lands | agent | waiting on F.1 |

## Engineering-degree video (`data\eng_degree\`)

| # | Item | Owner | Status |
|---|---|---|---|
| E.1 | Final script TEXT (the Whisper transcript was garble — standing rule: script text from you) | author | open (you) |
| E.2 | Per-beat graphics (images) for the beats you supply as visuals | author | open (you) |
| E.3 | Compose WITHOUT ComfyUI — Template B + ffmpeg (cards/placement/transitions/narration/cuts) | agent | ready when E.1+E.2 land |
| E.4 | (Only if a beat has no graphic and we must GENERATE one → ComfyUI, you queue — D192) | author queues | conditional on E.2 |

## Shared / cross-channel

| # | Item | Owner | Status |
|---|---|---|---|
| S.1 | Job prep from Sat 11-21 — NeetCode 1 problem/day MINIMUM (D252) | author | scheduled |
| S.2 | X session-cookie refresh (Brave DevTools 2-min copy) — **DONE 2026-11-26** (author re-copied; verified live 11-27 full timeline). Next refresh ~late Dec (X sessions last ~30 days) | author | ~12-26 |
| S.3 | ControlFoley TC-V2A install (after 11-24 — D228) | agent | 11-24+ |
| S.4 | ~~11-24 online day~~ **PASSED** (11-24 was the online day — model/font downloads were unblocked) | agent | **done 11-24** |
