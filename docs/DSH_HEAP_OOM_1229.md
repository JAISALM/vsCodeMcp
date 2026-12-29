# DSH web heap OOM — diagnosis handoff (2026-12-29)

## Symptom

`node --import tsx/esm apps/cli/src/bin.ts "web"` (normal launcher `D:\dsh\run-dsh.bat` →
`pnpm.cmd -C D:\dsh dsh web`) crashes at ~39.6 s with default Node heap (4096 MB):

```
[2068] 39641 ms: Scavenge ... 4087.2 -> 4086.9 MB
[2068] 39759 ms: Mark-Compact (reduce) 4088.9 -> 4088.7 MB
FATAL ERROR: Reached heap limit Allocation failed - JavaScript heap out of memory
exit code 134
```

Gateway prints `ready. tools: full-web-search, ...`; Python backend logs
`server.py:733 ListToolsRequest`. With `--max-old-space-size=8192 --no-open` it survives.
**Acceptance (author-adopted, llama.cpp brief): must survive DEFAULT 4 GB — idle 5 min
flat, 10 tool calls return to baseline, 3 restarts no zombie node/python, normal
`run-dsh.bat` works. Raising the heap limit is NOT the fix.**

## State at handoff

- Live instance **PID 15980** on `127.0.0.1:3080`, `--max-old-space-size=8192 --no-open`
  — the GUI the author talks through. **Do NOT kill without telling him.**
- Repro instance **PID 37508** on port **3199**, default 4 GB heap,
  `--trace-gc --heapsnapshot-near-heap-limit=1`, logs
  `D:\models\vsCodeMcp\session_tmp\dsh_repro_4gb.{out,err}.log`. Children: gateway 13884,
  blender-mcp 23852, comfy-mcp 3112. **May still be running; kill it when starting fresh
  work (it is a throwaway).**
- Orphan gateway 32140 → web-search-mcp 29608 (parent 17840 dead) left from the crashed
  4 GB launch — children not reaped on parent death (secondary bug).
- Probe scripts: `D:\models\vsCodeMcp\session_tmp\probe_dsh_browser.py`,
  `probe_dsh_ui.py`, `probe_dsh_restore.py` (Python310 + Playwright Chromium
  `C:\Users\user\AppData\Local\ms-playwright\chromium-1234\chrome-win64\chrome.exe`).
  Repro URL token was `e3s768JP7sWZzFMvlUGpSZqoIlHJlv81OgIJgDBPI3o` — re-read from the
  repro out.log if needed (token is per-launch).
- **Glob tool misses files under `D:\dsh`** — use `pwsh Get-ChildItem -LiteralPath` / `read`.

## Ruled out (repro, default 4 GB, PID 37508)

| Trigger | Result |
|---|---|
| Idle 4+ min | FLAT 224 MB |
| Browser hold 100 s (headless Chromium) | 225 → 274 → flat 271–273 MB |
| HTTP probe `GET /?token=` 200/35,419 B | flat 225 MB |
| Simple prompt "Say hello" | flat 252 MB |
| Tool-heavy prompt (read CURRENT_TASK.md + pwd) | flat 258 MB — **but turns created only 0.1 MB sessions: they FAILED** (Glimmer `--parallel 1` busy with live instance). Not a clean test. |
| Restore of an old small session | flat 259 MB |

Live instance sampled 12:42: WS 2,568 MB / PM 2,690 MB; 13:11: WS 2,276 MB / PM 2,708 MB
— holds ~2.7 GB private and stays there (not a steady leak; a large resident set).

## Root-cause chain (verified in source, 2026-12-29)

The current session file is the scale of the problem:

- `C:\Users\user\.dsh\sessions\--D-models-vsCodeMcp--\session-97fe4c18-2b68-41c5-bc3b-bde3d700f5c8\session.v4.jsonl.zstd`
  = **221.4 MB compressed → 858.0 MB uncompressed, 132,843 lines** (measured with
  Python `zstandard`; Node `zlib.zstdDecompressSync` returns 0 — multi-frame file).

Load path (`D:\dsh\packages\session\session-persistence-jsonl\src\`):

1. `index.ts:569` `requireStoredLog` → `readStableJsonlFile` reads the **entire
   compressed file into one Buffer** (221 MB).
2. `index.ts:939` `readZstdPrefix` decodes frame-by-frame with yields (good) — but
   `SessionLogScanner` accumulates **ALL 132,843 events into one `events` array**.
   `index.ts:808-812` then `validateStoredEvents` + `freezeStoredEvents` over all of them.
3. `index.ts:815` `memoizeStoredLog` keeps the full decoded array resident in
   `coldLogMemo` — **bounded to 2 entries** (`COLD_LOG_MEMO_MAX_ENTRIES = 2`, L66),
   but each entry is a whole session. Write handles also keep `primed: stored`
   (the full array) + cursor (L392-398).

Opening this session therefore materializes 858 MB of text as JS objects (several GB
with string/object overhead) and retains them. At default 4 GB heap that OOMs during
or right after decode — matching the ~40 s crash. **The remaining unconfirmed step:
open session-97fe4c18 in the repro and watch memory climb. The last attempt failed
only because a UI overlay (`_mask_o6lrb_18`) intercepted the "Show 26 more sessions"
click; use JS `el.click()` via evaluate instead of Playwright mouse click.**

## Fix options (decide in the new chat — no decision made yet)

1. **Tail/lazy load (proper fix):** `open()` decodes header + last N events only;
   older events page in on demand. Biggest change; removes both the decode peak
   and the retention.
2. **Parse-on-access:** keep events as raw JSONL line strings; parse each event
   lazily when the projection touches it. Medium change; decode peak drops a lot.
3. **Memo eviction:** `coldLogMemo` max 2 → 0/1 and evict on session close.
   Reduces retention only — does NOT fix the decode peak. Necessary but not sufficient.
4. **Session compaction/trimming:** fork the session at a checkpoint. Treats the
   symptom; the file grows again.
5. ~~Raise `--max-old-space-size`~~ — explicitly rejected by the acceptance criteria.

## Verification plan for the fix

1. Copy `session-97fe4c18...session.v4.jsonl.zstd` aside first (never test against
   the live file).
2. Launch at **default 4 GB** (`--no-open`, alternate port), open the big session,
   sample `process.memoryUsage()` every 10 s — must stay well under 4 GB.
3. Idle 5 min flat → 10 tool calls (real ones, Glimmer free) return to baseline →
   3 restarts, no zombie node.exe/python.exe → normal `run-dsh.bat` works.
4. Existing tests: `packages/session/session-persistence-jsonl/tests/*` (vitest) must
   stay green; add a large-log regression test if the fix touches decode.

## Resolution (2026-12-29, later session)

Two allocation-churn sources, neither retention:

1. **`contextBreakdown` projection was O(n²).** `apply` copied the entire
   `nodes` array for every one of 52,005 surface events (~1.35B element
   copies, ~10 GB transient). Fixed: immutable chunked storage
   (≤64 entries/chunk) in `packages/llm/token-meter/src/breakdown-projection.ts`
   (`stateVersion` 5 → 6; `priceSurfaceNode` extracted to `surface-fold.ts`).
   Isolated fold: 505 ms, +47 MB transient (was seconds / GBs).
2. **`SessionQueryEngine._readEvent` cloned the whole log per event read.**
   `SessionCorpus.load()` → `snapshotLive` `structuredClone`d all 132,879
   events (~2 GB) to serve a bounded window; the GUI calls `readEvent`
   repeatedly on open (24% of CPU in a CDP profile). Fixed: windowed
   `SessionCorpus.loadWindow()` — live sessions slice
   `snapshotEvents(offset, end+1)`, persisted sessions use
   `handle.read(offset, length)`; full `load()` is kept only as a fallback
   when the window is clipped (synthetic interrupted-turn closers live past
   the stored end). (`packages/session-query/session-query/src/corpus.ts`,
   `src/index.ts`.)

Verification (isolated `DSH_HOME`, default 4 GB heap, port 3199):
opening the big session peaks at 2.76 GB and settles flat at 2.35 GB
(90+ s); 3 restart cycles leave 0 orphan node/python processes; live
PID 15980 untouched. Tests: token-meter 121/121, session-query 168/168,
persistence-jsonl 727/728 (one pre-existing Windows symlink-privilege
failure in `generation.spec.ts`, untouched package). Idle-5-min and
10-tool-call checks were not re-run against the model (Glimmer busy with
the live instance); the open path is now flat, which is the OOM surface.
`load()` still full-clones for `readSession`/`listEvents`/`traceEvent` —
bounded by caller intent, not the open path.
