# Ideogram 4.6 — Select Area → Generate There (bbox region edit)

Workflow: **`image_ideogram_4_6_image_edit_bbox.json`** (this folder, Workflows tab)
Built 2026-12-11 from your working `image_ideogram_4_6_image_edit.json` (original untouched).
Validated: `valid=true, 0 errors, 24/24` (2 expected warnings = MagicPrompt + LoRA nodes bypassed on this path).

## What this does (one line)

You **draw a box** over the region of your image, **describe what goes there**, and Ideogram 4.6
regenerates the image changing ONLY that region — Photoshop-generative-fill style. The precision comes
from the model's native **bbox JSON caption** (the same "bbox text editing" from the Reddit post —
boxes become `0–1000 [ymin,xmin,ymax,xmax]` coordinates inside the caption the model reads).

## The node you were missing — names (use these to search/ask in the future)

| Node name (exact, as shown in the search box) | What it is |
|---|---|
| **`Ideogram46EditPromptBuilderKJ`** (display: "Ideogram 4.6 Edit Prompt Builder KJ") | **THE box editor for this workflow.** Draw boxes on the canvas (over your loaded image), pick each box's role (change / keep / change style / keep style), describe it. Outputs the JSON caption + a live preview image. |
| `Ideogram4PromptBuilderKJ` | Same editor for Ideogram 4 (text-to-image with placed elements) — the sibling, not used here. |
| `LayerForgeNode` (pack: Comfyui-LayerForge) | Photoshop-style **layer editor** — mask + canvas painting + inpaint (your route C). |
| `SAM2ModelLoader (segment anything2)` | Loads the SAM2 model (auto-downloads weights to `models/sam2/` on first use). |
| `GroundingDinoModelLoader (segment anything2)` | Loads GroundingDINO (auto-downloads ~694 MB to `models/grounding-dino/` on first use). |
| `GroundingDinoSAM2Segment (segment anything2)` | **Type a word** ("the title", "the frame") → returns boxes + pixel masks (your route D). |
| `InvertMask (segment anything)` / `IsMaskEmpty` | Mask helpers from the same pack. |

Nodes already in your graph (unchanged): `Ideogram46MagicPrompt` (plain-English → caption, the LoRA path),
`ComfySwitchNode` (the on/off toggle between caption sources), `ReferenceMultiLatent` (binds your image),
`Ideogram4Scheduler` (the 12-step turbo schedule), `CLIPTextEncode` (encodes the final caption — no-LoRA path).

## How the workflow knows what to change (the chain)

```
LoadImage (your image)
   │  (1) its IMAGE output feeds two places:
   │       ├─ the normal edit chain (as before)
   │       └─ the builder node's `image` input  ← this is the 4th wire; it just shows your image
   │                                             as the drawing background inside the box editor
   ▼
Ideogram46EditPromptBuilderKJ   ← YOU DRAW BOXES + TYPE HERE
   │  outputs `prompt` = the JSON instruction caption (see format below)
   ▼
ComfySwitchNode  (input: on_true)   ← the caption lands here; switch = TRUE uses it
   ▼
PreviewAny  →  CLIPTextEncode (qwen3vl_8b, NO LoRA)  →  ReferenceMultiLatent (your image bound)
   ▼
BasicGuider → SamplerCustomAdvanced (euler, 12 steps, Ideogram4Scheduler) → VAEDecode → SaveImage
```

The model never "sees" a mask — it reads the caption. The boxes you drew are inside that caption as
bbox coordinates + "what changes" + "what stays the same" lists. That's why region edits work natively
in Ideogram 4.6 (it was trained to follow these captions).

## How to use it (4 steps)

1. **LoadImage node** — pick your image (e.g. `pp_dp_final.png`). It appears as the background inside
   the builder node's canvas.
2. **`Ideogram 4.6 Edit Prompt Builder KJ` node:**
   - The **orange box** = "change this region" (its description says what goes there).
   - The **green box** = "keep this region exactly the same".
   - Edit each box's **description** text (click the box → type). Drag box edges to resize.
   - The **instruction line** at the top of the node = the one-sentence overall edit.
   - The **preview output** (bottom of the node) shows the rendered boxes + the exact caption JSON.
3. **Leave the switch ON (true)** — that routes the builder's caption into the model.
4. **Queue.** Output lands in the normal `SaveImage` (`ideogram_4_6_image_edit_...`).

## The example already filled in (so you can see it working immediately)

- Orange (change) box over the title area: *"Replace the title text in this box with: 'PRADHAANA PRASHNAM' in a bold cream serif, same size and position."*
- Green (keep) box over the whole image: *"Keep the ornate frame, doodles, background paper and all colors exactly the same."*
- Instruction: *"Change only the boxed region described below. Keep everything else in the image exactly the same."*

Edit those two descriptions to your actual request, resize the orange box around exactly what should change,
and queue. That's the whole workflow.

## The caption format it produces (what the model reads)

```json
{"instruction_caption": {
  "high_level_instruction": "Change only the boxed region described below. ...",
  "content_change_instructions": [
    {"type": "obj", "bbox": [300, 80, 600, 920], "desc": "Replace the title text ..."}
  ],
  "content_that_stay_the_same": [
    {"type": "obj", "bbox": [20, 20, 980, 980], "desc": "Keep the ornate frame ..."}
  ],
  "style_change_instructions": [],
  "style_that_stay_the_same": []
}}
```

`bbox` = `[ymin, xmin, ymax, xmax]` on a 0–1000 grid (y first — Ideogram's order). This is the same
structure as the Reddit post's "move 'beyond' to [71,511,191,644]" example.

## Useful variants

- **`positions` dropdown** (builder node): `bbox` (default — exact coordinates, best for text moves) ·
  `words` ("in the top left of the image" instead of coordinates) · `none` (unplaced).
- **`output_format`**: `compact` (default) / `pretty` (indented, for reading the caption).
- **Move text (the Reddit post case):** one orange box over the NEW location + desc "Move the text 'B'
  here." + one green box "Keep everything else exactly the same."
- **Swap a background region:** orange box over the sky/area + desc "Replace with a monsoon sky, same lighting."
- **Style-only edit:** use the purple/blue box types (`change style` / `keep style`) instead of orange/green.

## Troubleshooting

- **Region not respected:** make the orange box TIGHT around the change (big box = model has freedom),
  and make the keep box + keep description explicit. Ideogram 4.6 follows tighter boxes better.
- **Whole image changed:** you're on the wrong caption path — check the switch node is ON (true) so the
  builder's caption (with boxes) is used, not the plain-text path.
- **Boxes vanished from the node:** the node's UI re-saves the box list; if you pasted/edited
  `elements_data` by hand, it must stay a JSON LIST of `{"x","y","w","h" (0-1 fractions), "type", "desc"}`.
- **First run slow:** normal — bf16 DiT (17.3 GB) + int8 text encoder (9.4 GB) load into VRAM.

## Node names quick-list (for future asks)

`Ideogram46EditPromptBuilderKJ` · `Ideogram4PromptBuilderKJ` · `LayerForgeNode` ·
`SAM2ModelLoader (segment anything2)` · `GroundingDinoModelLoader (segment anything2)` ·
`GroundingDinoSAM2Segment (segment anything2)` · `InvertMask (segment anything)` · `IsMaskEmpty` ·
`Ideogram46MagicPrompt` · `ComfySwitchNode` · `ReferenceMultiLatent` · `Ideogram4Scheduler`
