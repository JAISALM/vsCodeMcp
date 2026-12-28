# Three.js Capability Benchmark — Nemochonk vs Qwen4 (EP1 Cabin) — 2026-12-28

Question: which local model writes better Three.js cabin code for EP1?
Scope: ONE scoped task, identical inputs, sequential runs, same verification.
No ComfyUI runs. No GPU rendering by the model — code only, agent renders.

## 0. Preconditions (author, D554 — agent never starts models)

- Only ONE brain at a time. Current state (12-28 16:51): Glimmer @8105 UP
  (PID 24920), 8110/8112 DOWN, VRAM free 6,720 MiB / used 25,468 MiB.
- Stop Glimmer before starting Qwen4 (61.87 GB MXFP8 file; needs ~30+ GB
  VRAM). Nemochonk @8110 first, then Qwen4 @8112 — sequential, never both.
- Each brain: `--ctx-size 262144` minimum (brief + code in one context).
  Single slot is fine for a benchmark (fairness over speed).

## 1. The task (identical for both models)

**Deliverable**: `src\videos\shunyan\cabin_test.ts` in
`D:\models\shorts\remotion\` — a self-contained Three.js module with:

1. `Parts` helper (box / rounded / plane / rod / pipe + `finish()` merge)
2. `buildSeatRow(parent, m, side, z, count)` — shell, cushion, handhold pipe
3. `buildRoof(parent)` — ceiling panels, light fixtures, grab rails
4. `buildStraps(parent)` — strap groups on ceiling rails, animated swing
5. `buildCabin(scene)` — deck + 2 rows + roof + straps + driver partition
6. `cabinUpdate(frame)` — strap swing + vibration from frame number

**Inputs given to the model** (same for both, nothing more, nothing less):
- `docs\THREEJS_CABIN_BRIEF_1228.md` (§§1-6, 9-10 only)
- `src\bridge\toon.ts` SHUNYAN/seat mode (read-only reference, do not edit)
- shiomi-pier `geometry.js` + `saloon.js` patterns (MIT, adapt not copy)

**Hard constraints** (in the prompt, verbatim):
- TypeScript, no new npm deps (three addons only). No AI models, no downloads.
- Deterministic: seed 261662374822964, LCG only. No `Math.random()`.
- `flatShading: true` on all standard materials. Palette from brief §5.
- Pivot at Y=0. Exports exactly the 6 functions above.
- 150-400 lines. No docs, no CLI, no comments beyond one line per function.

## 2. Prompt to send (paste identically, model name only changes)

```
You are building the bus cabin for a 9:16 cartoon episode. Read the attached
brief completely before writing code. Write ONE file: cabin_test.ts.

[BRIEF §§1-6, 9-10 pasted here]

Deliverable: src\videos\shunyan\cabin_test.ts exporting Parts, buildSeatRow,
buildRoof, buildStraps, buildCabin, cabinUpdate.

Constraints: TypeScript. No new npm dependencies (three/addons only).
Deterministic seed 261662374822964, LCG only, never Math.random().
flatShading on every MeshStandardMaterial. Pivot Y=0. 150-400 lines.
No documentation files, no CLI, no extra exports.

Output ONLY the file contents in one code block. No explanation before or
after. If the brief conflicts with itself, follow the brief's hard
constraints and note the conflict in one comment at the top.
```

## 3. Verification (agent, after each run — same for both)

1. Save output to `src\videos\shunyan\cabin_test_<model>.ts`.
2. `npx tsc --noEmit` on the project (or `npm run check` if present).
   Record: pass / errors count.
3. Wire into a throwaway `CabinTest` composition (1080x1920, 1 frame).
   Render still frame 150 with local `remotion.cmd still`.
4. Score the still against reference frame
   `benchmark_1224\scene01\references\ref_kKanHcP_o1g\contact.jpg`:
   ceiling curve? straps? seat rows? warm light? depth?
5. `cabinUpdate` check: render frames 0 and 30 — straps must move.

## 4. Scoring rubric (0-5 each, total /25)

| Criterion | What earns 5 |
|---|---|
| Compiles clean | tsc 0 errors, no edits needed |
| Renders | still renders, no black frame |
| Grammar match | ceiling + straps + rows + warm light all read as bus |
| Determinism | seed used, no Math.random, same output twice |
| Structure | 6 exports, Parts helper real (merged, cached), clean |
| Animation | straps swing with frame, cabin vibrates subtly |

Tie-break: grammar match > compiles clean. A model that renders a real bus
with 2 type errors beats a clean compile of a box room.

## 5. Results (fill after runs)

| Criterion | Nemochonk @8110 | Qwen4 @8112 |
|---|---|---|
| Compiles clean | | |
| Renders | | |
| Grammar match | | |
| Determinism | | |
| Structure | | |
| Animation | | |
| **Total /25** | | |
| Lines / time | | |
| Still path | | |

## 6. What this decides

- Winner writes the full `cabin.ts` (brief §9 contract) in the next session.
- Loser is used for EP2-4 doodle stills only (lower bar: 2D stick figures).
- If BOTH score <15: cabin goes back to shiomi-pier port (agent hand-port
  of saloon.js patterns), models used for narration/scripting only.
- Glimmer @8105 stays the default brain for non-benchmark work.

## 7. Rules

- D367: no creative calls — this benchmark measures capability only.
- D554: author starts/stops brains. D192: no ComfyUI runs involved.
- Same brief, same prompt, same verification. Do not help one model more
  than the other. Record failures as-is (D291 evidence).
