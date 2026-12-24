# Scene 1 tagged narration (OmniVoice / VoiceStudio MCP)

Source: `D:\models\gemma_writing\channels\ch2_pradhaana\drafts\001_thiriyuna_vandi.md`
lines 12, 15, 18, 20, 22 — **ML text untouched** (D367). Only working OmniVoice
tags added around it (strategy: `session_tmp\audio_test_2026-12-09\voice_script_rain_house.md`).
Tags render, never read aloud. `[breath]`, `[emotion:...]`, `[voice:...]` NOT used.

Rules for every call: `language="ml"`, `speed=1.0`, `steps=32` (quality),
chunk <= 15 s speech, 2-3 takes per line, author listen-approves each wav.
Voice: bound `dsh-agent` client voice (Settings -> MCP) or explicit `profile_id`.
Reference direction: `midhun_ml_2.wav` (126 s) performance.

## S01_L01 (17 words, ~9.6 s)
```
[slow] ഇതാണ് ശൂന്യൻ. [pause 500ms] നമ്മൾ എല്ലാവരും കാണാതെ പോകുന്ന ഒരാൾ. [pause 600ms] ഒരു ബസ്സിലെ വിൻഡോ സീറ്റിൽ, [pause 400ms] പുറത്തെ കാഴ്ചകളിലേക്ക് നോക്കി ഇരിക്കുന്ന ഒരു നിഴൽ. [/slow]
```
`instruct`: "narrator, slow, measured"

## S01_L02 (18 words, ~10.5 s)
```
ശൂന്യന്റെ ജീവിതം ഒരു വട്ടം ചുറ്റുന്ന ചക്രത്തെപ്പോലെയായിരുന്നു. [pause 600ms] ഒരേ സമയം എഴുന്നേൽക്കുന്നു, [pause 400ms] ഒരേ വഴിയിലൂടെ ഓഫീസിലേക്ക് പോകുന്നു, [pause 400ms] വൈകുന്നേരം ഇതേ ബസ്സിൽ വീട്ടിലേക്ക് വരുന്നു.
```
`instruct`: "narrator, calm, steady"

## S01_L03 (28 words, ~17.8 s — split into 2 chunks)
Chunk A:
```
[slow] പലപ്പോഴും ശൂന്യന്റെ മുഖത്ത് ഒരു സങ്കടം കാണാമായിരുന്നു. [pause 600ms] വീട്ടുവാടക, ബോസ്സിന്റെ ദേഷ്യം, ഒറ്റപ്പെടൽ... [/slow]
```
Chunk B:
```
സാധാരണ മനുഷ്യർ ജീവിതത്തിൽ നേരിടുന്ന അതേ പ്രശ്നങ്ങൾ. [pause 800ms] പക്ഷേ, ഒരു വൈകുന്നേരം ആ ബസ്സിലിരിക്കുമ്പോൾ ശൂന്യൻ ഒരു കാര്യം തിരിച്ചറിഞ്ഞു. [pause 600ms] [emphasis] പ്രധാന പ്രശ്നം ഇതൊന്നുമല്ല. [/emphasis]
```
`instruct`: "narrator, quiet, reflective"

## S01_L04 (20 words, ~14.0 s)
```
പണമില്ലാത്തതോ, സ്നേഹമില്ലാത്തതോ ഒക്കെ ജീവിതം ഉള്ളതുകൊണ്ട് ഉണ്ടാകുന്ന പ്രശ്നങ്ങളാണ്. [pause 700ms] ജീവിതം ഇല്ലെങ്കിൽ പിന്നെ ഈ പ്രശ്നങ്ങളൊന്നുമില്ലല്ലോ. [pause 700ms] അതുകൊണ്ട് ഇവിടെ പ്രധാന പ്രശ്നം... [pause 500ms] [emphasis] എന്തിനാണ് ഞാൻ ജീവിക്കുന്നത് എന്നതാണ്. [/emphasis]
```
`instruct`: "narrator, thoughtful, slowing down"

## S01_L05 (7 words, ~5.4 s)
```
[pause 800ms] [slow] ശനിയാഴ്ച. [pause 600ms] ശൂന്യൻ തീരുമാനിച്ചു. [pause 600ms] ഈ ലൂപ്പിൽ നിന്ന് ഇറങ്ങണം. [/slow]
```
`instruct`: "narrator, decisive, quiet"

## First test (before the batch)
Generate S01_L01 once via MCP, author listens and confirms: (1) tags rendered
(pauses/slow, not read as English words), (2) Malayalam sounds like Malayalam,
(3) voice is the bound one. If tags fail via MCP, fall back to the UI paste
(helper doc paste tests) and keep MCP for untagged takes.
