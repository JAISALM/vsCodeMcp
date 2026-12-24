# RESULT — SHUNYAN Ep1, Scene 1 "The Infinite Loop" (Lottie + rembg collage)

**Deliverable:** `SHUNYAN_Ep1_Scene1.mp4` — 1080×1920, 30 fps, **74.0 s** (in the 60–90 s brief), H.264 + AAC, 8.0 MB.
ffprobe PASS: `width=1080 height=1920 r_frame_rate=30/1 duration=74.000000`.

## What I did

- **Source read first:** `001_thiriyuna_vandi.md` lines 8–22. Scene 1 narration
  (lines 12, 15, 18, 20, 22) reused **verbatim** — see `narration.txt`.
  Voice: edge-tts `ml-IN-MidhunNeural`, rate −12% (slow, measured). Five blocks
  = 66.5 s of voice, placed at 1.0 / 12.9 / 26.1 / 47.8 / 65.0 s with 0.8 s gaps.
- **rembg cutout:** generated a flat-illustration source of Shunyan at a bus
  window with local ComfyUI (SDXL base, `workflows/sdxl_man_api.json` →
  `assets/shunyan_source.png`), then cut it out with the staged rembg
  (`pip install "rembg[cpu,cli]"`, isnet-general-use, `make_cutout.py` →
  `assets/shunyan_cutout.png`). Flattened to grey `#767676` keeping the rembg
  alpha (`make_grey_solid.py` → `shunyan_grey_crop.png`).
- **Lottie:** `npm install lottie-web` (5.13.0, `package.json`). The whole
  episode is one Lottie composition, `animation/shunyan_ep1_scene1.json`
  (2220 frames @ 30 fps, 8 layers): saturated sky pans, coconut tree / tea
  shop / grey office desk slide past and vibrate, red bus bobs, **Shunyan
  stays still** (breathing-scale only; bus bob and world pan stop after the
  Saturday decision). Punchline text layer fades in at 60 s and is held to
  the end — the closing beat. `render.py` samples this JSON keyframe-by-keyframe
  to render frames, so the Lottie file is the animation source of truth;
  `index.html` plays the same JSON with lottie-web (verified in headless
  Chromium: SVG paints, no errors).
- **Collage assets:** flat Pillow-drawn Kerala pieces in `assets/`
  (red bus, coconut tree, tea shop with ചായ sign, deliberately-grey office
  desk, sky). Captions (Nirmala UI) and title/punchline drawn from the same
  Lottie text + voiceover schedule; `captions.srt` included.
- **Audio — ambient only, NO music:** `mix_audio.py` = delayed voiceover mix +
  lowpassed pink noise (road rumble / wind). No score, melody, beat, rhythm,
  instruments or soundtrack anywhere in the pipeline.

## What I hit

1. **Default Comfy template broken** — `image_z_image_turbo` needs
   `qwen_3_4b` / `z_image_turbo_bf16` (not installed); `sdxl_simple_example`
   needs the SDXL refiner (not installed). Wrote a minimal single-pass SDXL
   API workflow instead. Validated clean, generated in 24 s.
2. **rembg CLI quirk** — `python -m rembg` does not exist in rembg 2.0.69;
   used the Python API. Install exit code 1 was only pre-existing
   numpy/huggingface-hub conflicts in other packages; rembg 2.0.69 + onnxruntime
   installed fine.
3. **Soft matte** — isnet gave alpha ~58 on the light shirt, so the grey man
   washed out. Binarising at alpha > 30 + closing/opening fixed it. Hole-filling
   (whole-image *and* largest-component) flooded the frame to 71.6% coverage:
   the mask is one frame-enclosing ring (window frame + man joined by line
   art). **Accepted result:** a solid grey *profile* silhouette with line-art
   interior — reads grey vs. the saturated world, but not a filled blob.
4. **Lottie player black screen** — two bugs: (a) image paths resolve relative
   to the JSON file, so they needed `../assets/...`; (b) layers without
   `"st": 0` compute `ip - st = NaN` in lottie-web and all render
   `display: none`. Both fixed; player re-verified.
5. Render speed ~1.5 fps in Pillow (~25 min for 2220 frames). Fine for a test;
   not publish-grade throughput.

## What I'd change

- **Better cutout:** generate Shunyan on a plain solid background with no
  window frame in the shot, or use a dedicated matting model — then the grey
  figure fills solid and the window can be a separate saturated layer.
- **60 fps + loudness normalise** for a publish cut (this test is 30 fps,
  un-normalised); add a real bus-engine/wind recording instead of filtered noise.
- **Motion polish:** true parallax (hills vs. road vs. bus) instead of a single
  sky pan, and a slow camera push on the punchline instead of a static hold.
- Consider HyperFrames as the renderer next time so the Lottie JSON, captions
  and audio live in one editable timeline instead of a Python frame sampler.
