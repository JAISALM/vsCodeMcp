# Session history archive — session-97fe4c18 (D:\models\vsCodeMcp)

Raw ground truth of the big session, extracted 2026-12-29 WITHOUT opening
the GUI session (streamed decompress + JSONL parse; the session file was
the thing crashing DSH at 4 GB heap — see D592 / `docs\DSH_HEAP_OOM_1229.md`).

**Source:** `C:\Users\user\.dsh\sessions\--D-models-vsCodeMcp--\session-97fe4c18-2b68-41c5-bc3b-bde3d700f5c8\session.v4.jsonl.zstd`
— 232,336,675 B, SHA256 `935F6F9F747FD05E09977AC1B65889E8564F4447D51280AEDC20D571E0251939`
(backup: `D:\models\vsCodeMcp\session_tmp\big-session-backup\`, hash-verified).
**Coverage:** 2026-10-17 23:22 → 2026-12-29 13:13 (132,879 events).

## Contents

- `TRANSCRIPT.md` (5.46 MB) — 1,606 USER messages (author verbatim) +
  1,549 ASSISTANT finals (last text block per turn; reasoning and tool
  calls stripped), interleaved by seq. This is the record of every
  decision, correction, and verdict.
- `COMPACTIONS.md` — last 5 auto-compaction summaries (the agent's own
  condensed state at recent points; last one 2026-12-29 13:11).
- `MODELS.md` — 53 model/selection events (which model was driving when).

## Relationship to other records

- `D:\models\vsCodeMcp\COMPACT_RECORD_1229.md` — faithful transcription of
  the compact the author pasted (curated high-level version, §§1–8).
- This archive = raw truth. **When they disagree, this archive wins.**
- Work after 2026-12-29 13:13 is NOT here: DSH heap fix, Scene 1
  compositor pass 1 (superseded), Gate 1 close-out, state consolidation —
  see `project-memory\DECISIONS.md` D592–D595, `CURRENT_TASK.md`, and
  `D:\models\jaisals_workbook\02-ch2-pradhaana\board\CHANNEL2_CURRENT_STATE_1229.md`.

## How new sessions use it

1. Start with `COMPACTIONS.md` (last state) or the current state doc.
2. Grep `TRANSCRIPT.md` for the topic (e.g. `grep -n -i "nemochonk"`)
   and read the surrounding turns. USER entries are the author's words;
   ASSISTANT entries are finals only — intermediate tool work is not here.
3. Re-extract anytime with
   `C:\Program Files\Python310\python.exe D:\models\vsCodeMcp\session_tmp\extract_session97_v2.py`
   (idempotent, overwrites this folder).
