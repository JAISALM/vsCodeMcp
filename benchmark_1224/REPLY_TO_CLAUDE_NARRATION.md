# REPLY TO CLAUDE — South Toons narration tone (local only, no paid plans)

Context: our earlier reply (REPLY_TO_CLAUDE.md v2) was never pasted. This one
supersedes it for the narration question. VoiceStudio is now **0.6.3** on this
machine and generating works. Everything below is measured, not guessed.

## What we measured in South Toons audio (downloaded 2026-12-24)

Two Shorts, audio extracted locally (yt-dlp, wav):
`kdXZbdip-dw` ("coconut has three eyes — why?", 53.9 s) and
`kev5Kdp-HaI` ("hotel with no menu, bill 50,000", 58 s).

- **Continuous narration, no cuts:** zero silence gaps >=0.3 s below -50 dB
  (coconut: one 0.37 s gap; hotel: none). At a stricter **-40 dB threshold the
  hotel video never drops below -40 dB for 0.2 s** — there is a continuous
  audio bed under the narration for the whole video (music and/or ambience;
  we cannot separate them from waveform data alone).
- **Pace: 1.48–1.68 words/sec** (from word-level caption timestamps).
- **Loudness: mean -16.6 to -18.4 dB, max -1.9 to -3.5 dB** (no clipping).
- Titles are questions; body is a steady explanation. The author hears the
  "questioning" delivery and wants that *tone*, not the same voice.

## What we tried locally (VoiceStudio 0.6.3, backend /generate)

Settings available: text, language, profile_id (saved clone/design voice),
instruct (style), speed 0.5-2.0, steps 8/16/32. No seed exposed via MCP.

| Take | Settings | Measured result | Author verdict |
|---|---|---|---|
| 1 | default voice, tagged text ([slow]/[pause]) | 4 gaps 0.3-0.6 s, mean -15.7 dB, 1.64 w/s | voice **switched mid-take** (female), flat |
| 2 | jaisal_calm clone, tagged | 3 gaps, mean -19.5 dB, 1.14 w/s (too slow) | **background noise** in reference, many cuts |
| 3 | unnamed ML clone b510bf57, plain text | **0 gaps**, mean -21.2 dB, 2.03 w/s (too fast) | **best so far** |
| 4 | same clone, plain, speed 0.85 | 9.42 s -> 1.80 w/s | "feels there is a cut because there is no background sound/effect like in South Toons" |

Working tags (rendered, never read aloud): [pause Nms], [slow]…[/slow],
[fast]…[/fast], [emphasis]…[/emphasis], [laughter], [sigh], [question-en],
[confirmation-en], [surprise-ah/-oh/-wa/-yo], [question-ah/-oh/-ei/-yi],
[dissatisfaction-hnn], [[respelling]]. NOT working on OmniVoice: [breath],
[emotion:...], [voice:...]. Reference clip = performance direction (delivery
is mirrored, not just timbre). No music is allowed in our channel (hard rule).

## Questions for you

1. **Delivery spec for our Scene 1** (5 locked Malayalam lines, single
   narrator): per line — instruct string, speed, chunking, where [emphasis]
   lands. Can tags + instruct reproduce the questioning/rhetorical delivery
   on a clone, or do we need an expressive reference clip for that? The
   locked text has no questions except the final rhetorical line.
2. **The background bed:** is it music, ambience, or both under South Toons?
   We cannot use paid plans and we cannot use music. How do we build the
   equivalent locally (natural ambience + SFX only) so the voice does not
   feel cut? What free/local sources or synthesis (ffmpeg, our ComfyUI
   SFX nodes, VoiceStudio) would you use, and at what level relative to
   voice (our voice mean is -21.2 dB, theirs -16.6 to -18.4 dB)?
3. **Different voice, same delivery:** feasible with a clone from a short
   expressive reference + instruct, or is there a better local route?
   Please name the exact reference requirements (length, style, transcript).

Return: a narration spec file we can paste straight into our generation
script, plus the bed plan. Local tools only, please.
