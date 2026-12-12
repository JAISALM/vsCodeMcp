"""inpaint_stray.py — teachable stray-mark removal (Photoshop spot-heal / content-aware fill equivalent).

HOW IT WORKS (5 steps):
  1. THRESHOLD  - the paper is light (~230), stray marks are dark (<thresh). dark = gray < thresh.
  2. ISOLATE    - connectedComponentsWithStats labels every dark blob. Real linework (cloud/coin/
                  lettering) is ONE big connected structure = large area. Stray marks are SMALL
                  isolated blobs. Keep components with area < maxarea. (This is what protects your art.)
  3. RESTRICT   - intersect kept blobs with the boxes you name, so blobs elsewhere are untouched.
  4. DILATE     - grow the mask ~2px so anti-aliased stroke edges are covered too.
  5. INPAINT    - cv2.inpaint fills every masked pixel by interpolating from surrounding clean
                  pixels (Navier-Stokes model = smooth diffusion). That interpolation IS the
                  "content-aware" part. Then (optional) a second grey pass catches faint specks.

USAGE:
  python utilities/inpaint_stray.py --src in.png --out out.png \
      --boxes "686,612,734,664;686,476,790,562" [--thresh 110] [--maxarea 900] [--grey 200]
Boxes are x0,y0,x1,y1 pixel rects, semicolon-separated. --grey runs the faint-speck follow-up pass.
"""
import argparse
import cv2
import numpy as np
from PIL import Image


def clean(src, dst, boxes, thresh=110, maxarea=900, grey=None):
    img = np.asarray(Image.open(src).convert('RGB'))[:, :, ::-1].copy()  # BGR
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    boxmask = np.zeros(g.shape, np.uint8)
    for x0, y0, x1, y1 in boxes:
        boxmask[y0:y1, x0:x1] = 1
    mask = np.zeros(g.shape, np.uint8)

    # steps 1-4: dark stray blobs inside boxes
    dark = (g < thresh).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(dark, 8)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] < maxarea:
            mask |= np.where(lab == i, 1, 0).astype(np.uint8) * boxmask
    mask = cv2.dilate(mask, np.ones((5, 5), np.uint8), 1)
    img = cv2.inpaint(img, mask, 5, cv2.INPAINT_NS)

    # optional step 5b: faint grey specks (second, tighter pass)
    if grey:
        g2 = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        m2 = np.zeros(g2.shape, np.uint8)
        n2, lab2, st2, _ = cv2.connectedComponentsWithStats((g2 < grey).astype(np.uint8), 8)
        for i in range(1, n2):
            if st2[i, cv2.CC_STAT_AREA] < 200:
                m2 |= np.where(lab2 == i, 1, 0).astype(np.uint8) * boxmask
        m2 = cv2.dilate(m2, np.ones((3, 3), np.uint8), 1)
        img = cv2.inpaint(img, m2, 5, cv2.INPAINT_NS)

    Image.fromarray(img[:, :, ::-1]).save(dst)
    return dst


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--boxes', required=True, help='x0,y0,x1,y1;...')
    ap.add_argument('--thresh', type=int, default=110)
    ap.add_argument('--maxarea', type=int, default=900)
    ap.add_argument('--grey', type=int, default=0, help='grey-speck pass threshold, 0=off')
    a = ap.parse_args()
    boxes = [tuple(int(v) for v in b.split(',')) for b in a.boxes.split(';')]
    print(clean(a.src, a.out, boxes, a.thresh, a.maxarea, a.grey or None))
