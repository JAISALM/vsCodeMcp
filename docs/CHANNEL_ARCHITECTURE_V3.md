# CHANNEL SYSTEM ARCHITECTURE — v3 (FINAL) — 2026-12-14

**Status:** SUPERSEDED by v4 — [`CHANNEL_ARCHITECTURE_V4.md`](CHANNEL_ARCHITECTURE_V4.md) (author 12-14 13:4x: lifecycle state machine, one-way promotion, kernel pinning, blind EN voice test + pre-decided fallback, frozen layout, minimal fixtures). Kept for reference.
**Original status:** final pending author approval (his 8 calls, §8).
**Supersedes:** v1/v2 shared-template assumptions (v1 = [CH3_FILM_AGENT_ARCHITECTURE.md](channels/CH3_FILM_AGENT_ARCHITECTURE.md) — its 8-stage loop REMAINS the Ch3 service's workflow spec; v2's "shared lane-templates" = RETRACTED per author 12-14).
**Author drivers (12-14, verbatim intent):** "templates are not common across 3 channels… channel 1 has its own architecture, channel 2 has a separate one — 2.5D stickman graphics, I plan to evolve it by integrating **Three.js** properly with more SVG workflows and repos… channel 3 is ComfyUI… **we must do it like microservices, so that one channel change or the additional style switch of channel 1 is not affecting other channels — think like an engineer**" + "**ComfyUI has English dialogues… we can pass the voice through the workflow and Minimax will keep the same voice for that character — we can achieve this by prompting**… so this workflow we need to think of when we are working with production changes."

---

## 1. The microservice model (design principles — non-negotiable)

1. **Each channel = an independent service.** Own repo · own stack/renderer · own lanes · own rules · own voice profiles · own board. A change in one channel's style/stack **cannot** touch another (failure isolation by construction, not by discipline).
2. **Shared kernel = code + policy ONLY** (vsCodeMcp): engine framework (validator/compiler/linter — generic, per-channel packs) · memory + git discipline (D131) · RAG/batch autonomous spine · ffmpeg · cross-channel POLICY (D041 no music · D367 no creative decisions · D192 author runs GPU · D291 named root cause). **No templates, no lanes, no workflows, no voice profiles, no content in the shared kernel** (v2's `lane-templates/` shared folder = retracted — lanes are channel-owned).
3. **Interface contract between services = final files only**, with stable IDs + the delivery spec (1080×1920@60 · LUFS-checked · D240 ffprobe-verified). Services never read each other's state.
4. **Open for extension, closed for modification:** a new channel (Ch4 football when unfrozen) = new repo + new assertion pack + new profiles — zero changes to existing channels or the kernel.
5. **Author-runtime bridge is PER-CHANNEL and explicit:** Ch3 = ComfyUI UI dir (T949, same-turn copy + Test-Path) · Ch2 = its render command · Ch1 = its own. Every channel service declares its own in its README. (T949 generalized, not global.)
6. **The unit of exchange = files with stable IDs** (shot / line / asset) — across services, across restarts, across chats. "The project is the folder."
7. **Anti-yes-man is structural:** Must-Ask list (duration · resolution · model/lane · chain · audio language · seed — never guessed, D367) + Assumption log (anything agent-decided shown at the approval gate) + fresh-context critic (charter: find mismatches, not defend) + Librarian (every correction → rule + assertion + fixture, same turn, D131).

---

## 2. The channel services (each independent)

### Ch1 — learnhadithAndQuranDaily (daily, 8 accounts)
- **Content:** 40 s hadith/Quran explainers, EN+ML, warning beat, **no recitation audio**.
- **Stack:** its own (author's own architecture — TTS narration + visuals; the renderer path is Ch1's choice, no cross-channel assumption).
- **Owns:** ch1 repo (when created) · its templates/lanes · its rules pack (40 s window · EN+ML order · no-recitation assertion · warning beat) · its voice profiles (narrator EN + ML).
- **Style-switch isolation:** a new Ch1 style = ch1 repo + ch1 pack + ch1 profiles. Nothing else moves.

### Ch2 — pradhana_prashnam (revenue, ML, news-driven)
- **Content:** punchline-first issue explainers.
- **Stack (author's evolution plan, 12-14):** **2.5D stickman graphics → Three.js integrated properly + more SVG workflows + its own repo.** Renderer = web/HTML→video path (SVG scenes now, Three.js 2.5D next; hyperframes-class HTML→frame→video render — **never touches the 5090**).
- **Owns:** ch2 repo · scene-graph format (SVG/Three.js scenes — NOT ComfyUI JSON) · its linter (scene spec: assets exist, 60 fps, punchline-first line order, D041) · its voice profiles (ML narrator) · its rules.
- **Evolution isolation:** Three.js integration = ch2 repo + ch2 renderer + ch2 linter only. Zero Ch1/Ch3 impact. This is the microservice property the author asked for, demonstrated on his own example.

### Ch3 — thejaisalcut (film — the active lane)
- **Content:** film. Screenplay → assets (sheets/environments/backgrounds) → H3 video → audio EN (in-video) + ML (lip-sync) → Resolve/ffmpeg → delivery.
- **Stack:** ComfyUI live tree (D281) — H3 lanes (flex6 = author's "good one" baseline · keystone continuation · camref · exo2ego · fusion h3i/IG46), Krea2/Qwen-Image asset lanes, lip-sync chain, 5090 32.6 GB.
- **Owns:** **ch3-film repo** — screenplay (`episode1\` moves here) · `film\<name>\` project files (bible/scenes/shotlist/assets/continuity) · **its lanes** (S1 pika flex · olympic v3_floral · keystone · flex6 · camref — all Ch3 content, NOT shared) · briefs · **ch3 rules** · **voice profiles char1/char2** (§3).
- **Workflow spec:** v1's 8-stage loop (intake → derived reqs → capability → build-by-modifying → 3-layer validator → fresh-context critic → **author run + judge** → librarian) + **compiler** (lanes templated once; shots stamped from `shotlist.json`) + **shotlist linter** + **fixtures** (8 s continuation & olympic 5/15 MUST fail; flex6/keystone/S1 MUST pass) + VRAM envelope table (39 f fits / 56 f overflow — static assertion). All channel-scoped now.

### Ch4 — football (FROZEN until ~Jan 2027)
- When unfrozen: new repo + pack + profiles, same model. F2 re-cut already closed (P1 78.00 s + P2 77.87 s delivered); 90 s rebuild lane ready.

---

## 3. VOICE IDENTITY — cross-path, data-driven (NEW in v3 — the author's prompting insight, engineered)

**One source of truth per character** (channel-owned: `ch3-film/audio/profiles/<character>.yaml`):

```yaml
character: char1_jaisal
descriptor: "deep, measured, ~30-year-old Malayali male voice, slightly husky, calm even pacing, soft consonants"   # STABLE STRING — stamped verbatim, diffable, versioned
paths:
  en_invideo:
    mechanism: h3-native          # audio is BORN WITH the video — NOT TTS
    stamped_into: overall_soundscape (voice line) + dialogue context
    use: <descriptor> verbatim    # compiler stamps it into EVERY shot prompt for this character
  ml_lipsync:
    mechanism: tts -> wav -> h3-mouth-regen
    engine: voicestudio           # adapter field — swappable (rvc | seedvc | voicestudio | higgs)
    donor: <author>
    consent: {status: recorded, date: , evidence: }
    ref_clips: [path + sha256]
state: staged -> test-line -> author-listen-gate -> approved   # unapproved = pipeline REFUSES
```

**The three delivery paths, one identity:**

| Path | Mechanism | Where voice consistency comes from |
|---|---|---|
| **Ch3 EN (in-video)** | MiniMax H3 generates dialogue + voice natively (D041 soundscape) | **The descriptor, stamped verbatim into every shot prompt by the compiler** — never improvised per prompt. Same string, all shots = same perceived voice. This IS the author's "pass the voice through the workflow by prompting" — made data-driven and diffable. |
| **Ch3 ML (lip-sync)** | TTS engine (adapter) → wav → MediaPipe mask + H3 mouth regen | Engine + ref clips from the profile; **whisper(wav) vs screenplay text = mechanical pronunciation check** before the author's ear |
| **Ch1/Ch2 narration** | Profile → TTS → mix | Same profile format; channel adapters feed lines from their own scripts |

**Mechanical enforcement (not memory):**
- Assertion: every stamped Ch3 prompt for a character CONTAINS that character's descriptor verbatim (validator checks — a missing/altered voice line = fail, same class as the D041 assertion).
- Assertion: D041 no-music clause present in every `non_diegetic_music`.
- ML: whisper round-trip vs screenplay text (pronunciation pass/fail computed) + length vs window + LUFS + clipping + silence.
- **Voice is MEASURED, not vibes:** P3 exit = **descriptor A/B** — two shots of char1 WITH descriptor vs the lane default → author listen gate → the "same voice across shots" claim is proven or the descriptor changes (one field) and restamps.
- Existing assets map in: H3 lip-sync/mouth-regen lane + VoiceStudio trio (staged 12-06, D387) = the ML-path engine adapters. The in-video descriptor path = NEW, tested in P3 (no speculation that it "keeps" the voice — the A/B decides).

---

## 4. What changed from v2 (refinements revised per author 12-14)

| v2 said | **v3 final** | Driver |
|---|---|---|
| Shared `lane-templates/` in vsCodeMcp (flex6/keystone/char-sheet usable by all channels) | **Lanes are channel-owned.** flex6/keystone/camref/S1 live in ch3-film. Ch1/Ch2 own theirs in their repos. Shared kernel = engine code + policy only | "templates are not common across 3 channels… one channel change must not affect other channels" |
| (implicit single-ComfyUI world) | **Ch2 = independent renderer service** (2.5D stickman → Three.js + SVG + own repo; HTML→video, no 5090) with its own scene format + linter + pack | author's Ch2 graphics evolution plan |
| Audio = post-TTS pipeline only | **Voice identity = data with THREE paths** (EN in-video descriptor prompting · ML TTS lip-sync · narration) from one profile; EN is NOT TTS | "Minimax will keep the same voice for that character… by prompting" |
| T949 as a global rule | **Runtime bridge is per-channel + explicit in each service README** (Ch3 = UI dir) | microservice: each service declares its own author-runtime path |

**Kept from v1/v2 (unchanged):** 8-stage loop with gates · compiler-over-per-shot-build (now per-channel compilers) · shotlist linter · rules-as-regression-tests (fixtures) · VRAM envelope as static assertion · rules.md single rule source (IDs linked elsewhere) · "static validity ≠ output looks good" (stage 7 = author) · tier with parameter-only-diff guardrail + full validator still runs · critic gets structural diff · walking-skeleton-first · ID-named delivery files · consent state machine · must-ask + assumption log · D041/D367/D192/D131.

---

## 5. Change-isolation table (the engineer's test — what a change touches)

| Change | Touches | Does NOT touch |
|---|---|---|
| Ch1 style switch / new template | ch1 repo + ch1 pack + ch1 profiles | Ch2, Ch3, kernel |
| Ch2 Three.js evolution | ch2 repo + ch2 renderer + ch2 linter | Ch1, Ch3, kernel, 5090 |
| Ch3 new lane / new film | ch3-film + ch3 pack + ch3 profiles | Ch1, Ch2, kernel |
| Voice engine swap (RVC→SeedVC) | ONE yaml field in the channel's profile | all other paths, other channels |
| Voice descriptor change | ONE yaml field → restamp all that character's prompts | other characters, other channels |
| Kernel change (rare: policy or engine) | engine + policy, versioned | — but ALL channels re-run their fixtures (contract) |

**Only inter-service artifact: final delivery files (+ stable IDs).** No shared state, no shared lanes, no cross-repo copies.

---

## 6. Repo map (final)

```
vsCodeMcp (SHARED KERNEL — code + policy)
  agent-engine\         # GENERIC: validator framework + compiler framework + linter framework
    packs\ch3\          # ch3-pack: H3 duration/refs/envelope/flex6-baseline assertions + fixtures (8s-bad, olympic-bad, flex6/keystone/S1-good)
    packs\ch1\          # (when ch1 repo exists)
    packs\ch2\          # (when ch2 repo exists)
    capabilities\       # ch3: LIVE /object_info + model listing (regen on install — kills the 08-27 stale cache)
  audio\                # SHARED CODE: 01_lines · 02_synthesize · 03_check (mechanical) · engine adapters
    out\                # DELIVERY: <channel>__<work>__<shot>__<line>__<lang>.wav (ID-named, all channels)
  memory/ + rag/ + utilities/ + ffmpeg + POLICY (D041 · D367 · D192 · D291 · D131)

ch3-film (CHANNEL SERVICE — content)
  screenplay\           # (episode1\ moves here)
  film\<name>\          # bible.md scenes.json shotlist.json assets.json continuity.md
  workflows\
    assets\character-sheets\  environments\  backgrounds\
    video\lanes\          # flex6 · keystone · camref · S1-pika-flex · exo2ego · fusion (CH3-OWNED, not shared)
    video\shots\          # GENERATED by compiler from shotlist.json — never hand-edited
    edit\  lipsync\
  audio\profiles\       # char1_jaisal.yaml · char2_zidhan.yaml (voice identity, §3)
  rules.md · briefs\ · board (CH3_JAISALCUT.md) · README (runtime bridge = T949)

ch2-pradhana (CHANNEL SERVICE — when planned)
  scenes\ (SVG now → Three.js 2.5D) · renderer\ · audio\profiles\ · rules · board · README (runtime = render cmd)

ch1-learnhadith (CHANNEL SERVICE — when planned)
  templates\ · audio\profiles\ (narrator EN+ML) · rules (40 s · no-recitation) · board · README
```

**Naming (strict, machine-parseable):** `<group>__<lane>__<purpose>__vNN.json` (ch3 workflows) · `<channel>__<work>__<shot>__<line>__<lang>.wav` (audio) · one canonical file per purpose (replace in place; old → `_archive\` + git history).

---

## 7. Phase plan (revised — measured exits, no endless setup)

| Phase | Work (channel-scoped) | **EXIT = measured artifact** |
|---|---|---|
| **P0** (this turn) | v3 approval (8 calls) · v3 doc · v1 marked superseded-in-part | Calls recorded + committed |
| **P1** (mechanical, zero GPU — Ch3 first, walking skeleton) | ch3-film repo + groups/naming + ch3 workflow moves (char-sheets first batch) · `agent-engine\` ch3-pack (validate + **5 fixtures** + compiler for keystone lane + shotlist linter) · **capabilities regenerated from LIVE /object_info** (kills 08-27 stale cache) · voice profiles char1/char2 yaml (descriptor + consent fields) · `audio\` skeleton (01→03 + ch3 adapter) | fixtures: bad FAIL / good PASS · **keystone shot compiles from a 3-line JSON** → validates 0/0 + descriptor assertion passes (stamped verbatim) · one ML line through 03 with real numbers |
| **P2** (walking skeleton) | **Keystone 90s = first shot through the loop** (validator-vs-VERDICT agreement check) + first screenplay → `film\<name>\` + author comprehension check + 3-shot scene | one judged take + traceability table + **≥1 rule fires on real data** |
| **P3** (voice live) | **EN descriptor A/B** (with vs without, char1, 2 shots → listen gate — the consistency claim is MEASURED) + first ML line (01→03 → listen gate) + lip-sync join on a passing shot | char1 EN consistency proven (or descriptor revised) · both ID-named wavs pass mechanical checks + approved |
| **P4** (scale) | Ch1 service (repo + pack + profiles) · Ch2 service (repo + Three.js/SVG evolution as its own sub-project) · Ch4 on unfreeze | per-channel measured exits |

---

## 8. AUTHOR CALLS (final 8 — D367)

1. **Approve v3** (microservice model + per-channel lanes + voice identity + change-isolation table)
2. **ch3-film repo GO** (GitHub repo creation = his 1-min action, or I push if he gives the remote)
3. **Audio contract GO** (4-axis + ID-named delivery + consent state machine + ML round-trip)
4. **Voice descriptor GO** — format above + first descriptor for char1: I draft **2-3 descriptor options** (data: what each sounds like — husky-measured / warm-casual / deep-formal) for his pick (D367: options + data, his words win)
5. Editor: **Resolve** (labeled recommendation)
6. First loop shot: **keystone 90s**
7. Language order: **EN → ML**
8. **D437 approve-as-subsumed** (its §F one-round loop lives inside v3's 8-stage loop)
