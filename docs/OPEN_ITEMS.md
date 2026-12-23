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

## H3 Experiments + Model Benchmark (added 12-23 15:5x — full details inline, single source of truth per D254)

Full setup context: `docs/SETUP_H3_EXPERIMENTS_1223.md` · research: `session_tmp/zuanfilm_emulsion_research_1223.md` + `session_tmp/kentskooking_h3_research_1223.md`

| # | Item — WHAT IT IS (self-contained) | Why it exists / where it's used | Owner | Status |
|---|---|---|---|---|
| P.1 | **G1 refiner = Kijai H3 realism LoRA** `minimax_h3_open_regenerate_2k_refiner_rank_16_bf16.safetensors` — a rank-16 "open-regenerate" refiner sliced to the LATE MLP blocks (blocks 25+), for the **MiniMax H3 VIDEO lane**. Purpose: optional "less-AI" realism polish (skin/texture). Referenced in a **BYPASSED (OFF)** slot — subgraph node 338 `H3ExperimentsSelectiveLoRA` @0.6, σ 0.78→0 — in the 4 kentskooking Multi-Image-Flow files (E1 8-image loop / E2 audio-reactive / E3 Gemini auto-prompt + older copy). NOT a Krea2/portrait asset. File NOT on disk → those 4 workflows each fail validation with 1 known error (combo name must exist among 106 on-disk LoRAs); output is UNAFFECTED (slot is OFF). **Options: (a) download (size stated first, D518) · (b) repoint node 338 to any on-disk LoRA (author's pick) · (c) leave as-is — E4/E5 run clean today** | Unblocks E1/E2/E3 validation only | author (pick a/b/c) → agent (execute) | open — no rush (E4/E5 ready) |
| P.2 | **Zuanfilm Emulsion = film-stock / movie-grade grading pack** (latent space, stills only): 10 nodes — `ZuanfilmEmulsion` core + `ZuanfilmAtlasSwitch` + 6 movie-grade switchers (TopColor/TopAction/Nineties/RetroLab/SciFi/TopHorror) + `LCFilmStockColor/BW`. 60 film stocks + 550 movie presets in repo. **INSTALLED 12-23 15:5x, verified live** (server PID 25988). Commercial OK (APACHE2.0NC). Grades Krea2 + H3-Image stills; does NOT touch H3 video | Ad/still lane — film-look grades on keyframes, character refs, ad stills | author | installed — **first baseline run pending** (10 baseline workflow JSONs in repo; run = author's GO, D493 window) |
| P.3 | **First technique run (kentskooking motion LoRAs)** — E4 = Anim2D (2D smear/squash-and-stretch, `H3_Anim2D_Motion_V1_768` @1.0, 107f 3:4) · E5 = AnimateDiff V2 (surreal morph, `H3_AnimateDiff_V2_768` @1.0, 124f 21:9) — BOTH validated 0/0 = RUN-READY NOW in `user\default\workflows\third_party\`. E1/E2/E3 pending P.1. Seed policy: repo-fixed seeds (447604160544858 / 907947809287202) vs our pin **261662374822964** (D490 S3) | Motion lane for H3 video (MIT LoRAs = commercial-clean once G8 closed) | author (which one first + seed pick) | open — runs only in D493 06:00–18:00 window |
| P.4 | **Ideogram-4.6 "weird people" yearbook LoRAs** — the 10 downloaded files `Stylized-people_yearbook_000002000…000004500` (201.9 MB each) = the **weird-character portrait LoRA** (a3xrfgb, exaggerated facial proportions, trained on `a3xrfgb/MidJourney`). Base on disk: `ideogram_4.6_bf16.safetensors` (17.7 GB). Trigger (card verbatim): `yearbookphotO style, A raw photograph of an exaggerated portrait…`. Card names NO recommended strength (D291: unknown — start at 000004500 if testing). **License = ideogram-4-6-non-commercial — ads EXCLUDED.** NOT the H3 lane, NOT Krea2 | Portrait/character-ref lane (storyboards, character sheets) | author (test or not — NC use only) | open |
| P.5 | **3-MODEL PRACTICAL BENCHMARK** — pick the production model BEFORE the first 6–10 min episode (author 12-23: "practical test for all three models"). Models: **Muse Glimmer `:8105` · NemoChonk `:8110` · Qwen4 `:8112`** — one at a time (D554). Kit: `docs/BENCHMARK_3MODEL_1224.md` (protocol + rubric) + `prompts/BENCHMARK_TASKS_1224.md` (T1 `style-sampling` 60–90s Malayalam episode-scale · T2 `hyperframes` build+render · T3 `media-use` ML voiceover+ambience (D041) · T4 raw = CH2 D257 script + H3 R2V prompt D462 · T5 coding probe, 3 planted bugs + passing test) + `benchmark_1224\{muse,nemo,qwen4}\T1–T5\` + `shared\broken_component.tsx`. **AUTHOR TO FILL: T1 STYLE + T1 TOPIC + run order** (bottom of tasks file), then run per model in the appropriate workspace (NOT this session). Verdict → `EXPERIMENTS.md` + D413 check ("Qwen 4 family does ALL CH1+CH2 animation") | Gates the first 6–10 min episode (author: "i dont want to test out the first episode itself") | author (run + verdict) → agent (sheet + memory) | open — before first-episode roll |
| P.6 | **H3 BASE LICENSE (G8)** — MiniMax H3 Community License text (free <$20M revenue + "Powered by MiniMax H3" credit) — the exact LICENSE file from `MiniMaxAI/MiniMax-H3` not yet fetched/verified | Required BEFORE shipping commercial/ad outputs on H3 (LoRA licenses are clean: kentskooking MIT · Zuanfilm APACHE2.0NC · Ideogram NC) | agent (fetch + record) — mechanical, no author decision | open (agent to close) |
