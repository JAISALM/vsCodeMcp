# VoiceStudio — Emotion Tags Prompt: Scene 1 (Shunyan)

Use with a DESIGN voice (not your clone) — e.g. middle-aged, low pitch,
Indian accent narrator, or any warm male narrator design voice.
Settings for every chunk: language `ml` (explicit, never Auto) · steps `32` ·
speed per chunk below · paste ONE chunk at a time, then join in order.

## Tag cheat-sheet (source-verified)

| Tag | Effect |
|---|---|
| `[pause 300ms]` | Silence of N ms. Bare `[pause]` = 350 ms. Max 10 s. Splits the text into separately generated spans — keep spans >= 1 sentence, ONE pause per chunk max (two pauses caused hard "cuts"). |
| `[slow]...[/slow]` | x0.85 speed (relative to base speed). Put on the emotional beat. |
| `[fast]...[/fast]` | x1.15 speed. Routine / loop lines only. |
| `[emphasis]...[/emphasis]` | x0.92 + emphasis flag. One word/phrase per chunk max. |
| `[spell]...[/spell]` | Spells letter-by-letter (e.g. "USA" -> "U S A"). |
| `[sigh]` | Renders an AUDIBLE sigh. Optional, only where a sigh fits. |
| `[laughter]` | Renders audible laughter. |
| `[[respelling]]` | Pronunciation override for a word. |

Rules: tags nest (innermost wins); unclosed tag runs to end of line;
case-insensitive. NEVER use: `[breath]`, `[emotion:...]`, `[voice:...]`
(they do not work). `[question-ah]` etc. render as audible "ah" sounds —
for Malayalam questions use `[emphasis]` + `[slow]`, not question tags.

## The 8 chunks (paste one at a time)

### 1. Intro — speed 0.72 — instruct: `calm curious storyteller, warm, intimate, steady pace`
```
ഇതാണ് ശൂന്യൻ. നമ്മൾ എല്ലാവരും [emphasis]കാണാതെ[/emphasis] പോകുന്ന ഒരാൾ. [pause 300ms] ഒരു ബസ്സിലെ വിൻഡോ സീറ്റിൽ, പുറത്തെ കാഴ്ചകളിലേക്ക് നോക്കി ഇരിക്കുന്ന ഒരു നിഴൽ.
```

### 2. The loop — speed 0.72 — instruct: `even and rhythmic, like a repeating routine, no emotion`
```
ശൂന്യന്റെ ജീവിതം ഒരു വട്ടം ചുറ്റുന്ന ചക്രത്തെപ്പോലെയായിരുന്നു. [pause 300ms] ഒരേ സമയം എഴുന്നേൽക്കുന്നു, ഒരേ വഴിയിലൂടെ ഓഫീസിലേക്ക് പോകുന്നു, വൈകുന്നേരം ഇതേ ബസ്സിൽ വീട്ടിലേക്ക് വരുന്നു.
```

### 3a. Sadness — speed 0.70 — instruct: `soft, lowered energy, quietly sad, slower on the list`
```
പലപ്പോഴും ശൂന്യന്റെ മുഖത്ത് ഒരു സങ്കടം കാണാമായിരുന്നു. [slow]വീട്ടുവാടക, ബോസ്സിന്റെ ദേഷ്യം, ഒറ്റപ്പെടൽ...[/slow] [pause 350ms] സാധാരണ മനുഷ്യർ ജീവിതത്തിൽ നേരിടുന്ന അതേ പ്രശ്നങ്ങൾ.
```

### 3b. Realisation — speed 0.72 — instruct: `thoughtful, building toward a realisation`
```
പക്ഷേ, ഒരു വൈകുന്നേരം ആ ബസ്സിലിരിക്കുമ്പോൾ ശൂന്യൻ ഒരു കാര്യം തിരിച്ചറിഞ്ഞു.
```

### 3c. The reveal — speed 0.66 — instruct: `deliberate reveal, low, held, weight on the last word`
```
[emphasis]പ്രധാന പ്രശ്നം[/emphasis] [slow]ഇതൊന്നുമല്ല.[/slow]
```

### 4a. Logic — speed 0.72 — instruct: `thoughtful and quietly logical, plain`
```
പണമില്ലാത്തതോ, സ്നേഹമില്ലാത്തതോ ഒക്കെ ജീവിതം ഉള്ളതുകൊണ്ട് ഉണ്ടാകുന്ന പ്രശ്നങ്ങളാണ്. [pause 300ms] ജീവിതം [emphasis]ഇല്ലെങ്കിൽ[/emphasis] പിന്നെ ഈ പ്രശ്നങ്ങളൊന്നുമില്ലല്ലോ.
```

### 4b. The question — speed 0.68 — instruct: `slow, hollow rhetorical question, pitch lifts then hangs unresolved`
```
അതുകൊണ്ട് ഇവിടെ പ്രധാന പ്രശ്നം... [pause 450ms] [emphasis]എന്തിനാണ്[/emphasis] ഞാൻ ജീവിക്കുന്നത് എന്നതാണ്.
```

### 5. Decision — speed 0.72 — instruct: `flat and decisive, short sentences, each word grounded`
```
[emphasis]ശനിയാഴ്ച.[/emphasis] [pause 350ms] ശൂന്യൻ തീരുമാനിച്ചു. ഈ ലൂപ്പിൽ നിന്ന് ഇറങ്ങണം.
```

## Optional variant: L01 with a sigh (sounds like an actual sigh)
```
ഇതാണ് ശൂന്യൻ. [sigh] നമ്മൾ എല്ലാവരും [emphasis]കാണാതെ[/emphasis] പോകുന്ന ഒരാൾ. [pause 300ms] [slow]ഒരു ബസ്സിലെ വിൻഡോ സീറ്റിൽ, പുറത്തെ കാഴ്ചകളിലേക്ക് നോക്കി ഇരിക്കുന്ന ഒരു നിഴൽ.[/slow]
```
