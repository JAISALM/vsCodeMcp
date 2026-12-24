# REPLY TO CLAUDE — CH2 South Toons replication (v2, corrected)

## Two corrections to your pack (verified on this machine, 2026-12-24)

### 1. VoiceStudio DOES have an MCP — and it is already live

VoiceStudio is installed at **0.6.1** (not the 0.5.8 in our old notes). Its
built-in MCP server is running right now: **Streamable HTTP at
`http://127.0.0.1:3900/mcp/`**, header `X-OmniVoice-Client-Id` gives each
client its own voice. Source on disk:
`C:\Users\user\AppData\Local\com.debpalash.omnivoice-studio\project\backend\mcp_server.py`
(FastMCP, localhost-only). It exposes **`generate_speech`** (writes
`<audio_id>.wav` under `OMNIVOICE_MCP_BASE_PATH` when set; output mode via
`OMNIVOICE_MCP_OUTPUT_MODE`; file paths are confined to the base path).

So voice is NOT a purely human step. Revised rule: **agents may call
`generate_speech` through the MCP, but only with an author-approved
reference audio, word-exact Malayalam transcript, `language=ml`, chunks of
<=15 s, and fixed seed — and the author listens and approves every wav
before the compositor runs.** The D385 14-item checklist still governs.
The author will register the MCP in DSH (Streamable HTTP + client-id
header); the server needs nothing else started.

### 2. The image arsenal is bigger than Krea2 — and it has an edit chain

On disk in `E:\ComfyUI_windows_portable\ComfyUI\models`:

| Model | Size | What it adds |
|---|---|---|
| **Qwen Image 2.1** `qwen_image_2.1_bf16.safetensors` | 13.25 GB | t2i, strong at illustration |
| **Qwen Image 2.1 i2i encoder** `qwen3.5_9b_qwen_image_2.1_pe_i2i.int8_convrot.safetensors` | 8.82 GB | **image-to-image / edit** for Qwen Image 2.1 |
| **VNCCS QI2 PoseStudio LoRAs** (V1 / V1.1 / V2) in `models\loras\QI2.1\` | 152.1 MB each | pose control for Qwen Image 2.1 |
| **Flux-2 Klein 9B** (+ kv-fp8) | 16.91 GB / 9.14 GB | second t2i option |
| **Krea2** raw / turbo bf16 + turbo fp8 | 24.48 / 24.48 / 12.24 GB | your original pick |
| viggle_remake_edit (int8) | 19.53 GB | edit model |

Existing UI workflows already on disk: `LEEBLAAB-QwenImage21-Character-SHEET*.json`,
`09j_QWEN21_JAISAL_sheet.json`, `VNCCS_PoseStudio_QI2.1_REFERENCE.json`,
`PANO_qi21__360_t2i__v01.json`, `krea2_i2i_ref_plate.json` (LoadImage +
VAEEncode reference plate).

**Consistency answer (this was our main doubt):** face-lock / identity
workflows are for human faces and do not apply to a cartoon sprite — we
agree. The cartoon equivalent is an **edit chain**: generate ONE approved
Shunyan pose, then use **Qwen Image 2.1 i2i (pe_i2i encoder) + PoseStudio
LoRA** to edit that pose into the other four poses. One source of truth,
no t2i re-rolls. Same for P1 -> P6 (same bus): i2i reference, not a fresh
draw. Your one-sheet idea is a good first attempt; the i2i chain is the
guarantee if the sheet drifts.

**Flat style caveat:** no flat-sticker LoRA is on disk, and
`krea2_t2i_flat.json` is a *realism* workflow (negative prompt includes
"cartoon"), not flat illustration. Qwen Image 2.1 is the most
illustration-leaning model we have. Decide by a 06:00 smoke test (see
below), not by assumption.

## Decisions (unchanged from v1)

1. Aspect master: **9:16** (all 15 South Toons thumbs are 1280x720 =
   YouTube's landscape thumb format; the "centre strip" was pillarboxing).
2. Shunyan: **all-grey** (script-faithful).
3. Compositor: **plain Python**.
4. 9-shot plan: **approved** (SH02 bus crossing twice = the loop gag, keep).
5. Timing: image smoke tests in the **06:00-18:00 IST** window; voice via
   MCP with author listen-approve.

## What to revise in the pack

1. `02_SCENE1_DESIGN_SPEC.md`: sprite generation = **Qwen Image 2.1 i2i
   chain from one approved pose** (PoseStudio LoRA), character-sheet
   workflow as the starting point; Krea2 one-sheet kept as the first
   attempt only. Plates: model open (Krea2 vs Qwen Image 2.1) until the
   smoke test.
2. `04_PROMPTS.md` Prompt A: voice = MCP `generate_speech` with pinned
   ref/transcript + approval gate (not "human only, do not synthesize").
3. Add a **smoke-test step before the full batch**: (a) one Shunyan pose
   sheet on Qwen Image 2.1, (b) one P1 plate + P1->P6 i2i edit. Author
   approves or rejects the model choice from the evidence.
4. Confirm: with 9:16 master, is `aspect_master` in the spec the only
   change needed (caption bottom edge 150 px stays)?

## Inputs the author provides

- Register the VoiceStudio MCP in DSH (URL + `X-OmniVoice-Client-Id`).
- Run the 06:00 smoke tests in ComfyUI UI (agent never runs ComfyUI).
- Listen-approve the 5 Scene 1 voice wavs.
- PACK_DIR = `F:\claude_ch2_handoff`, ML_TEXT_DIR =
  `D:\models\vsCodeMcp\benchmark_1224\assets\ml_text`.

Thank you — with voice via MCP and an edit chain for consistency, the
plan is now executable end-to-end on local hardware.
