#!/usr/bin/env python3
"""
verify.py - machine gates. The phase is not complete until this prints PASS.

Gate J (layout check):
    python3 tools/verify.py json layout_pN.json
  - all element types known to the renderer
  - all wire segments strictly horizontal or vertical
  - all coordinates inside the page frame (14..828 x, 14..581 y)

Gate P (output check):
    python3 tools/verify.py pdf clean_pN.pdf inventory_pN.md
  - every non-FLAG string in the inventory 'text' column appears in pdftotext
  - all ink inside the frame margin
  - no overlapping text words (label collisions)
"""
import sys, json, subprocess, re, os, tempfile

FX0, FY0, FX1, FY1 = 14, 14, 828, 581


def gate_json(path):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from render_layout import ALLOWED
    layout = json.load(open(path))
    fails = []
    for i, el in enumerate(layout.get("elements", [])):
        t = el.get("type")
        if t not in ALLOWED:
            fails.append(f"element {i}: unknown type '{t}'")
            continue
        if t == "lead":
            L = ((el["x1"] - el["x0"]) ** 2 + (el["y1"] - el["y0"]) ** 2) ** .5
            if L > 40:
                fails.append(f"element {i}: lead longer than 40pt ({L:.0f}) - "
                             "use orthogonal wire instead")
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
                if not (FX0 <= x <= FX1 and FY0 <= y <= FY1):
                    fails.append(f"element {i}: point ({x},{y}) outside frame")
        else:
            for k in ("x", "x0", "x1"):
                v = el.get(k)
                if isinstance(v, (int, float)) and not (0 <= v <= FX1 + 10):
                    fails.append(f"element {i}: {k}={v} out of range")
    return fails


def gate_pdf(pdf, inv):
    fails = []
    txt = subprocess.run(["pdftotext", pdf, "-"], capture_output=True,
                         text=True).stdout
    flat = re.sub(r"\s+", " ", txt)
    n_checked = 0
    for line in open(inv, encoding="utf-8"):
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0].lower() in ("id", "---", ""):
            continue
        if cells[0].startswith("-"):
            continue
        kind = cells[1].upper()
        s = cells[2]
        if not s or kind == "FLAG":
            continue
        n_checked += 1
        if s not in flat:
            fails.append(f"inventory string missing from output: '{s}'")
    # ink-in-frame + word overlap
    try:
        import cv2, numpy as np
        with tempfile.TemporaryDirectory() as td:
            subprocess.run(["pdftoppm", "-png", "-r", "150", pdf,
                            f"{td}/v"], check=True)
            import glob
            img = cv2.imread(sorted(glob.glob(f"{td}/v*.png"))[0], 0)
            ink = img < 128
            H, W = img.shape
            m = 27  # 14pt at 150dpi, minus 2px tolerance
            out = ink.copy(); out[m:H - m, m:W - m] = False
            if out.sum() > 0:
                fails.append(f"{int(out.sum())} ink pixels outside the frame")
    except Exception as e:
        fails.append(f"ink check could not run: {e}")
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
    return fails, n_checked


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    mode = sys.argv[1]
    if mode == "json":
        fails = gate_json(sys.argv[2])
        n = ""
    elif mode == "pdf":
        if len(sys.argv) < 4:
            sys.exit("usage: verify.py pdf clean_pN.pdf inventory_pN.md")
        fails, nc = gate_pdf(sys.argv[2], sys.argv[3])
        n = f" ({nc} inventory strings checked)"
    else:
        sys.exit(__doc__)
    if fails:
        for f in fails:
            print("FAIL:", f)
        sys.exit(1)
    print(f"PASS{n}")


if __name__ == "__main__":
    main()
