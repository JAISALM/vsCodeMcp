# JAISAL CUT (thejaisalcut) — QUALITY RULES (2026-12-12, author ask: "define a set of rules to ensure the
quality of work u are giving, right now its not upto the mark and needs 4 or 5 manual iteration to fix things")

**STATUS: DRAFT v1 — author to approve / prune. His top 2 recurring fixes become the first numbered rules in §G
(he names them, I append verbatim + rule in the same turn, D131).**

Why this file exists (record, not opinion):
- "one review round per video (13-round lesson)" — already a standing rule (CHANNELS_PLAN §Ch3 standing rules) —
  the iteration count is the known complaint on THIS lane too.
- The recurring jaisal-cut fix classes are already measured in memory: style drift (D021) · pose drift (denoise
  0.3 + anchor-to-reference lesson, 2026-08-27) · climate break (D024) · tone clash (D025) · character
  duplication (Krea2 quirk) · prompt bloat (D020: 5-image/500-word prompt = BAD; 2–3 refs + simple = GOOD) ·
  stale character text leaking in (LCPositive blonde leak, 2026-10-31) · face re-rolled per shot (D023).
- The rules below = those measured lessons + the hard standing rules, turned into a PRE-HANDOFF GATE so the
  fix never reaches the author as a fix.

---

## §A. What I hand over for this channel (deliverable types)

1. **Remake script** — beat map + full dialogue (per §C).
2. **Shot list / storyboard** — per shot: purpose, refs used, camera, action (per §D).
3. **Per-shot R2V prompts** — 6-section, wired into a VALIDATED workflow (per §D).
4. **Reference / asset plan** — face lock + style set (per §D).
5. **Caption / dialogue pass** — verbatim (D316).
6. **Packaged video** — ffprobe-verified (D240), LUFS-checked, to the agreed delivery folder.

## §B. Universal pre-handoff gate — EVERY deliverable, before the author sees it

| # | Rule | Source |
|---|---|---|
| R-Q1 | **No guessing.** Every claim in a deliverable verified against a source: the original film's beat, a memory file, or a file on disk (Test-Path / read-back). Named root cause for anything uncertain — never "probably / stale / leftover" as a final word. | D291 |
| R-Q2 | **Self-check block attached to every handoff:** what I verified + the evidence (paths, line numbers, frames, validate output) + the open author calls (labeled, D367). A bare file without its self-check is not a handoff. | D407 pattern |
| R-Q3 | **Hard-rule compliance pass before handoff:** D041 no music (full clause in `non_diegetic_music`) · D137 characters (char1/char2, no deprecated schoolboy) · D316 verbatim captions · D240 ffprobe-verify every video build · D017/D020 prompt shape · T949 any workflow copied to the UI dir in the SAME turn + Test-Path · D192 nothing GPU-queued by me. | standing |
| R-Q4 | **ONE review round per deliverable** (the 13-round lesson). Handoff = deliverable + self-check + open calls. Author fixes → I apply in ONE round → closed. If a fix reveals a missing rule → it becomes a numbered rule in §G the SAME turn, so that exact fix never costs a round again. | 13-round lesson |
| R-Q5 | **Memory + commit same turn** for every rule added, deliverable closed, or state change. | D131 |

## §C. Script rules (the remake lane — Ayyappanum Koshiyum / Ponniyin Selvan → cricket re-skin)

| # | Rule |
|---|---|
| R-S1 | **Beat map FIRST, always:** a table — original scene → what changes to cricket → what is KEPT (joke, beat, punchline, emotion). No beat map → no script. (This is where "not up to the mark" usually starts: the reskin changes the joke, not the setting.) |
| R-S2 | **Reskin the setting, keep the humor.** The original's beat structure and punchlines carry; only the world (film set → cricket world) changes. |
| R-S3 | **HALAL / IP flags where real-actor likeness is involved** — flagged with the practical note, decision = author's/scholar's (11-19 note). Never decided by me (D367). |
| R-S4 | Punchline / last line = author's words, or explicitly flagged as my draft for his pick. |
| R-S5 | Language / tone / length for the first video = OPEN AUTHOR CALL (listed in §H) — no silent default. |

## §D. Video-shot rules (refs + prompts + workflows)

| # | Rule | Source |
|---|---|---|
| R-P1 | 6-section R2V structure, station standard, NO bloat (no 500-word essays). | D017, D216 |
| R-P2 | **2–3 reference images max**, each with ONE explicit job (identity/style/pose/anchor), mapped 1:1 to a shot, `<Picture N>` tags in connection order. | D020, D018 |
| R-P3 | **Style set pre-generated BEFORE the video shots** (Krea2-styled reference set) so H3 doesn't smooth the look away. | D021 |
| R-P4 | Faces locked with identity-edit **ref_boost 4.0**; "ONLY ONE character, no other people, no duplicates" in every Krea2 prompt; no faceless characters. | D023, D137 |
| R-P5 | ONE climate / lighting tone across the piece (no rain-then-sunny jumps); references tone-matched to the scene (not the neutral sheet). | D024, D025 |
| R-P6 | Pose work: denoise ≤ 0.3 for preserve-pose edits; anchor the pose to the reference ("EXACTLY matching"), don't re-describe it as a new action; concrete pose negatives. | 2026-08-27 lesson |
| R-P7 | `validate_workflow` = 0 errors + full node count converted + no pruning warning, BEFORE any handoff. Workflows copied to `user\default\workflows\` SAME turn + Test-Path (T949). | D240 pattern, T949 |
| R-P8 | Every text node in the prompt chain audited for stale character text (the blonde-leak lesson) — dump ALL LCPositive/CLIPTextEncode/primitive widgets, not just the prompt bodies. | 2026-10-31 lesson |
| R-P9 | Audio: natural sounds only; NO music / melody / beat / instruments anywhere (D041, his faith, permanent). | D041 |

## §E. Handoff format (this channel, every time)

```
<deliverable>
WHAT I VERIFIED:  <evidence — paths / read-backs / validate output / ffprobe>
OPEN CALLS (yours): 1. ... 2. ...        (labeled, D367)
NEXT STEP:  <one line>
```

## §F. The loop that kills the 4–5 iterations

1. I start → §B gate runs (R-Q1..R-Q3) → handoff with self-check (§E).
2. Author reviews ONCE → his fixes are applied in the same round (R-Q4).
3. Every fix I didn't anticipate → I append it as a numbered rule in §G (with his quote, D316 pattern) in the SAME turn (R-Q5).
4. §G grows → next deliverable's §B gate is stronger → rounds trend to 1.

**This file is the single source of truth for thejaisalcut quality. I re-read it before every deliverable starts.**

## §G. Author-feedback rules (numbered, cumulative — his fixes, his words)

- **PRE-SEEDED from the record** (measured lessons above, listed so the gate has teeth from day 1):
  style-drift (D021) · pose-drift (0.3 + anchor) · climate-break (D024) · tone-clash (D025) · duplication (Krea2) ·
  bloat (D020) · stale-text leak (10-31) · face re-roll (D023).
- **AUTHOR'S RULES (to be added this turn, his top 2 recurring fixes, his words):**
  1. — (awaiting author)
  2. — (awaiting author)

## §H. Open author calls (D367 — his, not mine)

1. **First remake:** Ayyappanum Koshiyum or Ponniyin Selvan (both on the 11-19 plan)?
2. **Language of the remake videos** (Malayalam / English)?
3. **His top 1–2 recurring fixes** — the exact things he most often re-does — for §G.1–2.

## §I. Standing (unchanged)

D041 no music · D137 characters · D192 author runs GPU · D240 ffprobe · D291 named root cause · D316 verbatim +
one-round · D367 no creative defaults · D131 memory+commit · D258 thejaisalcut = cinema lane, slow-burn, its own
timeline (NOT in the December daily-cadence pressure).
