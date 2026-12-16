# H3 Realism Prompting Guide (2026-12-16, D462)

**Source:** @iamrichfree (优俊), X post `2131993993072287751` (2026-12-13, 83.2K views, 1.1K bookmarks) —
"AI生成的人脸，为什么一眼就假？我迭代了五版才搞明白，就四个坑" (Why do AI faces look fake at a
glance? It took me five versions to figure it out. There are just four pitfalls) + the full prompt he
published in the comments (3,026 chars, captured verbatim below — "Full prompt, take it and use it").

**Why it matters (author, 2026-12-16 07:40):** "the result was stunning and people won't be able to
tell it's AI, that's the quality, so i want that level, for our film project" → this guide is the
prompting standard for every H3 generation in this project.

**Agentic loop (D462):** MANDATORY — read this file before building or editing ANY H3 prompt node.
Wired into `AGENTS.md` (workflow build rules) and `docs/MINIMAX_H3_R2V_PROMPTING_GUIDE.md` (header).
D041 (NO music) remains top priority and stays verbatim in every prompt.

---

## The 4 pitfalls (mandatory rules — every H3 prompt must handle all four)

### 1. Highlights too oily (高光太油)
Forehead + nose tip fully reflective, "like waxed skin" (像打了蜡).
**Fix (write into the prompt):**
`Matte skin, low specular reflection, no oily shine or highlights, very faint blush while keeping a natural rosy, healthy flush, not too pale, not too red.`

### 2. Expression too performed (表情太演)
Toothy smile + head tilt + wink = "like putting on a show" (像在营业). Real people are restrained.
**Fix:**
`Her/his expression is restrained and natural, with only the faintest hint of a smile at the corners of the mouth, no teeth showing, no head tilt, no cutesy posing.`
Motion budget = micro-actions only: `breathing, blinking, lips slightly parted, breathing faintly visible, a light breeze gently stirring the hair.`

### 3. Timing too regular (节奏太整齐)
Actions scheduled by the second → the model executes "like clocking in" (像打卡).
**Fix:** describe IRREGULARITY, never lock seconds:
`she blinks slowly and irregularly`, `her lips part and close again unconsciously`.
(Never: "at 0:03 she blinks".)

### 4. Style changes between segments (分段就换画风)
The text-regenerated tail drifts skin tone and atmosphere (肤色和氛围全漂).
**Fix (the continuation rule):**
`Use the last frame of the previous segment as the starting image for image-to-video generation, continuing seamlessly... The visual style, character, skin tone and degree of rosiness, makeup, hairstyle, clothing, background, lighting, exposure, color temperature, composition, and camera distance must be exactly the same as in the previous segment. Do not redesign the character.`
→ **This independently confirms our drift90 architecture** (JoinMatch latent seam + per-beat context +
last-frame continuation — D461). Our v04 builds already implement it.

---

## Master template (his full prompt, VERBATIM — the "stunning, indistinguishable" level)

> Vertical 9:16, 10 seconds, one continuous shot, an extreme close-up right in the face. An original
> adult East Asian woman, about 24, young and fresh-faced, long black hair with fine wisps across her
> forehead, very light makeup, brown eyes, long lashes, natural lip color. A black satin dress with thin
> straps is only faintly visible at the bottom of the frame. Her face occupies about 85% of the frame's
> width on the left, with her right side facing the camera and the tip of her nose close to the right
> edge. A narrow strip of dark gray background remains on the right. Overcast window light mixed with
> faint warm sunlight, with soft transitions between light and shadow. Matte skin, low specular
> reflection, no oily shine or highlights, very faint blush while keeping a natural rosy, healthy flush,
> not too pale, not too red. Keep real pores, fine peach fuzz, eyelashes, lip lines, and strands of hair
> crossing her cheek. An 85mm lens look, shallow depth of field, no skin smoothing. Her expression is
> restrained and natural, with only the faintest hint of a smile at the corners of her mouth, no teeth
> showing, no head tilt, no cutesy posing. Her gaze is directed into the distance on the right side of
> the frame, she blinks slowly and irregularly, her lips part and close again unconsciously, her
> breathing is faintly visible, and a light breeze gently stirs her hair. The camera is almost still,
> with a very slight handheld feel and a realistic photographic texture.
>
> Use the last frame of the first 10-second video as the starting image for image-to-video generation,
> continuing seamlessly for 5 seconds. The visual style, character, skin tone and degree of rosiness,
> makeup, hairstyle, clothing, dark gray background, lighting, exposure, color temperature, composition,
> and camera distance must be exactly the same as in the previous segment. Do not redesign the character.
> Maintain an extreme close-up of her right side throughout, with her head angle unchanged and no turn
> toward the camera. Only make extremely subtle, natural movements: slow blinking, lips parting and
> closing gently, the corners of her mouth lifting just slightly, faint breathing movements, and a few
> strands of hair stirred by a light breeze. The camera is almost still, with a very slight handheld
> feel, as if this is a natural continuation of the same video.
>
> No oily shine or highlights, no plastic-looking skin, no excessive skin smoothing, no exaggerated
> expressions, no stiff smiles, no big toothy laughs, no head tilting or cutesy posing, no pale skin, no
> heavy blush, no face swaps, no turning toward the camera, no large movements, no watermarks, no text,
> no extra people, no jump cuts.
>
> For segmented videos, do not use text to regenerate the next segment. Use the last frame of the
> previous segment as the starting image for image-to-video generation, so the character, skin tone, and
> visual style do not drift.

---

## The 10 realism levers (extracted from the master template)

1. **Matte skin, low specular, no oily shine**
2. **Very faint blush — natural rosy flush, not too pale, not too red**
3. **Micro-texture kept: real pores, peach fuzz, eyelashes, lip lines, stray hairs crossing the cheek**
4. **85mm lens look + shallow depth of field + NO skin smoothing**
5. **Restrained expression: faintest smile hint, no teeth, no head tilt, no cutesy posing**
6. **Irregular micro-motion: slow irregular blinks, unconscious lip part/close, faint breathing, light breeze in hair**
7. **Camera almost still + very slight handheld feel + realistic photographic texture**
8. **Lighting: overcast window light mixed with faint warm sun, soft light↔shadow transitions (no hard rim/flash)**
9. **Negative list (always present):** oily shine/highlights · plastic skin · excessive smoothing · exaggerated expressions · stiff smiles · big toothy laughs · head tilt · cutesy posing · pale skin · heavy blush · face-swap look · turning to camera · large movements · watermarks · text · extra people · jump cuts
10. **Continuation rule:** last frame = next segment's i2v start; full style-lock list (style, character, skin tone + rosiness, makeup, hair, clothing, background, lighting, exposure, color temp, composition, camera distance); "Do not redesign the character"

---

## Application to OUR H3 lane (where each lever lands)

| Where | What |
|---|---|
| `detailed_description` (6-section R2V) | Levers 1–8 per shot; lever 7 goes in each `[Shot N]` camera block |
| `overall_soundscape` | Natural sounds only (D041); "breathing faintly visible" is the only performance cue |
| Face lane (Olympic / drift90 MatStar7 + FaceRefine) | Prepend matte / restrained / irregular lines to "Sharpen and enhance fine detail..." — the face path must NOT smooth (plastic look = smoothing + overacting) |
| Multi-beat (drift90 v04a/v04b) | Lever 10 = our JoinMatch / last-frame architecture (independent confirmation of D461) |
| Characters (D137) | Jaisal (wavy black hair, slim, plain black t-shirt) + Zidhan — same levers apply to male close-ups (gender-neutral rules) |

**Per-delivery check (agent duty, D462):** every workflow reply states which of the 10 levers are
active in its prompts (one line) — silent omission = the guide is not wired.
