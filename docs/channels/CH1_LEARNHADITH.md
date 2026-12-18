# CH1 — learnhadithAndQuranDaily (daily automation anchor)

> SEPARATED BOARD — 2026-12-13 (D448: one channel = one file = one session type; every item separate, worked one at a time).
> Session type: **DAILY** (see `SESSION_PROTOCOL.md`).
> State: **BUILT + IDLE since 11-26** — every remaining item is an author gate (D367).

## Identity
- Handle: `learnhadithAndQuranDaily` (author-confirmed 11-19: "daily only, dialy is a different meaning")
- Purpose (author): "for becoming better muslim"
- Language: **EN + ML** (separate pages) · 4 platforms × 2 languages = **8 accounts**
- Cadence: DAILY from 2026-11-25 · 1080×1920@60
- Format: 40 s 4-beat — TODAY'S SCENARIO (0–5 s) → THE WORD (5–13 s) → THE EXPLANATION (13–32 s) → THE WARNING (32–40 s) · full spec `docs/CHANNELS_PLAN.md` §Channel 1
- Tone: non-assertive comfort, no preaching, always source + warning (D250 no recitation · D390)

## State (2026-12-13)
| Piece | Status |
|---|---|
| Template B engine (v8, 7 palettes) | ✅ re-run GREEN |
| lesson_ledger.py interval program (D395) | ✅ SELFTEST 8/8 |
| Java API (D394) | ✅ mvn 6/6 · Tailscale-ready (:8090) |
| corpus.json | ✅ 37 items — ALL in author review queue (D367) |
| **Channel ① FIRST VIDEO — 6:42** (author 12-08 12:07: "masha allah … the chanel 1, first video is ready") | ✅ `data\lesson\bakeoff\2026-12-08_6-42\` — `d_visual_6_42.mp4` + `d_doodle_6_42.mp4` (ffprobe-gated) — **awaiting author upload** |
| Ubu al-Amal launch piece | ✅ shipped 11-25 |
- Channel idle since 11-26 — **nothing agent-side missing**; the gates below are all author calls.

## ITEMS (each separate — one per session, author may reorder)
| # | Item | Owner | State |
|---|------|-------|-------|
| 1 | **First video upload** (6:42 ready pair) + weekly style-rotation plan (D396) — **author target: Dec 15 (D450)** | author (upload) / agent (plan) | ⏳ awaiting author |
| 2 | **Pick 1 from best-5** (stage B — `project-memory/RECONSTRUCTION_PLAN.md` §2.1) | author | pending |
| 3 | **Arabic font gate (D228)**: fetch Amiri + verify libraqm shaping, OR stay romanized | author | pending |
| 4 | **Audio mode**: B (ambient-only) vs Voice Studio narration (D239) | author | pending |
| 5 | **Upload + 8-account Gmail** (fresh Gmail = author's action — agent cannot create accounts) | author | pending |
| 6 | **First full daily after gates** (stage contract A→E: scan → pick → script → produce → package) | agent (author gates each stage) | pending items 2–5 |

## DAILY SESSION PROTOCOL (one channel, one day, closed)
1. Morning RAG check (06:00 task + audit surfaces — AGENTS.md hard rule) → digest feeds the scenario beat.
2. Agent presents best-5 scenarios (RAG + Islamic lens) → **author picks 1** (D367).
3. Script per locked 4-beat spec → author approves.
4. Produce (Template B + narration per audio-mode gate) → frame review at beat centers 5/15/25/35 s (author's eye).
5. Package: 40 s + 2×20 s cuts (D241) · ffprobe verify (D240) · EN/ML captions.
6. **Author uploads** (8 accounts) → ledger `POST /api/episodes` → board updated + commit.
- No new items from other channels during a Ch1 session. No creative decisions (D367).

## Pointers
- Master spec: `docs/CHANNELS_PLAN.md` §Channel 1
- Stage contract A→E + corpus: `project-memory/RECONSTRUCTION_PLAN.md` §2.1
- Architecture v2 (Qwen-4 handover brief): `docs/ARCHITECTURE_CH1_LEARNHADITH.md`
- Open items sheet: `docs/OPEN_ITEMS.md` §1
- Shared rules/tools: `docs/channels/SESSION_PROTOCOL.md`
- Design styles + build-agent ask-protocol (common CH1+CH2): `docs/DESIGN_STYLES.md`
