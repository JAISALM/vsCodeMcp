# MiniMax H3 Image — Style Transfer Prompting Guide

**Scope:** this machine's H3-image style-transfer rig — the workflow
`workflows\pradhaana_pp_h3style\pradhaana_pp_h3style_transfer.json` (UI:
`pradhaana_pp_h3style\pradhaana_pp_h3style_transfer.json`), and any future
variant of it (personal photos, posters, brand work, video follow-ups).
Written 2026-12-10 after the black/red run that produced 8 outputs that were
copies of the style reference (root causes + fix below). Every mechanism line
below is read off the node's own source, not guessed.

---

## 1. What the rig is

| Part | File (all on disk, main tree) |
|---|---|
| UNet | `minimax_h3_image_pruned_int8_convrot.safetensors` (19.5 GB) |
| Text encoder | `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (14.6 GB) — CLIPLoader **type = `minimax`** |
| VAE | `minimax_h3_image_vae_fp16.safetensors` (1.1 GB) |
| Style LoRA | `Style_transfer_v1.1_AIToolkit_step1600.safetensors` (37 MB) / `Style_transfer_DS_step1080.safetensors` (148 MB) — Ashmotv `H3-Style-Transfer-LoRA`, trigger **`Styl3_transf3r`** |
| Conditioning node | `MiniMaxH3ImageConditioning` (ComfyUI-Continuity pack) |
| Sampler row | **6 steps · cfg 1 · euler · simple · denoise 1.0** |

H3 image is a **native image model** (a PDD distillation of the H3
transformer, 6 sigma-heads). It is not "run the video model for one frame" —
it draws the picture outright and edits one.

## 2. How the conditioning node works (source-verified)

From `ComfyUI-Continuity\creator\families\h3image\still.py` + core's
`nodes_minimax_h3.py`:

- **One node does the reading.** `MiniMaxH3ImageConditioning` takes the
  prompt + up to 100 pictures. Each picture is put in front of the **Qwen3-VL
  vision encoder prefixed `Picture N:`** — and with the VAE connected it is
  also **anchored as a reference latent**. So pictures condition the model
  through BOTH the text encoder and the latent space.
- **References are native — they work on the base weights, no LoRA needed**
  for reference-reading. The style LoRA only adds the style-transfer bias on
  top. (The LoRA is VIDEO-trained — keys match the image DiT, but "whether
  one does anything useful on an image model distilled to six heads is a lab
  question". Treat the LoRA as a lever, the prompt as the engine.)
- **`Picture 1` (slot `image_0`) is the picture an edit changes** — core's
  own tooltip says so, and with `edit_first` it also **decides the canvas**
  when width/height = 0.
- **Citations are 1-indexed:** `image_0` = `<Picture 1>`, `image_1` =
  `<Picture 2>`, etc. — MiniMax's `<Picture N>` convention (angle brackets,
  same as H3 video).
- **The schedule is baked:** six heads, one per sigma interval. **6 steps,
  cfg 1, euler/simple is the distilled row.** Any other step count
  "interpolates between heads the model was not distilled at" (allowed, but
  off-grid).
- **The canvas is big:** model-card working range **~4–20 MP, best near
  16 MP**. Below 4 MP the official template's own note says it "does not
  work well". (1024×1024 = 1 MP = out of range.)
- **Inpainting = a noise mask** attached as the guide, drawn over
  `<Picture 1>`. The mask is the whole control — no strength knob.
- **It is a REGENERATOR, not a transfer operator.** The node always samples
  from an EMPTY canvas latent (source: "the latent itself stays the
  conditioning node's empty one"). So references + the style LoRA are soft
  biases on top of text-to-image — ideal for a NEW image in a style; for
  AUTHENTIC restyling of your own image (pixel preservation), use the
  edit-native lanes: **Ideogram 4.6 image edit** (your image = the edit
  source + style reference slot 2 + Snapback pixel restore, D424) or
  **Krea2 img2img** (your image = the starting latent, denoise 0.5–0.7 +
  style LoRA). The Ashmotv LoRA's true home is the **H3 video Ref2VA**
  pipeline (it is video-trained; its H3-image effect is an unverified bias —
  D425).

## 3. The prompt template (the actual fix)

The LoRA's documented recipe (Ashmotv README): *"Give it a style reference
(image or video) and a plain content prompt, and it renders your content in
the reference's style. The aim is to transfer the style, not the
reference's subject."*

H3 image's version of that recipe — **trigger + style spelled out in words +
content spelled out in words + a keep-anchor**:

```
Styl3_transf3r <Picture 1> defines the STYLE to copy exactly: [STYLE IN WORDS — medium, line weight, palette, background, texture, what to avoid].
Content: [SUBJECT IN WORDS — who/what, pose, clothing, setting] rendered in that exact style.
Keep the face, pose and expression of the man in <Picture 2> exactly as in his photo.
[No photorealism, no gradients, no 3D. Clean flat shapes. Square 1:1.]
```

Fill-in rules:

1. **STYLE IN WORDS** — describe the reference as if the model had never seen
   it: `flat duotone red-and-black vector portrait, thick confident black ink
   outlines, flat solid color blocks, minimal shading, bold solid red
   background, bold graphic poster style`. Three words ("red and black
   drawing aesthetic") is NOT enough — that was the 12-10 failure.
2. **SUBJECT IN WORDS** — describe YOUR image's content the same way:
   `a portrait of a young man with short wavy black hair and a short beard,
   hands in jacket pockets, black quilted puffer jacket over a dark green
   t-shirt`. The model regenerates from text; the pictures are soft
   conditioning, the text is the strong hand.
3. **Keep-anchor** — name exactly what must survive (face/pose/clothing) and
   which `<Picture N>` it comes from.

### Slot wiring (two proven patterns)

- **A — style-first (proven 12-4, Malabar poster):** style reference =
  `<Picture 1>`, your content anchor = `<Picture 2>`, content spelled out in
  words. ← default in the PP workflow.
- **B — photo-edit (when your photo must lead):** your photo = `<Picture 1>`
  (the picture the edit changes — it also sets the canvas), style reference =
  `<Picture 2>`, style spelled out in words.

Both work; the prompt must carry the style AND the subject in words either
way.

### Parameters (do not improvise these first)

| Param | Value | Why |
|---|---|---|
| steps | **6** | distilled 6-head grid |
| cfg | **1.0** | template row (PDD) |
| sampler / scheduler | **euler / simple** | template row |
| denoise | **1.0** | the node always emits an EMPTY canvas latent — there is no init to partially keep |
| canvas | **2048×2048 (4 MP)** minimum · 4096×4096 (16 MP) for max | model-card floor ~4 MP · best near 16 MP |
| LoRA strength | 1.0 default · A/B 0.8 / 1.2 · A/B ON vs OFF | video-trained LoRA on an image model = lever, not guarantee |
| LoRA choice | `v1.1_AIToolkit_step1600` (37 MB) · A/B `DS_step1080` (148 MB) | two variants, both on disk |

## 4. The 12-10 failed run — root causes (ranked)

Setup: `black_red.jpg` (style ref, a black/red man-portrait) as `<Picture 1>`,
author's mountain photo as `<Picture 2>`, prompt =
`Styl3_transf3r <Picture 1> keep the exact pose and facial structure as
<Picture 2> don't change anything <Picture 2> but keep the red and black
drawing aesthetic from <Picture 1>`, 1024², 8 steps. Result (00001–00011):
the reference's man re-drawn, slightly different face each seed.

1. **No content to generate from.** The prompt carried only vague style
   words + preservation instructions — zero description of the actual
   subject. Weakest signal in the conditioning mix, the model fell back to
   the strongest one: the `<Picture 1>` reference itself → it re-rendered
   *that* portrait. **Fix: spell out style AND subject in words (template
   above).**
2. **Canvas 1 MP — below the model's ~4 MP working floor** → soft output and
   weak reference conditioning. **Fix: 2048×2048.**
3. **8 steps — off the distilled 6-head grid.** **Fix: 6.**
4. **Ashmotv LoRA is video-trained** — on the 6-head image distillation its
   effect is unverified; don't expect it to do the prompting's job.
   **Fix: the native recipe (template) carries it; LoRA stays as an A/B lever.**

## 5. Troubleshooting ladder (in order)

| Symptom | Do |
|---|---|
| Style not applying at all | (1) spell out style IN WORDS in the prompt · (2) confirm the style ref is actually in a connected `image_N` slot (dump the workflow's widgets — a `null` link = the picture never reached the model) |
| Output = copy of the style reference | The subject wasn't described → add SUBJECT IN WORDS (the #1 root cause above) |
| Face/identity drift | keep-anchor line + move your photo to `<Picture 1>` (pattern B) + describe the face in words |
| Soft / mushy result | canvas ≥ 2048² (4 MP) · steps back to 6 |
| Style too weak / too smeared | LoRA strength 1.2 / 0.8 · try the other LoRA file · A/B LoRA OFF (native recipe may be enough — it was, on 12-4) |
| Still not there | **Ideogram 4.6 image-edit lane** (the stated fallback; models 100% verified) |
| "I want MY image restyled, pixels must survive" | H3 image is a regenerator (empty canvas latent by design) — move to **Ideogram 4.6 image edit** (image 1 = your photo, image 2 = style ref, instruction + Snapback) or **Krea2 img2img** (denoise 0.5–0.7, style LoRA) — D424/D425 |

## 6. Video lane (future use — "personal images and videos and others")

The Ashmotv LoRA is primarily a **Ref2VA (video)** LoRA. For H3 VIDEO
style transfer, use the R2V pipeline instead (separate workflow family):
guide = `docs\MINIMAX_H3_R2V_PROMPTING_GUIDE.md` — `<Picture N>` tags in
connection order, 6-section structure, **2–3 reference frames max**, each an
explicit anchor; the same `Styl3_transf3r` trigger + style-in-words +
content-in-words applies. NO music rule (D041) still governs every audio
section.

## 7. Proven example on this machine (12-4, Malabar poster)

`profile_E_h3styl3.json` — ran clean with: style reference = `<Picture 1>`
(sports-poster image) + shape reference = `<Picture 2>` (Kerala map) +
prompt = `Styl3_transf3r <Picture 1> defines the STYLE to copy exactly:
bold flat 2D vector sports-poster illustration, thick confident black ink
outlines…` + full content description + LoRA `isofi_h3image_ep14` @ 0.9 ·
6 steps · cfg 1. Same recipe as this guide — it worked.
