# CH2 HANDOFF FOR CLAUDE — 2026-12-28 (compact context, evidence only)

Author request (verbatim intent): the single characters are good (approved), but
the composite output is bad — proportions wrong, sprite looks pasted onto another
image, no connection, caption text too large. "We are lost in the desert."
Ask: is the plate+sprite compositor direction right, and if so what fixes the
integration? Or is there a better approach? Author is the final judge of all
creative output. Do NOT make creative decisions on his behalf — present options
with data, let him choose.

## 1. The goal

- Channel 2 (CH2), Malayalam animated channel. Episode 1: **തിരിയുന്ന വണ്ടി
  (The Circling Vehicle)**, 7 scenes, ~8–10 min, runtime 9:16 vertical.
- Style DNA: **grey flat 2D billboard character (Shunyan) over a saturated
  soft-3D-rendered world** (South Toons as style reference, original cast).
  Grey vs saturated is the core device. No music (hard rule, author is Muslim).
- Captions: pre-rendered Malayalam text cards (`ml_text` PNGs), never typed.
  Narration: author records all characters himself with emotional performance;
  VoiceStudio cloning (D581 locked). No RVC, no design voices.
- Script: `D:\models\vsCodeMcp\benchmark_1224\claude_handoff_southtoons\02_what_we_have\story_ep1_full_draft.md`
  (134 lines, one main character + one-off NPCs: pharmacist, parents, 2 killers, tourists).
- Design spec (cast, plates P1–P7, bus): `D:\models\vsCodeMcp\benchmark_1224\scene01\claude_pack\02_SCENE1_DESIGN_SPEC.md`
- Scene 1 screenplay: `D:\models\vsCodeMcp\benchmark_1224\scene01\claude_pack\01_SCENE1_VISUAL_SCREENPLAY.md`

## 2. What is PROVEN (measured, not claimed)

- **Qwen Image 2.1 sprite stack works.** Bean head (~half total height), flat
  grey #9B9B9B, dot eyes, empty face, thin black line arms, flat hair cap —
  reliable at 1024×1024, ~17 s/generation, seed 261662374822964 fixed.
  Stack: `qwen_image_2.1_bf16.safetensors` + `qwen3vl_8b_int8_convrot`
  (CLIPLoader type `qwen_image`) + `qwen_image_2.1_vae_bf16` +
  `VNCCS_QI2_PoseStudioV1` LoRA @1.0, 25 steps, cfg 1, euler/simple.
  Files live in `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models\`
  (copied byte-exact, sha256-verified, 12-28 from the other tree
  `E:\ComfyUI_windows_portable\ComfyUI\models\`).
- **13 sprites cut** (rembg isnet-general-use, transparent, trimmed):
  `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\`
  `shunyan__{stand_front,sit_side,sit_side_sad,face_closeup,walk_side,phone,typing,counter}`,
  `bus_side`, `npc__{pharmacist,parent,killer1,killer2,tourist}`.
  Author judged stand/sit-sad/face EXCELLENT; sit/walk/phone/counter good.
- **P1 plate works** (Qwen 2.1 portrait 1024×1536, soft 3D saturated bus
  interior, red vinyl seats, palms through window):
  `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\plates\P1.png`.
- **Compositor mechanics work** (`D:\models\vsCodeMcp\benchmark_1224\scene01\compose.py`,
  pure Python Pillow+numpy+ffmpeg pipe, no GPU/3D/browser): plate + sprite
  paste at x/y/scale, camera moves (push_in/pull_out/pan/drift/hold,
  ease-in-out), fx (vibrate/desat/blur/vignette/grain, seeded),
  caption cards pasted after fx (native size, centered, bottom 4% margin),
  ffmpeg H.264 1080×1920 @30 fps. Demo rendered:
  `D:\models\vsCodeMcp\benchmark_1224\scene01\demo_out\preview.mp4`
  (120 frames, 4.000 s) + QA frame
  `D:\models\vsCodeMcp\benchmark_1224\scene01\demo_out\qa_frame60.png`.
- **Audio chain proven:** VoiceStudio 0.6.3 cloning; Demucs clean ~1.2 dB
  (echo is recording-side: mic 10–15 cm, quiet room); 14/14 CC0 ambience
  packs byte-exact; bed mix G5 PASS. Author has NOT yet recorded the 7 scenes.
- H3 (MiniMax) + Zuanfilm installed in ComfyUI :8188 (RTX 5090, 34.2 GB).

## 3. What is BAD / UNPROVEN (the actual problem)

- **Integration is bad.** Demo frame (author: "absolute trash"):
  - Sprite floats inside the window, sitting on nothing — no seat contact,
    no shadow, no perspective match with the plate.
  - Sprite too small vs the plate (scale 1.0 in `shots.yaml` was written
    before real sprites existed; never tuned).
  - Caption card at native size dominates the frame (1000 px-wide strips on
    a 1080 px canvas).
  - Author: "feels like we set the image to another image, no connection
    or whatsoever" — the billboard device reads as pasted-on, not intentional.
- **Krea2 REJECTED on visuals** (v1–v5 measured 12-26→12-28): bean head and
  dot eyes reliable, but line limbs + empty face resist prompt control at any
  scale (grey tube limbs, nose/ears appear). Qwen 2.1 replaced it.
- **PixaromaPromptEach API quirk (proven):** UI→API converter passes the whole
  state blob as the CLIP text input → encoder sees all 5 prompts, draws a
  multi-figure sheet. Agent-side workaround: single-pose CLIPTextEncode
  builders (`D:\models\vsCodeMcp\utilities\build_q21_pose_test.py`,
  `build_q21_one.py`, `build_q21_plate.py`). Pixaroma version = author-UI-only.
- **Remaining unbuilt:** plates P2–P7 + medical shop / room / cliff / kitchen
  (~11 plates); `shots.yaml` for scenes 2–7 not transcribed; author narration
  (7 scenes × 2 takes); sprite scale/position tuning per shot; Gate 3 (H3
  idle motion cycle from approved stand sprite — optional, Scene 1 doesn't wait).
- Deadlines already missed. Author is distressed and questioning the whole
  direction — treat "is this direction right?" as a real question, not a
  formality.

## 4. Hard constraints (do not violate)

- Single RTX 5090 (34.2 GB) shared: ComfyUI :8188 + llama.cpp brain :8105
  (Muse Glimmer 1.5-30B NVFP4). ComfyUI runs only 06:00–18:00 IST.
  Agent runs ComfyUI sequentially only (author-waived D192, 12-28); never
  parallel GPU jobs; one ComfyUI instance only.
- Seed `261662374822964` everywhere. No music in any output. Full absolute
  paths in all communication. Author = final judge; no creative defaults.
- Memory files (source of truth, NOT chat history):
  `D:\models\vsCodeMcp\project-memory\CURRENT_TASK.md` (~820 KB, newest-first),
  `DECISIONS.md` (latest D581; D582/D583 unwritten), `PROJECT_STATE.md`.
  Full handoff: `D:\models\vsCodeMcp\benchmark_1224\scene01\SESSION_HANDOFF_1226_FULL.md`.
  Gate detail: `D:\models\vsCodeMcp\benchmark_1224\scene01\GATES_1_2_3_DETAIL.md`.
  Release plan: `D:\models\vsCodeMcp\benchmark_1224\scene01\PLAN_1228_RELEASE.md`.

## 5. Questions for Claude

1. Grounding/scale: how do professional billboard compositor pipelines make a
   flat sprite read as sitting ON a 3D seat — contact shadows, scale keys,
   perspective anchoring, plate-vs-sprite depth cues? Concrete, implementable
   in Pillow/numpy (compose.py), not "use a video model".
2. Caption sizing: native 1000 px cards on 1080 canvas are too big — resize
   rule (fraction of width? height?) that keeps Malayalam legible at phone size?
3. Is plate+sprite compositor the right engine for this DNA at all, vs
   H3 R2V with still sprites + camera, vs generating plates+character in one
   pass? Cost in author hours and rework for each.
4. What is missing that makes this feel "lost"? Rank the gaps by impact on the
   final look, with the smallest fix that changes the impression.
