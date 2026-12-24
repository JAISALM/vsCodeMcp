# RESULT — BENCHMARK-1224-17 / Nemo T1

## Scope
SHUNYAN Ep1, Scene 1 — **The Infinite Loop**. This is the requested small Nemo T1 benchmark test, not the 17-style batch and not the production-queue episode.

## Deliverables
- `shunyan_scene1_1920x1080_h.mp4` — 1920x1080 hybrid master with `_h` captions.
- `shunyan_scene1_1080x1920_v.mp4` — 1080x1920 centre cut with `_v` captions; rendered from the same scene/timeline, not a raw pixel crop.

## Specification and verdict
- Shared narration/timeline: **70.062 s**. The user selected **60 fps** for this test. The READY story's 60-second target was not silently shortened; 70.062 s is within the later 60–90 s brief.
- Renderer: Playwright Chromium frame-by-frame screenshots + FFmpeg. **CPU SwiftShader only**; the work order prohibits GPU runs.
- Low-poly 3D world: **PASS** — flat-shaded saturated red bus, tea shop, coconut tree, grey office desk, Kerala landscape, foreground/midground/background depth.
- Locked flat-2D character: **PASS** — separate canvas-drawn grey silhouette with bold outline and minimal face; no 3D character model.
- Narration: **PASS** — verbatim source words, `ml-IN-MidhunNeural`, rate `-18%`, pitch `-3Hz`; punchline is last.
- Audio: **PASS** — narration plus procedural wind/road/bus ambience only; **no music, melody, beat, rhythm, or soundtrack**. Final audio is 48 kHz stereo AAC.

## Shot list
| Shot | Span (s) | Camera | Subject action | Props / FX | Light |
|---|---:|---|---|---|---|
| S1 hook | 0.200-11.027 | Low wide bus-window push-in + sway | Shunyan seated; bus and landscape already moving | Red bus, scrolling palms/houses/hills | Warm day; sun right |
| S2 tea shop | 11.727-16.798 | Wide track right | Shunyan stands in front of the counter | Tea shop, awning, cups, steam | Day; warm |
| S3 coconut | 16.798-19.679 | High-angle push-in | Shunyan walks slowly under the tree | Coconut tree, road, foreground palms | Day; saturated green |
| S4 office | 19.679-23.840 | Over-shoulder slow pan/push-in | Shunyan seated, head down | Grey desk, monitor glow, window | Grey-blue; window left |
| S5 face | 24.540-33.325 | Close-up ease-out push-in | Sad face in the bus window | Bus interior, window light | Soft day |
| S6 evening | 33.325-45.779 | Wide orbit + sway | Shunyan seated; head lifts once | Red bus, sunset, scrolling street | Sunset; sun low right |
| S7 realisation | 46.479-62.998 | Slow pull-out | Head turns toward camera; grey wash over world | Bus window, fading sunset | Sunset to grey |
| S8 Saturday | 63.698-70.062 | Track back | Shunyan steps off and walks; bus drives away | Bus door, morning palms, road | Fresh morning |

## Caption placement
- 16:9: native `_h` PNG size, horizontally centred at **x=960**, bottom edge **y=980** (100 px above the 1080 px frame bottom). Measured maximum bottom/centre errors: **0.000 px / 0.000 px** across 25 cards.
- 9:16: native `_v` PNG size, horizontally centred at **x=540**, bottom edge **y=1770** (150 px above the 1920 px frame bottom). Measured maximum bottom/centre errors: **0.000 px / 0.000 px** across 25 cards.
- One card at a time; sequential cards hand off at the next card's first word; final card of a spoken span keeps `+0.35 s`. No caption scaling or re-wrapping.
- Browser smoke: **PASS** for both aspects — 25 caption frames and 8 shots each; motion delta 0.348616; no page errors. Final MP4 stills are separate evidence below.

## Encoded-video verification
| Cut | Duration | Video | Audio | Integrated loudness |
|---|---:|---|---|---:|
| 16:9 | 70.067 s | 1920x1080, 60/1, h264, yuv420p | AAC 48000 Hz, 2 channels | -15.94 LUFS |
| 9:16 | 70.067 s | 1080x1920, 60/1, h264, yuv420p | AAC 48000 Hz, 2 channels | -15.94 LUFS |

Motion comparison from encoded stills: 16:9 mean absolute pixel difference **19.615**; 9:16 **15.601**. Both exceed the QA threshold.

QA contact sheets: `QA/final_contact_h.jpg` and `QA/final_contact_v.jpg`. Individual encoded-video stills are in `QA/final_h_*.jpg` and `QA/final_v_*.jpg`.

## Issues and fixes
- `wb start pradhaana_prashnam BENCHMARK-1224-17` was unavailable (`wb` not recognized). The supplied lane protocol was followed; no lane or scope change was made.
- Markdown `**` markers initially reached TTS as tokens. They were stripped as formatting only; narration was regenerated with clean word timings.
- First audio mix emitted 96 kHz. The mix was corrected to 48 kHz and verified as stereo AAC.
- The JPEG frame pipe initially produced `yuvj420p`; an explicit limited-range conversion produced standard `yuv420p`, and the full verification was rerun to PASS.
- Supplied sign textures produced stretched artefacts in software rendering. Sign overlays were removed; the tea shop is identified by its awning, counter, cups, and steam.
- Character framing was corrected with a screen-space 2D composite, aspect-specific scale, and camera framing; captions remain native size and the character stays clear of them.
- The generated 70.062 s timeline is documented rather than silently forced to exactly 60 s. FPS was explicitly resolved with the user at 60 fps; CPU rendering was retained because GPU runs are prohibited.

## Verification
Command: `python src/verify_qa.py`

**VERIFY PASS** — both encoded MP4s passed ffprobe stream/duration checks, 48 kHz stereo AAC and loudness checks, all 25 caption-placement checks per cut, and encoded-frame motion checks.

```text
VERIFY PASS
{
  "h": {
    "file": "shunyan_scene1_1920x1080_h.mp4",
    "bytes": 27876962,
    "duration": 70.066667,
    "video": {
      "codec_name": "h264",
      "width": 1920,
      "height": 1080,
      "pix_fmt": "yuv420p",
      "r_frame_rate": "60/1"
    },
    "audio": {
      "codec_name": "aac",
      "sample_rate": "48000",
      "channels": 2
    },
    "loudness_input_i": "-15.94",
    "loudness_input_tp": "-1.51",
    "caption_cards_checked": 25,
    "max_bottom_error_px": 0,
    "max_centre_error_px": 0.0,
    "motion_mean_abs_diff": 19.615142586162552,
    "qa_stills": [
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_h_hook_caption.jpg",
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_h_tea_caption.jpg",
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_h_face.jpg",
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_h_realisation.jpg",
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_h_saturday.jpg",
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_h_motion_a.jpg",
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_h_motion_b.jpg"
    ],
    "contact_sheet": "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_contact_h.jpg"
  },
  "v": {
    "file": "shunyan_scene1_1080x1920_v.mp4",
    "bytes": 17810284,
    "duration": 70.066667,
    "video": {
      "codec_name": "h264",
      "width": 1080,
      "height": 1920,
      "pix_fmt": "yuv420p",
      "r_frame_rate": "60/1"
    },
    "audio": {
      "codec_name": "aac",
      "sample_rate": "48000",
      "channels": 2
    },
    "loudness_input_i": "-15.94",
    "loudness_input_tp": "-1.51",
    "caption_cards_checked": 25,
    "max_bottom_error_px": 0,
    "max_centre_error_px": 0.0,
    "motion_mean_abs_diff": 15.600722415123457,
    "qa_stills": [
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_v_hook_caption.jpg",
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_v_tea_caption.jpg",
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_v_face.jpg",
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_v_realisation.jpg",
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_v_saturday.jpg",
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_v_motion_a.jpg",
      "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_v_motion_b.jpg"
    ],
    "contact_sheet": "D:\\models\\vsCodeMcp\\benchmark_1224\\nemo\\T1_lowpoly_world\\QA\\final_contact_v.jpg"
  }
}

```
