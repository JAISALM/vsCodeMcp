# VoiceStudio MCP — setup (done by agent 2026-12-24, 2 author actions left)

## What is already done
- VoiceStudio **0.6.1** installed; MCP server live on `127.0.0.1:3900` (verified).
- DSH registration added to `C:\Users\user\.dsh\profiles\web\cordis.patch.yml`
  (backup: `cordis.patch.yml.bak-2026-12-24-voicestudio`):
  `mcp-voicestudio`, `transport: streamable-http`, `url: http://127.0.0.1:3900/mcp/`,
  header `X-OmniVoice-Client-Id: dsh-agent`, timeout 300 s.
- User env vars set: `OMNIVOICE_MCP_OUTPUT_MODE=files`,
  `OMNIVOICE_MCP_BASE_PATH=D:\models\vsCodeMcp\benchmark_1224\scene01\audio`
  (wavs land on disk; nothing large enters agent context).
- Audio dir created: `benchmark_1224\scene01\audio\`.
- Scene 1 tagged narration written: `benchmark_1224\scene01\voice\S01_TAGGED_NARRATION.md`
  (ML text untouched; only working OmniVoice tags).

## Author actions (2)
1. **Restart VoiceStudio once** — the running process predates the env vars.
   After restart, port 3900 must listen again.
2. **Bind the voice:** VoiceStudio Settings -> MCP -> give client `dsh-agent`
   its own voice (the narrator profile, e.g. the `midhun_ml_2.wav` clone).
   Then restart the DSH web server once so the new MCP instance loads
   (tools appear as `mcp__voicestudio__generate_speech`, `list_voices`, ...).

## First test (agent + author ear)
1. Agent: `generate_speech` on S01_L01 (`language="ml"`, `speed=1.0`, `steps=32`,
   `instruct="narrator, slow, measured"`, tagged text from S01_TAGGED_NARRATION.md).
2. Author listens: (a) pauses/slow rendered, not read as English words;
   (b) Malayalam sounds like Malayalam; (c) voice is the bound one.
3. If tags fail via MCP: fall back to UI paste (helper doc paste tests) for
   tagged takes; keep MCP for untagged takes. Do not batch all 5 lines until
   the first test passes.

## Gates (unchanged)
- D385 14-item checklist: same-language ML reference, 3-10 s single-sentence
  reference in target style, word-exact transcript (never Whisper-auto),
  `language=ml` explicit, numbers/symbols spelled as ML words, <=15 s chunks,
  `speed=1.0`, 2-3 takes per line, listen-back verify, post-clean.
- No seed via MCP (not exposed) — keep the winner by file name + history entry.
- Author's ear is the final gate (D386). No music (D041) — voice only.
