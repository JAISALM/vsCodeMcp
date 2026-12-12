# PENDING TASKS — MASTER INDEX (rewritten 2026-12-13, D448 — per-channel separation)

Every pending item now lives in its **channel board**. One channel = one file = one session type.
This file is the index only — **do not add items here.**

## Where things live
| Channel | Board | State |
|---|---|---|
| ① learnhadith (daily) | `docs/channels/CH1_LEARNHADITH.md` | built — first video READY (author upload) + 4 author gates |
| ② pradhaana (revenue) | `docs/channels/CH2_PRADHANA.md` | LOCKED — 4 items separated (script / listen / ML source / build) |
| ③ thejaisalcut (film) | `docs/channels/CH3_JAISALCUT.md` | **D449 restructure = tomorrow** — 8 items separated |
| ④ football (frozen) | `docs/channels/FOOTBALL_FROZEN.md` | FROZEN Jan 2027 — CodecOPSD ×4 + desk_setup ×2 + media separated |

## Shared
- **`docs/channels/SESSION_PROTOCOL.md`** — per-day/per-channel rules · hard rules (D192/D367/D041/D447) · EXO2EGO kit · ComfyUI restart · voice lane · Basalt A/B · morning RAG check · commit standard.
- **EXO2EGO kit** (shared tool): `E:\exo2ego` 5 buttons — `docs/EXO2EGO_KIT.md`.

## Commit standard (author 12-13: "proper workflow commit for all the channels separately")
- Per-channel subjects: `ch1(learnhadith): …` · `ch2(pradhana): …` · `ch3(thejaisalcut): …` · `ch-football: …`
- Structure / protocol / memory changes = separate commit.

## Still-true pre-run facts (carried, verified 12-13 00:3x)
- Node status: ALL live except **CodecOPSD set** (pack on disk, loads on restart) · `sol_vae int8_convrot` MISSING (fp16 present) · pika flex + turbo PRESENT.
- Prompt fixes (all validate 0/0): olympic named/positional sync · keystone R2V node 110 · camref node 138 identity-agnostic.
- **D447 audit gate ACTIVE** on every workflow before "ready".
