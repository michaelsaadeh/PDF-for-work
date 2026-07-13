#!/usr/bin/env python3
"""
verify_sheet.py - machine gates for the new-style package.

Gate J:  python3 newtools/verify_sheet.py json sheet.json
  - element types known to render_sheet.py
  - wire segments strictly orthogonal
  - all wire points inside the content frame

Gate P:  python3 newtools/verify_sheet.py pdf out.pdf [inventory.md]
  - no overlapping text words (collisions)
  - if an inventory file is given: every non-FLAG 'text' column string
    appears in pdftotext output
"""
import sys, json, subprocess, re, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_sheet import ALLOWED, FX0, FY0, FX1, FY1


def gate_json(path):
    layout = json.load(open(path))
    fails = []
    for i, el in enumerate(layout.get("elements", [])):
        t = el.get("type")
        if t not in ALLOWED:
            fails.append(f"element {i}: unknown type '{t}'")
            continue
        if t == "wire":
            pts = el.get("pts", [])
            if len(pts) < 2:
                fails.append(f"element {i}: wire with fewer than 2 points")
            for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
                if xa != xb and ya != yb:
                    fails.append(f"element {i}: diagonal wire segment "
                                 f"({xa},{ya})->({xb},{yb})")
            for (x, y) in pts:
                if not (FX0 - 1 <= x <= FX1 + 1 and FY0 - 1 <= y <= FY1 + 1):
                    fails.append(f"element {i}: point ({x},{y}) outside frame")
    return fails


def gate_pdf(pdf, inv=None):
    fails = []
    if inv:
        txt = subprocess.run(["pdftotext", pdf, "-"], capture_output=True,
                             text=True).stdout
        flat = re.sub(r"\s+", " ", txt)
        for line in open(inv, encoding="utf-8"):
            if not line.strip().startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 3 or cells[0].lower() in ("id", "---", "") \
               or cells[0].startswith("-"):
                continue
            if cells[1].upper() == "FLAG" or not cells[2]:
                continue
            if cells[2] not in flat:
                fails.append(f"inventory string missing: '{cells[2]}'")
    bbox = subprocess.run(["pdftotext", "-bbox", pdf, "-"],
                          capture_output=True, text=True).stdout
    words = [(float(m[0]), float(m[1]), float(m[2]), float(m[3]), m[4])
             for m in re.findall(
                 r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" '
                 r'yMax="([\d.]+)">([^<]*)</word>', bbox)]
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            a, b = words[i], words[j]
            ox = min(a[2], b[2]) - max(a[0], b[0])
            oy = min(a[3], b[3]) - max(a[1], b[1])
            if ox > 1.5 and oy > 1.5:
                fails.append(f"overlapping text: '{a[4]}' and '{b[4]}'")
    return fails


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    mode = sys.argv[1]
    if mode == "json":
        fails = gate_json(sys.argv[2])
    elif mode == "pdf":
        fails = gate_pdf(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    else:
        sys.exit(__doc__)
    if fails:
        for f in fails:
            print("FAIL:", f)
        sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()
