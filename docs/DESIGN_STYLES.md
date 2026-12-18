# DESIGN STYLES + BUILD-AGENT (common CH1 + CH2) — 2026-12-18

> Author directive 12-18: "list down the design style, and agent should ask which way we should
> build whenever we give one plot, and it can be common for both channel 1 and 2." CH2 is NOT
> doodle — it uses animation (references: South Toons / BoXMan), the same way CH1 uses animation.
> **D367 holds: the agent PRESENTS options and the AUTHOR picks. No default, no ranking-as-choice.**

## 1. The six repos surveyed (what each actually gives us)

| Repo | What it is | Design style / engine it offers | Lane for us |
|---|---|---|---|
| **QwenLM/Qwen-SVG** | research model: vision+language+audio as ONE pure-SVG code file (`<path>`, `<animateTransform>`, `<text>`, `<cosine>`/`<band>`) | code-drawn SVG animation with synced text + audio | experimental / model lane (needs GPU inference) — NOT a skill we run today |
| **heygen-com/hyperframes** | open-source HTML→deterministic-MP4 editor (the engine we ALREADY use) | web-tech motion graphics — any style expressible in HTML/SVG/GSAP; ~450-block catalog | **PRIMARY engine** for CH1 + CH2 2D/2.5D |
| **gokayfem/shader-skills** | GLSL/Shadertoy procedural-shader skill (275 fns, 25 modules, bundler+checker, 43 studies) | procedural / shader art: raymarch, noise, water, atmosphere, SDF | atmosphere + abstract background layers (not character animation) |
| **XiaoyeCodes/code-animation-prompts** | 341 style prompts + 196 reference stills + 10 series (particles, neon, ink-wash, paper-cut, comic, cinematic, Chinese, magazine, Oscar-film refs) + offline style-picker | a **STYLE CATALOG** (prompt library) — the "list down the design style" source | style reference feeding the build-agent's picker |
| **remotion-dev/skills** | Remotion (React→video) agent skills | React-component video + `@remotion/three` 3D | **OUR football + Thames 3D-story lane** — `D:\models\shorts\remotion` (remotion 4.0.547 + @remotion/three + three + @react-three/fiber); Football2D / BarcaFull / Thames V1-V2 built here; finn-x-blender-mcp skill rides it |
| **voyager-so/vork** | 3D/VFX/motion-graphics engine (code→scene→GPU render; path tracing, fluids, fire, terrain, 2D titles) | 3D / VFX hero shots; fast 2D exports | 3D/VFX hero shots (alt to Blender/ComfyUI) |

## 1b. Engine map (two engines, both live)

- **HyperFrames** (HTML→MP4) = CH1 doodle/dawn + CH2 2D/2.5D. Our primary 2D/2.5D engine.
- **Remotion + Three.js** (React→MP4, `@react-three/fiber`) = football (Football2D / BarcaFull) + Thames 3D-story lane + finn-x-blender-mcp skill. Our 3D/story engine.
- **Qwen-SVG** = generation reference (writes SVG + motion + audio as code); feeds either engine's SVG lane.

## 2. The design-style catalog (the list)

Families, each with what it looks like + where it fits. The build-agent offers 2–4 of these per plot.

| # | Family | Look | Fits | Source |
|---|---|---|---|---|
| S1 | **Ink / doodle** | paper `#f2e9d8` + ink `#17132e`, stick figures, stroke-draw trees, resident chicken | CH1 comfort (style 2, locked for 6:42 + 21:87) | our lane |
| S2 | **Dawn / 2.5D cinematic** | indigo dawn, light shafts, glow-orb blooms, walk-cycle walker | CH1 comfort (style 1, locked for 6:42) | our lane |
| S3 | **Flat-2D story cast** | bold black outlines, minimal faces, warm brown skin, sepia/night-blue palette, RECURRING characters + low-poly props + DOF backgrounds | **CH2 story shorts** (the South-Toons-locked look) | refs §6.1 |
| S4 | **Procedural / shader atmosphere** | noise/water/atmosphere/SDF backgrounds, abstract organic texture | CH1 + CH2 background layers | shader-skills |
| S5 | **Particle / neon / code-animation** | particles, neon rain, ink-wash, paper-cut, comic, cinematic, magazine layouts | CH2 satire/cinematic beats; CH1 title cards | code-animation-prompts |
| S6 | **3D / VFX** | path-traced hero shots, fluids, fire, terrain | rare hero shots (CH1/CH2) | vork / Blender |
| S7 | **Code-SVG unified** | one SVG carrying vision+text+audio | experimental only | Qwen-SVG |

## 3. The build-agent ask-protocol (common CH1 + CH2)

Whenever a **plot / topic** arrives (either channel):

1. **Read the plot.** Identify channel (CH1 comfort vs CH2 satire/story), language, length.
2. **Present 2–4 style options** drawn from §2, each with: what it looks like · what it does ·
   cost (free / paid / author-GPU) · which channel it suits · a reference still or link.
3. **ASK the author which way to build** (D367 — he picks; the agent never defaults or ranks).
4. **On his pick, build** in that lane: HyperFrames for S1/S2/S3/S5 (2D/2.5D) · shader-skills for
   S4 atmosphere layers · vork/Blender for S6 hero shots.
5. **Frame review** (hook + punchline frames as images) → author picks/adjusts → render →
   ffprobe gate (D240) → author uploads.

CH2 specifics: cast = rigged SVG (S3, direction (a) per §7.1, final sign-off at build); NOT doodle;
animation via HyperFrames + Qwen4 lane (D413); ML captions burned in (muted-first).
CH1 specifics: S1 doodle or S2 dawn (author's locked choice per episode); EN+ML; no recitation (D250),
no music (D041).

## 4. Pointers

- CH1 board: `docs/channels/CH1_LEARNHADITH.md` · CH2 board: `docs/channels/CH2_PRADHANA.md`
- CH2 full spec + stage contract S1–S7: `docs/PRADHAANA_PRASHNAM.md`
- Style rules (author corrections): `docs/HOW_WE_ANIMATE.md`
- CH2 references: `docs/channel2_references/` (South Toons + BoXMan deep-dives)