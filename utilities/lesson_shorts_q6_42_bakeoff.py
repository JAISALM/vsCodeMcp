#!/usr/bin/env python
"""Q6:42 — "And do not despair of relief from Allah" — 40 s Template B build (BAKE-OFF ① of 3).

Bake-off 2026-12-08 (author pick #3 from TOP-5, D367 cross-check):
  ① THIS FILE — Template B (our 2D line-art engine, offline, pixel-stable)
  ② HyperFrames (session_tmp\\hf_6_42) — motion/2.5D lane
  ③ Blender 5.2 (MCP) — real 3D lane
Same 4-beat script in all three (see data\\lesson\\bakeoff\\script.md).

RULES: D250 no recitation · D041 no music (silent render) · D244 weekday palette
  (12-08 = Tuesday -> B_indigo) · 40 s = 4 x 10 s beats, no padding (11-18 pacing call).

Run:  "C:\\Program Files\\Python310\\python.exe" utilities\\lesson_shorts_q6_42_bakeoff.py
Out:  data\\lesson\\bakeoff\\2026-12-08_6-42\\b_2d_templateB.mp4
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesson_shorts_template_b import (render, encode, figure, road, lantern,
                                       door, W)

CARD = [60, 880, 960, 600]
FEET = 1380
CEN = 540          # centered figure x
AHEAD = 700        # lantern position (ahead on the road = "it is on its way")


def card_scene(t0, t1, label, label_fade, elements, text, fadeout=None):
    return dict(t0=t0, t1=t1, card=CARD, card_fade=[t0 + 0.4, t0 + 0.9],
                fadeout=fadeout or [t1 - 0.7, t1],
                elements=elements, label_gold=label, label_sub="",
                label_fade=label_fade, text=text)


def T(s, t0, t1, y, mode="slide"):
    return dict(s=s, t0=t0, t1=t1, font="caption", color="white", align="center",
                x=W // 2, y=y, mode=mode)


def spec():
    return dict(
        duration=40.0, fps=60, handle="@learnhadithAndQuranDaily",
        handle_fade=[1.5, 2.1],
        palette="B_indigo",   # D244: Tuesday
        text=[],
        scenes=[
            # ---- B1 hook (0-10) ----
            dict(t0=0, t1=10.0, fadeout=[9.4, 10.0], text=[
                dict(s="SOME DAYS,", t0=0.9, t1=3.7, font="big", align="center",
                     x=W // 2, y=760),
                dict(s="THE WEIGHT SITS", t0=2.0, t1=4.8, font="big", align="center",
                     x=W // 2, y=850),
                dict(s="ON YOUR CHEST.", t0=3.0, t1=5.8, font="big", align="center",
                     x=W // 2, y=940),
                dict(s="And you don\u2019t even have the words for it.", t0=6.2, t1=9.4,
                     font="caption", color="muted", align="center", x=W // 2, y=1040),
            ]),
            # ---- B2 relief on the way (10-20) ----
            card_scene(10.0, 20.0, "RELIEF IS COMING", [11.4, 12.0],
                       road(120, 960, FEET, 10.5)
                       + figure(CEN, FEET, 11.0, pose="walk")
                       + lantern(AHEAD, FEET - 112, 13.4),
                       [T("But relief is not far.", 12.6, 15.4, 560),
                        T("It is already on its way \u2014", 15.4, 18.6, 640)],
                       fadeout=[19.3, 20.0]),
            # ---- B3 the verse (20-30) ----
            card_scene(20.0, 30.0, "THE PROMISE \u00b7 6:42", [21.4, 22.0],
                       door(640, 1100, 740, FEET, 20.6, beam=True)
                       + figure(560, FEET, 21.8, pose="walk"),
                       [T("\u201cAnd do not despair of relief from Allah;", 23.4, 25.8, 520),
                        T("for no one despairs of relief", 25.8, 28.0, 590),
                        T("from Allah except the disbelievers.\u201d", 28.0, 29.7, 660)],
                       fadeout=[29.3, 30.0]),
            # ---- B4 comfort close (30-40) ----
            dict(t0=30.0, t1=40.0, text=[
                dict(s="BREATHE.", t0=30.8, t1=31.8, font="close", align="center",
                     x=W // 2, y=800),
                dict(s="IT IS COMING.", t0=31.4, t1=32.4, font="close", align="center",
                     x=W // 2, y=890),
                dict(s="THE QURAN \u00b7 6:42", t0=32.6, t1=33.6, font="cite",
                     color="gold", align="center", x=W // 2, y=990, spacing=5),
                dict(s="For you, and for everyone", t0=34.0, t1=39.4, font="caption",
                     color="muted", align="center", x=W // 2, y=1070),
                dict(s="carrying a heavy load today.", t0=34.4, t1=39.4, font="caption",
                     color="muted", align="center", x=W // 2, y=1140),
            ]),
        ],
    )


def main():
    root = r"D:\models\vsCodeMcp\data\lesson\bakeoff\2026-12-08_6-42"
    os.makedirs(root, exist_ok=True)
    out = os.path.join(root, "b_2d_templateB.mp4")
    frames_dir = os.path.join(root, "frames_b")
    sp = spec()
    frames_dir, n, fps = render(sp, frames_dir)
    print(f"[render] {n} frames @ {fps} fps -> {frames_dir}")
    encode(frames_dir, n, fps, out)
    print(f"[done] {out}")


if __name__ == "__main__":
    main()
