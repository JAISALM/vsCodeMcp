# RECORD: two reference clips for Scene 1 narrator (Claude 05 spec)

One session, same mic, same room, same distance. Phone is fine. Export WAV
(48 kHz, mono, PCM 16-bit). One continuous take each, no edits.

Setup: quiet room, phone 10-15 cm from mouth, pop filter or off-axis,
no TV/music, close to a wardrobe or under a duvet (kill echo).

## Clip A - CALM (10-15 s, 2-3 sentences)
Delivery: curious storyteller at ~1.6 words/sec. First sentence ends with a
small lift. Last sentence falls clearly. 2-3 natural pauses of 0.2-0.35 s.

Read (do not copy from Scene 1 - this is original):
> ഒരു വൈകുന്നേരം ഞാൻ കടലിന്റെ ഓരത്ത് നടക്കുകയായിരുന്നു. കാറ്റ് മണലിനെ പൊടിയായി പറത്തിക്കൊണ്ടിരുന്നു. വീട്ടിലേക്ക് മടങ്ങുമ്പോൾ ഞാൻ ഒന്ന് നിന്നു, ആ നിശബ്ദത കേട്ടു.

## Clip B - RHETORICAL (8-12 s)
Delivery: one slow rhetorical question - pitch lifts and hangs unresolved -
then one low, deliberate statement with weight on the last word.

Read:
> എന്തുകൊണ്ടാണ് നമ്മൾ ചിലപ്പോൾ ഒരേ ചോദ്യം വീണ്ടും വീണ്ടും ചോദിക്കുന്നത്? കാരണം, ഉത്തരം നമ്മൾ തന്നെ അറിയുന്നുണ്ട്.

## After recording
1. Save as `A_calm.wav` and `B_rhetorical.wav` in
   `D:\models\vsCodeMcp\benchmark_1224\scene01\audio\refs\`
2. Self-check (I run it): duration, peak -6 to -3 dBFS, quietest windows
   below -60 dBFS. If peak is hot, I normalise once - no re-record needed
   unless the room is echoey.
3. Clone both in VoiceStudio (Settings -> Voices -> New -> Clone), give the
   exact transcript above. I take the two profile IDs and run
   `gen_scene1.py calibrate` on L01.
