#!/usr/bin/env python3
"""
crop.py - targeted zoom crop of an upright page image.

Usage:  python3 tools/crop.py upright_pN.png x0 y0 x1 y1 [zoom] [--grid]

  x0 y0 x1 y1   pixel coordinates in the upright image (use grid_pN.png to read them)
  zoom          magnification, default 2.6 (use 3-4 for faint text)
  --grid        crop from the grid overlay image instead (pass grid_pN.png)

Writes crop_<x0>_<y0>_<x1>_<y1>.png
"""
import sys
import cv2

def main():
    args = [a for a in sys.argv[1:] if a != "--grid"]
    if len(args) < 5:
        sys.exit(__doc__)
    path, x0, y0, x1, y1 = args[0], *map(int, args[1:5])
    zoom = float(args[5]) if len(args) > 5 else 2.6
    img = cv2.imread(path)
    if img is None:
        sys.exit(f"cannot read {path}")
    H, W = img.shape[:2]
    x0, x1 = max(0, x0), min(W, x1)
    y0, y1 = max(0, y0), min(H, y1)
    crop = cv2.resize(img[y0:y1, x0:x1], None, fx=zoom, fy=zoom,
                      interpolation=cv2.INTER_NEAREST)
    out = f"crop_{x0}_{y0}_{x1}_{y1}.png"
    cv2.imwrite(out, crop)
    print(out, crop.shape[1], "x", crop.shape[0])

if __name__ == "__main__":
    main()
