# VISUAL SCREENPLAY: Ep1 "Thiriyuna Vandi", Scene 1 (The Infinite Loop)

**Status:** DRAFT for author approval. Agents must not change anything here. If something is unclear, write a question list and stop.
**Format:** `aspect_master` = 9x16 (1080x1920), pending your check. If 16x9, the shots still apply and the safe column is x 420 to 1500 at 1920 wide.

## A. Template (reuse for every scene)

Each shot has these fields. A shot with any field missing fails gate G1.

```
shot:      SHnn
lines:     the line IDs it covers (duration = sum of their wav lengths)
plate:     plate ID from the design spec
sprites:   list of {id, pose, x, y, scale} or none
camera:    one of: hold | push_in(a,b) | pull_out(a,b) | pan(dx) | drift
fx:        optional: vibrate(amp_px,hz) | desat(a,b) | blur(a,b) | vignette(s)
sfx:       list of sfx IDs
captions:  from manifest (never typed)
```

Camera scale values are percentages (100 = full plate). Easing is always ease-in-out.

## B. Scene 1 narration (reading order, 5 lines, about 90 words)

| Line | Content (gloss) | Words | Approx. length |
|---|---|---|---|
| S01_L01 | This is Shunyan, someone we all overlook. A shadow in a bus window seat, watching the scenery. | 17 | 9.6 s |
| S01_L02 | His life was a wheel going in circles. Same wake-up, same road to the office, same bus home. | 18 | 10.5 s |
| S01_L03 | Often a sadness showed on his face: rent, the boss's anger, loneliness. But one evening on that bus he realised: the main problem is none of these. | 28 | 17.8 s |
| S01_L04 | Money or love missing are problems that come with having a life. With no life, none of them. So the main problem is: why am I living? | 20 | 14.0 s |
| S01_L05 | Saturday. Shunyan decided. He must step out of this loop. | 7 | 5.4 s |

Lengths are from test B and are only a guide. **The real wav lengths set every duration.**

## C. Shots

| Shot | Lines | Plate | Sprites | Camera | FX | SFX |
|---|---|---|---|---|---|---|
| SH01 | L01 | P1 bus interior, day | `shunyan sit_side` at the window seat (x 50%, y 62%, scale 100%) | push_in(100,108) | vibrate(2px, 8Hz) on the plate only | bus_engine, street_murmur |
| SH02 | L02 first sentence | P2 road with palms | `bus_side` crosses left to right, twice, wrapping around | hold | none | bus_pass |
| SH03 | L02 second sentence, part 1 | P3 tea shop | none | pan(+3%) slow | none | murmur |
| SH04 | L02 second sentence, part 2 | P4 coconut tree | none | pan(-3%) slow | none | wind_light |
| SH05 | L02 second sentence, part 3 | P5 grey office desk | none | push_in(100,104) | desat(0,40) | office_hum |
| SH06 | L03 first part (sadness, rent, boss, loneliness) | P6 bus interior, golden hour | `shunyan sit_side_sad` at the window seat | drift | vignette(0.25) | bus_hum |
| SH07 | L03 second part (the realisation) | P6 | crossfade to `shunyan face_closeup` (x 50%, y 60%, scale 150%) | push_in(100,112) | blur(0,10) on the plate, vignette(0.4) | bus_hum |
| SH08 | L04 | P6 (blurred) | `shunyan face_closeup` | push_in(100,104) | desat(0,60) across the line, plate blur held at 10 | bus_hum, then silence 0.6 s before the last words |
| SH09 | L05 | P7 bus stop, dawn | `shunyan stand_front` (x 45%, y 70%); `bus_side` pulls away to the right | hold, then fade_out 0.5 s | none | bus_leave, birdsong_light |

### Notes on the shots
- **Montage (SH03 to SH05)** shows the same three places the script names: the tea shop, the coconut tree, the grey desk. No other characters appear in Scene 1.
- **Grey Shunyan, saturated world** is carried by sprite colour (all-grey) against saturated plates. SH05 is the grey place, hence the desaturation.
- **"The world vibrating"** (script, line 9) is done by vibrating the plate while the sprite stays still (SH01).
- **No Malayalam typed in code.** Captions come only from `ml_text` cards via the manifest.
- **No music.** SFX only. SFX IDs are names for the existing Python synth to produce. Ask if any is missing.
- **Frame safety:** keep sprites inside the safe column and above the caption zone (bottom 20% of the frame).

## D. Caption policy (from your hard rules)
One card per spoken span (span plus 0.35 s). Bottom centre. Bottom edge 150 px above the frame bottom in 9:16 (100 px in 16:9). Native asset size, never scaled, never stacked.

## E. Open items for the author
1. Confirm the 9-shot plan.
2. Confirm all-grey Shunyan.
3. Approve or change the shot order in SH02 to SH05 (loop shown once, not twice).
