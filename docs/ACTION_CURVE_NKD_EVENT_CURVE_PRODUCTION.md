# Action-Curve Production Guide — 😺NKD Event Curve (JoshDaws + Nekodificador)

**2026-12-04 (D364).** Author: "JoshDaws + Nekodificador = keep all the details and the node
details in a separate md file, we need to work with this, this is extremely useful in
production setup." The author's node hunch was RIGHT: the technique's node
(`NKDEventCurveAudio`) is IN OUR LIVE TREE.

---

## 1. Source material

| Source | What it is |
|---|---|
| X post **2121219066618634306** (Nekodificador, ~Nov 13) | "my own method for controlling the action in a video — control the pacing…" — the origin post. The curve-editor node was **unpublished** at that time. |
| X thread **2128117562844062161** (Nekodificador, Dec 2) | Follow-up thread on the same method. |
| X thread **2128111954870882359** (Josh Daws, Dec 2) | Ep 5 "The Continuing Adventures of Mary Sue" — Seedance 2.5 4K via CapCut. Full 8-min ep: **youtu.be/maBCFoDTMQ0**. |
| Raw fetches | `session_tmp\x_5_*.txt`, `x_6_*.txt`, `x_8_*.txt` (thread 8 = origin post). |

**The problem the technique solves (Josh Daws Ep 5):** frame-accurate singing lip-sync
across a whole musical number. Audio-reference conditioning drifts — the mouth falls out
of sync mid-number. The curve is the fix: you draw exactly *when* the singing happens,
and the model follows the drawn timing, not a drifting audio reference.

---

## 2. The technique in one paragraph

Prompt describes the ACTION ("the character sings"). A hand-drawn CURVE (time → intensity)
describes WHEN. The curve is synthesized into a 32 kHz guide TRACK (H3's native audio
rate) and **anchored at frame 0 of the joint audio+video model (MiniMax H3)** via
`MiniMaxH3AddGuide`. Whatever the prompt describes happens where the curve is high.
The curve can also be a periodic shape (sine/square/triangle/sawtooth/pulses), or it can
FOLLOW a wired `source`: audio → RMS loudness envelope (sync to a real song), video
frames → motion envelope (copy another clip's timing).

---

## 3. THE NODE — 😺NKD Event Curve (`NKDEventCurveAudio`)

Pack: `comfyui_fearnworksnodes` → installed at
`E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\custom_nodes\ComfyUI-NKD-Basic-Tools`
(file `nkd_event_curve.py`). Category `😺NKD Nodes/Conditioning`.

### Inputs

| Widget | Type / range | Default | Meaning (from source) |
|---|---|---|---|
| `guide` | COMBO: **P / F / M / B / U / W Guide** | F Guide | The KIND of action (semantics below) |
| `shape` | COMBO: custom / sine / square / triangle / sawtooth / pulses | custom | custom = hand-drawn curve; others repeat over the clip (cycles × phase). P and B read shapes as ON/OFF. **Ignored when `source` is connected.** |
| `cycles` | FLOAT 0.25–64 (step 0.25) | 2.0 | How many times a periodic shape repeats = how many events. "A full-body action needs about a second per cycle; short events fit twice as many." |
| `phase` | FLOAT 0–1 (step 0.01) | 0.0 | Slides a periodic shape along the clip, in cycles (0.5 = half a cycle later). |
| `length` | INT 1–3600 | 141 | **Clip length in FRAMES — must equal the video latent's length.** |
| `fps` | FLOAT 1–240 (step 0.01) | 24.0 | Clip fps. |
| `strength` | FLOAT 0–1 (step 0.01) | 0.5 | How hard the guide pushes. "Lower it if the result feels forced." |
| `curve` | STRING (JSON) | `{"points": [[0,0],[0.25,1],[0.5,0],[0.75,1],[1,0]]}` | The hand-drawn curve. Points = `[t, level, corner?]`, t/level normalized 0–1, optional 3rd flag = corner (as in NKD Curves). custom + non-binary guide = spline through the points; binary guide (P/B) = staircase holding each point's level until the next. |
| `preview_width` / `preview_height` | INT | 1280 / 240 | Preview render size. "Match the video to stack it underneath." |
| `source` | AUDIO,IMAGE link (optional) | — | Take the curve from here instead: audio → its **RMS loudness** (20 ms windows, sync to music or a recorded sound); video frames → **motion envelope** (copy another clip's timing). |

### Outputs

| Output | Type | Use |
|---|---|---|
| `guide` | AUDIO | **Anchor it at frame 0: `MiniMaxH3AddGuide`, or a slot of NKD MiniMax Guides.** The synthesized guide track (32 kHz, stereo). |
| `preview` | IMAGE | The curve as frames (one per video frame) with a playhead line — stack it under the generated clip to watch both in sync. |

### Guide semantics (from the source tooltips — the "pick the kind of action" dial)

| Guide | Kind | What the synthesized track sounds like | Use for |
|---|---|---|---|
| **P Guide** (punch) | BINARY on/off | sharp single events — a dry 120 ms thump at every rise | bounces, steps, hits |
| **F Guide** (flow) | smooth envelope | gradual intensity, softened env × noise (default) | lights, wind, water |
| **M Guide** (motor) | smooth | an engine: saw-like hum climbing two octaves with the curve (70→280 Hz), firing pops | engines, acceleration |
| **B Guide** (blast) | BINARY on/off | a bang on each rise that RINGS while the curve stays on (100→30 Hz thump, saturated bands) | explosions, gunshots, thunder |
| **U Guide** (uncanny) | smooth | warbling high tone (1400 Hz, ±½ octave swings, 9→18 swings/s), faster + higher as the curve rises, over a hiss | UFOs, magic, sci-fi effects |
| **W Guide** (words) | smooth | speech heard through a wall: 130 Hz buzz chopped into syllables, **2 → 8 syllables/s** bottom→top of curve; pauses wherever the curve drops to 0 | talking / singing — **the lip-sync guide** |

**W Guide lip-sync rule (from the tooltip):** "give it a low until (around 0.2) so it only
sets the timing" — i.e. keep the curve near 0.2 baseline and peak at each sung/spoken
phrase; syllable rate = 2 + 6×curve-height. For a musical number: one peak per sung
phrase (from the transcript's phrase timestamps), or wire `source` = the actual song
audio and let the RMS envelope drive the syllable pacing automatically.

### Implementation notes (from `nkd_event_curve.py`)

- `SAMPLE_RATE = 32000` — H3's native audio rate (other models resample).
- All periodic shapes **start low**, so the first event never sits on frame 0.
- Binary guides quantize the curve at 0.5 (`on = env >= 0.5`).
- `_soften()` fades hard edges over 5 ms so they don't click.
- Output is `[1, 2, T]` stereo, scaled by `strength × 2`, clamped to ±1.
- The node is an **output node** — runnable on its own to preview the curve-from-source.

---

## 4. THE WIRING — anchoring the guide into an H3 graph

Anchor node: **`MiniMaxH3AddGuide`** ("Add Guide for MiniMax H3", CORE pack — already in
every H3 graph we run). "Anchor an image, a short clip, audio, or a clip with its
soundtrack at any frame of a MiniMax H3 video. Chain several nodes to anchor several
frames."

### Inputs

| Input | Type | Required | Default | Notes |
|---|---|---|---|---|
| `positive` | CONDITIONING | yes | — | the existing conditioning (from `MiniMaxH3ReferenceToVideo` / FL2VA / T2V node) |
| `latent` | LATENT | yes | — | the same node's LATENT output |
| `frame_idx` | INT −9999..9999 | yes | **0** | the anchor frame — the guide track starts here |
| `image` | IMAGE | no | — | optional image anchor at `frame_idx` |
| `audio` | AUDIO | no | — | **the event-curve guide track** |
| `vae` / `audio_vae` | VAE | no | — | optional |

Output: `positive` (CONDITIONING) → `BasicGuider`.

### Production chain (on our H3 ref2va graph)

```
NKDEventCurveAudio ──guide(AUDIO)──────────┐
                                            ├─> MiniMaxH3AddGuide ──positive(CONDITIONING)─> BasicGuider ─> SamplerCustom
MiniMaxH3ReferenceToVideo ─positive(COND)───┤      (positive = R2V's positive,
MiniMaxH3ReferenceToVideo ─LATENT───────────┘       latent = R2V's latent,
                                                     frame_idx = 0,
                                                     audio = curve guide)
```

The `MiniMaxH3AddGuide` sits BETWEEN the R2V node's `positive` and the `BasicGuider`:
the R2V `positive` feeds the Add Guide's `positive` input; the Add Guide's `positive`
output feeds the `BasicGuider` (replacing the direct R2V→Guider wire). The R2V node's
`LATENT` feeds the Add Guide's `latent`.

### Recipe — frame-accurate singing (Josh Daws Ep 5 scenario)

1. R2V node: content prompt = "the character sings the song, lips move exactly with the
   vocals" (no `<Picture N>` needed for audio; refs are for VISUAL style/identity).
2. `NKDEventCurveAudio`: `guide = W Guide`, `shape = custom`, `length` = clip frames
   (e.g. 141 @ 24 fps = ~5.9 s — or the full number in chained clips, see §5),
   `fps = 24`, `strength = 0.7` (raise if the mouth feels timid, lower if forced).
3. `curve` points: baseline ~0.2, one peak (1.0) per sung phrase at the phrase's
   normalized timestamp. **Or** wire `source` = the actual song AUDIO and use
   `shape` ignored → the RMS envelope drives the pacing for free.
4. `MiniMaxH3AddGuide`: `frame_idx = 0`, `audio` = curve guide.
5. D041 note: if the clip has NO vocals, the W Guide is silent at the 0.2 baseline —
   ambient-only stays ambient-only.

### Recipe — action pacing (origin-post scenario)

`guide = P Guide` (bounces/steps) or `B Guide` (explosions), `shape = custom` with a
staircase: 0 until the event, 1 during, 0 after. `cycles`/`phase` + periodic shapes for
repeating actions (running = square, cycles ≈ steps count).

---

## 5. Companion production nodes (all installed, same pack family)

### 😺NKD AV Latent (`NKDAVLatent`) — `😺NKD Nodes/Masking`

"Picture and sound in, one masked AV latent out, for a model that samples both at once
(MiniMax H3, LTXV). **Replaces the whole chain** — VAE Encode, VAE Encode Audio, a Set
Latent Noise Mask on each and Concat AV Latent — and says what happens to the
soundtrack."

Inputs: `images` (IMAGE), `audio` (AUDIO), `video_vae` (VAE), `audio_vae` (VAE) — all
required; `audio_mode` COMBO **keep / regenerate / follow mask** (default keep); `fps`
(default 24); `ramp_ticks` / `ramp_out_ticks` INT 0–40 (default 0) — head/tail blend
length; `ramp_shape` COMBO **cosine / linear / high band / exponential in /
exponential out** (default cosine); optional `latent_mask` (MASK) + `audio_mask` (MASK).
Output: `latent` (LATENT).

**Production value:** i2v with an existing soundtrack (`audio_mode = keep`), or
regenerate the audio (`regenerate`), or mask which audio region gets regenerated
(`follow mask`). The ramp params give clean head/tail transitions when stitching.

### 😺NKD AV Latent Extend (`NKDAVLatentExtend`) — `😺NKD Nodes/Masking`

"Extend a MiniMax H3 clip: the tail of the previous AV latent is planted at the start of
the new empty one and masked as 'keep', so the sampler generates a continuation of its
motion and sound. Feed the result to the KSampler; after decoding, drop the regenerated
overlap with Image Batch Extend With Overlap (overlap_frames) and Trim Audio Duration
(trim_seconds)."

Inputs: `previous` (LATENT), `new_latent` (LATENT) — required; `overlap_chunks` INT
1–16 (default 2). Outputs: `latent` (LATENT), `overlap_frames` (INT), `trim_seconds`
(FLOAT).

**Production value:** continuity across shots — chain clips without a visible cut; the
overlap region is regenerated identically and then dropped. Shorts continuity + long
scenes from chained clips.

### 😺NKD Mask Scheduler (`NKDMaskScheduler`) — `😺NKD Nodes/Sampling`

"Generate a mask that follows a schedule of floats (e.g. the 'floats' output of NKD
Sigmas Curve). Emits one mask per schedule value, scaled by that value — 1.0 → full
mask, 0.0 → empty. Leave 'mask' unplugged to generate a solid width×height mask; plug
one in to schedule it instead."

Inputs: `schedule` (FLOAT, link — required); `width`/`height` INT (default 512);
`value` FLOAT 0–1 (default 1.0) — global scale; optional `mask` (MASK) — plug to
schedule it instead of a solid mask; `normalize` BOOL (default true); `invert` BOOL
(default false). Output: `mask` (MASK).

**Production value:** schedule-driven masking — per-step region control (which region
gets attention at which sigma).

### 😺NKD Alpha Matte (`NKDAlphaMatte`) — `😺NKD Nodes/Compositing`

"Turns an image and a roto mask into a transparent cut-out (RGBA), frame by frame for
video. Shapes the edge on the GPU and cleans the old background's colour out of the soft
parts (hair, motion blur), so it doesn't halo over a new background."

Inputs: `image` (IMAGE), `mask` (MASK) — required; `mask_is_subject` BOOL (default
true); `black_point` FLOAT 0–1 (default 0.0); `white_point` FLOAT 0–1 (default 1.0);
`expand` INT −256..256 (default 0); `feather` INT 0–128 (default 0); `smooth_in_time`
INT 0–16 (default 0) — temporal mask smoothing; `decontaminate` BOOL (default true) —
**colour decontamination**. Outputs: `image` (IMAGE, RGBA), `alpha` (MASK).

**Production value:** local background removal / subject compositing — the local
substitute for LTX Alpha Gen (see the LTX compositing thread — the 3rd layer, not yet
open-sourced; RAG watches `ltx compositing` for the release).

---

## 6. Status / next steps

- **Installed & validated:** `NKDEventCurveAudio` + all four companions are in the live
  `:8188` tree (`ComfyUI-NKD-Basic-Tools`, `ComfyUI-NKD-Preview-Tools`,
  `ComfyUI-NKD-VFX-Tools` — 3 packs, ~60 nodes).
- **First author-queue run (D192):** H3 ref2va + `NKDEventCurveAudio` (W Guide,
  custom 2-phrase curve) + `MiniMaxH3AddGuide` (frame 0) + `NKDAVLatent`
  (`audio_mode = keep` with a real song audio) — verify the guide wiring and lip-sync
  accuracy. The guide→ref-audio vs guide→AddGuide wiring is the one thing to confirm in
  the first run (the node's output tooltip says Add Guide; the R2V node also has
  `ref_audios.ref_audio_0..2` slots — test which lands tighter).
- **W Guide meanings are from the source tooltips** — P/F/M/B/U/W confirmed from
  `nkd_event_curve.py` (see §3 table).
