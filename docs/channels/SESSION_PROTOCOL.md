# SESSION PROTOCOL — per-day / per-channel (2026-12-13, D448)

Author (2026-12-13): "we will work on this tomorrow and get a betetr working items, and we will make a proper workflow commmit for all the channels separately, and lets keep each and every item separate before we work on them individually, hopefully we can work on separate sesissons per channel instead of this large session."

## Board map (one channel = one file = one session type)
| Channel | Board | Session type | State (12-13) |
|---|---|---|---|
| ① learnhadithAndQuranDaily | `CH1_LEARNHADITH.md` | **DAILY** | built — author gates (upload, best-5, font, audio, Gmail) |
| ② pradhaana_prashnam | `CH2_PRADHANA.md` | **per-script** | LOCKED — author gates (script, listen, build) |
| ③ thejaisalcut (film) | `CH3_JAISALCUT.md` | **per-remake** | **D449 restructure = tomorrow** — 8 items separated |
| ④ Football Talkies | `FOOTBALL_FROZEN.md` | per-match (frozen) | FROZEN → Jan 2027 — CodecOPSD ×4 + desk_setup ×2 separated |

## Hard rules in EVERY session (no exceptions)
- **D192** — author runs ComfyUI (agent never queues workflows; VRAM shared with Qwen)
- **D367** — no creative decisions for the author (options + data; his call)
- **D041** — no music, ever (natural sounds only)
- **D447** — audit gate before any workflow is called "ready" (prompts + refs = ours · media staged · duration stated)
- **T949** — every workflow copied to `user\default\workflows\` SAME turn + Test-Path verified
- **`docs/WORKFLOW_BUILD_STANDARD.md`** — 10-item bar; missing item = draft, said explicitly
- **D241 / D240** — 40 s + 2×20 s cuts, ffprobe-verified in every build
- **D131** — memory + commit in the same turn the state changes

## Shared tools & actions (not channel-specific)
| Item | Where | State |
|---|---|---|
| **EXO2EGO** 3rd→1st person (WSL, 5-button kit) | `E:\exo2ego` · `docs/EXO2EGO_KIT.md` | ✅ 100% ready — `exo2ego_run_sample.bat` first |
| **ComfyUI restart** (CodecOPSD pack + `--enable-agent` + manager fixes) | author's bat | ⚠️ author's timing (D192) |
| **Voice lane** (ML narration, D417) | `voice_project\` | ⏸ blocked on donor audio (friend, after juma) |
| **Basalt A/B** (Swift 32G vs old 43G, :8112) | — | author's run → delete loser |
| **Qwen4-35B-A3B** = working model for upcoming items (D433 addendum 4) | :8112 | ✅ live |

## Morning (every workday, before channel work)
1. RAG 06:00 check per AGENTS.md hard rule (task + `audit.log` / `scheduled.log` / `skips.log` + store freshness; manual fallback if dead).
2. Report digest state → THEN open the day's channel board.
3. Ch1's digest = its scenario beat (one news fetch, two lenses — Islamic / issue perspective).

## Session hygiene (why this exists)
- Long mixed session = forgotten items + garbage results (author's own diagnosis, 12-13).
- Each session: open ONE channel board → work ONE item → close with board updated + memory + **per-channel commit**.
- Commit standard (author 12-13: "proper workflow commit for all the channels separately"): subject prefixes `ch1(learnhadith):` · `ch2(pradhana):` · `ch3(thejaisalcut):` · `ch-football:` — structure/protocol/memory changes in a separate commit.

## THIS session (12-12 → 12-13) closes after the board is accepted
No new items, no RAG/batch work from here (author's standing order). First Ch3 session = D449 restructure.
