# PRADHAANA PRASHNAM — Channel 2 Architecture (2026-12-09, T956)

**STATUS: architecture + agent spec READY — author's 3 calls pending (§7), then first script.**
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
| Cadence | shorts only · **compilation video after every 5 uploads** · NO long-form (author) |
| Handle spelling | OPEN — author call (OPEN_ITEMS 2.3): `pradhaana_prashnam`? |

## 2. Episode anatomy (the format contract)

One idea → one issue → one keyword punchline. Every episode:

| t | Beat | What happens |
|---|---|---|
| 0–1 s | HOOK | face / action / one bold line already on screen (never black, never logo — vertical contract) |
| 1–10 s | THE IDEA | a normal scene where a character proposes an idea / dream / solution (dialogue, ML) — author's example: friends discussing their futures ("we'll be engineers and pilots") |
| 10–22 s | THE CONSEQUENCE | the issue / problem / reality that blocks or poisons the idea unfolds (satire/politics/cinematic beat) |
| 22–28 s | **PRADHAANA PRASHNAM** | the keyword punchline lands — the *main* question nobody asked (author's example: "but pradhaana prashnan ithonnum alla — eda +2 pass aavande") |
| 28–32 s | TAG | handle card, 1 s hold, loop-friendly last frame |

- Target length **25–35 s** (shorts; the 643K-view South Toons flagship is 8:32 long-form — we are
  NOT copying long-form, author: "that's it" = shorts + compilation).
- **Muted-first:** every line burned in as Malayalam caption (many viewers watch muted — vertical
  contract); picture carries the hook without sound.
- **Pacing:** shots 1–2 s, a new beat every 2–4 s, payoff before the swipe (vertical contract).
- **Compilation rule:** after upload #5 → 1 compilation short (best 5, re-cut); then the counter
  resets. No exceptions, no long-form (author).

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

## 6. Reference channel analysis (measured 2026-12-09, direct SSR fetch — `docs\channel2_references\yt_data.json`)

| | **thesouthtoons ("South Toons")** | **BoXManMalayalam** |
|---|---|---|
| Subscribers | **8.11K** | 37 |
| Videos | 15 | 10 |
| Joined | **Nov 16, 2026** (≈ 3.5 weeks old) | **Nov 16, 2026** (≈ 3.5 weeks old) |
| Description | "Sometimes funny, sometimes educational and sometimes creepy.." | (empty) |
| Flagship video (author's link `aMvjZlBX53M`) | **"രാത്രി 2:10-ന് ഒരിക്കലും ഈ ഗേറ്റ് തുറക്കരുത്.."** — 643,016 views · 8:32 · published Dec 3, 2026 · Malayalam creepy story (railway gate, 20 years no trains, a guest arrives every night at 2:10, the new gatekeeper breaks the rule) | — |

**What the data says:**
1. **Both reference channels are 3.5 weeks old and joined the SAME day (Nov 16, 2026)** — this
   is a live, fast-moving format wave, not a mature niche. South Toons: 0 → 8.1K subs and a
   643K-view video inside ~3 weeks. The author's "getting popular nowadays and it's so fast"
   is confirmed by the numbers.
2. **Story-driven Malayalam content is what carries** (creepy story with a rule + a
   consequence = structurally the SAME shape as our IDEA → CONSEQUENCE → PRADHAANA PRASHNAM
   contract — the wave validates the format, not just the topic).
3. South Toons mixes **long-form flagships + shorts** — we are deliberately shorts-only
   (author's call); the compilation-after-5 is our standing "long" content.
4. **Audio is the differentiator we already have a decision on** (D386: stock ML voices,
   liked floor = Sobhana/Midhun) — the reference channels' natural-sounding Malayalam
   dialogue is the bar; our tier ladder (§3) covers it without any download decision.

**Failed tier (named, D202):** per-video list extraction (view counts / cadence / shorts
titles) — SSR HTML no longer carries the video-renderer lists (0 rows, both layout parsers);
next tier = the real-browser CDP tier (`utilities\real_browser_fetch.py`, :9222) when the
author's Brave is up — LOW PRIORITY (channel-level stats + flagship video already captured).
**Websearch gateway:** engine DOWN since ~12-08 23:0x (calls return 0 results, "Search
engine: None"; gateway process alive, log confirms the last successful call 12-08 23:06) —
use the direct-fetch tier (web_fetch / Python SSR) for known URLs until it recovers.

## 7. Open author calls (D367 — none decided without him)

| # | Call | Options (data in §3–§4) |
|---|---|---|
| 1 | **Cast look** (the recurring characters) | (a) rigged SVG (agent-buildable today) · (b) Krea2 stills rigged (author GPU time) · (c) LayerGen-peeled (b) |
| 2 | **First script** | his own (spec: "i will come up with the script") — or pick 1 from the agent's TOP-5 (S1, from the 10-day accumulated feed + evergreen pool) — OPEN_ITEMS 2.2 has 3 agent candidates from 11-19 still unstructured |
| 3 | **Handle spelling** (OPEN_ITEMS 2.3) | `pradhaana_prashnam` vs `pradhana_prashnam` vs other |

## 8. Paths & standing items

- Feed (LIVE, D255): `rag\pipelines\pradhana_kerala\digests\digest_YYYY-MM-DD.md`
- Ledger (to create at S2): `data\channel2\ledger.jsonl`
- Episodes: `data\channel2\YYYY-MM-DD\<slug>\` (master + cuts + voice + beat sheet)
- Voice refs: `D:\voice_notes\voicestudio_kit\midhun_ml\*.wav` (Sobhana/Midhun liked samples)
- TTS research (12-06, full): `session_tmp\malayalam_tts_research_2026-12.md`
- Style rules: `docs\HOW_WE_ANIMATE.md` (append channel-2 rules as they come)
- References: `docs\channel2_references\yt_data.json` + this file §6
- D041: no music anywhere · D192: author runs ComfyUI · D240: ffprobe-verify every build
