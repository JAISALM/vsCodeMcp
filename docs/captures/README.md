# `docs/captures/` — session capture series

One file per work session that produces details "we might need later, but don't know when".
Captures are SNAPSHOTS (as-of date stamped in the file header) — the live source of truth is
`rag/config.json`, `project-memory/DECISIONS.md` (D-numbered entries), and the store
(`rag/news/...`); a capture links to those, never replaces them.

## Naming convention

```
docs/captures/SESSION_CAPTURE_YYYY-MM-DD.md
```

- One file per calendar day of agent work (multiple sessions the same day = same file, appended).
- If a capture grows a distinct durable topic (e.g. a tool gets a full manual), split that topic
  into its own `docs/<TOPIC>.md` and leave a pointer in the capture.

## Structure of every capture (keep this section order)

1. **Header** — what the file is, as-of date, pointer to the live source of truth + D-number cross-refs.
2. **Config/state tables** — every list the session touched (handles, terms, scopes, models, files) with file paths.
3. **Mechanics** — how each system works, WHY it works that way (measured evidence, not guesses), code locations, dry-run commands.
4. **Decisions** — author's verbatim orders + the evidence split + the resulting policy (D-number).
5. **Pending/owed table** — item | owner (author/agent) | notes. This table is the bridge to `project-memory/PENDING_ITEMS.md`.

## Relation to the other "P" series (do not confuse)

| Series | Location | What it is |
|---|---|---|
| **SESSION_CAPTURE_*** | `docs/captures/` | per-day session snapshots (this series) |
| **PENDING_ITEMS.md** | `project-memory/` | the ONE-BY-ONE QUEUE (author directive 2026-10-24: "list them out and we will do one by one") — items **P1–P9** (P1 Malayalam dub/LatentSync · P2 Blender→H3 · P3 character LoRAs · P4 H3 R2V scenes · P5 SFX/DaVinci · P6 SeedVR2 · P7 long-shot suites · P8 workflow inventory (DONE) · P9 incoming-queue log) + a DO-NOT-RUN dead-routes list. Each item carries: what / ready (verified on disk) / not-started order / rules. |
| **P9–P11_WORKFLOW_SHEET.md / *_BATCH.md** | `project-memory/` | workflow sheet + batch files for the incoming-queue batches (the "P10 batch = 10 workflows" pattern). |
| **CURRENT_TASK.md** | `project-memory/` | the day-by-day running log (top = newest); OWED-NEXT lines feed the pending table. |

## Index

| File | As of | Topics |
|---|---|---|
| `SESSION_CAPTURE_2026-11-30.md` | 2026-11-30 ~08:00 IST | RAG discovery config (X handles 18 / X terms 18 / HF terms 9 / Reddit 3 tiers incl. scoped+paged search tier mechanics) · RGBMoCap HMR backends (ExMR default, keep-both policy, poll evidence) · H3 style-transfer LoRA (Ashmotv, 2 files) · ComfyReel (cloned, restart pending) · pending/owed table |
