# EXO2Ego SETUP LOG — every error + difficulty, chronologically

**Purpose (author order, 2026-12-19 07:4x):** "i want u to keep on my file for the errors and
difficulties we came across setting this up" — this file is the running record. **MAINTENANCE
RULE: every new error in this lane gets an entry HERE in the same turn it is root-caused** —
number · time (IST) · symptom (verbatim) · root cause (with evidence) · fix · verification.
No "probably", no "stale/leftover" (D291).

**Pattern (what all of these actually are):** (A) environment-version gaps between the
author's 4090 handoff tree and our `E:\comfyUi_latest` embedded python (pyav 17 vs older,
decord/smplx/pycocotools absent, torch DLL load order) — items 9–11, 15; (B) glue-code bugs in
our orchestrator/format handling — items 1–8, 13–14; (C) test-harness assumptions — item 12.
Zero blueprint misunderstandings: his pipeline was correct in every case; the gaps were on the
environment/our-glue side, now closed and verified.

| # | Time (IST) | Symptom (verbatim/short) | Root cause (evidence) | Fix | Verification |
|---|-----------|--------------------------|-----------------------|-----|--------------|
| 1 | 12-18 22:3x | 2x-accelerated clip came out **25/1 fps** (artifact) | `setpts=N/(24*TB)` on a 25 fps stream: the 1/25 timebase CANNOT represent 1/24 s steps → pts truncated to 1 unit | `fps=24,settb=1/24,select=not(mod(n,2)),setpts=PTS/2` — pick the timebase BEFORE retiming | ffprobe: 120 f @24/1, frame0 = 0.000000, all pts exact 1/24 grid (measured) |
| 2 | 12-18 22:3x | `-r 24` after select → **240 f** (every frame doubled) | output-rate resampling duplicates frames instead of retiming | drop `-r`; retime via `setpts=PTS/2` | 120 f exact (measured) |
| 3 | 12-18 22:3x | `N`-counter variant → **frame0 = 0.041667** (+1/24 offset) | counter-based pts starts at N=1 | `setpts=PTS/2` (frame 0 → 0.000000) | measured frame0 = 0.000000 |
| 4 | 12-18 22:4x | T3 broadcast error on mask band | band slice broadcast against full mask | `content = person[PADTOP:HPAD-PADTOP, :]` | 6/6 suite pass |
| 5 | 12-18 22:4x | mask reader dropped a **dark red jersey** (gray ≈ 66) | threshold `bgr > 127` too strict for real footage | `gray > 32` + **largest connected component** + content-band extraction (his prepare's own CC logic) | synthetic 1920×1080 cutout: 1 CC, 161,500 px; real tracked masks c01/c02 through |
| 6 | 12-18 21:5x | mask convention confusion (white vs alpha) | pack `nodes.py` = `torch.where(mask > 0.5)` = person; LoadImage MASK = 1−alpha → person = transparent (alpha 0) | convert author's white-person → alpha-0 inside rows 24..744 = his prepare output exactly | closed from pack source + his prepare code (both read) |
| 7 | 12-18 21:5x | UI dropped wires on machine-built graphs | `version` as STRING "0.4" hits the legacy link path (`X.create()` on array links) → `id: undefined` ×all links | machine-built files: numeric `0.4` + `last_node_id`/`last_link_id` = max ids | 15/15 links after fix (measured in real frontend) |
| 8 | 12-18 21:5x | validator regressions: ExoSaveAVLatent / Prepare 11-value / KJv2 8-value `widgets_values` | hidden `control_after_generate`-style widgets + passthrough outputs not in `/object_info` | shape copied from his working graphs: ExoSaveAVLatent (LATENT, STRING) · Prepare 11-value · KJv2 8-value | validate 0/0 ×2 against live :8188 |
| 9 | 12-19 07:0x | `ModuleNotFoundError: No module named 'decord'` (SAM3 import chain: `sam3_image_dataset → decord`) | decord absent in embedded python (present on his tree) | `pip install decord` → 0.6.0 (import verified) | tracking run proceeds past the import chain |
| 10 | 12-19 07:1x | `OSError WinError 1114 … c10.dll … DLL initialization routine failed` — **deterministic**: same code fails as `python script.py` (3/3), passes as `python -c` (3/3) | DLL load-ORDER conflict: decord + the pack's 7 bootstrap dirs imported before torch → torch's `c10.dll` DllMain fails (measured matrix: torch-alone OK · decord+torch OK · SRC+decord+common+torch FAIL · torch-FIRST OK 3/3) | **import torch FIRST** in standalone scripts using this pack (applied in `exo_mbappe_track.py`) | 3/3 pass (measured); full tracking run then succeeded |
| 11 | 12-19 07:1x–07:2x | `No module named 'pycocotools'` (SAM3 train-data chain) then `No module named 'smplx'` (MHR conversion chain) | both packages present on his tree, absent here. Note: first `pip install smplx` silently no-op'd — "Requirement already satisfied" was only its DEPS | `pip install pycocotools` · `pip install smplx` → 0.1.28 (verified `import smplx`) | tracking run completed end-to-end |
| 12 | 12-19 07:3x | T3 assertion `a[100:600, 500:780].max() == 0` failed with real tracked masks | test hardcoded the SYNTHETIC fixture's rectangle position; real masks put the person elsewhere (c01 = left edge f0, c02 = center f51) | position-independent checks: person px > 100 in band · not whole frame · pad rows opaque | 6/6 suite re-pass with real masks |
| 13 | 12-19 07:31 | author run 1: all pre-stages green (VRAM 30.2 GB · masks 3,481/19,898 px · cuts) → `KeyError: 'parts'` at chunk 1 | stale `status.json` (state=failed, **no parts key** — earlier partial attempt) adopted verbatim by resume code (`state = old`) → required key dropped | **merge** known keys onto fresh defaults + re-validate parts entries (dict + video + latent) + warn on total mismatch (commit 533050a) | tested against the EXACT stale file → clean fresh start; schema-correct stale file with 1 part → resumed; 6/6 suite pass |
| 14 | 12-19 07:42 | author run 2: chunk 1 queued (`b8df3b83…`) → node 32 `Exo2EgoPrepare`: `'av.video.frame.VideoFrame' object has no attribute 'chroma_location'` (engine `video.py` L102 `frame.chroma_location = 0`) | **pyav 17.1.0** (ours) — `VideoFrame` is a C struct with no settable `chroma_location` (probed: attrs = color_primaries/color_range/color_trc/colorspace only; assignment raises the exact error). His 4090 tree ran an older pyav where it worked | version-tolerant `try/except AttributeError` around the assignment in engine `video.py` (subpixel chroma phase only — swscale default alignment used for the rgb24→yuv420p reformat) | engine round-trip test: 8 f written via the exact `video_writer` path + read back (8, 768, 1280, 3) — PASS |
| 15 | 12-19 07:4x | (process) repeated author-facing failures after "6/6 tests passed" | local tests covered the CPU logic but NOT the engine's GPU-runtime code paths (video.py, sam3 imports) — those only execute inside the live ComfyUI process | every engine touchpoint now exercised for real: SAM3 tracking full run (44.5 s) · engine video round-trip · mask round-trip · resume-logic test against the real stale file | all green; remaining unknowns = only the diffusion sampling itself |

**How to use this file:** when a new error appears, add the next row BEFORE asking "why" —
symptom first, then root-cause with evidence, then fix + verification. The reply to the author
for that turn must cite the row number.

**Status of the lane (12-19 07:4x):** all 15 items CLOSED + VERIFIED. Author re-runs
`exo2ego_run_full.bat` → chunk 1 sampling is now the first untested step (the 4090-proven core).
