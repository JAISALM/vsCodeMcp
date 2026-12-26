# CH2 Scene 1 — GATES 1, 2, 3 (FULL DETAIL, 2026-12-26)

Numbering (author's): GATE 1 = generate assets · GATE 2 = compositor ·
GATE 3 = H3 motion cycle. Every path below is a FULL path. Every prompt is
verbatim from `D:\models\vsCodeMcp\benchmark_1224\scene01\claude_pack\02_SCENE1_DESIGN_SPEC.md`
and `D:\models\vsCodeMcp\benchmark_1224\scene01\claude_pack\01_SCENE1_VISUAL_SCREENPLAY.md`.
Seed everywhere: **261662374822964**. ComfyUI window 06:00-18:00 IST. Agent
never runs ComfyUI (D192); author runs Gates 1 and 3.

Look-check reference for ALL judging:
`D:\models\vsCodeMcp\benchmark_1224\scene01\references\southtoons_frames\lookcheck_sheet.jpg`
(23 source frames in `D:\models\vsCodeMcp\benchmark_1224\scene01\references\southtoons_frames\`)

---

## GATE 1 — GENERATE (author runs in ComfyUI)

### 1A. Shunyan sprite sheet — THE GATE

Workflow: `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\krea2_t2i_char1.json`
Stack (verified): `krea2_turbo_fp8_scaled.safetensors` (UNET) ·
`Krea2-realism-V2.safetensors` (LoRA) · `famegrid_spicy_3167060.safetensors`
(LoRA) · `qwen_image_vae.safetensors` · `qwen3vl_4b_fp8_scaled.safetensors`.

**⚠ CRITICAL: this file is a REALISM stack. Before running, set BOTH LoRA
strengths to 0.0** (`Krea2-realism-V2` and `famegrid_spicy_3167060`). With
LoRAs on, Krea2 draws photorealistic people — the opposite of flat-2D
stickers. LoRAs at 0.0 is the flat-2D attempt; it is UNPROVEN (no flat-2D
Krea2 workflow exists on disk yet — this is the gate).

Prompt (paste exactly, style block expanded in full):
```
character design sheet of one adult man shown five times on a plain white background, evenly spaced, same character in every pose: (1) sitting in side view facing left, hands on knees, neutral expression; (2) the same sitting pose with the head lowered, sad; (3) head and shoulders close-up facing the front, faintly sad; (4) standing, front view, arms at his sides; (5) walking, side view. All-grey palette, short dark hair. flat 2D cartoon sticker style, bold dark plum ink outlines, solid flat colours, no shading, no gradients, no texture, simple dot eyes, plain white background, no text, no extra characters
```
Negative (paste exactly): `photorealistic, 3D render, shading, gradients, text, watermark, extra people`

Settings: seed **261662374822964** · EmptyLatentImage **2048 x 1024**
(landscape, five poses in a row) · steps/cfg as the workflow defaults.

Save raw sheet: `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\shunyan_sheet_raw.png`
Then agent cuts the 5 slots (tight box, same scale, transparent PNG) to:
- `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\shunyan__sit_side.png`
- `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\shunyan__sit_side_sad.png`
- `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\shunyan__face_closeup.png`
- `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\shunyan__stand_front.png`
- `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\shunyan__walk_side.png` (spare)

**Bus sprite (same workflow, LoRAs 0.0, same seed):**
```
side view of a red Indian city bus, flat 2D sticker, bold dark plum ink outline, solid flat colours, plain white background, no text, no logo, no number plate. flat 2D cartoon sticker style, bold dark plum ink outlines, solid flat colours, no shading, no gradients, no texture, simple dot eyes, plain white background, no text, no extra characters
```
Save raw: `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\bus_side_raw.png`
Cut: `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\bus_side.png`

**JUDGE (author, vs lookcheck_sheet.jpg) — all five must pass:**
1. Five poses look like ONE person (same face, same hair, same clothes).
2. All-grey reads against a saturated plate (skin #9B9B9B, shirt #7A7A7A,
   trousers #5E5E5E, hair #3A3A3A, ink #241726).
3. Bold dark outline, dot eyes, NO shading/gradients.
4. White background only, no text, no extra characters.
5. Poses readable: sit-side, sit-sad (head lowered), face close-up,
   stand-front, walk-side.

Fail any → **1B fallback**. Fail 1B too → STOP, rethink characters.

### 1B. Fallback — Qwen Image 2.1 + PoseStudio

Workflow: `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\LEEBLAAB-QwenImage21-Character-SHEET.json`
Stack (verified): `qwen_image_2.1_bf16.safetensors` ·
`qwen_image_2.1_int8_convrot.safetensors` · `qwen_image_2.1_vae_bf16.safetensors` ·
`qwen3vl_8b_bf16.safetensors` / `qwen3vl_8b_int8_convrot.safetensors`.
Pose-control variant: `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\VNCCS_PoseStudio_QI2.1_REFERENCE.json`
(+ `VNCCS_QI2_PoseStudioV1.safetensors`).
Same prompt, same negative, same seed, same 2048 x 1024, same save paths as 1A.

### 1C. Plate P1 — ONLY after 1A/1B passes

Workflow: `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\krea2_t2i_env_cine.json`
Stack (verified): `krea2_turbo_fp8_scaled.safetensors` ·
`Krea2_Cinematic_Artstyle.safetensors` · `Krea2-realism-V2.safetensors` ·
`qwen_image_vae.safetensors` · `qwen3vl_4b_fp8_scaled.safetensors`.
(Realism stack is CORRECT for plates — PLATE_STYLE wants soft
semi-realistic 3D-rendered painterly.)

Prompt (plate text + style block, paste exactly):
```
interior of a red city bus seen from the aisle toward an empty window seat, a large open window showing blurred green coconut palms passing, red vinyl seats, bright daytime sun. soft semi-realistic 3D-rendered painterly environment, warm natural light, soft depth of field, gentle film grain, Kerala India, vertical 9:16 composition, the centre third calm and uncluttered, the bottom fifth calm, no people, no text, no signage, no logos
```
Negative (paste exactly): `photorealistic, 3D render, shading, gradients, text, watermark, extra people`

Settings: seed **261662374822964** · EmptyLatentImage **1080 x 1920**
(9:16). Generate 3-4 candidates, pick one.
Save: `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\plates\P1.png`

**JUDGE:** centre third + bottom fifth calm · no people/text/logos ·
warm soft light · looks like the worlds in lookcheck_sheet.jpg.

---

## GATE 2 — COMPOSITOR BUILD (agent, Prompt B)

Files (full paths):
- `D:\models\vsCodeMcp\benchmark_1224\scene01\compose.py`
- `D:\models\vsCodeMcp\benchmark_1224\scene01\shots.yaml`
- `D:\models\vsCodeMcp\benchmark_1224\scene01\RESULT.md`
- Output dir: `D:\models\vsCodeMcp\benchmark_1224\scene01\out\`

Engine: pure Python (Pillow, numpy, ffmpeg pipe) — no 3D, no browser, no
GPU, no network. Seed 261662374822964 for every random element.

### shots.yaml — SH01 (smoke test, from screenplay §C, mechanical)
```yaml
spec: { aspect_master: 9x16, fps: 30, w: 1080, h: 1920, tail_s: 0.6 }
lines:
  S01_L01: S01_L01.wav
shots:
  - id: SH01
    lines: [S01_L01]
    plate: P1
    sprites:
      - { id: shunyan__sit_side, x: 0.50, y: 0.62, scale: 1.0 }
    camera: { type: push_in, from: 100, to: 108 }
    fx: [{ vibrate: { target: plate, amp_px: 2, hz: 8 } }]
    sfx: [bus_engine, street_murmur]
```
All 9 shots transcribed the same way from screenplay §C (SH02 P2 bus_side
crossing x2, hold, bus_pass · SH03 P3 pan +3%, murmur · SH04 P4 pan -3%,
wind_light · SH05 P5 push_in 100-104, desat 0-40, office_hum · SH06 P6
sit_side_sad, drift, vignette 0.25, bus_hum · SH07 P6 face_closeup 150%,
push_in 100-112, blur 0-10 + vignette 0.4, bus_hum · SH08 P6 face_closeup,
push_in 100-104, desat 0-60, bus_hum + 0.6 s silence before last words ·
SH09 P7 stand_front x 0.45 y 0.70, bus_side pulls away right, hold then
fade_out 0.5 s, bus_leave + birdsong_light).

### Build steps (run in order, test after each, paste real output)
1. **Stand-ins:** draw rectangles as plate + sprite; render 3 s;
   print ffprobe. Command:
   `& "C:\Program Files\Python310\python.exe" D:\models\vsCodeMcp\benchmark_1224\scene01\compose.py build D:\models\vsCodeMcp\benchmark_1224\scene01\shots.yaml --out D:\models\vsCodeMcp\benchmark_1224\scene01\out --seconds 3`
2. **Camera + fx:** push_in/pull_out/pan/drift/hold (ease-in-out, scale
   % of plate), vibrate/desat/blur/vignette/grain (all seeded). Render 4 s
   + contact sheet:
   `& "C:\Program Files\Python310\python.exe" D:\models\vsCodeMcp\benchmark_1224\scene01\compose.py sheet D:\models\vsCodeMcp\benchmark_1224\scene01\out`
3. **Captions:** from the ml_text manifest
   (`D:\models\vsCodeMcp\benchmark_1224\assets\ml_text\` cards, one card
   per spoken span +0.35 s, bottom centre, bottom edge 150 px above frame
   bottom in 9:16, NATIVE size, never scaled, never stacked). Dummy PNG
   cards first, numeric placement check.
4. **Audio + outputs:** narration back-to-back with planned pauses, SFX
   hook, loudness -15.5 LUFS, 9x16 master + 16x9 (master centred over a
   scaled, blurred radius-40, darkened-60% copy — not a raw crop),
   verify G0-G6.

### Verify gates
- G0 paths exist (plates, sprites, wavs, cards, manifest) · G1 plate +
  camera + line range, no unknown IDs · G2 caption coverage 100%, no
  overlap, never two cards · G3 video length = audio + tail +/- 0.1 s ·
  G4 1080x1920 / 30 fps, sprite boxes inside safe area · G5 loudness
  within 2 LU of -16, no music-like track · G6 no black frames, no frozen
  span > 12 frames outside planned holds.
- Command: `& "C:\Program Files\Python310\python.exe" D:\models\vsCodeMcp\benchmark_1224\scene01\compose.py verify D:\models\vsCodeMcp\benchmark_1224\scene01\out`

### Audio dependency (honest)
`D:\models\vsCodeMcp\benchmark_1224\scene01\audio\S01_L01.wav` ...
`S01_L05.wav` do NOT exist yet in that form — the author records all 7
scenes this afternoon. Steps 1-2 use the screenplay's approximate lengths
(9.6 / 10.5 / 17.8 / 14.0 / 5.4 s) marked as placeholders. Steps 3-4 run
only on the real recorded wavs; durations always come from ffprobe.

---

## GATE 3 — H3 MOTION CYCLE (author runs, Higgsfield pattern)

Only after Gate 1 passes (needs the approved sprite). Scene 1 does not
wait for this gate — it ships camera-only if this drifts.

1. **Key-pose:** `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\shunyan__stand_front.png`
   (the approved cut sprite) as the H3 reference image.
2. **H3 run:** workflow
   `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\motion\h3_r2v_pose_test.json`
   (node `MiniMaxH3ReferenceToVideo`, ref_image = key-pose).
   Prompt: camera locked, one action only — slow idle: breathing, small
   weight shift, head turns 10 degrees. `non_diegetic_music` = NO music,
   NO instrumental music, NO musical instruments, NO melody, NO beat, NO
   rhythm, NO soundtrack, NO song. Natural ambient sounds only.
   Seed **261662374822964**. 5 s, 1080x1920, 30 fps.
3. **Frames:** `ffmpeg -i <clip>.mp4 -vf fps=12 D:\models\vsCodeMcp\benchmark_1224\scene01\motion\shunyan_idle\f_%04d.png`
4. **Cutout:** rembg each frame (transparent PNGs, same box/scale as the
   sheet slots).
5. **JUDGE:** identity holds across all frames vs lookcheck_sheet.jpg.
   Holds → cycle feeds the compositor as an animated sprite. Drifts →
   ship camera-only, revisit later.

---

## AFTER THE GATES
- Prompt C assembly (`D:\models\vsCodeMcp\benchmark_1224\scene01\claude_pack\04_PROMPTS.md`):
  shots.yaml from screenplay, smoke build `--seconds 10` + sheet, STOP for
  author, then full build + verify.
- Prompt D look-check: 6 yes/no questions only, written to
  `D:\models\vsCodeMcp\benchmark_1224\scene01\out\LOOKCHECK.md`.
