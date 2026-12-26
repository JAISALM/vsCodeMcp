# DESIGN SPEC: Scene 1 (characters, set plates, Krea2 prompts)

**Run by:** the author, in ComfyUI (`krea2_t2i_env_cine.json` for plates). Agents never run these.
**Status:** DRAFT. The prompts are my proposals in plain language. Adjust the wording to what Krea2 responds to best.
**Original cast only.** Use South Toons as a style reference. Do not copy its characters.

---

## 1. Style blocks (paste as given, then add the shot text)

**PLATE_STYLE:**
soft semi-realistic 3D-rendered painterly environment, warm natural light, soft depth of field, gentle film grain, Kerala India, vertical 9:16 composition, the centre third calm and uncluttered, the bottom fifth calm, no people, no text, no signage, no logos

**SPRITE_STYLE:**
flat 2D cartoon sticker style, bold dark plum ink outlines, solid flat colours, no shading, no gradients, no texture, simple dot eyes, plain white background, no text, no extra characters

**Always add as a negative:** photorealistic, 3D render, shading, gradients, text, watermark, extra people.

## 2. Characters

### Shunyan (locked cast, author approves once)
- Adult man, humanoid. Head large (about one third of body height), oval. Two solid black dot eyes. Thin brows that can angle down for sadness. Small mouth line. Short flat dark hair cap. Thick tapered limbs, mitten hands.
- **All grey** (the script device): skin `#9B9B9B`, shirt `#7A7A7A`, trousers `#5E5E5E`, hair `#3A3A3A`, ink `#241726`, outline about 5 to 6 px at 1080 wide.
- Plain clothes: a collared shirt and trousers. No logo, no text.

**Sprite sheet prompt (one generation, five poses, so the character stays consistent):**
> character design sheet of one adult man shown five times on a plain white background, evenly spaced, same character in every pose: (1) sitting in side view facing left, hands on knees, neutral expression; (2) the same sitting pose with the head lowered, sad; (3) head and shoulders close-up facing the front, faintly sad; (4) standing, front view, arms at his sides; (5) walking, side view. All-grey palette, short dark hair. [SPRITE_STYLE]

**Slots to cut out (transparent PNG, tight box, same scale across poses):**

| Sprite ID | Pose |
|---|---|
| `shunyan__sit_side` | seated, side view |
| `shunyan__sit_side_sad` | seated, head lowered |
| `shunyan__face_closeup` | head and shoulders, front |
| `shunyan__stand_front` | standing, front |
| `shunyan__walk_side` | walking, side (spare, not used in Scene 1) |

### Bus (prop sprite)
> side view of a red Indian city bus, flat 2D sticker, bold dark plum ink outline, solid flat colours, plain white background, no text, no logo, no number plate. [SPRITE_STYLE]

Slot: `bus_side` (transparent PNG, wide).

If one sheet won't give consistent poses, try three generations with the same prompt and pick the best. The fallback is hand-drawn SVG sprites.

## 3. Plates (vertical, as close to 1080x1920 as the workflow allows)

Each prompt = plate text + PLATE_STYLE. Generate 3 to 4 candidates each and pick one.

| ID | Plate text |
|---|---|
| P1 | interior of a red city bus seen from the aisle toward an empty window seat, a large open window showing blurred green coconut palms passing, red vinyl seats, bright daytime sun |
| P2 | a Kerala country road lined with coconut palms, red earth shoulders, late-morning light, the road crossing the frame horizontally with space for a bus to pass, hazy backwaters far off |
| P3 | a small roadside Kerala tea shop (chayakkada) exterior, tin roof, wooden bench, steel tea glasses, hanging banana bunches, no people, no readable text |
| P4 | a single tall coconut tree leaning slightly at the roadside beside a dirt road, soft morning haze |
| P5 | a plain grey office desk with an empty chair and a computer monitor, beige-grey walls, flat fluorescent light, muted desaturated colours |
| P6 | the interior of the same red city bus at golden hour, orange light through the window, long shadows on red seats, empty window seat in the centre |
| P7 | a Kerala roadside bus stop with a simple shelter at dawn, wet road, mist, soft blue and pink light, empty |

**Continuity:** P1 and P6 must look like the same bus. Generate P1 first, then reuse its wording and seed family for P6. If they drift, use P1 as an edit reference if your workflow supports it.

## 4. Where to save (so the agents find them)

```
scene01/assets/
  plates/   P1.png ... P7.png
  sprites/  shunyan__sit_side.png ... bus_side.png
scene01/audio/   S01_L01.wav ... S01_L05.wav     (from VoiceStudio)
ml_text/         manifest.json                    (card -> exact text, order)
```

## 5. Approval checklist (you, before any agent work)
- [ ] The five Shunyan poses look like one person.
- [ ] Shunyan reads as grey against saturated plates.
- [ ] P1 and P6 are the same bus.
- [ ] Nothing in any plate shows readable text or a logo.
- [ ] The centre third and bottom fifth of each plate are calm.
