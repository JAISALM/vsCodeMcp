# Three.js Section 2 — Occupants, Rain, Exterior (CH2, 2026-12-28)

Section 1 (cabin geometry) is DONE — both models passed tsc + stills.
Section 2 benchmarks the half Section 1 never tested: Pen billboard people,
rain, and Kenney GLB exterior. Each model builds Section 2 on top of ITS OWN
Section-1 cabin file. The cabin files are FROZEN — do not edit them.

## 1. What you build

ONE file: `src\videos\shunyan\cabin_occupants_<model>.ts` exporting exactly
six functions: `makeBillboard`, `buildOccupants`, `buildRain`, `rainUpdate`,
`buildExterior`, `exteriorUpdate`. The session agent wires a
`BusCabin10s_<model>` composition (1080x1920, 30fps, 300 frames) that calls
your file + your Section-1 cabin file. You write only the occupants file.

## 2. Inherit, do not rebuild (verified on disk 12-28)

- `D:\models\shorts\remotion\src\bridge\toon.ts` exports: `Pen`, `bodyFront`,
  `bodySide`, `SHUNYAN`, `KID`, `PARENT`, `OFFICER`, `RIFLEMAN`,
  `townsfolk(v)`, `soldier(v)`, `SKINS`, `INK`, `Expr`.
- `bodyFront(p, outfit, opts)`: `opts.mode` = `"march" | "stroll" | "stand" |
  "sit" | "seat" | "fall"`; `opts.expr` includes `"shunyan"` (dot eyes, dash
  mouth); `opts` also has `phase`, `look`, `blink`, `light`, `facing`, `seed`.
  `mode: "seat"` = bus-chair sit (thighs horizontal, shins vertical, back
  straight). READ the file first — do not guess signatures.
- Billboard recipe (proven, brief §2): draw on a 1200x2000 canvas with
  `g.scale(2, 2)` → `CanvasTexture` → `PlaneGeometry` (width = height x 0.6)
  → `MeshBasicMaterial` with `alphaTest`. Height in meters: kid 1.0, adult /
  stout 1.6. Anchor the plane so the canvas soles (y = 975 of 1000) sit at
  ground / seat height. The composition calls `mesh.lookAt(camera)` on every
  occupant mesh EVERY frame — your code must not bake rotation into the mesh.
- Shunyan stays GREY `#9b9b9b` against the saturated cabin (the device).
- Kenney load pattern (from `src\videos\shunyan\world.ts` `loadKit`, L22):
  `loader.loadAsync(staticFile("bridge/kenney/<name>.glb")).then(...).catch(() => [name, null])`
  — per-asset catch, null-safe. `buildExterior` is async and returns the
  group; the composition awaits it.

## 3. The six occupants (crowded KSRTC night bus)

Place inside cabin bounds: X in [-1.245, +1.245], Z in [-4.88, +5.61].

1. **Shunyan** — `SHUNYAN`, `mode: "seat"`, `expr: "shunyan"`, window seat,
   left side (X ≈ -0.9), z ≈ -1.5. The hook shot.
2. **Driver** — `townsfolk(2)` (adult), `mode: "seat"`, front partition area
   (z ≈ -4.3), facing forward.
3. **Passenger seated** — `townsfolk(1)`, `mode: "seat"`, right row, z ≈ 0.5.
4. **Passenger seated** — `PARENT`, `mode: "seat"`, left row, z ≈ 1.8.
5. **Passenger standing** — `townsfolk(3)`, `mode: "stand"`, near middle
   door (X ≈ 0.6, z ≈ 2.5).
6. **Kid seated** — `KID`, `mode: "seat"`, right row, z ≈ -0.8.

Positions are guidance, not law — do not overlap seat backs badly. All six
must be visible from the composition camera (0, 1.5, 4.6) looking at
(0, 1.35, -4.88).

## 4. Rain and exterior

- **Rain:** ~200 streaks OUTSIDE the cabin walls (X beyond ±1.245), falling
  diagonally, deterministic positions from the LCG seed. `rainUpdate` moves
  them down and wraps. Rain must be visible through windows at frame 150.
- **Exterior:** ONLY these 13 GLB names exist on disk
  (`D:\models\shorts\remotion\public\bridge\kenney\`): `tree_oak`,
  `tree_default`, `tree_detailed`, `tree_fat`, `tree_cone`, `plant_bush`,
  `plant_bushDetailed`, `plant_bushLarge`, `grass`, `grass_large`,
  `flower_purpleA`, `flower_redA`, `flower_yellowA`. **NO palms on disk**
  (verified 12-28, palm count 0) — do not reference `tree_palm*`,
  `tree-high-round`, or `tree`; they will 404. Scatter trees/bushes/grass on
  BOTH sides outside the windows. `exteriorUpdate` scrolls the group along Z
  with wrap (modulo span) so it never runs away.

## 5. Constraints (same as Section 1)

- TypeScript, existing Remotion project only. No new npm dependencies.
- Deterministic seed **261662374822964**, LCG only — never `Math.random()`.
- 150–400 lines. No documentation files, no CLI, no extra exports.
- Do NOT edit `cabin_test_<model>.ts` (frozen Section-1 file).
- Do NOT rebuild the Pen engine. Import from `../../bridge/toon.ts`.
- Output ONLY the file contents in one code block. If the brief conflicts
  with itself, follow the hard constraints and note the conflict in one
  comment at the top.

## 6. Camera (composition, session-agent wired — specified here so both
compositions are identical)

Push-in: camera z from 4.6 → 3.9 over 300 frames, height 1.5, always
`lookAt(0, 1.35, -4.88)`. Per frame the composition calls, in order:
`cabinUpdate(frame)` → `rainUpdate(rain, frame)` → `exteriorUpdate(group, frame)`
→ `mesh.lookAt(camera)` for every occupant mesh.

## 7. Verify (session agent, per work order)

1. `.\node_modules\.bin\tsc.cmd --noEmit` — exit 0.
2. Register `BusCabin10s_<model>` in `src\Root.tsx` (300f, 30fps, 1080x1920).
3. Render stills f0, f150, f300 — all exit 0.
4. Visual checks recorded in RESULTS.md: 6 billboards present; Shunyan grey
   vs saturated cabin; billboards face camera (f0 vs f150 angles differ);
   rain visible through windows at f150; exterior trees visible through
   windows; f0 vs f150 differ (rain + scroll + push-in).
5. Stop rule: 3 failed renders → append to `board\STATUS.md`, stop.

## 8. Rubric (Section 2, 6 criteria x /5 = 30)

1. Compiles clean (tsc) · 2. Renders (still frame 150) · 3. Grammar:
   billboards read as flat characters in a 3D cabin; grey device; crowd of 6
   · 4. Determinism (seed, no Math.random) · 5. Structure: exactly 6 exports;
   inherits toon.ts (no Pen rebuild); loadKit pattern; only the 13 verified
   GLB names; cabin file untouched · 6. Animation: lookAt tracks camera,
   rain moves, exterior scrolls, camera push-in.

## 9. Combined verdict

Section 1 (re-scored on cabin geometry only — characters were never
requested) + Section 2 decide the winner. Winner writes the full
`cabin.ts` + `BusCabin10s`; loser does EP2–4 doodle stills. Both < 15 in
either section → agent hand-ports shiomi-pier `saloon.js`.
