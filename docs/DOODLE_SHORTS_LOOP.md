# Doodle Shorts — Staged Agent Loop (D312, 2026-11-30)

Author (11-30): *"once that passed your confidence meter, then only you should be building things, and you
have to consider the frames, and run all the agents one by one — we have lots of agents so we have to
configure them in loop. That's the best way to get a good output. We should be able to build things for
good result, not just potentials."*

## The rule (non-negotiable)
**Stage N+1 is not built until stage N's GATE passes: frame-based judge areas meet thresholds AND the
judge's own confidence is at or above the floor.** The confidence meter is a GATE, not a report.
Low-confidence verdict = NOT a decision = re-run (never build on an uncertain judgment).

## The roles (our "lots of agents")
1. **Controller (me)** — orchestrates the loop, owns stage config, spawns domain agents ONE BY ONE
   (sequential — their sandbox rule: one owner per file), never edits a stage's file while its agent owns it.
2. **Domain agents (subagents, one per file, run one at a time)** — each owns exactly ONE file for its
   stage. Input: (a) the gate-fail list, (b) the frame-evidence paths (sheets), (c) the style spec
   (their STYLE_BIBLE measured values + repo reference frames). Edits ONLY its own file. Returns a summary.
3. **Judge (`:8100` VLM via `utilities\closeness_meter.py`)** — frames ONLY (matched side-by-side sheet,
   never code-reading or vibes): per-area 0-10 + confidence + fix list. `--gate` = machine-readable verdict.

## Stage graph (each gate must pass before the next stage is BUILT)
| # | Stage | Owned file(s) | Agent | Gate (areas ≥ threshold, conf ≥ 0.7) |
|---|---|---|---|---|
| 0 | Engine | Remotion project | me | render succeeds + character visible (manual, once) |
| 1 | World | `src/doodle/world.ts` | world-agent | scene ≥ 8, palette ≥ 8 |
| 2 | Character | `src/doodle/worker.ts` | char-agent | character ≥ 9, motion ≥ 7 |
| 3 | Camera | `src/doodle/story.ts` | cam-agent | camera ≥ 8 |
| 4 | Captions | `src/doodle/captions.tsx` | caption-agent | captions ≥ 8 |
| 5 | Audio | `audio/*.py` | audio-agent | loudness −14 ±1 LUFS + silence scan (`short_qa.py` — mechanical, NOT VLM) |
| 6 | Final QA | — | — | `short_qa.py` every frame + full meter PASS conf ≥ 0.7 → **AUTHOR GATE** |

## One iteration (per stage)
1. Render the stage comp — mechanical runner: `shorts_loop.py --stage <name> --render "<cmd>"`.
2. Extract matched frames → labelled sheet (ours vs target reference).
3. Judge: `closeness_meter.py --ours <mp4> --ref <mp4> --gate "scene=8,palette=8" --min-conf 0.7 --stage <name>`.
4. **GATE PASS (exit 0)** → stage done → next stage's agent is spawned.
   **GATE FAIL (exit 2)** → fix list goes to that stage's domain agent (subagent, sequential) →
   agent edits its ONE file → goto 1. **Max 3 iterations per stage**; a 3rd failure STOPS the loop and
   hands the author the sheet + fix list (escalate, never loop forever — electricity rule).
5. Every verdict + sheet saved `session_tmp\loop\<stage>_iter<N>.json` — the audit trail the author inspects.

## Frame-evidence rule
Every agent decision (and the judge) runs on **actual extracted frames** (PNGs + sheets), never on
code-reading or assumption. Domain agents receive sheet PATHS as input; the author's review = sheets + mp4.

## Electricity budget (author's standing rule)
One iteration = 1 render (180 f ≈ 1 min @720p / ~5 min @1080p for 60 s) + 1 judge call (~40-60 s brain).
A 3-iteration stage ≤ ~10-15 min render. The loop only renders when a gate needs it — no speculative renders.

## Current state (11-30)
- Meter gate mode BUILT (`closeness_meter.py --gate "area=thr,..." --min-conf 0.7` → exit 0/2).
- Engine stage 0 = PASSED (bridge template ported + rendering; see D311 UPDATE in DECISIONS).
- Runner: `utilities\shorts_loop.py` (mechanical iteration: render → meter-gate → verdict+fixlist).
- Next: stage 1 (world) on the DOODLE comp — needs the comp to exist (stage 2 of the adoption plan:
  `src/doodle/*` from our v2 scene + their engine).
