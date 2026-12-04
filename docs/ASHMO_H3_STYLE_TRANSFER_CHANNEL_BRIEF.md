# Ashmo H3 Style-Transfer LoRA — Channel Item Brief (2026-12-04)

**Channel item candidate (author, 12-04: "this feels like a good item for youtube channel
for kids etc.")** — a kids-friendly "one video, 9 art styles" style-transfer demo using
Ashmo's H3 style-transfer LoRA, run 100% locally on the H3 ref2va kitchen route.

## 1. Source threads (details kept per author)

### Thread A — peteromallet, 2026-12-02 (x.com/peteromallet/status/2128127012468294130)
> "Ashmo's style-transfer LoRA for H3 is really impressive, demo'd here by The Shadow.
> It's the product of years of honing his craft w/ whatever GPU time he could get his
> hands on, all while sharing his work + learnings openly. To follow: @ashmoTv
> Link: https://huggingface.co/Ashmotv/H3-Style-Transfer-LoRA"

20.1K views · 571 likes · 595 replies. Thread tone: strongly positive — "looks superb",
"oh gosh", "Indeed! An 'infinite renaissance' as a wise man once said", "this is cool —
adding it to my long list of shit to play with". One skeptic reply ("mierda slop", 81
likes vs 93 for "whats the input video? the source" — the source-video question is the
one genuinely useful technical thread: the LoRA takes style reference **or** style video,
content comes from the prompt).

### Thread B — plasm0, 2026-12-03 (x.com/plasm0/status/2128474612107460801)
> "Trying to push @ashmoTv Style Transfer to the limit: 9 different style references
> into 1 video — Clay · Yarn · Paper · Crayon · Toy Bricks · Felt · Chrome · Stained
> Glass · Marble. (I tried to push 12 but things started to melt)"

**Findings (his reply, kept verbatim):**
- The H3 reference node takes a **max of 9 style images** (`<Picture 1>` to `<Picture 9>`).
  A 10th errors out.
- **9 separate style images beat one labeled 9-panel ref sheet.** At 3 styles they were
  equal; at 9+ separate images win clearly.
- "The big fix: at first many players…" (truncated in fetch — follow-up replies on the
  thread continue the findings).

plasm0 = surreal/oddities music-video creator (youtube.com/@plasm0_official).

## 2. The LoRA (HF card, from RAG store `2026-11-30\manual_hf_Ashmotv__H3-Style-Transfer-LoRA.md`)

| Field | Value |
|---|---|
| Repo | `Ashmotv/H3-Style-Transfer-LoRA` (Hugging Face) |
| What | style-transfer LoRA for **MiniMax H3 Ref2VA** — give it a **style reference** (image OR video) + a **plain content prompt** → renders new video of your content in the reference's style. **Transfers the style, not the reference's subject.** |
| Base model | `MiniMaxAI/MiniMax-H3` (base_model_relation: adapter) |
| Pipeline tags | image-to-video · video-to-video · ref2va · comfyui |
| **Trigger prompt** | **`Styl3_transf3r`** (instance_prompt — must appear in the prompt) |
| License | `minimax-community-license` (NOT fully open — community license terms apply; check before commercial upload) |
| Stats at fetch (11-30) | 4,514 downloads · 35 likes · created 2026-11-25 |
| Examples | basketball, firefighter, "more styles" example videos on the HF page |

## 3. Running it locally (our stack)

- **UNET:** `minimax_h3_ref2va_pruned_int8_convrot.safetensors` (19.53 GB — already in
  live `diffusion_models\`).
- **LoRA:** `H3-Style-Transfer-LoRA` — **NOT downloaded yet** (verified 12-04: no
  ashmo file in live `models\loras\`). Download from HF → `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models\loras\`.
- **Route:** the H3 ref2va kitchen graph (same chain as the pika E/F files: UNETLoader →
  LoraLoader → H3MemoryOptimization → H3SparseAttention → BasicGuider) with the style
  reference on `ref_image_0` (or style video on `ref_video_0`) and the content prompt +
  **`Styl3_transf3r`** trigger.
- **Multi-style:** up to 9 style images on `ref_image_0`…`ref_image_8` (`<Picture 1>`…`<Picture 9>`)
  — separate images, NOT a 9-panel sheet (plasm0's measured finding).
- **Open question:** the LoRA was trained on the official H3 ref2va base — our UNET is the
  pruned int8 convrot variant. Our pika LoRAs work on that UNET, so compatibility is
  expected but unverified for this LoRA → first run = verification run (author queues).

## 4. Channel item plan (kids angle)

- **Concept:** "ONE video, NINE art styles" — a short kid-friendly clip (a ball, a
  character, a simple action) rendered through Clay · Yarn · Paper · Crayon · Toy Bricks ·
  Felt · Chrome · Stained Glass · Marble in one pass (9 style refs, 9 segments or one
  9-panel scene), exactly like plasm0's demo but with our own content.
- **Why it works for kids:** tactile, recognizable art forms (clay, felt, paper) — the
  "watch it turn into clay" beat holds attention without dialogue.
- **Format:** 9:16 2K short (1440×2560, 30fps — our production bar), flowing word-synced
  captions, NO music (D041 — ambient only), Ryan voice +14% or a soft kid-safe read.
- **Steps:** (1) author approves → (2) download LoRA (D192: agent copies, author approves
  size) → (3) author queues the ref2va style-transfer test run (1 style first = the
  compatibility check) → (4) if clean, build the 9-style short → (5) render + captions +
  upload.

## 5. Status (12-04)

- Threads fetched + details kept (this file).
- LoRA **not downloaded**; H3 ref2va UNET present; kitchen route ready.
- License = minimax-community-license — **author to confirm commercial-upload terms**
  before the video goes live.
- Related local finds (12-04, same research pass): NKD pack `NKDEventCurveAudio`
  (action-curve node for H3 — see CURRENT_TASK D363) + full LTX-2.5 kit in `F:\ltx2.5\`
  incl. the Alpha Gen LoRA from the LTX compositing thread.
