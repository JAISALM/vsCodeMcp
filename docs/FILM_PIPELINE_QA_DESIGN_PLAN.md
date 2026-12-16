# Film pipeline: my questions, answers, design and plan

This continues an ongoing chat. Read all of it, list anything unclear or missing, then wait for my approval before building.

---

## Part 1. My questions and the answers

### 1. Backgrounds and environments

**My points**
- I didn't get the earlier explanation.
- I planned to revise the prompt MD so prompts can be copied and pasted. Now I think we should go with panorama. What is the suggested approach? Should we still generate images?
- The test images from 2 or 3 weeks ago were far from what we wanted. They did not fit our realism or natural cinematic look.
- Which models are better for cinematic realism: Ideogram 4, MiniMax H3 image, Qwen Image 2.1 or Krea 2?
- Krea 2 Kerala backgrounds were only okay. They lacked naturalness and looked like early-2000s photographs.
- We have Malayalam films on the F drive. Can we learn from them? We cannot copy blindly; we need our own way to reach that reality.

**Answers**
- **Images or panorama:** both. A strong still first, then expand the approved still to a 360 panorama, then extract camera angles and refine them. A 2048 × 1024 panorama is soft when viewed one angle at a time, so refining is required. Test one location first.
- **Models:** Ideogram 4 is the main candidate for backgrounds. Compare it with Krea 2, Krea 2 + cinematic LoRA and Qwen Image 2.1 on the same three locations. Ideogram 4.6 is an editing model and is **not** considered for background generation. MiniMax H3 is kept for video.
- **Licence:** Ideogram 4 open weights were released for non-commercial use only. Check this before using its images in monetised work.
- **Why the old look:** likely thin prompts with no light direction, lens or lived-in detail. This still has to be tested.
- **Malayalam films:** study light, lens, framing and palette, and write our own "look sheet". No copying shots, no training on frames, no film frames as image references. Our own photos of real Kerala places are good inputs.

### 2. What is BG5?
The label cannot be identified from what I have here. It may be background number 5 in a prompt list. **To confirm:** find the line containing "BG5" in the MD file.

### 3. Upscaling
**My instruction:** do not start the upscaling test. All upscaler workflows need a common prefix and their own folder, not common workflows.

**Plan:** prefix `UPSCALE_`, folder `workflows/upscale/`. Testing waits.

### 4. LoRAs
**My points:** our LoRA is saved in the working tree. We also downloaded cinematic and other LoRAs, especially a "cinematic LoRA v2", which we must test and integrate. We have many LoRA and prompting guides and cannot mess things up. Production starts once background and character generation is done.

**Plan:** list every LoRA with base model, trigger, strength and licence. Identify the v2 file (it may be Astro Cinema V2 for Krea 2; check the filename). Test one LoRA at a time with a fixed seed, and confirm the character's face does not change.

### 5. Main ask: cinematic prompting for Ideogram 4 and Krea 2
**My points:** the Reddit comparison (Ideogram 4.0 vs 4.6) looks to me like 4 has superior cinematic quality. We have an Ideogram MD file. My main doubt is how to get cinematic moments with Krea 2, our best choice for realism so far, with our LoRA trained on it. Backgrounds can use other models; characters stay on Krea 2. Our prompts lack detail: lighting, camera and so on.
Post: https://www.reddit.com/r/StableDiffusion/comments/1yjvrcn/ideogram_40_vs_46_i_love_the_speed_of_image/
(The post could not be opened, so the comparison is my own reading.)

**Answer:** see Part 3.

---

## Part 2. My proposed design

1. Character images in Krea 2 with our LoRA, focused on realism.
2. Character sheets.
3. Backgrounds and environments.
4. Motion from Blender (through MCP), or mocap or community motion assets.
5. Feed 4 or more references and details into MiniMax for the final video.
6. Audio, which must stay consistent across scenes, shots and dialogues.

This is a production pipeline, so every step needs care.

**Notes on the design**
- MiniMax H3 reference mode takes up to 9 images, 3 videos and 3 audio clips.
- Blender motion can be used as a depth or pose control video. Test whether it works together with references.
- Audio: make dialogue in our own voice pipeline, one voice profile per character. Give it to MiniMax as an audio reference, and keep the original file as the final track. Test Malayalam lip-sync. One ambience bed per location, no music.
- MiniMax licence: from India, under $20M yearly revenue, local commercial use is free with a "Powered by MiniMax H3" credit. Outputs used in the US, EU, UK or Korea need a paid licence.

---

## Part 3. Prompting

### Every prompt states
Shot size and camera height; lens and depth of field; exact place with foreground, middle and background; time and weather; light source, direction and softness; palette and film texture; lived-in detail (moss, stains, wires, puddles, patchy paint).
Skip empty words such as "8k", "masterpiece" or a bare "cinematic".

### Ideogram 4 (JSON caption, copy and paste)
```json
{"high_level_description":"A wide photograph of a narrow laterite-walled lane in a Kerala village just after monsoon rain.","style_description":{"aesthetics":"natural, quiet, lived-in","lighting":"early morning overcast, weak low sun from the left, soft shadows, light mist","photo":"eye-level, 35mm lens, moderate depth of field, fine film grain","medium":"photograph","color_palette":["#4F6B45","#8A4B32","#A7ADA6","#3B3A36"]},"compositional_deconstruction":{"background":"Areca palms and an old tiled-roof house behind moss-covered laterite walls, sagging electric wires, pale cloudy sky.","elements":[{"type":"obj","desc":"A shallow rain puddle in the foreground reflecting the sky."},{"type":"obj","desc":"A rusted iron gate with patchy paint and an old bicycle leaning beside it."}]}}
```

### Krea 2 (full sentences, copy and paste)
```
A wide shot at eye level on a 35mm lens of a narrow laterite-walled lane in a Kerala village just after monsoon rain. A shallow puddle in the foreground reflects the sky, a rusted gate and a leaning bicycle stand in the middle, and areca palms and an old tiled-roof house sit behind. Early morning, overcast, a weak low sun from the left, soft shadows and light mist between the trees. Muted greens and red-brown earth, gentle highlight roll-off, fine film grain. Moss on the walls, sagging electric wires, patchy paint.
```
Add the LoRA trigger words at the start once confirmed.

---

## Part 4. Structure and plan

### Folders
```
workflows/
  character/
  character_sheet/
  background/
  motion/
  video/
  upscale/      (all files start with UPSCALE_)
prompts/        (one MD per model, copy-paste blocks)
docs/           (look sheet, LoRA list, licences, test log)
```

### Gates (stop after each for approval)
| Gate | Test | Pass when |
|---|---|---|
| 0. Inventory | LoRAs, MD files, licences, BG5 | Nothing unknown |
| A. Model | 3 locations on Ideogram 4, Krea 2, Krea 2 + LoRA, Qwen 2.1 | I pick blind |
| B. Panorama | Approved still to 360, 4 views | Same place, sharp, no seam |
| C. Character | Image and sheet, with and without LoRA | Same face |
| D. Motion | One control clip | Motion followed |
| E. Video | One 5 s MiniMax shot | Identity, place and motion hold |
| F. Audio | One voice over 3 shots | Same voice, lips match |
| G. Production | All gates passed | Start |

### Rules
- Do not invent file names, nodes, triggers or settings. Check or ask.
- Change one thing per test and log model, LoRA, strength, seed, steps and prompt.
- I queue the renders. No model downloads without my approval.
