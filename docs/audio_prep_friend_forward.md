# Audio prep — forward package for donor (2026-12-10, D417)

**Send together (2 items):**
1. This forward message (copy the text below)
2. The script file: `docs\malayalam_reference_recording_script.md` (self-contained — the donor reads everything they need from it)

---

## Copy-paste message (for WhatsApp / email)

> Hi — small voice project, and I'd really like YOUR voice in it.
>
> I'm recording reference voices for a film project — natural Malayalam speech, for voice training (RVC). The attached script is the whole job: read it and record it, in your own normal voice. About **10–12 minutes total** — that's it.
>
> **The only rules that matter:**
> - Quiet room, no fan, no echo. Phone is fine — hold it 15–20 cm from your mouth, keep it still.
> - Your **natural** voice. Don't act, don't slow down, don't shout.
> - **Part 0 comes first** — it's a short consent line with your name and today's date (the script has the exact wording).
> - If you stumble: pause 2 seconds and repeat the line. Keep recording.
> - One file per part: `yourname_partA.wav`, `yourname_partB.wav` … `yourname_partE.wav` (WAV, 48 kHz if your recorder allows; phone voice-note converted to WAV is fine too).
> - Tired? Do it in two sessions — that's normal, the script even says so. If Part B (the letter drills) gets boring, that's the part we can compress.
>
> Send the files to me and I'll take care of the rest. Thank you — this is the kind of thing you only get to do once, and it's for a film.
>
> (Your voice stays yours — the consent line in Part 0 is for your protection, and we keep the recording of it as proof.)

---

## What to expect back (checklist before files land in `voice_project\refs\`)

- [ ] `Part 0` consent **recorded first** in the file (name + date spoken) — if missing, ask for a 10-second make-up clip
- [ ] One WAV per part: `partA` … `partE` (A–C = drills, D = moods, E = free speech with a real laugh/sigh)
- [ ] 48 kHz preferred; mono; no background music or TV
- [ ] Same mic/distance across the session (the script says: don't change midway)
- [ ] Save as: `D:\models\ai-movie\voice_project\refs\<donor>_partX.wav`
- [ ] Consent note: `D:\models\ai-movie\voice_project\consent\Vx.md` (donor name, date, voice slot, clip of Part 0)

## Then (D417 sequence, no change)

② author trial (full script) → ③ donor files in → ④ train per voice (10–12 min @ 40 kHz recipe) → ⑤ rain-house 60 s all-voices pilot. **Author's ear = the gate (D386).**
