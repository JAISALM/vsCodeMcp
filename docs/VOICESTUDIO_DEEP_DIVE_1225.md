# VoiceStudio deep dive — 2026-12-25 (source-verified, live-tested)

Scope: the author's 19:00 questions. All claims below are file:line from the
source checkout `C:\Users\user\AppData\Local\com.debpalash.omnivoice-studio\project\`
or live API measurements on 127.0.0.1:3900. No subagents used (fork crash).

## 1. STORIES — WORKS. Whole script in, one render out.

- `POST /audiobook` (JSON) — `api/routers/audiobook.py:1164`. Fields:
  `text`, `default_voice` (profile id), `language`, `format` (m4b|mp3 only),
  `bitrate`, `loudness`, `voice_map` ({[voice:NAME] → profile id}), plus
  ExpressiveMixin: `num_step`, `guidance_scale`, `seed`, `emo_*` (IndexTTS2
  only), `vary_repeats`. Returns SSE; `done` event carries `output` filename,
  served at `/audio/<name>`.
- Script grammar (`services/longform_parser.py`): `# chapter` → `[voice:NAME]`
  → `[pause Nms]` → SSML-lite `[slow]/[fast]/[emphasis]/[spell]` → `[spell]`.
  Spans carry `voice_id, text, pause_ms_after, speed` — **no per-span
  `instruct`**: the profile's stored instruct applies to all its spans
  (`audiobook.py:236 _resolve_voice`). One profile per delivery type is the
  pattern (the 3 author clones fit exactly).
- `POST /audiobook/plan` = parse preview, no GPU. `POST /longform/render` =
  pre-built chapter/span plan (Stories Editor's compiled cast+lines).
  `POST /stories/encode` = transcoder only (WAV → MP3/M4B/OGG).
- **TESTED 12-25:** Scene 1 script, 3 author clones (warm/sad/rhetorical),
  language ml, num_step 32, mp3 320k → `benchmark_1224\scene01\audio\stories_S01.mp3`
  (1,352,763 B). Plan: 23 spans. Render: 67.56 s, 19 segments, 21.8 s wall.
  Measured: pace 1.33 w/s, floor p10 −80.5 dBFS (digital-silence gaps — the
  stitch inserts true silence), 15 gaps ≥0.3 s @−50 dB. Bed-mixed
  (`mix_S01_stories.wav`): I=−16.1 LUFS, TP=−2.1, LRA=5.8 — **all G5 PASS**
  (continuity min −29.3, floor p10 −28.0). Caveats: [slow] = absolute 0.85
  (slow render); output is compressed mp3/m4b (no WAV); LRA wider than the
  author's take (3.6) because of the silence gaps.
- Script used: `benchmark_1224\scene01\stories_scene1.py`.

## 2. WHY DESIGN VOICES SWITCH PEOPLE — root cause found.

Design profiles created from archetypes store `ref_audio_path: null`,
`audio_url: null` (identity sample never rendered). In `generation.py:148-174`
a profile is treated as design when `instruct and not is_locked and not
ref_audio_path` → `out["ref_audio_path"] = None`. Same in
`audiobook.py:259-262`. Generation then runs **instruct-only**: the model
samples a fresh voice from the text description on every call — no anchor,
so Malayalam text + an English-accent description gives a different person
per take. Clones pass a real `ref_audio` → stable. Stored `seed: 42` on
design profiles explains the byte-identical duplicates we measured (same
description + seed = same take). **Fix: lock a design profile (renders an
identity sample) or use clones.** Design voices are not a CH2 voice source.

## 3. VOICE DIRECTOR — a vocabulary helper, not an emotion engine.

`POST /tools/direction` (`api/routers/tools.py:111-122`) → `services/director.py`.
Natural language ("urgent and surprised") → taxonomy tokens:
energy (calm/relaxed/steady/energetic/urgent/frantic) · emotion
(happy/sad/angry/surprised/fearful/neutral/warm/cold/hopeful/resigned) ·
pace (slow/measured/conversational/quick/rushed) · intimacy
(whispered/intimate/conversational/projected/announcing) · formality
(casual/neutral/formal/clinical). Output = `instruct_prompt` (flattened
instruct string) + `rate_bias` (0.92–1.1) + `translate_hint`. LLM parse if an
LLM is configured, else a keyword heuristic (LLM is **off** today, so the
heuristic runs). Built for the dub pipeline. Use it to write instruct
strings in words the model understands; it does not generate anything.

## 4. TOOLS INVENTORY (backend)

| Tool | Endpoint | What | CH2 / movie use |
|---|---|---|---|
| Probe | POST /tools/probe | ffprobe metadata | utility |
| Incremental | POST /tools/incremental | which segments need regen | dub pipeline |
| Direction | POST /tools/direction | NL → instruct tokens (§3) | instruct wording |
| Rate-fit | POST /tools/rate-fit | fit speech rate to a slot | dub timing |
| Effects | GET /tools/effects | audio DSP presets (Broadcast, Cinematic…) | post-processing presets |
| Plugins | GET /tools/plugins | registered engine plugins | info |
| Video-context | POST /tools/video-context/{job} | per-segment mood/brightness → instruct hints | dub only |
| Convert | POST /convert | transcribe source clip (ASR) → re-speak in target profile | **movie: author records dialogue, convert to character voice** |
| Media tools | /media-tools/* | ffmpeg/ffprobe/yt-dlp management | maintenance |
| Batch | /batch/* | batch generation | possible |
| Dub | /dub_* | full dub pipeline (translate + generate + export) | future dubs |
| Pronunciation / glossary / sonitranslate | routers | respelling lexicon, term glossary, translation | Malayalam respelling |
| Stories / Audiobook | /audiobook, /longform/render | §1 | **CH2 narration** |

`/convert` is transcribe + re-speak (zero-shot), NOT pitch-preserving RVC.

## 5. COSYVOICE 3 — never tried. No reason to download for Malayalam.

History: 12-06 test-stack order was IndicF5 → CosyVoice3 → Seed-VC → RVC.
`EXPERIMENTS.md:153`: "CosyVoice3 (demoted: no ML)". It was deprioritized
because its 9 languages exclude Malayalam — **never run, never judged bad**.
Live: `cosyvoice` available=False, est 15,032,385,536 B; `cosyvoice-gguf`
also uninstalled. A CosyVoice node exists in the installed TTS-Audio-Suite
pack but its weights were never pulled. For Malayalam: pointless. For
English movie dialogue: untested option; OmniVoice already clones English.

## 6. THE 10.5 GB DOWNLOAD — not running.

Install-status polls (12-25 19:4x): voxcpm2 / qwen3-tts / cosyvoice /
moss-tts-nano all `installed=False, job_state=` (empty). No file >50 MB
modified in the last 8 h under AppData. The click did not start an install.
Both 10 GiB candidates (VoxCPM2 30 langs, Qwen3-TTS 10 langs) have **no
Malayalam** — neither helps CH2. `AppData\Roaming\OmniVoice\engines\moss-soundeffect`
(15.5 GB) is a leftover from an older app version: no `moss-soundeffect`
entry in the 0.6.3 engine registry and no matching source engine — **not a
live SFX engine**.

## 7. MOVIE — practical multi-character path (different ages/tones)

1. **One CLONE profile per character.** Author records one 10–15 s emotional
   reference per character (in character, phone 10–15 cm, floor < −60 dBFS).
   Clone → lock (`is_locked`, renders identity sample) → same ref every
   scene. This is the only mechanism proven to hold a voice.
2. **Malayalam dialogue:** record lines himself → `POST /convert` into the
   character profile (transcribe + re-speak), or clone-direct narration
   through Stories with `[voice:]` + `voice_map` (proven §1).
3. **English dialogue:** same clone method (OmniVoice clones English fine);
   in H3, pin the same `ref_audio_0` clip per character per shot (verified
   technique, still untested — one author run gate).
4. **Design voices only as placeholders** — they drift (§2). Never final.

## 8. SFX / LAYERS — keep separate, reusable

Layers on the editor timeline: `video` · `voice.wav` · `bed.wav` · `sfx/*.wav`.
Never bake SFX into the voice file. Sources (no live VoiceStudio SFX engine
in 0.6.3): ffmpeg synthesis (proven for the bus bed in `mix_bed.py`) ·
author's phone recordings (birds/nature/vehicles/murmur — halal, no
instruments) · TTS-Audio-Suite `moss_soundeffect_v2` node in ComfyUI
(installed pack, untested). Bed: `mix_bed.py` recipe, −34 dBFS, tonal
guard ≤8 dB (Claude `06_BED_PLAN_S01.md`).

## Open from this session

- Author ear verdict on `mix_S01_stories.wav` (vs `mix_S01_author.wav`).
- Author's VoiceStudio-cleaned recording: file not identified yet — measure
  floor/echo vs raw take when located (VoiceStudio outputs → `/audio/`).
- VoxCPM2/Qwen3-TTS: hold — no Malayalam. Revisit only for English dialogue.
