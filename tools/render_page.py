#!/usr/bin/env python3
"""
render_page.py - render one scan page upright and produce study images.

Usage:  python3 tools/render_page.py <source.pdf> <page_number>

Produces in the working directory:
  upright_pN.png        300 DPI, rotated counter-clockwise to upright
  overview_pN.png       0.45x whole-page overview
  grid_pN.png           upright image with a labelled 100 px coordinate grid
  zone_pN_rC.png        3x2 overlapping grid crops at 1.4x (r0c0..r1c2)
"""
import sys, subprocess, glob, os
import cv2

def main():
    if len(sys.argv) != 3:
        sys.exit("usage: render_page.py source.pdf page_number")
    src, n = sys.argv[1], int(sys.argv[2])
    subprocess.run(["pdftoppm", "-png", "-r", "300", "-f", str(n), "-l", str(n),
                    src, f"_raw_p{n}"], check=True)
    raw = sorted(glob.glob(f"_raw_p{n}*.png"))[-1]
    img = cv2.imread(raw)
    up = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
    cv2.imwrite(f"upright_p{n}.png", up)
    os.remove(raw)
    H, W = up.shape[:2]
    small = cv2.resize(up, None, fx=0.45, fy=0.45, interpolation=cv2.INTER_AREA)
    cv2.imwrite(f"overview_p{n}.png", small)
    g = up.copy()
    for x in range(0, W, 100):
        cv2.line(g, (x, 0), (x, H), (0, 140, 255) if x % 500 else (0, 0, 255),
                 1 if x % 500 else 2)
        if x % 200 == 0:
            cv2.putText(g, str(x), (x + 3, 28), cv2.FONT_HERSHEY_SIMPLEX,
                        0.7, (0, 0, 255), 2)
    for y in range(0, H, 100):
        cv2.line(g, (0, y), (W, y), (0, 140, 255) if y % 500 else (0, 0, 255),
                 1 if y % 500 else 2)
        if y % 200 == 0:
            cv2.putText(g, str(y), (5, y + 22), cv2.FONT_HERSHEY_SIMPLEX,
                        0.7, (0, 0, 255), 2)
    cv2.imwrite(f"grid_p{n}.png", g)
    for r in range(2):
        for cidx in range(3):
            x0 = max(0, W * cidx // 3 - 80); x1 = min(W, W * (cidx + 1) // 3 + 80)
            y0 = max(0, H * r // 2 - 60);    y1 = min(H, H * (r + 1) // 2 + 60)
            crop = cv2.resize(up[y0:y1, x0:x1], None, fx=1.4, fy=1.4,
                              interpolation=cv2.INTER_NEAREST)
            cv2.imwrite(f"zone_p{n}_r{r}c{cidx}.png", crop)
    print(f"upright_p{n}.png ({W}x{H}), overview, grid, 6 zone crops written")

if __name__ == "__main__":
    main()
