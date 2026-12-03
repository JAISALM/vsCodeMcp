# X FIND — plasm0: pushing the H3 Style-Transfer LoRA to the limit (2026-12-03)

**Source:** https://x.com/plasm0/status/2128474612107460801
**Fetched:** 2026-12-03 ~22:30 IST (post published 13:01 UTC = 18:31 IST same day)
**Fetch route:** fxtwitter API + Twitter syndication API (computed token `9ugxnorl8w`). X cookie tier EXPIRED (both env + HKCU values render the login wall — the 11-26 session is dead; author re-copy of `X_AUTH_TOKEN`/`X_CT0` needed to read replies).

## Post (verbatim)

> Trying to push @ashmoTv Style Transfer to the limit:
> 9 different style references into 1 video
>
> Clay · Yarn · Paper · Crayon · Toy Bricks · Felt · Chrome · Stained Glass · Marble
>
> (I tried to push 12 but things started to melt)

**Author:** plasm0 (ρŁ𝐀𝔰Ｍʘ) — Chicago, surreal music-video creator, 7.1k followers. Verified.
**Stats at fetch:** 19 likes · 3 replies · 1 RT · 559 views · posted 2026-12-03 13:01 UTC.

## Media

10.125 s video, 1376×768 (16:9-ish), 10.4 Mbps H264. **All CDN URLs 404 from this machine's IP (region-blocked — every bitrate variant + the thumbnail)** — open the post in the author's browser to watch. URLs kept for reference:
- 1376×768: `https://video.twimg.com/amplify_video/21283583441813506/vid/avc1/1376x768/SMIRIv10yTFapW0w.mp4`
- 1290×720: `.../vid/avc1/1290x720/TixCvzyJw5UgEURt.mp4` · 644×360: `.../vid/avc1/644x360/GM3vDZ0zZL3JAyF4.mp4` · 482×270: `.../vid/avc1/482x270/m8yk8nZS3f8QlLIY.mp4`
- HLS: `https://video.twimg.com/amplify_video/21283583441813506/pl/s_G0XW0CTYmh5Y0p.m3u8`

## What this proves (findings)

1. **The Ashmotv H3 Style-Transfer LoRA takes MULTIPLE style references into one generation** — plasm0 pushed **9 simultaneous style refs** (Clay, Yarn, Paper, Crayon, Toy Bricks, Felt, Chrome, Stained Glass, Marble) into a single H3 Ref2VA video. The node's image slots are autogrow (`images.image_0..N`), so N refs = N wires.
2. **The ceiling is ~9 refs** — "tried to push 12 but things started to melt" (style bleed / identity collapse above ~9).
3. **Our node parity:** `MiniMaxH3ImageConditioning` (core pack) exposes the SAME autogrow `images.image_N` slots on the H3 **IMAGE** pipeline — so the multi-ref style setup is reproducible for stills, not just video.

## Our setup (the LoRA we now have)

- **File:** `E:\comfyUi_latest\...\models\loras\Style_transfer_v1.1_AIToolkit_step1600.safetensors` (40 MB, downloaded 12-03 from HF `Ashmotv/H3-Style-Transfer-LoRA` — the author's 11-30 RAG find, D292).
- **Base:** MiniMaxAI/MiniMax-H3 (Ref2VA). **Pipeline tag:** image-to-video / video-to-video.
- **Trigger word / instance prompt:** `Styl3_transf3r`.
- **README behavior:** give it a style reference (image OR video) + a plain content prompt → renders new content in the reference's style. Goal = transfer the STYLE, not the reference's subject.
- **Sibling files on HF (not downloaded):** `Style_transfer_DS_step1080.safetensors` + `experimental/Style_transfer_merge_{balanced,latetame2}.safetensors` — grab only if v1.1 underperforms.

## IMAGE experiment (author: "basically used for video model, but lets try this for image too")

**LANE E built + validated (2026-12-03):** `E:\comfyUi_latest\...\user\default\workflows\malabar_baller_profile_h3styl3.json` (repo mirror `D:\models\vsCodeMcp\workflows\malabar_baller_profile_h3styl3.json`) — 10 nodes / 12 links, `valid:true 0/0`:

```
UNETLoader(minimax_h3_image_pruned_int8_convrot, default)
  → LoraLoaderModelOnly(Style_transfer_v1.1_AIToolkit_step1600 @ 1.0)
  → KSampler(6 steps, cfg 1.0, euler/simple, denoise 1.0, seed randomize)
CLIPLoader(qwen3vl_32b_minimax_h3_nvfp4_awq, minimax) ─┐
VAELoader(minimax_h3_image_vae_fp16) ──────────────────┤
LoadImage(malabar_style_ref.jpg) → images.image_1 ──────┤→ MiniMaxH3ImageConditioning
LoadImage(kerala_map_ref.png)    → images.image_2 ──────┘   (1024×1024, prompt w/ <Picture N> + trigger)
conditioning.LATENT → KSampler → VAEDecode → SaveImage(h3styl3_profile)
```

- **Prompt (in the node):** trigger `Styl3_transf3r` + `<Picture 1>` = STYLE ref (the author's flat 2D illustration `malabar_style_ref.jpg` — bold flat vector, thick ink, halftone) + `<Picture 2>` = CONTENT ref (`kerala_map_ref.png` — use its EXACT silhouette as the Kerala home-turf element) + content brief (tactics-board poster, ball character on the map, MALABA/BALLE + shared R + two curved arrows, yellow/white/black, flat 2D).
- **What this tests:** does the video-trained style-transfer LoRA apply to the H3 **image** UNET (19.54 GB, near-identical size to the video UNET) — i.e. does style transfer work for stills?
- **Author runs (D192):** fresh Workflows tab → Queue Prompt. Output = `output\h3styl3_profile_*.png`.
- **Knobs:** LoRA strength (1.0 → 0.7 if style overpowers content) · seed · steps (6 → 10) · swap `malabar_style_ref.jpg` for a 2010-poster-style reference · push more refs (the 9-ref plasm0 trick = wire more LoadImages to `images.image_3..`).
- **If the LoRA fails to load on the image UNET** (shape mismatch) → error will name the LoRA; fallback = drop node 202 (run H3 image without the style-transfer LoRA, style via the reference conditioning alone).

## Comments (3 replies)

**Text behind the login wall** (X cookies expired; syndication/fxtwitter return the parent tweet only). To capture: author re-copies `X_AUTH_TOKEN` + `X_CT0` from Brave DevTools (2 min) → set user-level env → `python D:\models\vsCodeMcp\rag\x_browser_fetch.py https://x.com/plasm0/status/2128474612107460801` → paste reply text here.

## Action items

- [ ] Author re-copies X cookies (11-26 session expired) — unblocks reply capture + the X RAG tier (evening RAG may be silently running anonymous since ~mid-Dec).
- [ ] Author queues `malabar_baller_profile_h3styl3.json` (LANE E) → verdict: does style transfer work for images?
- [ ] If yes → LANE E becomes a profile candidate in the D358 race (alongside H3 image / QI 2.1 / Krea2 lanes).
