# ARCHITECTURE — Channel ① learnhadithAndQuranDaily (v1, 2026-12-08)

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
      RENDER — Template B engine (PIL + numpy, OFFLINE, 1080×1920@60, weekday palette D244)
                    ↓
      FRAME REVIEW — frames shown as images in chat → AUTHOR picks / adjusts (D367)
                    ↓
      CUT 2×20 s + ffprobe gate (D240)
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
| **CONTENT** | 4-beat script + Template B render + 2×20 s cut | `utilities\lesson_shorts_template_b.py` | agent builds · author decides (D367) | D250/D041/D244 |
| **PUBLISH** | 8 accounts (EN+ML × YT/IG/FB/X) | author's accounts | author uploads | OPEN_ITEMS 1.1 |

## 4. Step contract (who does what — the D367 loop)

| # | Step | Agent does | Author does |
|---|---|---|---|
| 1 | Context | 06:00 RAG run + honest digest report (D291) | — |
| 2 | Selection | run the TOP-5 gate, present 5 with scores + reasons | **picks 1 (or names a context)** |
| 3 | Script | draft 4 beats, non-assertive comfort (D390) | **approves / edits the words** |
| 4 | Render | Template B render (weekday palette D244) | — |
| 5 | Frame review | show frames as images in chat | **picks / adjusts (D367)** |
| 6 | Cut + verify | 2×20 s cuts + ffprobe (D240) | — |
| 7 | Upload | hand files + EN/ML caption drafts | **uploads (6 ready accounts; X when done)** |
| 8 | Log | `POST /api/episodes` → ledger | — |

## 5. Change protocol (D396)
1. A change is needed → **update this doc first** (the section it touches + a version row: date, change, why, by).
2. Commit (D131) — the doc change is the record.
3. Then change the code / process to match.
4. Anything in chat that contradicts the doc = the doc wins (until a version row says otherwise).

## 6. Open items (this channel)
- X account + both profile pictures (author — X first, one by one) — OPEN_ITEMS 1.1
- **First upload (①'s 0 → 1)** — in progress: selection → script → render → review → cut
- Malayalam/Arabic font (D228 open) — romanized text until a font lands in `fonts\`
- Longer-story 2D/3D lane (ComfyUI + LoRA — author's "which will be cool") — after the daily rhythm is stable

## Version history
| v | date | change | why | by |
|---|---|---|---|---|
| v1 | 2026-12-08 | initial architecture (post D393/D394) · 8-account status updated (YT/IG/FB ready · X + pics pending) · D396 doc-first rule adopted | author: "like a team engineering product than the ai slop" | agent + author |
