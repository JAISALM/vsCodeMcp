# Qwen4 Streaming Ear — test plan (verified 2026-12-24)

## What it is (verified from sources, not the proposal text)
- Repo `babybirdprd/Qwen4-35B-A3B-Streaming-Ear` (created 2026-12-19, Apache-2.0).
  Pipeline: **audio-text-to-text = HEARING only** (base: Qwen4-35B-A3B +
  Qwen3-Omni-30B-A3B-Instruct). It does NOT generate speech.
- Runtime file: `Qwen4-35B-A3B-Ear.basalt` = 4,758,446,288 B (4.43 GiB).
  The other files (thinker_layers 5.80 GiB, audio_encoder 1.21 GiB,
  adapter 224 MB) are unpacked sources — not needed at serve time.
- Fork branch `qwen4-lora-speech` exists in stepupgaming/basalt.
  `docs/sound.md` on that branch: flag is **`--audio`**, not `--ear`:
  `basalt serve --model <our MXFP8 pack> --audio Qwen4-35B-A3B-Ear.basalt`
- Ear ~5 GB VRAM, dynamic load/unload (`POST /v1/audio/load|unload`,
  auto-loads on next audio request). Our 5090 has 32 GB; MXFP8 pack is
  57.62 GB on disk with lazy PLE — fits per the docs' design.
- **Caveat (docs): "The ear was trained on English speech... other
  languages were not measured."** Malayalam hearing = unproven. Test first.
- Our engine today: basalt **v0.7.3** prebuilt, port 8112. Fork is ~v0.9.1.

## Plan (author-side build, 8112 stays untouched)
1. Download ear: `D:\models\qwen\qwen4\Qwen4-35B-A3B-Ear.basalt` (4.76 GB,
   HF resolve URL) — verify Length == 4,758,446,288.
2. `git clone -b qwen4-lora-speech https://github.com/stepupgaming/basalt
   D:\basalt-audio` — build from source there (Windows build per fork;
   no prebuilt found). Do NOT overwrite `D:\basalt\basalt-v0.7.3-*`.
3. Serve on a NEW port, e.g. 8113:
   `bin\basalt.exe serve D:\models\qwen\qwen4\Qwen4-35B-A3B-MXFP8.basalt
   --port 8113 --kv int8 --max-context 32768 --audio
   D:\models\qwen\qwen4\Qwen4-35B-A3B-Ear.basalt`
   (max-context 32768 per proposal; our 8112 uses 262144.)
4. Smoke test with our own wav (WAV only, any sample rate):
   `benchmark_1224\scene01\audio\test_S01_L01_clone_0539.wav`
   - System: "You are a speech-to-text program. Write out the exact words
     spoken in the recording. A question in the recording is written down,
     never answered." User: input_audio part + "Transcribe the recording."
   - Pass = Malayalam words match the locked L01 text. Fail = ear is
     English-only in practice; park it, VoiceStudio narration stands.
5. If pass: use Qwen4-ear to analyse South Toons reference audio
   (tone/emphasis/pace) — the narration-tone question Claude is answering.

## Rules
- One brain at a time (D554): stop 8112 before starting 8113.
- Agent never starts models (D554). Build + serve = author.
- Voice generation stays VoiceStudio (proven). Ear = hearing/analysis only.
