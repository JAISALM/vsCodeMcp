"""Assemble the 5 sheet panel outputs into a JoshDaws-style CHARACTER MASTER SHEET.

Companion to build_sheet_workflow.py. The workflow saves
sheet_{char}_{face,front,back,left,right}_*.png in the ComfyUI output dir; this
script composites them into one 3840x2160 (4K) sheet:

  [title]  CHARACTER MASTER SHEET — <NAME>
  [FACE CLOSE UP] [FRONT] [BACK] [LEFT PROFILE] [RIGHT PROFILE]
  (spec block under the face panel)   (height ruler on the 4 full-body panels)

Spec block rows: NAME / AGE / HEIGHT / WEIGHT / GENDER / COSTUME (JoshDaws layout).
Height/weight are YOUR call — pass --height/--height-cm/--weight (or leave TBD).

Usage (author runs, from any dir):
  python build_char_sheet.py --char char1
  python build_char_sheet.py --char char1 --height "5'9\"" --height-cm 175 --weight 70
  python build_char_sheet.py --char char1 --clean     # A/B: panels only, NO text

Output: sheet_{char}_master_{YYYYMMDD_HHMMSS}.jpg (or ..._clean_...jpg) next to
the panel images (default dir = the ComfyUI output dir).
"""
import argparse
import glob
import os
import sys
import time
from PIL import Image, ImageDraw, ImageFont

DEFAULT_OUT_DIR = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\output"
PANELS = ["face", "front", "back", "left", "right"]
PANEL_LABELS = ["FACE CLOSE UP", "FRONT", "BACK", "LEFT PROFILE", "RIGHT PROFILE"]

SPEC = {
    "char1": dict(name="Jaisal", age="~26", height="TBD", weight="TBD",
                  gender="Male", costume="plain black t-shirt"),
    "char2": dict(name="Zidhan", age="~26", height="TBD", weight="TBD",
                  gender="Male", costume="plain white t-shirt"),
}

F_REG = r"C:\Windows\Fonts\arial.ttf"
F_BOLD = r"C:\Windows\Fonts\arialbd.ttf"


def font(sz, bold=False):
    return ImageFont.truetype(F_BOLD if bold else F_REG, sz)


def find_panels(out_dir, char):
    found = {}
    for key in PANELS:
        matches = glob.glob(os.path.join(out_dir, "sheet_%s_%s_*.png" % (char, key)))
        if not matches:
            continue
        matches.sort(key=os.path.getmtime, reverse=True)
        found[key] = matches[0]
    missing = [k for k in PANELS if k not in found]
    if missing:
        print("MISSING panels for %s: %s" % (char, missing))
        print("expected: sheet_%s_<panel>_*.png in %s" % (char, out_dir))
        sys.exit(1)
    return found


def render(panels, spec, clean=False, height_cm=None):
    """Pure render: panels = {key: PIL.Image}. Returns the 3840x2160 canvas."""
    W, H = 3840, 2160
    canvas = Image.new("RGB", (W, H), "#f2f2f4")
    d = ImageDraw.Draw(canvas)

    pw, ph = 700, 963          # panel size (1024x1408 scaled)
    gap, x0, y0 = 40, 40, 170

    if not clean:
        title = "CHARACTER MASTER SHEET — %s" % spec["name"].upper()
        tf = font(46, bold=True)
        tw = d.textlength(title, font=tf)
        d.text(((W - tw) / 2, 48), title, font=tf, fill="#222")

    for i, key in enumerate(PANELS):
        x = x0 + i * (pw + gap)
        label = PANEL_LABELS[i]
        lf = font(26)
        d.text((x + (pw - d.textlength(label, font=lf)) / 2, y0 - 34),
               label, font=lf, fill="#333")
        img = panels[key].convert("RGB")
        img = img.resize((pw, ph), Image.LANCZOS)
        canvas.paste(img, (x, y0))
        d.rectangle([x, y0, x + pw, y0 + ph], outline="#222", width=3)

        if not clean and height_cm and key != "face":
            # height ruler: floor at panel bottom, scale = 85% of panel = 190 cm
            px_per_cm = 0.85 * ph / 190.0
            rx = x + pw - 26
            floor = y0 + ph - 10
            d.line([rx - 10, floor, rx, floor], fill="#222", width=3)
            for cm in range(0, 201, 30):
                y = floor - cm * px_per_cm
                if y < y0 + 6:
                    break
                d.line([rx - 10, y, rx, y], fill="#888", width=2)
                d.text((rx - 56, y - 10), "%d" % cm, font=font(18), fill="#888")
            hy = floor - height_cm * px_per_cm
            m, rem = divmod(int(height_cm), 100)
            ft_in = "%d'%d\"" % (m, int(round(rem * 0.3937)))
            d.line([rx - 16, hy, rx + 4, hy], fill="#c00", width=3)
            lab = "%s / %d cm" % (ft_in, int(height_cm))
            d.text((rx - 60 - d.textlength(lab, font=font(20, True)), hy - 12),
                   lab, font=font(20, True), fill="#c00")

    if not clean:
        # spec block under the FACE panel
        sx, sy = x0 + 10, y0 + ph + 40
        rows = [("NAME", '"%s"' % spec["name"]),
                ("AGE", spec["age"]),
                ("HEIGHT", spec["height"]),
                ("WEIGHT", spec["weight"]),
                ("GENDER", spec["gender"]),
                ("COSTUME", spec["costume"])]
        for j, (k, v) in enumerate(rows):
            y = sy + j * 46
            d.text((sx, y), k, font=font(24), fill="#666")
            d.text((sx + 220, y), v, font=font(26, True), fill="#111")
            d.line([sx, y + 38, sx + 660, y + 38], fill="#d0d0d0", width=1)
    return canvas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--char", required=True, choices=list(SPEC))
    ap.add_argument("--out-dir", default=DEFAULT_OUT_DIR,
                    help="dir holding the sheet_%s_<panel>_*.png panels" % "char")
    ap.add_argument("--height", default=None, help="display height, e.g. \"5'9\\\"\"")
    ap.add_argument("--height-cm", type=float, default=None, help="numeric height in cm (drives the ruler)")
    ap.add_argument("--weight", default=None, help="display weight, e.g. \"70 kg\"")
    ap.add_argument("--clean", action="store_true",
                    help="A/B variant: panels only, no title/spec/ruler")
    args = ap.parse_args()

    spec = dict(SPEC[args.char])
    if args.height:
        spec["height"] = args.height
    if args.weight:
        spec["weight"] = args.weight
    if args.height_cm is None and spec["height"] != "TBD":
        try:  # parse "5'9\"" -> cm
            s = spec["height"].replace("cm", "").strip()
            if "'" in s:
                ft, rest = s.split("'")
                inch = rest.split("\"")[0]
                spec_cm = int(float(ft)) * 30.48 + float(inch or 0) * 2.54
                spec["height_cm"] = spec_cm
        except Exception:
            pass
    if args.height_cm is not None:
        spec["height_cm"] = args.height_cm

    panels = {k: Image.open(p) for k, p in find_panels(args.out_dir, args.char).items()}
    canvas = render(panels, spec, clean=args.clean, height_cm=spec.get("height_cm"))
    tag = "clean_" if args.clean else ""
    stamp = time.strftime("%Y%m%d_%H%M%S")
    out = os.path.join(args.out_dir, "sheet_%s_master_%s%s.jpg" % (args.char, tag, stamp))
    canvas.save(out, quality=92)
    print("WROTE %s (3840x2160)" % out)
    print("panels used:")
    for k, p in find_panels(args.out_dir, args.char).items():
        print("  %s: %s" % (k, p))
    print("NEXT: feed this sheet to H3 as ref_image_0 (identity job). For the A/B: "
          "run once more with --clean, then the SAME H3 shot with both sheets and compare.")


if __name__ == "__main__":
    main()
