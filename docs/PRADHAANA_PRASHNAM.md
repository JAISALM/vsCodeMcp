# PRADHAANA PRASHNAM — Channel 2 Architecture (2026-12-09, T956)

**STATUS: architecture + agent spec + FULL reference analysis READY (both channel deep-dives MEASURED 2026-12-09, §6) — author's 3 calls pending (§7), then first script.**
Author spec (2026-12-09 04:2x, verbatim core): "the idea of this channel is to create 3d or 2.5d
animation stories, backed by my script, it must be satire, political and sometimes cinematic, but
the main intention is to tell / identify / notify the issues or something that's happening around
society… the term pradhaana prashnam is our keyword… we will propose a new idea and then we will
explain the consequence or the issue preventing the idea… we will not focus on long form content,
we will create short content and make a compilation video after 5 uploads, that's it."

Precedents: D246 (4-channel vision) · D247 (punchline-first: "this will be the punchline in every
video, we will explain one idea, and we will explain the issue after saying this punchline") ·
D254 (ML final) · D257 (script formula) · D255 (Kerala news feed LIVE) · D367 (no creative
decisions without author) · D041 (no music, ever).

---

## 1. Identity

| Field | Value |
|---|---|
| Name | **pradhaana_prashnam** ("main issue" — the keyword punchline in every video, D247) |
| Purpose | tell / identify / notify — the issue happening around society (revenue channel, D246) |
| Tone | satire · political · sometimes cinematic · simple-yet-effective humor (OPEN_ITEMS tone line) |
| Language | **Malayalam, final** (D254) |
| Format | **2.5D / 3D animated STORY SHORTS** with dialogue — author-scripted (today's spec; upgrades D247's "explainer" into story form) |
| Cadence | shorts 25–35 s = the daily pace engine + **compilation after every 5 uploads** · **LONG now allowed (author 2026-12-21, D543 — supersedes the 12-09 "shorts only" line): 3–7 min sweet spot, HARD MAX 10 min** — "we must conclude things within 10 min … then only we can generate more stories and keep daily uploads" |
| Handle spelling | **FINAL: `pradhaana_prashnam`** (author 12-09: "exact meaning of malayalam" — OPEN_ITEMS 2.3 closed, D413) |

## 2. Episode anatomy (the format contract)

One idea → one issue → one keyword punchline. Every episode:

| t | Beat | What happens |
|---|---|---|
| 0–1 s | HOOK | face / action / one bold line already on screen (never black, never logo — vertical contract) |
| 1–10 s | THE IDEA | a normal scene where a character proposes an idea / dream / solution (dialogue, ML) — author's example: friends discussing their futures ("we'll be engineers and pilots") |
| 10–22 s | THE CONSEQUENCE | the issue / problem / reality that blocks or poisons the idea unfolds (satire/politics/cinematic beat) |
| 22–28 s | **PRADHAANA PRASHNAM** | the keyword punchline lands — the *main* question nobody asked (author's example: "but pradhaana prashnan ithonnum alla — eda +2 pass aavande") |
| 28–32 s | TAG | handle card, 1 s hold, loop-friendly last frame |

- Target length **25–35 s** (shorts — the daily pace engine; compilation after 5).
- **LONG band (D543, author 2026-12-21): 3–7 min sweet spot · hard max 10 min** — the long form
  carries the full story + the **mid-story PRADHAANA PRASHNAM dialogue** (the required identity
  moment — the other side of the story, the root question) + the reframe punchline. Single
  narrator throughout (dialogue = quoted with attribution). See `D:\models\gemma_writing\channels\ch2_pradhaana\STYLE.md` (the writing contract).
- **Muted-first:** every line burned in as Malayalam caption (many viewers watch muted — vertical
  contract); picture carries the hook without sound.
- **Pacing:** shots 1–2 s, a new beat every 2–4 s, payoff before the swipe (vertical contract).
- **Compilation rule:** after upload #5 → 1 compilation short (best 5, re-cut); then the counter
  resets. No exceptions, no long-form (author).

**Data-backed refinements (from §6.3 — AUTHOR CALLS per line, D367; adopt or reject):**
first 2 s = the hook LINE (voice over scene — top-4 of BOTH references open on dialogue, not a scene)
· one rhetorical viewer-address at the ~50 % mark (shared trait of both top-2 videos — retention reset)
· optional mid-sentence cut on the punchline (6/10 of theirs) — if used, the "pradhaana prashnam"
line still lands on screen and the loop continues in the description
· title = the story's first line (prohibition "…കാണരുത്.." or question "…എന്തിന്?") + trailing ".." — never a topic name
· thumbnail = face-on character + ONE story prop + 2–6 word Malayalam hook (white/yellow, thick outline) — dense, not pretty
· bilingual packaging (ML + EN) + `#pradhaanaprashnam` brand tag + `#malayalamshorts #satireanimation` on 100 % of uploads
· publish window **10:00–13:30 IST** (the genre's proven window — overnight accumulation).

## 3. Voice lane (author's #1 doubt — resolved by existing decisions)

**D386 (author, 12-06, GOVERNS): Pradhana Prashnam = PRE-TRAINED stock voices (edge-tts
Sobhana/Midhun — "the liked samples").** Cloning is the Jaisal Cut lane, not this channel.

| Tier | Engine | Use | Status / license |
|---|---|---|---|
| **1 — daily driver** | edge-tts: **Sobhana (F)** / **Midhun (M)** | all dialogue + narrator; liked samples already exist in `D:\voice_notes` | free · instant · CPU · stable (the floor the author liked) |
| 2 — quality upgrade (if edge-tts prosody disappoints on a line) | **ai4bharat/indic-parler-tts** (Apache-2.0, ML-native, ~4 GB VRAM, sentence-chunked, style via description text) | re-render the weak lines | **cleanest license of any ML TTS** (D386 research, 12-06); weak spot = flat-ish prosody, pin transformers<5 |
| 3 — hero lines (rare) | **bosonai/higgs-tts-3-4b** (best prosody of any candidate; zero-shot + multi-speaker) | 1–2 lines that must hit | monetized-channel use OK **only with visible attribution** in description (D386); NOT open license |
| 4 — fallback | Piper `ml_IN` (meera/arjun, 63 MB, CPU) | if GPU lane unavailable | dataset license UNSTATED — verify before monetizing (D386) |

- **Rejected for ML lane (recorded, don't re-litigate):** IndicF5 (author 12-06: "both these
  doesnt speak malayalam" — D389) · XTTS-v2 (no ML + NC) · MMS-TTS (NC) · OpenVoice (no ML base).
- **Line QC (every line, D291):** (1) Malayalam script renders (Nirmala.ttc) · (2) listen:
  consonant clusters + chillu correct · (3) timing fits the beat window ±0.5 s · (4) one
  voice-per-character, consistent across the episode · (5) D041: no music, natural SFX only
  (numpy-synthesized, the proven 6:42 ambient recipe).
- **Dialogue vs narration:** stock voices do DIALOGUE fine for short lines (≤ 8 s); long
  expository lines = narrator register (Sobhana). Fast comedic timing is the known weak spot —
  if a line fails tier 1–2, tier 3 or author records it himself (2-min cost, D387 protocol).

## 4. Animation lane (2.5D, in-house proven)

> **HARD RULE (author 12-09, D413 — generalizes D397):** all animation/rendering for this channel = **Qwen 4 family** session. **Qwen 3.8 does no animation.** Visible on both channels (CH1 + CH2).

**Engine = HyperFrames** (HTML → deterministic video; the 6:42 three-lane build 12-08 is the
reference). Contract highlights that apply to EVERY episode:

- 1080×1920 vertical · safe zone (288–1248 px down, 120–888 px across) · frame 0 = hook.
- Every timed element `class="clip"` + `data-start` + `data-duration` · per-beat clip windows
  (the overlap gate that bit us 12-08) · GSAP timeline registered per composition.
- **Character rigging (the story lane):** a rig = parameters over time (position, squash, arm
  angles, eye state, mouth state per moment); mood changes as keyed states the rig eases between;
  offset the parts (head leads, arms follow) — never move both arms/eyes in unison (character
  contract).
- **SVG joint pivots = `svgOrigin` with real user-space joint coords** — `transformOrigin` px is
  bbox-relative and silently detaches limbs (12-08 rule, the walk-cycle bug).
- **Flow captions** engine (word-stagger, opacity-only reveal — no reflow) for the burned-in
  Malayalam captions.
- Ambient bed = numpy FFT noise shaping (wind body + shimmer + LFO swells, 3–4 s fades) — D041
  compliant, proven in 6:42.
- **Standing style rules: `docs\HOW_WE_ANIMATE.md`** — every author correction is a numbered rule
  with his quote (rules 8–10 added 12-08); new channel-2 corrections append there (D316 pattern).
- **Check gate:** `npx hyperframes check --json` = 0 errors + snapshot review of hook/punchline
  frames BEFORE any full render (D291: verify before claiming).
- **Hero shots (rare, optional):** ComfyUI Krea2/H3 — **author queues (D192)**; LayerGen peel for
  asset extraction from generated stills (D403, studio at :8189 when needed — free the models
  first with the desktop bat, D404).

**Cast (OPEN, D367 — author's call):** options for the recurring faces (the friends, the
gatekeeper-type characters): (a) simple rigged SVG characters (the 6:42 stick-rig pattern —
fast, editable, our proven lane) · (b) Krea2-generated character stills rigged in HF (richer
look, author runs the gen, D192) · (c) LayerGen-peeled layered characters from (b). Data: (a)
is fully agent-buildable today; (b)/(c) add author GPU time per new character. **Author picks the
look — no default (D367).**

## 5. The Channel 2 agent — stage contract (mirrors RECONSTRUCTION_PLAN §2.1)

```
S1  TOPIC SCAN (agent — from the LIVE feed, zero new infra):
    input  = rag\pipelines\pradhana_kerala\digests\ (D255 feed: manorama/news18/keralakaumudi,
             runs in the daily RAG bookends; 10+ days of material already accumulated 11-22→12-08)
           + evergreen issue pool (D257 domains: corruption / study / culture — evergreen first,
             news = optional seasoning)
    output = TOP-5 candidates, each with: the IDEA (setup) + the ISSUE (consequence) + the
             PRADHAANA PRASHNAM angle (the "main question" one-liner) + source line
    GATE B = **AUTHOR PICKS 1** (D367 — he may name his own topic outside the 5)
S2  SCRIPT (author writes — his spec: "i will come up with the script"; agent drafts ONLY on
    request): beats per §2 + every dialogue line (ML) + the punchline.
    Ledger gate = data\channel2\ledger.jsonl (same JSONL-in-git pattern as the lesson ledger,
    D393: versioned table, git = backup): issue / angle / last-used → no same-issue within 30 d,
    no same-angle within 14 d (knobs tunable, one place).
S3  BEAT SHEET (agent, mechanical): per beat → shot, character action, caption text, SFX,
    rig states → the machine-readable build spec (one JSON per episode).
S4  VOICE (agent, mechanical): tier-1 lines via edge-tts (Sobhana/Midhun) → per-line QC
    checklist (§3) → weak lines to tier 2 (parler) or tier 3 (Higgs + attribution) → author
    hears the full dialogue pass (his ear is the gate, D386).
S5  ANIMATE (agent, mechanical): HyperFrames comp per §4 · rig + flow captions + ambient bed ·
    check --json 0 errors + snapshot review (hook + punchline frames) → author watches the
    preview (D316: render only on his OK).
S6  PACKAGE (agent): master 1080×1920 + ffprobe verify (D240) + title/description copy (ML,
    punchline in title) + captions file → data\channel2\<date>\.
    GATE = author UPLOADS (his action — account is his).
S7  COMPILE (agent, trigger = 5th upload since last compilation): re-cut best 5 into 1
    compilation short → package → author uploads.
```

**No new services, no DB, no hosting** — right-sized per the D393 verdict (ledger = JSONL in
git; feed = the existing RAG pipeline; agent = this contract executed in-session). One channel
at a time (author, D246-era rule): Channel 1 stays the daily anchor until 2 uploads are live.

## 6. Reference channel analysis — FULL DEEP-DIVES (both channels, MEASURED 2026-12-09)

Complete reports (all transcripts + thumbnails + comments + raw data on disk):
- **South Toons:** `docs\channel2_references\southtoons\deepdive.md` (43.7 KB) + 15/15 transcripts + 15/15 thumbs + comments (6 real) + raw Gemini-ASR VTTs
- **BoXMan:** `docs\channel2_references\boxman\deepdive.md` (37.5 KB) + 10/10 transcripts + 10/10 thumbs + VTTs

### 6.1 South Toons (@thesouthtoons) — the 8.1K reference
**Channel (MEASURED):** 8.1K subs · 15 videos (13 shorts + 2 longs 8:18/8:32) · **6.19M total views** · joined **Nov 16, 2026** (~3.5 weeks live) · ~4.3 uploads/wk · 15 finished videos in 23 days (~2.5/day capacity) · flagship long 643K views / 2.7K likes / 84 comments.
**Perf split (MEASURED):** top-5 ALL stories — 1.90M (gate short) · 1.10M (cassette) · 698K (room) · 643K (gate long) · 418K (hotel); trivia shorts plateau at 193–314K → **stories outperform trivia 3–9×**.
**Growth engine (MEASURED):** short→long funnel — short ends MID-SENTENCE (open loop), long ships 24–72 h later (gate pair 23.7 h, cassette pair 62.8 h), pinned "Full Story in My Video!" → comment sections fill with "full story veeenam". The confusion IS the CTR.
**Voice (MEASURED + INFERRED):** one warm male Malayalam voice in all 15 · third-person, dialogue quoted WITH attribution ("…അയാൾ പറഞ്ഞു") · NO voice-acting · near-perfect clean ASR (TTS-class clarity) · captions = **Gemini ASR auto** (`variant=gemini`, no manual subs) → Google-class stack MEASURED · origin = high-quality Malayalam TTS (ElevenLabs/Google-class) OR one pro VA — INFERRED, channel never discloses; audience asks in comments ("Ith AI aano / eath AI tool aanu? / claude ano???") and PRAISES the voice ("your voice is more attractive").
**Visuals (MEASURED, all 15 thumbs):** LOCKED flat-2D cast (bold black outlines, minimal faces, warm brown skin, sepia/night-blue palette) + low-poly 3D props + DOF "realistic" backgrounds · the SAME characters recur across videos (gatekeeper/tailor/old-woman — instantly recognizable) · thumbnail = first frame + 2–4 word Malayalam hook text (white/yellow, thick black outline).
**Titles (MEASURED):** = the story's first line — prohibition ("…കാണരുത്..") or curiosity question ("…എന്തിന്?") + trailing ".." — never a topic name.
**Cadence (MEASURED):** dominant publish window **10:00–13:30 IST** (9/15) — morning upload, overnight accumulation.
**Competitor set (MEASURED subs):** 90s_radio 600K > Naaalum naaataarum 404K > Wonder Files 276K > synapse.malayalam 203K > The Backstory 109K > kadhakettu 72K > South Toons 8.1K — smallest in the set, highest velocity.

### 6.2 BoXManMalayalam — the 37-sub control
**Channel (MEASURED):** 37 subs · 10 videos (8 shorts + 2 longs) · **21,175 total views** · joined Nov 16, 2026 · active Nov 17 → Dec 6 (20 days) · 277 likes · **2 comments total** (8 videos = zero).
**Micro-scale signal (MEASURED):** shorts 1,063–6,844 = **29× to 185× the sub base** (pure algorithm, non-subscriber) · longs 214/250 ≈ 6× subs (**effectively invisible at this scale**) · top-2 shorts = 58 % of the channel's entire views · like-rate 1.29 % overall, highest on the most story-like shorts (1.62–1.91 %).
**Winning lane (MEASURED):** documented case + emotional hook + NAMED verifiable details — past-life girl 6,844 · Hexham Heads 5,630 · Pollock twins 1,828 · 2yo ex-pilot 1,618 — vs pure Kerala folklore cluster 1,231–1,361 → **"real" beats folklore ~2.6× at micro scale**.
**Format traits (MEASURED, all 10 transcripts):** single male narrator with TTS-tells (zero fillers, uniform cadence) · BGM 8/10 · **6/10 end MID-SENTENCE** (open loop) · quote-as-hook in the top-4 · one mid-video viewer-address at the ~50 % mark (shared trait of the top-2) · **paper-bag-head mascot** brand character (10/10 consistent, re-skinned per topic — identity without a face) · self-branded "AI Faceless Animation" in 10/10 titles/tags · bilingual ML+EN packaging + niche hashtag clusters in 10/10 · publish 16:00–19:13 IST (8/10) · pair order INVERTED (long → short) = zero observable funnel.

### 6.3 Synthesis — what it means for pradhaana_prashnam
1. **Shorts-first is validated by BOTH channels.** BoXMan's longs are invisible at 37 subs; South Toons' long only works at 8.1K subs. Our shorts-only + compile-after-5 = correct; no long-form bets before ~1K subs. (Author's spec already said it — the data confirms.)
2. **Anchor every episode in ONE real verifiable fact** (D257's "NOT easy in practice" is exactly this — the `pradhana_kerala` feed supplies the facts; BoXMan proves "real" is the micro-scale retention asset, South Toons proves the story frame is the viral asset).
3. **Single-voice discipline is the micro-channel standard** (both channels, both praised) → the D386 stock-voice lane (Sobhana/Midhun liked floor) is the right call; one warm neutral voice, attribution carries the drama (TTS-friendly, no voice-acting).
4. **Format refinements (data-backed → AUTHOR CALLS per line, D367):** (a) first 2 s = the hook LINE (voice over scene) · (b) one rhetorical viewer-address at the ~50 % mark · (c) optional mid-sentence cut on the punchline (loop continues in description) · (d) title = story's first line + trailing ".." · (e) thumbnail = face-on character + ONE story prop + 2–6 word Malayalam hook · (f) bilingual + `#pradhaanaprashnam` tag on 100 % of uploads · (g) publish 10:00–13:30 IST.
5. **Visual brand:** BOTH references run locked simple character templates (South Toons' cast / BoXMan's mascot — 10/10 measurable consistency) → data point for cast-look option (a) rigged SVG (agent-buildable today). Author's call, not a decision (D367).
6. **Voice-lane context:** both references are INFERRED TTS or one VA; the audience perceives AI and asks about tools; our stack (edge-tts → parler Apache-2.0 → Higgs v3 + attribution, all free) is the same class — the differentiator is Malayalam line quality (D386 QC checklist).
7. **Wave confirmed:** both reference channels joined the SAME day (Nov 16, 2026) and one went 0 → 8.1K subs / 6.19M views in 3.5 weeks — a live, fast-moving format wave, not a mature niche (author: "so fast" — confirmed by the numbers).

### 6.4 Execution record (D406 lesson, MEASURED)
- **BoXMan v1:** LOOped at ~113K tokens re-deriving the fetch pipeline (llama.cpp: `n_tokens = 113137`, 3.85 GB prompt-cache eviction) → author stopped it.
- **BoXMan v2 (anti-loop brief: exact script paths + reuse-don't-reinvent + 15-min checkpoint + 25–40 min timebox + write-to-disk-early):** complete in ~30 min, zero detours, 10/10 stages first-or-second try.
- **South Toons (slot 1):** complete in ~50–60 min, 15/15 all stages (one ASR-track language-mislabel recovered).
- Root cause + prevention = **D407 (subagent brief standard)**.

**D202 closed:** per-video lists for BOTH channels now MEASURED (innertube browse API — the SSR 0-row failure of the first attempt is resolved). **Websearch gateway:** engine still down (0 results) — the direct-fetch tier (web_fetch + Python310 + the SA pipeline scripts in `session_tmp\southtoons_*.py`) did 100 % of the work.

## 7. Open author calls (D367 — none decided without him)

| # | Call | Options (data in §3–§4) |
|---|---|---|
| 1 | **Cast look** (the recurring characters) | (a) rigged SVG (agent-buildable today) · (b) Krea2 stills rigged (author GPU time) · (c) LayerGen-peeled (b) — **DIRECTION (a) 12-09** (author alignment-confirmed vs the stickman repo + layer rig; final sign-off at build, D413) |
| 2 | **First script** | his own (spec: "i will come up with the script") — or pick 1 from the agent's TOP-5 (S1, from the 10-day accumulated feed + evergreen pool) — **AUTHOR'S OWN 12-09: "i will write and deliver it to you"** (D413; OPEN_ITEMS 2.2 re-anchored) |
| 3 | **Handle spelling** (OPEN_ITEMS 2.3) | **RESOLVED 12-09: `pradhaana_prashnam`** (author: "exact meaning of malayalam", D413) |

## 8. Paths & standing items

- Feed (LIVE, D255): `rag\pipelines\pradhana_kerala\digests\digest_YYYY-MM-DD.md`
- Ledger (to create at S2): `data\channel2\ledger.jsonl`
- Episodes: `data\channel2\YYYY-MM-DD\<slug>\` (master + cuts + voice + beat sheet)
- Voice refs: `D:\voice_notes\voicestudio_kit\midhun_ml\*.wav` (Sobhana/Midhun liked samples)
- TTS research (12-06, full): `session_tmp\malayalam_tts_research_2026-12.md`
- Style rules: `docs\HOW_WE_ANIMATE.md` (append channel-2 rules as they come)
- References: `docs\channel2_references\yt_data.json` + this file §6
- D041: no music anywhere · D192: author runs ComfyUI · D240: ffprobe-verify every build
