# Motion Continuity + One-Click Vlogger — Tracker

**Umbrella (author, 2026-12-07): "it all comes under one umbrella ultimately,
which is continuity without degradation."** Everything below — the character
sheet, H3 clip chains, motion context, chain upscale, 48 fps — serves that one
goal: long-form video where character, motion and audio continue across joins
without quality falling apart.

Created 2026-12-07 (author turn 895) from two Reddit posts + both GitHub repos
(fetched same turn, CDP tier + raw READMEs).

---

## 1. Local stack state (verified 2026-12-07, live tree `E:\comfyUi_latest\...custom_nodes`)

| Pack | Author | State | Notes |
|---|---|---|---|
| `ComfyUI-H3-Motion-Context` | NikoDemon80 | **INSTALLED v0.8.0** (commit 949d3e5, 2026-11-28, tag v0.8.0) | v0.9 released ~1 day before this turn (post `1ydv04x`) — **UPDATE PENDING (author call)** |
| Geiru Context Suite (`geiru_context_suite`) | roycho87 | **NOT INSTALLED** (no Geiru nodes in live tree beyond H3MC's own `geiru_drop` widget) | install = ComfyUI-Manager or `git clone https://github.com/roycho87/geiru_context_suite`; no extra Python packages |
| `h3_clown_anchoring` | (Clown Anchoring pack) | INSTALLED | separate ecosystem pack: pins the END of an H3 gen to the START of the next shot using the next shot's real saved latents; built for in-between shots (gen shots 1 & 3, then shot 2 ending exactly on shot 3). `tail_frames` 39 usual, `drop_frames` 17 default (steps of 17). NOT the Geiru suite (former "Clown Context Suite" ≠ this pack) |
| `Comfyui-MMH3-UltimateUpscale`, `Comfyui_Minimax_h3_latent_Upscaler`, `seedvr2_videoupscaler` | — | INSTALLED | existing H3 upscale options (context) |
| `ComfyUI-H3-Disk-Upscale` | — | not installed | README says remove if present (replaced by H3MC) — nothing to do |

## 2. H3 Motion Context — v0.9 changelog (post `1ydv04x`, "H3 Motion Context v0.9 is live", 1d, u/Sad_Berry_4621)

**Post-update warning (IMPORTANT for us):** use the NEW workflows; if any
Motion Context node throws **NaN** after updating (new settings reorder
widgets), pull it out and wire a fresh node for each one that errors.

**New in v0.9:**
- **48 fps** — Chain Upscale + Disk Decode can make 48 fps. A frame
  interpolation model (RIFE or FILM) draws a frame between every pair, using
  ComfyUI's own frame-interpolation nodes. Hard cuts are HELD, not blended.
  Interpolation runs in parallel with encoding on a different thread. +~1–2%
  render time.
- **Clips carry their own prompt + LoRAs** — Save Latent records each clip's
  conditioning + LoRAs (order + strengths) from the workflow. Upscale workflow
  no longer needs a text encoder, prompt list or LoRA loaders — the upscale
  model pulls the correct LoRAs straight from disk, correct order, correct
  strength. (Wired-LoRAs still allowed as before.)
- **1x scale** — keep size, skip upscaler; for a detail-refine pass, 48 fps,
  or both.
- **Single clips** — clips made on their own (not chained) can be upscaled one
  by one and joined end-to-end with hard cuts.
- **Save button** in the player — copies clip/movie to `output/video` with a
  numbered name (nothing overwritten); automate via new **"Save Copies"**
  setting (bottom of upscale node settings).
- **Trim `last_clip`** — on the low-res pass, turn it ON for the last clip of
  a chain to keep its final 17 frames with Geiru drop on.
- **Masked hold is now the DEFAULT** — if Motion Context's latent output
  isn't wired into the sampler, it now STOPS and tells you instead of quietly
  losing the join.
- **Protection from other packs** — Chain Upscale gained a plug-in point
  (`H3MC-HOOK`; node classmethod `h3mc_upscale_guard(...)`) for other packs to
  fight drift down a chain. **Roycho's Geiru Motion Context Adapter is the
  first to use it** — put it in the upscale workflow (wired or not), set to
  **MC and Upscale** or **Upscale Only**.

**Fixed in v0.9:** Chain Upscale panel not loading over https/proxy (RunPod,
tunnels) · old upscale playing after re-rolling a clip · Chain Upscale starting
an upscale on every queue · Sparse Hold using the wrong join in upscale.

**ONE RULE:** keep Geiru drop the SAME for every clip of a chain, last one
included. Last clip of chain → toggle `last_clip` ON on the H3 Motion Context
Trim node.

## 3. Geiru Context Suite (post `1yertas`, "Geiru Motion Context Adapter", 2h, u/roychodraws → repo `roycho87/geiru_context_suite`)

Post body (full): "Check out the post on Motion Context for more info.
[r/StableDiffusion/s/98wNDBaVUX] Notes in the readme. [github link] Enjoy."
(Its linked post = the v0.9 post above — chain complete, no further posts.)

**The core idea (README "The problem, and the fix"):** each chained H3 clip
starts from the tail of the last one, so a little detail and colour is lost
every clip and the loss STACKS. **Clip 1's first frame is the only frame from
before any drift → Geiru Keystone pulls every shot back toward it, so the loss
can't stack up.** Start from the "Geiru Toneido Default" workflow.

**Nodes (all under the `Geiru Context Suite` category):**
| Node | What it does |
|---|---|
| **Geiru Context** | Holds the previous shot's last frames (and audio) at the start of this shot. Has the `degradation_protection` switch. |
| **Geiru Keystone** | Puts clip 1's first frame (the keystone) into every shot. |
| **Geiru Keystone Attention** | Makes the keystone pull harder than the carried frames on the lighting blocks, holding clip 1's brightness. |
| **Geiru Context Noise** | Context noise on the held frames so H3 doesn't copy them too exactly. |
| **Geiru Motion Context Adapter** | Adds the degradation protection to H3 Motion Context chains and Chain Upscale, from one node (v0.9 hook; set MC and Upscale / Upscale Only). |
| **Geiru Hybrid Windows** | One long render (a minute or more) in overlapping windows, keystone in every window. |
| **Geiru Window Director** | Optional, after Hybrid Windows: build the render one window at a time. |
| **Geiru Late Lock** | (README table row — reference-locking node; details in repo README) |

**Identity:** formerly **Clown Context Suite** (renamed to avoid mix-ups with
ClownsharkBatwing's RES4LYF nodes). Old workflows still load.

**Ecosystem credits (who the method builds on):** seitanism (MultiRef — masked
held-latent carry; masked hold's origin) · NikoDemon80 (chain/Save/Load
Latent, sound trim, drift measurements, Window Director idea, v0.9 hooks) ·
ethanfel/Lumifel (context noise, H3-Prompt-IDE) · drozbay (native H3
latent-mask support + masked-extension method — MaskVidExperiments) · kijai
(ComfyUI MiniMax H3 support + H3 context windows PR #17425, memory fix PR
#17993) · JalenBrunson (HybridWindows) · ckinpdx (Carry Attention → Keystone
Attention) · TrentHunter82 (degrade node — clean frame 0 matters → Keystone
idea) · justinthevoid (Window Director "Replace selected").

**Experimental (separate repos):** `roycho87/Geiru-Protection-LoRa-Experimental`
· `roycho87/Geiru-Prophecy-Experimental`.

**Install (README):** ComfyUI-Manager, or
`cd ComfyUI/custom_nodes && git clone https://github.com/roycho87/geiru_context_suite`.
No extra Python packages needed.

## 4. H3 Motion Context — mechanics reference (README `NikoDemon80/ComfyUI-H3-Motion-Context`)

- **What:** chain MiniMax H3 clips so motion AND sound keep going across the
  cut. Clip B picks up clip A: same motion/speed/direction, audio CONTINUED
  (not a similar-sounding new take). Repeat as long as you like.
- **Why it exists (the two unsolved parts):** (1) Add Guide round-trips
  through PIXELS at every join (decode → resize → re-encode) = colour drift +
  softening down long chains. H3MC slices the previous clip's tail straight
  out of its LATENT — bit-for-bit the same numbers. (2) Add Guide restarts
  audio at a frame running forward; true continuation needs the carried window
  to END at the join and reach BACKWARDS into the sound already played.
- **Wiring:** `MiniMaxH3 ImageToVideo/ReferenceToVideo → H3 Motion Context
  (← previous clip's latent) → guider/sampler → decode IMAGE+AUDIO → H3 Motion
  Context Trim (wire trim_frames + geiru_drop across) → Create Video/save`.
- **Hold modes:** `masked` (DEFAULT; held frames written into the latent,
  locked with noise mask 0 — no redraw, no extra tokens; needs `context_latent`
  from Load Latent + Motion Context's `latent` output into the sampler) vs
  `pinned` (keyframes, model redraws them; the only hold for chaining from
  frames). Workflows saved on 0.8 stay pinned until changed; pre-0.8 load as
  masked and may need the latent wire added.
- **Geiru drop:** H3's last frames come out a little degraded and motion winds
  down (trained to finish a clip) — carried over, that stiffens motion after
  the join. Geiru drop drops the previous clip's LAST 17 FRAMES (one whole
  latent cycle — arithmetic stays exact) so they're made again. ONE switch
  propagates: Trim then also cuts this clip's last 17 frames (picture+sound);
  Save Latent records it so Chain Upscale matches it automatically. Turn it
  on/off in ONE place and the rest follows. (From Roycho's Geiru Context.)
- **`sound_release`** (masked hold + Geiru drop on): how gently carried sound
  hands over to new sound (stops pops on noisy sound like water/wind). Default
  12, 0 = switch at once.
- **`audio_context_length`:** grid-aligned (a frame = 5/3 of an audio step);
  longer than held frames (22, or 39 with Geiru drop on) gives the model the
  EARLIER part as reference — brings back other voices in multi-speaker clips.
  Try 120 (5 s) or more; longer costs a little time + VRAM.
- **Chain node group rule:** the Chain node only sees Load + Save if all three
  sit in the SAME canvas group (or one subgraph, or it finds exactly one of
  each workflow-wide). Otherwise every button does nothing.
- **Chain node buttons:** Run/Re-roll (queues at current indices) · Approve
  (advances both, queues next once) · Chain (Approve on a loop; `segments` =
  how many clips; 0 = until Stop) · Reset (Load 0/Save 1) · Clear latents
  (deletes numbered chain slots). Files = `clip_00002.safetensors` = clip 2.
  Do NOT use queue run-on-change to walk the chain (two widgets = two runs).
- **Save Latent records** (v0.9: clips carry themselves): `pin_frames`,
  `geiru_drop`, `prompt`, `conditioning` + the model's LoRAs (read from the
  workflow, order + strengths) + another pack's upscale protection note.
- **Recommended starting point (README):** `hold masked`, `geiru_drop` ON,
  `context_length 22`, `audio_context_length 18`, `context_latent` wired
  through the Save/Load Latent pair, Trim wired for picture+sound with
  `match_tail` on, Spectrum off. Chain Upscale: refine on, start noise 63 with
  4 steps, CRF 16–18 for a final movie.
- **Requirements:** ComfyUI **0.34.0+** (where H3 gained arbitrary keyframe
  anchors); v0.3.1 of the pack runs on that and everything older. If the
  separate ComfyUI-H3-Disk-Upscale pack is installed, remove it (replaced).
- **H3 Disk Decode:** standalone node — disk-decoded frames for viewing, can
  feed the same 48 fps path as Chain Upscale (frames on disk stay 24).
- **Prompting for chains:** with Geiru drop on, BUDGET THE TAIL — Trim also
  cuts each clip's last 17 frames, so prompt time budget must account for it.

## 5. One-click vlogger workflow (the end goal)

Author's end state: a one-click vlogger pipeline under the same umbrella —
continuity without degradation.

**Pipeline shape (all pieces exist or are pending author call):**
1. **Character consistency** → H3 jaisal v3 sheet (Gemma4-26B wired, 2MP test
   pending — author: "we will test that in a few hours"; the 4 template
   images: author has NONE — his call: own images or re-bypass the 4 nodes).
2. **Motion + audio continuity** → H3 Motion Context chain (v0.9 after update:
   clips carry own prompt/LoRAs, masked hold default, Geiru drop rule).
3. **Drift protection** → Geiru Context Suite (Keystone method; Adapter on the
   v0.9 protection hook for the upscale).
4. **Resolution** → H3 Chain Upscale (refine, no re-opening of joins; 1x pass
   available).
5. **Smoothness** → 48 fps (RIFE/FILM, hard cuts held, +1–2%).
6. **Output** → Save button / "Save Copies" → `output/video`, numbered.

**Pending decisions (author's — D367):**
- [ ] H3MC **v0.8.0 → v0.9 update** (git pull in the LIVE tree
  `E:\comfyUi_latest\...\custom_nodes\ComfyUI-H3-Motion-Context`) — do at the
  next ComfyUI restart (the same restart already needed for the 26B
  `clip_name`). Mechanical = agent executes on author's word.
- [ ] **Geiru Context Suite install** (git clone, no extra Python packages) —
  needed for the Keystone method + the v0.9 upscale-protection hook.
- [ ] After update: existing Motion Context workflows may need fresh nodes
  (widget reorder → NaN) — rewire only the ones that error.

**Standing rules from the posts:** ONE RULE (Geiru drop same for the whole
chain; last clip → Trim `last_clip` ON) · masked hold default · keep the
Chain/Load/Save trio in one group · use the NEW v0.9 workflows.
