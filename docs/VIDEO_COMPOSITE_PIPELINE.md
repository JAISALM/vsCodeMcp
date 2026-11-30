# COMPOSITE VIDEO PIPELINE — "film-essay" + "vertical short" formats (2026-11-30)

Author-surfaced reference videos (2026-11-30, attached):
- **A** = landscape 920×718 @23.97 fps, 65 s — film-essay format: real film clips shown
  inside a white dashed rounded-border "viewfinder" + yellow dashed rule-of-thirds
  crosshair + corner logo watermark, with grey **title cards** (bold yellow centred
  text, e.g. "PARALLELS") between segments.
- **B** = vertical 720×1280 @30 fps, 71 s — short-form format: real footage (stadium
  with star ceiling) + **3D cartoon scenes** (desert, camel, two characters, toon
  shading) + **big bottom-centre captions** (one word at a time, white + black
  outline, karaoke-style).

**Key insight (answers "how without a multimodal model"):** neither video is a
single-model text-to-video output. Both are **composites**: source clips + 2D
overlay graphics + title/caption cards + audio, assembled. No multimodal model is
needed — the recipe is footage + graphics + assembly, all doable on our local stack.

## Pipeline A — landscape film-essay (format A)

| Layer | Tool | Notes |
|---|---|---|
| Source footage | H3 / LTX clips, Krea2 stills | our own generated film plates (D275 1080p floor) |
| Container graphics (dashed border, crosshair, logo) | **ffmpeg** `drawbox`/`drawtext` overlays OR **Blender** 2D/3D text objects | ffmpeg = fast/no-GPU; Blender = designed look |
| Title cards | ffmpeg `drawbox`+`drawtext` on a flat grey clip, or Blender text scene | bold yellow, centred |
| Assembly | ffmpeg `concat` (filter or demuxer) | per-segment encode then concat |
| Audio | author narration / TTS | **D041: no music** — narration + ambient only |

### ffmpeg recipe (format A frame, pure CLI)
```bat
:: source clip -> 920x718 canvas with black padding, dashed-ish border, crosshair, corner tag
ffmpeg -i src.mp4 -vf "scale=760:592,pad=920:718:(920-ow)/2:(718-oh)/2:color=black,^
drawbox=x=70:y=63:w=780:h=592:c=white:t=3,^
drawbox=x=459:y=63:w=2:h=592:c=0xFFFF0088:t=2,^
drawbox=x=70:y=362:w=780:h=2:c=0xFFFF0088:t=2" ^
-c:a copy out.mp4
```
(Continuous dashed lines: `geq`/tile tricks or a PNG border overlay — a PNG overlay
of the frame art is the cleanest way to get the exact dashed look.)

### Blender route
Scene with a video-textured plane (the clip as a `MovieClip` on a plane or a
compositor `Movie Clip` node) + text objects for border/crosshair/cards → render.
Use when the overlay must be "designed" (rounded corners, logo, animated reveals).

## Pipeline B — vertical short (format B)

| Layer | Tool |
|---|---|
| Real-footage segments (stadium, street) | H3 / LTX (author-queued, D192) |
| 3D cartoon segments | **CORRECTED 2026-11-30 (D306):** the refs' cartoon segments are actually **flat 2D doodle-style animation**, NOT 3D — the 3D-primitives route was a miss (dead "toys"). The correct route is now `docs\DOODLE_EXPLAINER_PIPELINE.md` (Krea2 style-locked stills → H3 i2v beats → ffmpeg screen-space captions). Blender 5.2 headless stays available for real 3D needs only. |
| Captions (word-per-segment, bottom-centre, white+black outline) | Blender text objects with `hide_render` keyframes (constant interpolation) OR ffmpeg `drawtext` with `enable='between(t,f0,f1)'` |
| Assembly | ffmpeg concat of segments |
| Audio | author narration / TTS, ambient — **D041 no music** |

### Caption timing format (shared by both routes)
```
word|start|end
house|0.0|1.0
camel|1.0|2.0
desert|2.0|3.0
```

## Asset-stack map (what we have, verified 2026-11-30)

| Job | Ours |
|---|---|
| Photoreal footage | MiniMax H3 (R2V/FL2V) · LTX-2.3/2.5 (staged `F:\ltx2.5`, not loaded) |
| 3D cartoon / blockout / motion graphics | **Blender 5.2** (`C:\Program Files\Blender Foundation\Blender 5.2\blender.exe` — headless `--background --python` proven; MCP port 9876 was DOWN 2026-11-30 → headless CLI is the reliable route) |
| Character identity | Krea2 t2i + identity-edit v1.2 (ref_boost 4.0) + face sheets |
| Faces in video | H3 FaceFix (photo-anchored redraw + size fade) / H3 FaceRefine (track-crop-regen-stitch) |
| Upscale | MMH3 Ultimate Upscale (latent, audio-preserving, low denoise = natural); SEEDVR2-sharp = targeted only |
| Assembly / overlays / cards / captions | ffmpeg (on PATH) |
| Audio | author voice / TTS; ambient only (D041) |

## Demo (2026-11-30) — DONE, verified 13:4x

First pipeline-B test: `session_tmp\build_demo_short.py` — 720×1280 @30 fps, 90
frames (3 s): desert + dunes + tree + low-poly camel + two characters (red-hair /
white-robe) sitting on a log; captions `house → camel → desert` bottom-centre
(white + black outline, hard cuts); slight camera dolly. Render = headless Blender
5.2 EEVEE → PNG frames → ffmpeg H264.
**VERIFIED OUTPUT `session_tmp\demo_short_desert.mp4`: 3.00 s, 720×1280 @30 fps,
H264 — same container/format as reference B** (90 frames rendered in ~14 s).
Silent by design — narration is the assembly step. Iterations v1→v4: v1 was
washed-out (AgX view transform) with floating heads + a clipped caption; v4 fixed
(`view_transform='Standard'`, big-head toon proportions, caption on mid-ground
sand, warmer palette).
**Gotchas banked:** Blender 5.x Action API (`act.fcurves` →
`act.layers[0].strips[0].channelbag.fcurves`, wrap in try/except) · `scenes.new()`
world is None (assign `bpy.data.worlds.new()`) · cannot remove the last scene
(create-then-remove-others) · verify animation by hashing SOURCE PNGs, not
ffmpeg-extracted copies (the `select=` extraction returned duplicate frames once).

## Rules
- Agent does NOT queue ComfyUI footage gen (D192) — it builds scripts/workflows/
  renders Blender + ffmpeg; author queues H3/LTX runs.
- D041: no music in any output — narration + ambient only.
- Captions/timing files live next to the workflow; one word per line.
