# BED PLAN: Scene 1 (natural ambience and SFX only, no music)

**Measured on:** the two South Toons Shorts and your two clone takes (S01_L01, speed 1.00 and 0.85).
**Tools:** ffmpeg 6.1 and numpy. Everything in section 4 was run, not guessed, using your clone take as a stand-in voice.

---

## 1. What the measurements say

| Measure | South Toons (coconut / hotel) | Your clone takes |
|---|---|---|
| Channels | stereo, but L/R correlation 1.000 / 0.998 (mono bed, no stereo width) | mono |
| Integrated loudness | -15.9 / -14.0 LUFS | -18.9 / -19.4 LUFS |
| Loudness range | 2.7 / 2.8 LU | 2.2 / 1.9 LU |
| True peak | -3.5 / -1.9 dBFS | -1.8 / -1.6 dBFS |
| Quiet-window floor (50 ms RMS, 5th percentile) | **-31 / -38 dBFS** | **-52 / -58 dBFS** |
| 25th percentile | -24 / -27 dBFS | **-47 / -48 dBFS** |
| 1st percentile | -47 (final fade) / -42 | **-75 / -81 dBFS** (digital silence) |
| Speech-active mean | -18.8 / -17.2 dBFS | about -20 dBFS on speech windows |
| Gap between speech and floor | about 9 to 19 dB | about 30 to 40 dB |
| Pauses of 0.2 s or more below -30 dBFS | 6 in 54 s / 13 in 60 s, mostly 0.2 to 0.35 s | 5 in each take (8.4 s and 9.4 s), 0.2 to 0.9 s, at -45 dBFS |
| Pitch range, p10 to p90 | about 11 semitones (tracker inflated by their bed) | 3.4 to 3.8 semitones |
| Start / end | voice within 50 ms of frame 0. One ends with a 1.0 to 1.4 s fade, one cuts at the floor. | n/a |

**Why your take "feels cut":** between phrases your floor falls to -45 dBFS and below, while South Toons never drops below about -31 to -38 dBFS. The voice switches on and off against silence. In theirs, something is always sounding. Longer pauses and flatter pitch add to it. The first two are fixed by a continuous bed and shorter pauses. The third is the narration spec's job.

## 2. Is their bed music or ambience?

I can't prove it from a waveform. The evidence leans toward **a tonal bed, most likely music or a pad, plus effects**: in the quiet frames the averaged spectrum has narrow peaks **19.5 and 14.9 dB** above its local level and stays stable from frame to frame (similarity 0.79 and 0.70). Noise-only ambience shows almost no such peaks. My synthesised noise bed measured **0.8 dB**.

One metric that did *not* help: spectral flatness. My noise bed scored 0.024, the same as the coconut video, because of spectral tilt. Use the **tonal-peak** measure, not flatness.

You can't use music, so the bed here is natural ambience plus SFX. The "cut" feeling is about **continuity**, not about melody, and section 4 shows a noise-only bed fixes the floor. I also treat a sustained pad or synthetic drone as music. Engine rumble, wind, room tone and street sound are natural sounds. If you want to allow a melody-free drone, that is your decision.

## 3. Targets for our mix

| Item | Target |
|---|---|
| Voice, speech-active mean (50 ms windows above -26 dBFS) | **-17.5 dBFS** |
| Bed level (RMS) | **-34 dBFS**, about 17 dB under the voice |
| Floor, 10th percentile of 50 ms windows | -36 dBFS or higher |
| Continuity | no 100 ms window below **-45 dBFS** from 0.3 s to the end minus 1.2 s |
| Integrated loudness | **-15.5 plus or minus 1 LUFS** |
| True peak | **-1.5 dBTP or lower** |
| Loudness range | 2 to 4 LU |
| Start | bed from frame 0 at full level, no fade-in. First word at 0.15 to 0.30 s. |
| End | bed fades out over 1.0 s |
| Pauses | sentence 0.25 to 0.35 s. Reveal 0.7 s. Before the final question 0.55 s. |
| Tonal-peak guard (bed alone, 100 to 2000 Hz) | **8 dB or less** above the local spectrum (this is the "no music" check) |

These are starting points. **Your ear decides.** Render three mixes of the same line with the bed at -31, -34 and -38 dBFS and pick one.

## 4. The recipe (tested)

Variables: `D` = total seconds (last voice end + 1.0). Names are examples.

**Step 1: synthesise a bus-interior bed** (engine rumble, road, air):
```
ffmpeg -y -f lavfi -i "anoisesrc=d=D:c=brown:r=48000:a=0.5" -f lavfi -i "anoisesrc=d=D:c=pink:r=48000:a=0.5" -f lavfi -i "anoisesrc=d=D:c=pink:r=48000:a=0.5" \
 -filter_complex "[0]lowpass=f=140,tremolo=f=13:d=0.35[eng];[1]highpass=f=200,lowpass=f=900,tremolo=f=0.2:d=0.5,volume=0.6[road];[2]highpass=f=1500,lowpass=f=5000,tremolo=f=0.13:d=0.6,volume=0.15[air];[eng][road][air]amix=inputs=3:normalize=0[b]" \
 -map "[b]" -ac 1 -ar 48000 bed_raw.wav
```

**Step 2: set the bed to -34 dBFS RMS and add the 1 s end fade.** Measure the overall RMS with `ffmpeg -i bed_raw.wav -af astats=metadata=1:reset=0 -f null -` (use the last "RMS level dB" line), then:
```
ffmpeg -y -i bed_raw.wav -af "volume=<-34 minus measured>dB,afade=t=out:st=<D-1>:d=1.0" bed.wav
```

**Step 3: voice chain** (each chunk, after VoiceStudio): `highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120,aresample=48000`, then set the speech-active mean to -17.5 dBFS with `volume`.

**Step 4: place chunks on the timeline** with `adelay=<ms>|<ms>` (start times from the narration spec pauses). Never trim pauses to digital silence. The bed fills them.

**Step 5: mix, then loudness:**
```
ffmpeg -y -i voice_timeline.wav -i bed.wav -filter_complex "[0][1]amix=inputs=2:normalize=0:duration=longest[m]" -map "[m]" -ar 48000 -ac 1 mix_raw.wav
```
Measure integrated loudness, apply `volume` to reach -15.5, finish with `alimiter=limit=0.78:level=disabled`, and measure again. **Read the loudness from the "Summary:" block** of `ebur128` (`-af ebur128=peak=true`). The first `I:` line is a running partial value (my first attempt read -70 and applied +55 dB).

**Measured result on your clone take as stand-in voice (S01_L01, speed 0.85, 9.4 s):**

| | Result | Target |
|---|---|---|
| Bed RMS | -34.5 dBFS | -34 |
| Voice, speech-active mean | -17.0 dBFS | -17.5 |
| Floor, 10th percentile | **-34.0 dBFS** (the clone alone: -71) | -36 or higher |
| Gap, active mean to floor | 17.0 dB | 12 to 20 |
| Integrated loudness | -15.7 LUFS (limiter 0.84, true peak -1.2) and **-16.1 LUFS (limiter 0.78, true peak -1.9)** | -15.5 plus or minus 1, true peak -1.5 or lower |
| Loudness range | 2.4 LU | 2 to 4 |
| Tonal peak of the bed | 0.8 dB | 8 or less |

Use limiter 0.78 (that setting passes true peak). If loudness lands below -16.5, raise the pre-limiter gain 1 dB and re-measure (maximum two rounds).

## 5. Ambience map for Scene 1

A **room-tone layer** (pink noise, lowpass 2.5 kHz, about -40 dBFS RMS) runs under the whole scene so the floor never drops. Scene layers sit on top at -34 total. Cross-fade them over 0.5 to 0.8 s at each shot change. The bed is never silent.

| Shots | Bed | SFX (IDs from the screenplay) | Source |
|---|---|---|---|
| SH01, SH06 to SH08 (bus) | the step 1 bed. In SH07 and SH08 sweep the lowpass from 5 kHz to 1.8 kHz so it darkens with the picture. | `bus_engine`, `bus_hum`, `street_murmur` | synth (tested) or your own recording |
| SH02 (road) | road and air layers, engine off | `bus_pass` (noise burst, bandpass sweep, 2 s envelope) | synth (untested sketch) or record |
| SH03 (tea shop) | murmur, clink | `murmur` | **record** (babble doesn't synthesise well) |
| SH04 (tree) | wind in palms (pink noise, bandpass 300 to 1200 Hz, slow tremolo 0.2 Hz) | `wind_light` | synth (untested sketch) |
| SH05 (office) | room tone plus a soft mains hum | `office_hum` | synth or record. A pure hum is tonal, so keep it low and below the tonal guard. |
| SH08, last words | dip the bed 4 to 6 dB for 0.6 s before "why am I living", never below -45 dBFS windows | none | mix |
| SH09 (dawn stop) | light birdsong, mist air | `bus_leave`, `birdsong_light` | **record** or CC0 |

**SFX levels:** under speech at -26 dBFS RMS or lower, in pauses at -20 or lower, and never louder than the voice.

## 6. Where the sounds come from (local and free)

1. **Record your own** (best): 60 s each of a bus interior, a roadside, a tea shop and an office. A phone is fine. It is Kerala-authentic, original, and has no licence question.
2. **Synthesise** with ffmpeg (the recipe above).
3. **CC0 libraries:** on Freesound, filter to the **CC0** licence only. Record the URL and licence of every file in `sfx_licenses.csv`. For any other library, read each file's licence. Never use YouTube-ripped audio.
4. **ComfyUI audio nodes:** if they are text-to-audio models, treat them as an ambience generator. Prompt "no music, no melody", then run the tonal-peak guard on the result.

## 7. Gate G5 (replaces the old G5 in `03_SKILL_ch2-plate-sprite.md`)

| Check | Pass |
|---|---|
| Integrated loudness | -16.5 to -14.5 LUFS |
| True peak | -1.5 dBTP or lower |
| Continuity | no 100 ms window below -45 dBFS from 0.3 s to end minus 1.2 s |
| Gap, speech-active mean to bed floor | 12 to 20 dB |
| Tonal-peak guard on the bed alone | 8 dB or less |
| Pauses | none over 0.9 s except planned (and the 10 s hum-only beat in S07) |
| No music | tonal guard passes **and** no melodic SFX |

## 8. Caveats
- Waveforms can't separate music from ambience, so section 2 is a probability.
- The pitch tracker was disturbed by their bed (inflated range), but the gap to your takes (about 3x) is far larger than that error.
- The stand-in voice isn't your final narrator. Re-run the numbers on the real takes.
- I measured, but I haven't listened to the synthetic bed. Your ear is the gate.
