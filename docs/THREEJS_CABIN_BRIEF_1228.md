# Three.js Bus Cabin Brief — CH2 Scene 1 (2026-12-28)

Purpose: one document a local model (Glimmer @8105, Qwen4 @8112) can build the
KSRTC bus cabin from, at top level, without re-deriving decisions. Read this
whole file before writing code. Do not invent a new architecture.

## 1. Target grammar (measured from reference `kKanHcP_o1g`, 12-28)

- **World**: soft 3D bus interior — curved cream ceiling, hanging straps,
  red/green seat rows, warm interior light, driver cabin, rain outside windows.
- **Characters**: FLAT bean-head outlined billboards (the Pen engine in
  `D:\models\shorts\remotion\src\bridge\toon.ts`) — NOT 3D people.
- **Demographic**: crowded KSRTC night bus — driver, conductor, standing
  passengers, lungis, women. Seats mostly occupied.
- **Camera**: interior, slow push-in, subtle vibration (bus motion).
- **Captions**: pre-rendered Malayalam cards, opaque-bbox rule (<=78% width,
  <=11% height), pasted AFTER fx. Never typed text.
- **Audio**: author-recorded narration only. NO music (D041).

## 2. Proven architecture (do not change)

- Render: Remotion (node v25.6.1, `npm.cmd` only) + Three.js in
  `D:\models\shorts\remotion\src\videos\shunyan\`.
- Characters: `bodyFront(new Pen(g), SHUNYAN, {...})` drawn to canvas,
  `charCanvas 1200x2000 -> g.scale(2,2) -> CanvasTexture -> PlaneGeometry
  (600x1000 x SU) -> MeshBasicMaterial + alphaTest -> mesh.lookAt(camera)`.
  Per-frame lookAt is what makes billboards read. SHUNYAN outfit + `"shunyan"`
  expr + `mode: "seat"` already exist in `src\bridge\toon.ts` and render GOOD
  stills (sit / stand / seat). Proportions are NUMBERS in `BUILD` — never
  prompt them.
- Cabin: procedural Three.js boxes/curves (this brief). NO AI image/video
  model, NO Blender required for v1, NO flat 2D canvas world (BusShot was
  rejected: no depth).
- Verify loop (the only guarantee): render still -> compare vs reference
  frame -> fix numbers -> repeat. One low-poll render + ffprobe + contact
  sheet per nano-code2video.

## 3. The Parts helper — ADAPT, do not reinvent

Source: `shubhu121/shiomi-pier` (MIT, 2026). Its `src/geometry.js` `Parts`
class batches hundreds of boxes/rods into ONE mesh per material. Adapt it
verbatim in spirit into `src\videos\shunyan\parts.ts`:

```ts
class Parts {
  constructor(parent) { this.parent = parent; this.byMaterial = new Map(); }
  // box(m, x, y, z, w, h, d, rx?, ry?, rz?) — shared unit BoxGeometry, scaled
  // rounded(m, x, y, z, w, h, d, radius, rx?, ry?, rz?) — RoundedBoxGeometry (cached by key)
  // plane(m, x, y, z, w, h, yaw?, pitch?, roll?)
  // rod(m, [ax,ay,az], [bx,by,bz], radius, sides=8) — cylinder between two points
  // pipe(m, points[], radius, steps=22) — TubeGeometry along CatmullRomCurve3
  finish() { // mergeGeometries per material, one Mesh each, add to parent
  }
}
export function standard(color, roughness = 0.65, metalness = 0, extra = {}) {
  return new THREE.MeshStandardMaterial({ color, roughness, metalness, ...extra });
}
export function luminous(color, power = 1) { // emissive-looking light bars
  return new THREE.MeshBasicMaterial({ color: new THREE.Color(color).multiplyScalar(power) });
}
```

Rules from the source: shared unit geometries cached in a `Map` keyed by
shape; every part converted `toNonIndexed()` + `clearGroups()` before merge;
`mergeGeometries` from `three/addons/utils/BufferGeometryUtils.js`;
`RoundedBoxGeometry` from `three/addons/geometries/RoundedBoxGeometry.js`.

## 4. Cabin construction (adapted from shiomi-pier `src/saloon.js`, MIT)

Coordinate system: X = width (left -1.245 / right +1.245), Y = up, Z = length
(front -4.88, rear +5.61). Build in meters; camera at passenger height.

- **Deck**: floor segments around door wells (front + middle doors), rear
  step, alloy handrails, rubber treads with yellow stripe.
- **Seat rows** `row(p, m, side, z, count, level)`: pitch 0.428, seat shell
  (rounded box), cushion via rounded boxes, handhold pipe on each seat back,
  base frame + footrest. Use red + green seat materials (reference has both).
- **Roof**: ceiling panels (9 segments), ivory light fixtures with dark
  slats, side grab rails (rounded boxes + tubes), ad panels above windows.
- **Vestibule**: poles (rod, radius 0.021, height 2.188), bell at y 1.16,
  bell cords along both walls.
- **Straps**: `THREE.Group` per strap at ceiling rail; strap box + alloy
  cap + ivory loop (pipe). Animate: `strap.rotation.set(movement.strapPitch,
  yaw, movement.strapRoll, 'ZXY')` driven by bus vibration. This is the
  single most important "bus" cue — do not skip.
- **Exterior**: Kenney kit through windows (see §7) scrolling past; rain
  optional. Windows = open frames on both walls; put a scrolling ground
  plane + palm/tree GLBs outside.
- **Driver cabin**: front partition, driver billboard (Pen `mode: "seat"`).

## 5. Materials & lighting

- `flatShading: true` on every `MeshStandardMaterial` (asset-studio rule).
  roughness 0.7-0.9, metalness 0.0-0.2 organic / 0.6-0.9 metal.
- Warm interior: `luminous('#ffd9a0', 1.2)` light bars + one warm
  `PointLight` per 3m + dim hemisphere (sky cream / ground dark).
- Curated palette, no pure primaries: cream `#f2e3b8` walls, red seats
  `#c0392b`, green seats `#2e7d32`, alloy `#b8b8b0`, dark trim `#241726`.
- Shunyan stays GREY `#9b9b9b` against the saturated cabin (the device).

## 6. Determinism

- Seeded PRNG only (LCG from geometry.js):
  `seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0; return seed / 4294967296;`
- Global seed: **261662374822964**. Same seed every render — no randomness
  between takes. Pivot at Y=0 ground level for every sub-asset.
- Vertex jitter (asset-studio pattern) for foliage only, seam-grouped by
  rounded position key so shared verts displace identically.

## 7. Assets on disk (verified 12-28 — no render before this check passes)

- `D:\models\shorts\remotion\public\bridge\kenney\` — Kenney Nature Kit
  (CC0): tree_oak, tree_default, tree_detailed, tree_fat, tree_cone,
  plant_bush*, hedge missing, flower_*, grass*, **full tree_palm* set**
  (use palms for Kerala roadside). Missing `tree-high-round` / `tree` =
  renamed in this kit version (tree_simple/small/tall cover them);
  `loadKit()` catches per-asset failures.
- `D:\PSX Mega Pack v3.2.1.zip` — 601 GLBs (Pizza_Doggy, MIT-style gift):
  Furniture / Lighting / Modular Structures / Props. Arsenal for tea shop +
  office dressing. NO bus, NO trees. Extract on demand to
  `D:\models\shorts\remotion\public\psx\`.
- PENDING: Kenney City Kit (roads + suburban) — author downloading to
  `D:\models\shorts\remotion\kenney_zips\`. Gives lantern/cart/stall.
- `D:\models\shorts\remotion\public\bridge\kenney\` was MISSING until 12-28
  (that was the last failure: sky-blue stills + captions only). Never trust
  "it rendered" — verify files + still.

## 8. Repo shortlist (what to take, licenses)

| Repo | Take | License |
|---|---|---|
| shubhu121/shiomi-pier | Parts helper, saloon rows/roof/straps, bus.js, upholstery canvas textures | MIT |
| zinkkrysty/three-js-asset-studio | PRNG, flatShading rules, treeGenerator (palm curve), SKILL.md conventions | MIT (check) |
| mrdoob/three.js | examples: webgl_geometry_shapes, instancing, postprocessing | MIT |
| mikedh/trimesh | GLB inspection/conversion if a pack file is wrong | BSD |
| 1391819/interactive-low-poly-environment | procedural environment assembly | check before use |
| elalish/manifold | CSG booleans if seat/ceiling shapes need cutting | BSD |
| patriciogonzalezvivo/lygia | GLSL shaders (grain, warm grade) later | MIT |

Parked (do not chase): Hunyuan3D-2 / TripoSR / TRELLIS / InstantMesh
(image->3D, photoreal, GPU-heavy), nerfstudio / gsplat / gaussian-splatting
(wrong tool for cartoon), FreeCAD / CadQuery / OpenSCAD (overkill),
LivePortrait (faces), e1pi.com (unknown), Intelfy virality-skills (Roblox).

## 9. Build contract for the model

Deliverable: `src\videos\shunyan\cabin.ts` exporting
`buildCabin(scene, frame)` + `cabinUpdate(frame)` (strap swing, vibration,
scrolling exterior). Then a `BusCabin10s` composition (1080x1920, 30fps,
300 frames) rendering Shunyan `mode: "seat"` + driver + 4 passengers.

Hard constraints:
- TypeScript, existing Remotion project only. No new npm deps except
  three addons already present. No `npm.ps1` (blocked) — `npm.cmd`.
- No AI models, no downloads, no Blender. Deterministic seed 261662374822964.
- Every GLB load via the existing `loadKit()` pattern with per-asset catch.
- Render still at frame 150 FIRST. Report: does the cabin read as a bus
  interior (ceiling curve, straps, seat rows, warm light)? Fix numbers, not
  prompts. Only after the still passes, render the 10s video.

## 10. What NOT to do (measured failures)

- Flat 2D canvas world (BusShot10s, rejected: no depth/demographic).
- AI-generated plates + hand-paste (floating sprite, no contact).
- Ideogram edit-model inserts (per-frame supervision, drifted from style).
- Krea2/Qwen sprites for characters (proportions wrong every time).
- Trust a render that exits 1 with 404s — inspect the still.
- Rebuild the Pen engine from scratch (PIL proof was "absolute trash").
  Inherit `bridge/toon.ts`.
