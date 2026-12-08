# ARCHITECTURE — Channel ① learnhadithAndQuranDaily (v2, 2026-12-08)

> **Standing rule (author, 12-08, D396):** the architecture doc is the source of truth for the
> channel's process. **Change the doc first, then the process.** No second-guessing from chat
> memory; no undocumented deviations. Each channel gets its own doc; process change = doc update
> (+ version row) + commit (D131) → then implementation.

## 1. Goal (one line)
One **40-second comfort video per day** — a verse / hadith / Islamic-history story — comfort to the
affected (D390 framing: Palestine, Assam Indian Muslims, people with a bad day), **non-assertive,
no preaching** → published to the **8 accounts (EN + ML × YT/IG/FB/X)**.

## 2. Data flow (the pipeline)

```
06:00 RAG (world context)            corpus.json (author's reviewed item queue)
         \                                    /
          →  [ SELECTION GATE ]  ←  ledger.jsonl (TRUTH: what we already used)
               TOP-5 — Java API :8090  ≡  Python CLI (same engine, same Knobs)
                     ↓
       AUTHOR PICKS 1            (D367 — his call; phone or PC; or he names a context)
                     ↓
       SCRIPT DRAFT — 4 beats × 10 s = 40 s (D250 no recitation · D041 no music)
                     ↓
       AUTHOR APPROVES THE WORDS
                     ↓
       VISUAL LANGUAGE (D397, 12-08) — the words must be CARRIED BY STAGING, not text cards:
       stick-figure-style graphics in a Muslim way · real motion · aesthetic detail
       (author's examples: stickman walking · sitting under a tree · tree with flowers)
       reference bar = the THEMES ANIMATION (S1 Jaisal race) — "words connect through visuals"
                     ↓
       BUILD + RENDER — lane chosen by AUTHOR from options + data (D367):
       HyperFrames 2.5D · Blender 3D · Template B (text-card fallback) · other — 1080×1920, ~40 s, silent
                     ↓
       FRAME REVIEW — frames shown as images in chat → AUTHOR picks / adjusts (D367)
                     ↓
       CUT / encode + ffprobe gate (D240)
                     ↓
       AUTHOR UPLOADS — YT/IG/FB (EN+ML) ready · X + profile pics pending (OPEN_ITEMS 1.1)
                     ↓
       LEDGER LOG — POST /api/episodes → ledger.jsonl → engine never repeats the combo
                     ↓
       NEXT DAY
```

## 3. Layers (what runs where · who owns it)

| Layer | What | Where | Owner | Refs |
|---|---|---|---|---|
| **L0 TRUTH** | `ledger.jsonl` (author's columns) + `corpus.json` (review-queue items) | `data\lesson\` (git-versioned) | author reviews (`reviewed:false` = his queue) | D393 |
| **L1 RULES** | Knobs + interval gate + scorer — verse 30 d / hadith 45 d / story 60 d / calendar 21 d · same-surah overlap ≥ 14 d · same-context-7 d −1.0 · same-surah-disjoint −0.5 · TOP-5 | `Knobs.java` ≡ `lesson_ledger.py` (parity tests 6/6 + selftest 8/8) | agent maintains parity | D393/D394 |
| **L2 API** | `lesson-api` — Spring Boot 4.2.0 + JDK 25 LTS · `GET /api/candidates?context=&n=5` · `POST /api/episodes` · `GET /api/episodes?since=&type=&ref=` · `GET /api/stats` · `GET /api/episodes/export.csv` · port 8090 | `services\lesson-api\` (git) | **author** (his stack, his portfolio) | D394 |
| **L3 ACCESS** | Tailscale tailnet — PC `workstation` (100.79.63.48) + phone `motorola-edge-50-neo` · GUI + ComfyUI + API reachable from phone | phone/PC apps | author (free personal plan) | D394 |
| **CONTENT** | 4-beat script + **visual-language staging** (D397) + render in the author-chosen lane (12-08: handover to a Qwen 4 session for the build) | `data\lesson\bakeoff\2026-12-08_6-42\` (episode artifacts) · `utilities\lesson_shorts_template_b.py` (fallback engine) | agent designs options · author decides (D367) · Qwen 4 session builds (author's handover) | D250/D041/D244/D397 |
| **PUBLISH** | 8 accounts (EN+ML × YT/IG/FB/X) | author's accounts | author uploads | OPEN_ITEMS 1.1 |

## 4. Step contract (who does what — the D367 loop)

| # | Step | Agent does | Author does |
|---|---|---|---|
| 1 | Context | 06:00 RAG run + honest digest report (D291) | — |
| 2 | Selection | run the TOP-5 gate, present 5 with scores + reasons | **picks 1 (or names a context)** |
| 3 | Script | draft 4 beats, non-assertive comfort (D390) | **approves / edits the words** |
| 4 | **Visual language** | **propose 2–3 per-beat staging options (stickman / Muslim-aesthetic / motion) + what each beat looks like — labeled, data-backed, no silent defaults** | **picks the staging (D367)** |
| 5 | Build + render | author-chosen lane (HyperFrames / Blender / Template B / other) · 1080×1920 · ~40 s · silent | — |
| 6 | Frame review | show frames as images in chat | **picks / adjusts (D367)** |
| 7 | Cut + verify | encode + ffprobe (D240) | — |
| 8 | Upload | hand files + EN/ML caption drafts | **uploads (6 ready accounts; X when done)** |
| 9 | Log | `POST /api/episodes` → ledger | — |

## 5. Change protocol (D396)
1. A change is needed → **update this doc first** (the section it touches + a version row: date, change, why, by).
2. Commit (D131) — the doc change is the record.
3. Then change the code / process to match.
4. Anything in chat that contradicts the doc = the doc wins (until a version row says otherwise).

## 6. Open items (this channel)
- X account (author — X first) — OPEN_ITEMS 1.1
- **Profile pictures (T943/T944, 12-08):** author direction = Kiarostami long-shot (Close-Up '90 / Taste of Cherries palette) — **AUTHOR-PICKED** render `profilepic_learnhadith_kiarostami_00001_`; channel name composited in-palette (deterministic PIL, sky-sampled tint, tracked serif + hairline) → **`data\lesson\profilepics\learnhadith_profilepic_final.png`** — awaiting author OK; 2nd pic (ML account) reuses this base or the doodle variant (`krea2_profilepic_doodle_stickman.json`)
- **First upload (①'s 0 → 1) — VISUAL LANDED (v3/v4):** 6:42 film = `d_visual_6_42.mp4` (2.5D lane, author pick D398; verse split per v4 correction) + `d_doodle_6_42.mp4` + EN/ML caption drafts in the bake-off folder. **Remaining = author's upload call** (6 ready accounts now vs wait for X) + weekly style-rotation plan.
- Malayalam/Arabic font (D228 open) — romanized text until a font lands in `fonts\`
- Longer-story 2D/3D lane (ComfyUI + LoRA — author's "which will be cool") — after the daily rhythm is stable
- **Style rotation plan** (which lane on which day) — author's cross-check of the bake-off outputs + the new staging, then locked here

## 7. HANDOVER BRIEF — 6:42 visual-language build (for the Qwen 4 session, 12-08 08:53)

**Why this handover (author, verbatim core):** "there is no visual language here, we can have that
stickman graphics, in muslim way, we can add more aesthetics such as the stickman is walking and
sitting under a tree, tree have flowers etc … we need visual language, then only the words will
connect with audience … remember the themes animation, we need something like that … we need qwen 4
model for better 3d and 2d animation … lets give all the rendering duties to qwen4 model, lets stop
this, and handover to qwen 4."

**What the task IS:** turn the APPROVED 4-beat script of Al-An'am 6:42 into a **visually staged,
animated 40-second vertical comfort video** — stick-figure-style graphics in a Muslim way, with real
motion and aesthetic detail (author's examples, not an exhaustive list: a stickman **walking**, a
stickman **sitting under a tree**, a **tree with flowers**). The bar = the THEMES ANIMATION (S1
Jaisal race project) — visuals that carry the words, not text cards on a gradient.

**What the task is NOT:** re-writing the approved words (they are locked in the script file below —
D367: if a word change is needed, propose to the author, don't swap silently).

### 7.1 The locked script (single source of truth: `data\lesson\bakeoff\2026-12-08_6-42\script.md`)
| Beat | ~10 s | Text (locked) |
|---|---|---|
| B1 "the weight" | 0–10 s | SOME DAYS, / THE WEIGHT SITS / ON YOUR CHEST. · "And you don't even have the words for it." |
| B2 "relief on the way" | 10–20 s | But relief is not far. / It is already on its way — |
| B3 "the promise" | 20–30 s | "And do not despair of relief from Allah; for no one despairs of relief from Allah except the disbelievers." · THE QURAN · 6:42 |
| B4 "breathe" | 30–40 s | BREATHE. / IT IS COMING. · THE QURAN · 6:42 · "For you, and for everyone / carrying a heavy load today." |

### 7.2 Hard constraints (non-negotiables)
- **Format:** 1080×1920 vertical · **~40 s** (4 × 10 s beats) · **SILENT** — NO music / NO instruments (D041, author is Muslim) · NO audio recitation (D250) — the verse is DISPLAYED as text, never spoken.
- **Tone:** comfort, non-assertive, no preaching (D390). Side = Palestine governs the framing.
- **Brand:** handle **@learnhadithAndQuranDaily** appears in the publish caption (EN + ML drafts prepared for upload; 6 accounts ready, X pending).
- **Palette:** brand palette family (B_indigo was the Tuesday slot; keep the indigo/warm-gold family unless the author picks otherwise).
- **Verify before claiming (D240):** ffprobe every final mp4 (resolution / fps / duration / silent) — `D:\ffmpeg\ffmpeg-2025-08-25-git-1b62f9d3ae-full_build\bin\ffprobe.exe`.
- **D367 loop (HARD):** staging options + data + labeled recommendation → **author picks → then build**. No creative defaults.

### 7.3 What already exists (all in `data\lesson\bakeoff\2026-12-08_6-42\` — reusable as fallback or reference)
| Lane | File | Status |
|---|---|---|
| ① Template B (flat 2D text cards, PIL engine `utilities\lesson_shorts_template_b.py`) | `b_2d_templateB.mp4` | RENDERED + ffprobe-verified (1080×1920@60, 40.0 s, silent) — text-only |
| ② HyperFrames (2.5D motion text, project `session_tmp\hf_6_42\`) | `c_2d5d_hyperframes.mp4` | RENDERED + verified (30 fps, 40.0 s; `check` 0 errors) — text-only |
| ③ Blender 5.2 EEVEE (3D text corridor) | `b_3d_blender.mp4` (v2, superseded) | v3c build works (camera + text solved); **superseded by this handover — do not continue unless the author says so** |
| Keyframes for cross-check | `kf1_b_*.png` · `kf2_c_*.png` · `kf3_d_*.png` (stale v2) | ① + ② keyframes verified; ③ stale |

### 7.4 Machine + tooling context (so the next session doesn't re-learn it)
- **OS:** Windows 11 · **GPU:** RTX 5090 32 GB · 64 GB RAM · one model at a time on VRAM.
- **Blender:** 5.2.2 at `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`. Headless works: `blender -b --python build.py`. Engine name `BLENDER_EEVEE` (NOT `BLENDER_EEVEE_NEXT`). FFMPEG output enum is gone in 5.2 → render PNG frames + encode with the project ffmpeg.
  - **Blender 5.2 headless gotchas (proven this session):** `rotation_quaternion` keyframes do NOT drive the camera (use static `rotation_euler=(radians(-90),0,0)` + **location-only** keyframes) · a SINGLE location keyframe = constant value across ALL frames (need two keys to "hold then move") · a light between text and a back surface casts the text's shadow magnified by (light→surface)/(light→text) · text stacking = cumulative from top (`y_local = H/2 - acc - steps[i]/2`, local +Y = up after Rx(−90°) parent) · test frames = beat centers **120/360/600/840** @24 fps (passing seconds 5/15/25/35 as frame numbers is the bug that hid beat framing) · "exit code: 1" after "Blender quit" = stderr artifact, not failure.
- **ffmpeg:** `D:\ffmpeg\ffmpeg-2025-08-25-git-1b62f9d3ae-full_build\bin\{ffmpeg,ffprobe}.exe` · encode: `-framerate 24 -start_number 1 -i frame_%04d.png -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p`.
- **HyperFrames:** project pattern in `session_tmp\hf_6_42\` (index.html + compositions\b{1..4}.html) — the `hyperframes` / `hyperframes-cli` skills describe the render contract; ② was produced there.
- **ComfyUI (D192 HARD):** live server `E:\comfyUi_latest` :8188 — **the agent NEVER queues/runs ComfyUI**; the author taps Queue in the UI. Building + validating workflow JSON is agent-side and fine.
- **Local LLMs:** brain Qwen3.8-27B @8108 · writer Gemma4-31B @8106 (new files only).
- **DSH GUI:** `http://127.0.0.1:3080` (token) · remote cockpit via Tailscale `https://workstation.tail8cf121.ts.net/?token=SI5PPu9iOFYqA-ZFPYZKCCagCHQ3s_L94-bwI6J1kcw`.

### 7.5 The production loop the Qwen 4 session runs (D367 + D396)
1. **Read this doc** (esp. §7) + `data\lesson\bakeoff\2026-12-08_6-42\script.md`. Words are LOCKED.
2. **Propose the visual language (author picks first — D367):** 2–3 options for the whole video, each = per-beat staging (what the stickman/scene does in B1–B4) + the tooling lane (HyperFrames / Blender / other) + honest cost (time/complexity). Author's own examples to work from: stickman walking · sitting under a tree · tree with flowers.
3. **Author picks** → build in the chosen lane, beat by beat.
4. **Frame review in chat:** render the 4 beat-center frames → show as images → author picks/adjusts (D367) → fix → re-show.
5. **Encode + ffprobe gate (D240)** → final mp4 in `data\lesson\bakeoff\2026-12-08_6-42\` (name it clearly, e.g. `d_visual_6_42.mp4`) + 4 keyframes `kf4_*.png`.
6. **Hand over:** final mp4 + keyframes + EN/ML caption drafts (handle @learnhadithAndQuranDaily) → **author uploads** (6 ready accounts now or wait for X — his call).
7. **Ledger:** `POST /api/episodes` (Java API :8090) → `data\lesson\ledger.jsonl` gains the 6:42 row → engine never repeats it (D393 intervals).
8. **Doc + commit (D396/D131):** update this doc's open-items (first upload done) + version row; `.md` changes committed same turn via `utilities\commit_md.ps1`.
9. **Then:** the weekly style-rotation plan (which lane on which day) = author's cross-check verdict, recorded here before any pipeline change.

## Version history
| v | date | change | why | by |
|---|---|---|---|---|
| v1 | 2026-12-08 | initial architecture (post D393/D394) · 8-account status updated (YT/IG/FB ready · X + pics pending) · D396 doc-first rule adopted | author: "like a team engineering product than the ai slop" | agent + author |
| v2 | 2026-12-08 | **D397: visual language is REQUIRED — text-only rejected** (author: "no visual language here … stickman graphics in muslim way … remember the themes animation") · pipeline + step contract now carry the staging step (step 4) · **render handover to a Qwen 4 session** with full brief (§7: locked script, hard constraints, existing artifacts, machine/tooling gotchas, the D367 loop) · first upload blocked on the visual | author: "lets give all the rendering duties to qwen4 model, lets stop this, and handover to qwen 4" | agent (on author's order) |
| v3 | 2026-12-08 | **6:42 film BUILT in the v2 2.5D lane (author pick, D398):** HyperFrames film project `session_tmp\hf_6_42_v2film` (single 40 s comp: walk-in, sit-on-stone, canopy bloom + verse, breathe close; registry `mesh-gradient-bg` sky layer restyled full-bleed; 22 seeded petals; Cormorant Garamond + Cinzel variable fonts) · check 0 errors · render + ffprobe D240 -> `d_visual_6_42.mp4` + `kf4_*.png` + EN/ML caption drafts in the bake-off folder · ledger POST · registry 3D/richness route evaluated and verdict recorded (EXPERIMENTS 2026-12-08) | author: "we can build the whole thing based on that ... lock in and produce the results" | agent (Qwen 4 session) |
| v4 | 2026-12-08 | **author correction on beat 3:** verse split into TWO frames — half-verse one alone ("And do not despair of relief from Allah;"), then half-verse two with the cite; no full-verse stack in one frame. Re-rendered + ffprobe-gated + kf4 stills regenerated | author: "dont include everything into a single frame and make it conjusting, its not good design and doesnt have visual appeal and the reader may not read everything" | agent (Qwen 4 session) |
| v5 | 2026-12-08 | **Profile pic ① (T943/T944):** Kiarostami long-shot author-picked; channel name added IN-PALETTE (deterministic PIL composite on the render — sky-sampled tint (78,83,80), tracked Georgia + hairline, "aesthetic not random font") → `data\lesson\profilepics\learnhadith_profilepic_final.png`; in-model text route available via `Typnosis_Krea2` LoRA if ever wanted | author: "lets add the channels name with the same aesthetics … we need it to be aesthetic not just using random font" | agent |
