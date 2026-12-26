# CH2 own South Toons-like skill — research 2026-12-26

## Search done (12-26 06:5x)
3 web searches + 1 page fetch (CDP Google engine, working). **No ready-made
South Toons / flat-2D-sticker-over-painted-world skill exists anywhere.**
Channel joined Nov 2026, ~8k subs — nobody has packaged the look.

## Closest transferable patterns found
1. **Higgsfield `game-2d-animation.md`** (higgsfield-ai/skills) — key-pose →
   video model → frame extraction → per-frame bg removal → spritesheet.
   Key insight: "an model drawing N frames independently cannot hold the
   character identical across frames — animation boils. A video model
   animates ONE [character], so every frame is the same character by
   construction." **Adapts 1:1 to our stack:** key-pose (Qwen Image 2.1 /
   Krea2) → **H3 R2V** (camera-locked, one action, facing lock, negative
   block) → ffmpeg frame dump → **rembg** → sprite sheet. This solves the
   compositor's limit (camera + pose swaps only) by giving it real idle/
   walk cycles. UNTESTED locally — author runs H3 in the 06:00–18:00 window.
2. **artemnovitckii/claude-animation-skills** (MIT) — 16 Claude skills
   (PS2, Sims, Vox paper-collage, Kurzgesagt flat-vector, stick-figure…),
   HyperFrames/GSAP, macOS/Linux tested, Windows partial. None matches the
   South Toons grammar. Useful as a pattern library for SKILL.md structure
   only. Not staged (Windows unproven).
3. **karem505/character-animation-skill** — paid (Nano Banana 2 / Gemini).
   Skip. **jnMetaCode/ai-shortfilm-prompts** — prompt-only (Sora/Kling/Veo).
   Skip. **charlie947/motion-graphics-skills** — motion graphics, not
   character animation. Skip.

## NEW EVIDENCE: South Toons character grammar (12-26 06:5x)
23 reference frames extracted (144p, yt-dlp format 269) from
`kdXZbdip-dw` (11) + `kev5Kdp-HaI` (12) →
`benchmark_1224\scene01\references\southtoons_frames\` (lookcheck_sheet.jpg).
Findings, correcting the thumbnail-only assessment:
- **Adults = round bean heads + thin stick arms/legs, bold outline, flat
  colour clothes** (bearded man, waiter) — SAME grammar as the Thames
  skill's Pen API (`toon.ts`).
- **Kids = more proportioned bodies** (red-shirt kid, old man with
  glasses), same outline/flat-colour system.
- Worlds = soft 3D-rendered rooms / beach, warm light — painted/3D, not
  flat geometric. Characters composited on top as sticker layers.
- Captions: white text, dark outline, bottom centre.
**Consequence:** the Thames-skill route is NOT ruled out by grammar — Test
A's failure was execution (missing Bridge.tsx, Kenney GLBs, plain Lambert
interiors, edge-tts, 0-byte QA files) + no design spec + no reference
frames to check against. A retest WITH Claude's design spec (02) + these
frames as look-check ground truth is a real option again.

## Can we build our own skill? Yes — proven pattern
The Thames skill itself was built exactly this way (Claude, from a private
study channel: SKILL.md + templates + 38 reference frames + 20 sheets +
STYLE_BIBLE). Claude's `03_SKILL_ch2-plate-sprite.md` is already a draft
skill. Missing pieces for a real `ch2-south-toons` skill:
1. ✅ Reference frames — DONE 12-26 (23 frames, lookcheck_sheet.jpg)
2. STYLE_BIBLE — write from frames + Claude's 02 design spec
3. Compositor — Prompt B (mechanism PROVEN 12-26: compose_test.py 5s/150
   frames; full build = 4 steps, ~60 min budget)
4. Sprite sheet + plates — gates unproven (Krea2 flat-2D unknown; fallback
   Qwen Image 2.1 + pe_i2i + PoseStudio)
5. Motion layer — either compositor camera/pose (proven, limited) or
   Higgsfield→H3 cycle pipeline above (untested)
6. Look-check loop — sheet.png vs these frames (Prompt D questions)

## Time: Claude route vs own skill — same core, different reuse
- **Core work is identical:** compositor + sprite sheet + 7 plates +
  assembly. Neither route avoids it. The unproven gates (Krea2 flat-2D,
  H3 motion on this style) cost iteration days under ANY route.
- **Skill packaging** (STYLE_BIBLE + references + gates doc) adds ~1 day
  upfront, then Scenes 2–7 become mechanical repeats (same chain, new
  screenplay only). Without it, every scene is a redesign — that is what
  made Tests A/B fail.
- Recommendation (author decides): build the skill around the compositor
  (Prompt B) + these frames; Scene 1 is the skill's first test, not a
  one-off. H3 motion pipeline is the upgrade after Scene 1 ships.

## ADDENDUM 12-26 07:1x — style-based search (author correction: search the STYLE, not the channel)
Author caught the first search: "south toons is a channel name, we will not find the skill if we go with that, go with the style."

### The style, precisely (from the 23 extracted frames)
2D flat characters (bold outline, bean head for adults, stick limbs, flat-colour
clothes; kids more proportioned) composited as BILLBOARDS/STICKERS on top of
soft 3D-rendered environments (warm light, Blender-like semi-realistic).
Camera moves through the 3D world; characters stay readable/facing camera.
White captions, dark outline, bottom centre.

### Technique name: 2D billboard sprites over a 3D world
Style-word searches hit stock photos only. Technique searches hit:
1. **spriterrific.com Three.js Sprite Generator** — sprite sheets as billboard
   planes over 3D worlds; UV animation, facing flip, MeshBasicMaterial
   alphaTest 0.12, depthWrite false. The exact engine family.
2. **elithrar/dotfiles .agents/skills/animated-sprites** (fetched raw) —
   discipline skill: character identity, planted feet, loop seams,
   registration, motion review at actual speed. Discipline layer, not a
   generator. Adoptable like nano-code2video was for Test A.
3. Higgsfield game-2d-animation (above) — key-pose -> H3 -> frames -> rembg.

### Consequence: the Thames skill IS this technique family
@remotion/three world + Canvas2D 	oon.ts characters as camera-facing
billboards. It does not need to be thrown away. What it needs for CH2:
(a) kid proportions added to the Pen API (one design task, code-drawn so
identity is guaranteed by construction — NO Krea2 flat-2D gate, NO sprite
sheet consistency problem); (b) look-check against THESE 23 frames instead
of the study channel; (c) VoiceStudio + ml_text captions (solved); (d)
optionally H3 motion cycles (Higgsfield pattern, author runs).
Claude's plate+sprite compositor remains the alternative (camera + pose
swaps only, AI-image gates). No ready-made South Toons skill found by style
either — own-skill build is the only route, and its engine is already proven.