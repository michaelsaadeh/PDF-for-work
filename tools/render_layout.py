#!/usr/bin/env python3
"""
render_layout.py - deterministic schematic renderer.

Usage:  python3 tools/render_layout.py layout_pN.json clean_pN.pdf

Reads a layout JSON (see PIPELINE.md for the schema) and renders it with the
LOCKED symbol primitives. The model preparing the JSON must NOT modify this
file. If a needed primitive is missing, STOP and report - do not work around.

Page: landscape A4 (842 x 595 pt), 14 pt margin frame drawn automatically.
Style: 0.8 pt black lines, Helvetica, real selectable text, no title block.
"""
import sys, json, math
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas as _canvas
from reportlab.lib.colors import black

PAGE_W, PAGE_H = landscape(A4)
MARGIN = 14


class R:
    def __init__(self, c):
        self.c = c

    # ------------------------------------------------------------ text
    def text(self, x, y, s, size=7, anchor="l", **_):
        c = self.c
        c.setFont("Helvetica", size)
        if anchor == "l":   c.drawString(x, y, s)
        elif anchor == "c": c.drawCentredString(x, y, s)
        else:               c.drawRightString(x, y, s)

    def header(self, x, y, s, size=8, **_):
        self.text(x, y, s, size)
        w = self.c.stringWidth(s, "Helvetica", size)
        self.c.line(x, y - 3, x + w, y - 3)

    def vtext(self, x, y, s, size=6.5, **_):
        c = self.c
        c.saveState(); c.translate(x, y); c.rotate(90)
        c.setFont("Helvetica", size); c.drawString(0, 0, s)
        c.restoreState()

    # ------------------------------------------------------------ wires
    def wire(self, pts, dashed=False, **_):
        c = self.c
        if dashed:
            c.saveState(); c.setDash(2, 2)
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            c.line(xa, ya, xb, yb)
        if dashed:
            c.restoreState()

    def lead(self, x0, y0, x1, y1, **_):
        """short diagonal connector (isolator->motor leads only)."""
        self.c.line(x0, y0, x1, y1)

    def vfuse(self, x, y, w=12, h=36, label=None, lsize=6, **_):
        """fuse on a vertical wire (y = centre)."""
        c = self.c
        c.rect(x - w / 2, y - h / 2, w, h, stroke=1, fill=0)
        cr = (w / 2) - 2.0
        ct, cb = y + h / 2 - cr - 2.0, y - h / 2 + cr + 2.0
        for cy in (ct, cb):
            c.circle(x, cy, cr, stroke=1, fill=0)
            d = cr + 3.0
            c.line(x - d * .707, cy - d * .707, x + d * .707, cy + d * .707)
        if label is not None:
            self.text(x + w / 2 + 3, y - 2, str(label), lsize)

    def vcontact(self, x, y0, y1, **_):
        """relay/contactor contact on a vertical wire: circles + bar at right."""
        self.node(x, y0); self.node(x, y1)
        self.c.line(x + 2.6, y0 + 2.0, x + 2.6, y1 - 2.0)

    def pb_no(self, x0, x1, y, **_):
        """normally-open pushbutton, horizontal: switch pole + T actuator."""
        self.switch(x0, x1, y)
        mx = (x0 + x1) / 2.0
        self.c.line(mx, y + 9, mx, y + 14)
        self.c.line(mx - 5, y + 14, mx + 5, y + 14)

    def pb_nc(self, x0, x1, y, **_):
        """normally-closed pushbutton: closed blade across nodes + T actuator."""
        self.node(x0, y); self.node(x1, y)
        self.c.line(x0, y + 2.0, x1, y + 2.0)
        mx = (x0 + x1) / 2.0
        self.c.line(mx, y + 9, mx, y + 14)
        self.c.line(mx - 5, y + 14, mx + 5, y + 14)

    def resistor(self, x0, x1, y, amp=3.5, n=6, label=None, **_):
        """zigzag resistor on a horizontal wire."""
        c = self.c
        step = (x1 - x0) / (2.0 * n)
        px, py = x0, y
        for i in range(2 * n):
            nx = x0 + step * (i + 1)
            ny = y + (amp if i % 2 == 0 else -amp)
            if i == 2 * n - 1:
                ny = y
            c.line(px, py, nx, ny)
            px, py = nx, ny
        if label:
            self.text((x0 + x1) / 2, y + amp + 3, label, 6.5, anchor="c")

    def hatch(self, x0, x1, y, n=4, gap=2.6, **_):
        """hatched block (e.g. transformer secondary drawn as hatching)."""
        for i in range(n):
            self.c.line(x0, y - i * gap, x1, y - i * gap)

    def screen(self, x, y0, y1, r=8, **_):
        """cable-screen bracket: shallow arc to the right of wires y0..y1."""
        self.c.arc(x - r, y0, x + r, y1, -60, 120)

    def ladder_no(self, x, y, h=7, gap=6, **_):
        """PLC ladder NO contact -| |- centred at (x, y) on a horizontal rung."""
        c = self.c
        c.line(x - gap / 2, y - h / 2, x - gap / 2, y + h / 2)
        c.line(x + gap / 2, y - h / 2, x + gap / 2, y + h / 2)

    def ladder_nc(self, x, y, h=7, gap=6, **_):
        """PLC ladder NC contact -|/|-."""
        self.ladder_no(x, y, h, gap)
        self.c.line(x - gap / 2 - 2, y - h / 2 - 1, x + gap / 2 + 2, y + h / 2 + 1)

    def ladder_coil(self, x, y, r=6, **_):
        """PLC ladder output coil -( )-."""
        self.c.arc(x - 2 * r, y - r, x, y + r, -70, 140)
        self.c.arc(x, y - r, x + 2 * r, y + r, 110, 140)

    def jdot(self, x, y, r=1.5, **_):
        self.c.circle(x, y, r, stroke=0, fill=1)

    def node(self, x, y, r=2.0, **_):
        self.c.circle(x, y, r, stroke=1, fill=0)

    # ------------------------------------------------------------ contacts
    def switch(self, x0, x1, y, **_):
        """genuine switch pole on a horizontal wire: node-blade-node."""
        self.node(x0, y); self.node(x1, y)
        self.c.line(x0, y, x1 - 2.5, y + 7)

    def vswitch(self, x, y0, y1, **_):
        """genuine switch pole on a vertical wire (y0 below y1)."""
        self.node(x, y0); self.node(x, y1)
        self.c.line(x, y0, x - 7, y1 - 2.5)

    def contact(self, x0, x1, y, **_):
        """relay/contactor contact: 2 circles + bar ABOVE, no blade."""
        self.node(x0, y); self.node(x1, y)
        self.c.line(x0 + 2.0, y + 2.6, x1 - 2.0, y + 2.6)

    def contactor(self, x, gap, ys, label=None, **_):
        for yy in ys:
            self.contact(x, x + gap, yy)
        if label:
            self.text(x + gap / 2.0, max(ys) + 2.6 + 6, label, 7, anchor="c")

    def gang(self, x, y0, y1, **_):
        """dashed mechanical link."""
        self.wire([[x, y0], [x, y1]], dashed=True)

    # ------------------------------------------------------------ devices
    def fuse(self, x, y, w=36, h=12, label=None, lsize=6, **_):
        c = self.c
        c.rect(x, y - h / 2, w, h, stroke=1, fill=0)
        cr = (h / 2) - 2.0
        cl, crx = x + cr + 2.0, x + w - cr - 2.0
        for cx in (cl, crx):
            c.circle(cx, y, cr, stroke=1, fill=0)
            d = cr + 3.0
            c.line(cx - d * .707, y - d * .707, cx + d * .707, y + d * .707)
        if label is not None:
            self.text((cl + crx) / 2, y - 2, str(label), lsize, anchor="c")

    def overload(self, x, cy, w=44, h=24, value="", label="KT3-25", **_):
        self.c.rect(x, cy - h / 2, w, h, stroke=1, fill=0)
        if label:
            self.text(x, cy + h / 2 + 4, label, 7)
        if value:
            self.text(x + w / 2, cy - 2.5, value, 7, anchor="c")

    def box(self, x, y, w, h, lines=None, size=7, **_):
        """generic rectangle; lines = list of centred text lines inside."""
        self.c.rect(x, y, w, h, stroke=1, fill=0)
        lines = lines or []
        n = len(lines)
        for i, s in enumerate(lines):
            yy = y + h / 2 + (n - 1) * 5.5 - i * 11 - 2.5
            self.text(x + w / 2, yy, s, size, anchor="c")

    def tagbox(self, x, y, s, size=6, pad=2.5, **_):
        """boxed rack/connector tag centred at (x, y) in-line on a wire."""
        w = self.c.stringWidth(s, "Helvetica", size) + 2 * pad
        h = size + 2 * pad
        self.c.rect(x - w / 2, y - h / 2, w, h, stroke=1, fill=0)
        self.text(x, y - size * 0.36, s, size, anchor="c")

    def term(self, x, y, r=2.6, **_):
        """module terminal hole: circle + contained TL->BR diagonal."""
        self.c.circle(x, y, r, stroke=1, fill=0)
        d = r * 0.71
        self.c.line(x - d, y + d, x + d, y - d)

    def winding(self, x0, x1, y, n=6, **_):
        r = (x1 - x0) / (2.0 * n)
        for i in range(n):
            cx = x0 + r * (2 * i + 1)
            self.c.arc(cx - r, y - r, cx + r, y + r, 0, 180)

    def core(self, x0, x1, y1, y2, **_):
        self.c.line(x0, y1, x1, y1)
        self.c.line(x0, y2, x1, y2)

    def motor(self, x, y, r=19, rating="", name="", nsize=6.5, **_):
        self.c.circle(x, y, r, stroke=1, fill=0)
        if rating:
            self.text(x, y - 2.5, rating, 7, anchor="c")
        if name:
            self.text(x + r + 4, y - 2.5, name, nsize)

    def isolator(self, x, cy, w=36, h=44, caption="ISOLATOR", **_):
        self.c.rect(x, cy - h / 2, w, h, stroke=1, fill=0)
        if caption:
            self.text(x + w / 2, cy - h / 2 - 9, caption, 6.5, anchor="c")

    def socket(self, x, y, r=11, **_):
        c = self.c
        c.circle(x, y, r, stroke=1, fill=0)
        c.line(x - 6.5, y + 3.0, x - 3.0, y + 6.5)
        c.line(x + 6.5, y + 3.0, x + 3.0, y + 6.5)
        c.line(x, y - 3.0, x, y - 7.5)

    def lamp(self, x, y, r=6, **_):
        c = self.c
        c.circle(x, y, r, stroke=1, fill=0)
        d = r * 0.71
        c.line(x - d, y - d, x + d, y + d)
        c.line(x - d, y + d, x + d, y - d)

    def coil(self, x, y, w=44, h=13, tag="", **_):
        """relay coil: rectangle with tag centred inside (y = wire axis)."""
        self.c.rect(x, y - h / 2, w, h, stroke=1, fill=0)
        if tag:
            self.text(x + w / 2, y - 2.5, tag, 6.5, anchor="c")

    def earth(self, x, y, **_):
        c = self.c
        c.line(x, y, x, y - 6)
        for i, w in enumerate((7.0, 4.6, 2.2)):
            yy = y - 6 - i * 2.6
            c.line(x - w, yy, x + w, yy)

    def arrow(self, x, y, dir="up", s=5.0, label=None, **_):
        c = self.c
        p = c.beginPath()
        if dir == "up":
            p.moveTo(x, y + s); p.lineTo(x - s * .7, y); p.lineTo(x + s * .7, y)
        elif dir == "down":
            p.moveTo(x, y - s); p.lineTo(x - s * .7, y); p.lineTo(x + s * .7, y)
        elif dir == "left":
            p.moveTo(x - s, y); p.lineTo(x, y - s * .7); p.lineTo(x, y + s * .7)
        else:
            p.moveTo(x + s, y); p.lineTo(x, y - s * .7); p.lineTo(x, y + s * .7)
        p.close(); c.drawPath(p, stroke=1, fill=0)
        if label:
            if dir == "up":     self.text(x, y + 8, label, 7, anchor="c")
            elif dir == "down": self.text(x, y - 14, label, 7, anchor="c")
            elif dir == "left": self.text(x - 8, y - 2.5, label, 7, anchor="r")
            else:               self.text(x + 8, y - 2.5, label, 7)


ALLOWED = {n for n in dir(R) if not n.startswith("_")}


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: render_layout.py layout.json out.pdf")
    layout = json.load(open(sys.argv[1]))
    c = _canvas.Canvas(sys.argv[2], pagesize=(PAGE_W, PAGE_H))
    c.setLineWidth(0.8); c.setStrokeColor(black); c.setFillColor(black)
    c.rect(MARGIN, MARGIN, PAGE_W - 2 * MARGIN, PAGE_H - 2 * MARGIN,
           stroke=1, fill=0)
    r = R(c)
    errors = []
    for i, el in enumerate(layout.get("elements", [])):
        t = el.get("type")
        if t not in ALLOWED:
            errors.append(f"element {i}: unknown type '{t}'")
            continue
        kw = {k: v for k, v in el.items() if k != "type"}
        try:
            getattr(r, t)(**kw)
        except TypeError as e:
            errors.append(f"element {i} ({t}): bad parameters - {e}")
    if errors:
        for e in errors:
            print("ERROR:", e)
        print("Allowed types:", ", ".join(sorted(ALLOWED)))
        sys.exit(1)
    c.showPage(); c.save()
    print(f"wrote {sys.argv[2]} ({len(layout.get('elements', []))} elements)")


if __name__ == "__main__":
    main()
