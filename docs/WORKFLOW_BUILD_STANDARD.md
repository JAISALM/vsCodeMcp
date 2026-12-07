# WORKFLOW BUILD STANDARD (2026-12-07, T924/T925)

Author's demand (2026-12-07, after 80+ iterations and a missed deadline):
"WHEN CREATING COMFYUI WORKFLOW YOU SHOULD ALWAYS THINK ABOUT THE GOAL:
1) KEEP THE PROMPT READY … CHECK THE PROMPT MD FILE TO GET THE ACCURATE WAY OF
PROMPTING AND DELIVER THE WORKFLOW WITH PROPER PROMPTS … 2) ALWAYS KEEP GROUPED
NODES WHEN WORKING ON BIGGER ITEMS … I WANT YOU TO EXTRACT DETAILS FROM THEM
[50+ proven workflows] AND KEEP AN AGENT FOR BUILDING THE WORKFLOW PROPERLY. …
THE PLANNING AGENT, THE WORKFLOW BUILDER AGENT. WE WILL PLAN FOR A SHOT, AND WE
WILL BUILD IT PROPERLY, I DONT WANT ANY SECOND GUESING OR LOOPING INDEFINITELY."

**Minimum bar: a workflow that misses any item below is NOT delivered.**

---

## Stage 1 — PLANNING (the "planning agent")

Before touching any file, write a **SHOT PLAN** per shot. Author approves the
plan; only then is a build started. Plan items:

1. **Shot id + purpose** — what the shot must show, one line (his words, not invented).
2. **Subject + costume** — exact, from his spec (e.g. S1 = royal blue tee + white
   circular fist emblem left chest + royal blue track pants white side stripe +
   white sprint shoes). Never a creative substitute.
3. **Refs** — file name + role per ref, in connection order:
   `<Picture 1>` = ref_image_0, `<Picture 2>` = ref_image_1 … (D017/D020: 2–3 max).
4. **Duration** — seconds AND the frame value (a = seconds, formula
   `max(5, round(a*24)) + (5 - (max(5, round(a*24)) % 17)) % 17`;
   a=5→124 · a=10→243 · a=15→362). One number, stated in the plan — no 5/10/15 drift.
5. **Beats (event curve)** — timestamp + action per beat, matching the duration.
6. **Soundscape** — natural only, beat-synced to the beat timestamps (D041).
7. **Exclusions** — ONE targeted "Do not carry over …" (never a wall of negatives).
8. **Full prompt text** — to the 6-section standard below, written BEFORE the build.
9. **Output prefix** — where the file lands (`output\<prefix>_0000N.mp4`).
10. **Verification** — the 2-line visual check the author performs before/after the run.

The shot plan is the single source of truth for the build. If a build deviates
from the plan, the build is wrong, not the plan.

## Stage 2 — BUILD (the "builder agent")

Build/edit the file strictly from the shot plan. Checklist, every time:

1. **PROMPT IN THE FILE (the #1 failure this project kept repeating):**
   - Written to the 6-section standard, in the prompt node's `widgets_values`
     (positional) AND `widgets_values_named` if the node carries it.
   - **WIRED to the r2v node's `prompt` input** — verify the link by slot index,
     and identify which node actually feeds the prompt (never assume).
   - **Verified by reading the file back after the write**: node id, char count,
     first/last ~60 chars, and the link id into the r2v prompt slot.
   - A "delivered" workflow with an empty prompt node = not delivered.
2. **GROUPS** — every region grouped (native format:
   `{"id", "title", "bounding", "color", "flags"}` — the shape all 20+ proven
   files carry, e.g. `minimax_h3_sam_r2v_cinematic.json`). Inert machinery
   (continuation rigs, bypassed stages) gets its OWN group + an explicit
   "INERT for …" title so it is self-explanatory on the canvas.
3. **LAYOUT** — prompt top-left, model row, sampler row, decode/save row;
   continuation rig in its own right column. No orphan nodes, no 40-node sprawl
   with zero groups.
4. **PURPOSE-FIT** — every node serves the shot. If a rig exists for a future
   clip (S2/S3 chain), it stays labeled and inert for the current clip.
5. **HEADER** — `version: 0.4` (JSON NUMBER, never the string), `config: {}`,
   `extra` may carry UI state (`ds`, `frontendVersion`, `VHS_*` — same as the
   known-good files), `last_node_id` = max node id, `last_link_id` = max link id
   (bump both when appending).
6. **SEED** — `randomize` unless the author names a fixed seed.
7. **REFS** — 2–3 max (D020), each mapped 1:1 to a `<Picture N>` tag.
8. **AUDIO** — no audio reference file unless the author names one (the 150 Hz
   drone ref lesson, T914); `non_diegetic_music` = D041 no-music block verbatim;
   `overall_soundscape` = natural sounds only.
9. **VALIDATE** — `validate_workflow` = 0 errors / 0 warnings; state the
   converted count and explain any non-converting node (MarkdownNote is UI-only
   → 39/40 on a 40-node file is expected, not a failure).
10. **HANDOFF (zero manual work)** — author: close any open tab of that file
    (stale canvas = D052; the UI re-save can clobber values), open the file in a
    FRESH tab, verify the 2-line check (prompt text visible in the prompt node +
    correct ref images), then ONE CLICK. Runtime estimate stated as BOTH numbers:
    base pass 10–20 min/take; finalize +15–25 min on passing shots only (T910).

## Prompt standard (extracted from the author's shared station prompt, T919/T924)

Six sections, in order:

```
subject_definitions:
<Subject 1> is … Reference role: form and material anchor. Features to follow exactly: …
<Subject 2> is … Reference role: identity and gear anchor. Features to follow exactly: …
<Subject 3> is … (attribute transfer from <Subject 1> + <Subject 2>) — invented to match.

summary:
[reference generation] A <N>-second single continuous shot: … one move, no cut.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - <feature list>.
<Subject 2> (appears at the end of [Shot 1]): fully_preserved - <feature list>.
<Subject 3> (appears at the end of [Shot 1]): attribute_transfer - …
<Picture 1> background: weak_reference only - …
No audio reference is used in this generation.
(one targeted: "Do not carry over the light grey studio background of <Picture 1>.")

detailed_description:
<one style/cinematography paragraph, then>
[Shot 1] … (single continuous move: narrative markers "At about one and a half seconds",
"At about three seconds", "At about four and a half seconds" — NOT a shot list)
   — or, for multi-beat action shots (the race pattern): [Shot 1] At 00:00.000 /
[Shot 2] At 00:01.500 / [Shot 3] At 00:05.000 beats, each with camera + action.

overall_soundscape:
Natural only, beat-synced to the action timestamps.

non_diegetic_music:
NO music, NO instrumental music, NO musical instruments, NO melody, NO beat,
NO rhythm, NO soundtrack, NO song. Natural ambient sounds only.
```

Reference shape files (the proven set this standard was extracted from):
- `workflows\movies\motion\test_h3_race_15s_olympic.json` — the station standard
  (5082-char prompt, groups, 5 s, the quality bar the author shared).
- `workflows\movies\motion\test_h3_race3_S1_pika_flex.json` — the S1 race final
  (3952-char prompt to this standard, 8 groups, layout, continuation rig labeled,
  validated 0/0, 39/40 converted — MarkdownNote is UI-only).
- `workflows\movies\motion\minimax_h3_sam_r2v_cinematic.json` — native group
  format + "User Inputs" grouping convention.
- `docs\MINIMAX_H3_R2V_PROMPTING_GUIDE.md` — 6-section structure, `<Picture N>`
  connection order, D041 no-music rule.
- `docs\CAMERA_SHOT_VOCABULARY.md` — camera vocabulary when a shot names a move.

## Process (standing, from 2026-12-07)

1. Author states the shot (or points at the plan).
2. **Planning**: shot plan written per Stage 1 → author approves (one line at a time, no creative invention — D367).
3. **Building**: file built/edited per Stage 2 checklist, prompt verified by read-back.
4. **Handoff**: fresh tab + 2-line verification + one click + both time numbers.
5. Memory: plan + build + result into `project-memory\` the same turn (D131 commit).

No stage may be skipped. A missing item = the workflow is not delivered, it is
a draft — say so explicitly.
