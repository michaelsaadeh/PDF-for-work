#!/usr/bin/env python3
"""
render_sheet.py - modern A3 schematic sheet renderer (new-style package).

Usage:  python3 newtools/render_sheet.py sheet.json out.pdf

Style modeled on the client's example set: A3 landscape, border with grid
references (columns 1-12, rows A-G), minimal title block (project, sheet
title, sheet number, date, rev). AS/NZS-flavoured symbols, 0.7pt lines,
Helvetica. Sheet content is data (JSON) - one element list, same philosophy
as the original pipeline renderer but with a modern symbol library.

JSON: {"sheet": 16, "title": ["CONTROL CIRCUIT", "..."], "date": "...",
       "rev": "A", "project": "...", "elements": [...]}
Coordinates in points, y-up, inside the content frame returned by FRAME.
"""
import sys, json, math
from reportlab.lib.pagesizes import A3, landscape
from reportlab.pdfgen import canvas as _canvas
from reportlab.lib.colors import black

PAGE_W, PAGE_H = landscape(A3)          # 1190.55 x 841.89 pt
M_OUT = 18                              # outer margin
BAND = 16                               # grid-reference band width
TB_H = 46                               # title block height
# content frame (usable drawing area)
FX0 = M_OUT + BAND
FY0 = M_OUT + BAND + TB_H
FX1 = PAGE_W - M_OUT - BAND
FY1 = PAGE_H - M_OUT - BAND
COLS, ROWS = 12, 7                      # grid refs 1-12 / A-G


def gridref(sheet, x, y):
    """(x,y) inside frame -> 'sheet.RowCol' cross-reference string."""
    col = min(COLS, max(1, 1 + int((x - FX0) / ((FX1 - FX0) / COLS))))
    row_i = min(ROWS - 1, max(0, int((FY1 - y) / ((FY1 - FY0) / ROWS))))
    return f"{sheet}.{chr(ord('A') + row_i)}{col}"


class R:
    def __init__(self, c):
        self.c = c

    # ------------------------------------------------------------ text
    def text(self, x, y, s, size=7, anchor="l", bold=False, **_):
        c = self.c
        c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
        if anchor == "l":   c.drawString(x, y, s)
        elif anchor == "c": c.drawCentredString(x, y, s)
        else:               c.drawRightString(x, y, s)

    def vtext(self, x, y, s, size=6.5, **_):
        c = self.c
        c.saveState(); c.translate(x, y); c.rotate(90)
        c.setFont("Helvetica", size); c.drawString(0, 0, s)
        c.restoreState()

    def netlabel(self, x, y, s, size=6.5, anchor="l", **_):
        """wire/net name sitting just above its wire."""
        self.text(x, y + 2.5, s, size, anchor)

    def xref(self, x, y, s, size=6.5, anchor="l", **_):
        """cross-reference like (4.B11)"""
        self.text(x, y, f"({s})", size, anchor)

    def header(self, x, y, s, size=9, **_):
        self.text(x, y, s, size, anchor="c", bold=False)
        w = self.c.stringWidth(s, "Helvetica", size)
        self.c.line(x - w / 2, y - 3, x + w / 2, y - 3)

    def note(self, x, y, lines, size=7, dy=11, **_):
        for i, s in enumerate(lines):
            self.text(x, y - i * dy, s, size)

    # ------------------------------------------------------------ wires
    def wire(self, pts, dashed=False, **_):
        c = self.c
        if dashed:
            c.saveState(); c.setDash(3, 2.4)
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            c.line(xa, ya, xb, yb)
        if dashed:
            c.restoreState()

    def jdot(self, x, y, r=1.7, **_):
        self.c.circle(x, y, r, stroke=0, fill=1)

    def node(self, x, y, r=1.9, **_):
        self.c.circle(x, y, r, stroke=1, fill=0)

    def arrow(self, x, y, dir="right", label=None, ref=None, **_):
        """continuation arrow with optional net label + (sheet.grid) ref."""
        c, s = self.c, 5.5
        p = c.beginPath()
        if dir == "up":
            p.moveTo(x, y + s); p.lineTo(x - s * .6, y); p.lineTo(x + s * .6, y)
        elif dir == "down":
            p.moveTo(x, y - s); p.lineTo(x - s * .6, y); p.lineTo(x + s * .6, y)
        elif dir == "left":
            p.moveTo(x - s, y); p.lineTo(x, y - s * .6); p.lineTo(x, y + s * .6)
        else:
            p.moveTo(x + s, y); p.lineTo(x, y - s * .6); p.lineTo(x, y + s * .6)
        p.close(); c.drawPath(p, stroke=0, fill=1)
        lbl = (label or "") + (f"  ({ref})" if ref else "")
        if lbl:
            if dir == "up":      self.text(x, y + 9, lbl, 7, anchor="c")
            elif dir == "down":  self.text(x, y - 15, lbl, 7, anchor="c")
            elif dir == "left":  self.text(x - 9, y - 2.5, lbl, 7, anchor="r")
            else:                self.text(x + 9, y - 2.5, lbl, 7)

    # ------------------------------------------------------------ contacts
    # horizontal versions (rung style); v* = on vertical drops
    def c_no(self, x, y, label=None, gap=16, **_):
        """NO contact on horizontal wire: ticks + open diagonal blade."""
        c = self.c
        c.line(x - gap / 2 - 6, y, x - gap / 2, y)
        c.line(x + gap / 2, y, x + gap / 2 + 6, y)
        self.node(x - gap / 2, y); self.node(x + gap / 2, y)
        c.line(x - gap / 2 + 1.2, y + 1.4, x + gap / 2 + 1, y + 7.5)
        if label:
            self.text(x, y - 12, label, 6.5, anchor="c")

    def c_nc(self, x, y, label=None, gap=16, **_):
        """NC contact: blade closed across + release tick."""
        c = self.c
        self.node(x - gap / 2, y); self.node(x + gap / 2, y)
        c.line(x - gap / 2 + 1.5, y + 2.2, x + gap / 2 + 1.5, y + 2.2)
        c.line(x + gap / 2 + 1.5, y, x + gap / 2 + 1.5, y + 4.5)
        if label:
            self.text(x, y - 12, label, 6.5, anchor="c")

    def _actuator(self, x, ytop, kind):
        c = self.c
        c.line(x, ytop, x, ytop + 6)
        if kind == "pb":
            c.line(x - 5, ytop + 6, x + 5, ytop + 6)
        elif kind == "estop":                       # mushroom head
            c.line(x - 6, ytop + 6, x + 6, ytop + 6)
            c.arc(x - 6, ytop + 3, x + 6, ytop + 9, 0, 180)
        elif kind == "sel":                         # selector lever
            c.line(x, ytop + 6, x + 6, ytop + 10)

    def pb_no(self, x, y, label=None, kind="pb", **_):
        self.c_no(x, y)
        self._actuator(x, y + 5, kind)
        if label:
            self.text(x, y - 12, label, 6.5, anchor="c")

    def pb_nc(self, x, y, label=None, kind="pb", **_):
        self.c_nc(x, y)
        self._actuator(x, y + 4, kind)
        if label:
            self.text(x, y - 12, label, 6.5, anchor="c")

    def vc_no(self, x, y, label=None, gap=14, **_):
        """NO contact on a vertical drop."""
        c = self.c
        self.node(x, y + gap / 2); self.node(x, y - gap / 2)
        c.line(x - 1.4, y + gap / 2 - 1.2, x - 7.5, y - gap / 2 - 1)
        if label:
            self.text(x + 5, y - 2, label, 6.5)

    def vc_nc(self, x, y, label=None, gap=14, **_):
        c = self.c
        self.node(x, y + gap / 2); self.node(x, y - gap / 2)
        c.line(x - 2.2, y + gap / 2 - 1.5, x - 2.2, y - gap / 2 - 1.5)
        c.line(x, y - gap / 2 - 1.5, x - 4.5, y - gap / 2 - 1.5)
        if label:
            self.text(x + 5, y - 2, label, 6.5)

    def mcb(self, x, y, label=None, rating=None, **_):
        """breaker/fuse on a vertical drop: blade + x at supply contact."""
        c = self.c
        c.line(x, y + 9, x, y + 14)
        c.line(x - 3.2, y + 5.8, x + 3.2, y + 12.2)   # the x
        c.line(x + 3.2, y + 5.8, x - 3.2, y + 12.2)
        c.line(x, y - 14, x - 6.5, y + 8)             # blade
        c.line(x, y - 14, x, y - 9)
        lbl = " ".join(filter(None, [label, rating]))
        if lbl:
            self.text(x - 6, y - 2, lbl, 6.5, anchor="r")

    def gang(self, x0, x1, y, **_):
        self.wire([[x0, y], [x1, y]], dashed=True)

    # ------------------------------------------------------------ devices
    def tagbox(self, x, y, s, size=6.5, pad=3, **_):
        """inline boxed tag on a wire (X5-nn fuse/terminal tags)."""
        w = self.c.stringWidth(s, "Helvetica", size) + 2 * pad
        h = size + 2 * pad
        self.c.rect(x - w / 2, y - h / 2, w, h, stroke=1, fill=0)
        self.text(x, y - size * 0.36, s, size, anchor="c")

    def coil(self, x, y, tag="", w=30, h=16, terms=True, **_):
        """relay/contactor coil on horizontal rung."""
        self.c.rect(x - w / 2, y - h / 2, w, h, stroke=1, fill=0)
        if tag:
            self.text(x, y - 2.6, tag, 7, anchor="c")
        if terms:
            self.text(x - w / 2 - 2, y + 3, "A1", 5, anchor="r")
            self.text(x + w / 2 + 2, y + 3, "A2", 5)

    def lamp(self, x, y, label=None, r=7, **_):
        """22mm pilot style: circle with 4 ticks."""
        c = self.c
        c.circle(x, y, r, stroke=1, fill=0)
        for ang in (45, 135, 225, 315):
            a = math.radians(ang)
            c.line(x + r * math.cos(a), y + r * math.sin(a),
                   x + (r + 4) * math.cos(a), y + (r + 4) * math.sin(a))
        if label:
            self.text(x, y - r - 12, label, 6.5, anchor="c")

    def motor(self, x, y, r=15, tag="M", rating="", name="", **_):
        c = self.c
        c.circle(x, y, r, stroke=1, fill=0)
        self.text(x, y + 1, tag, 8, anchor="c")
        self.text(x, y - 7, "~", 8, anchor="c")
        if rating:
            self.text(x, y - r - 9, rating, 6.5, anchor="c")
        if name:
            self.text(x, y - r - 18, name, 6.5, anchor="c")

    def box(self, x, y, w, h, lines=None, size=7, **_):
        """generic device box, x,y = bottom-left, centred text lines."""
        self.c.rect(x, y, w, h, stroke=1, fill=0)
        lines = lines or []
        n = len(lines)
        for i, s in enumerate(lines):
            yy = y + h / 2 + (n - 1) * (size + 3) / 2 - i * (size + 3) - 2.5
            self.text(x + w / 2, yy, s, size, anchor="c")

    def termbox(self, x, y, w, h, lines=None, tt=None, tb=None, tl=None,
                tr=None, size=7, tsize=5.5, **_):
        """device box with terminal stubs+labels on any edge.
        tt/tb/tl/tr = [[offset, label], ...] offsets from box left/bottom."""
        self.box(x, y, w, h, lines, size)
        for off, lbl in (tt or []):
            self.node(x + off, y + h + 4); self.c.line(x + off, y + h, x + off, y + h + 2.1)
            self.text(x + off + 3, y + h + 8, lbl, tsize)
        for off, lbl in (tb or []):
            self.node(x + off, y - 4); self.c.line(x + off, y, x + off, y - 2.1)
            self.text(x + off + 3, y - 12, lbl, tsize)
        for off, lbl in (tl or []):
            self.node(x - 4, y + off); self.c.line(x, y + off, x - 2.1, y + off)
            self.text(x - 7, y + off + 3, lbl, tsize, anchor="r")
        for off, lbl in (tr or []):
            self.node(x + w + 4, y + off); self.c.line(x + w, y + off, x + w + 2.1, y + off)
            self.text(x + w + 7, y + off + 3, lbl, tsize)

    def module(self, x, y, w, h, title="", pts_edge="top", pts=None,
               tag=None, **_):
        """PLC I/O module: long box, numbered terminal circles on one edge.
        pts = [[offset, pin, addr], ...]"""
        self.c.rect(x, y, w, h, stroke=1, fill=0)
        if title:
            self.text(x + w / 2, y + h / 2 - 2.5, title, 7.5, anchor="c")
        if tag:
            self.text(x + w - 4, y + h - 10, tag, 6.5, anchor="r")
        for off, pin, addr in (pts or []):
            if pts_edge == "top":
                self.node(x + off, y + h); self.text(x + off + 4, y + h + 3, str(pin), 5.5)
                if addr: self.text(x + off, y + h + 14, addr, 6, anchor="c")
            else:
                self.node(x + off, y); self.text(x + off + 4, y - 9, str(pin), 5.5)
                if addr: self.text(x + off, y - 20, addr, 6, anchor="c")

    def winding(self, x0, x1, y, n=6, **_):
        r = (x1 - x0) / (2.0 * n)
        for i in range(n):
            cx = x0 + r * (2 * i + 1)
            self.c.arc(cx - r, y - r, cx + r, y + r, 0, 180)

    def core(self, x0, x1, y1, y2, **_):
        self.c.line(x0, y1, x1, y1)
        self.c.line(x0, y2, x1, y2)

    def earth(self, x, y, **_):
        c = self.c
        c.line(x, y, x, y - 6)
        for i, w in enumerate((6.5, 4.2, 2.0)):
            c.line(x - w, y - 6 - i * 2.4, x + w, y - 6 - i * 2.4)

    def sol(self, x, y, tag="", name=None, w=26, h=14, **_):
        """solenoid valve coil box"""
        self.c.rect(x - w / 2, y - h / 2, w, h, stroke=1, fill=0)
        if tag:
            self.text(x, y - 2.4, tag, 6.5, anchor="c")
        if name:
            self.text(x, y - h / 2 - 9, name, 6, anchor="c")

    def screen(self, x, y0, y1, r=8, **_):
        self.c.arc(x - r, y0, x + r, y1, -60, 120)

    def hfuse(self, x, y, w=34, h=11, label=None, above=True, **_):
        """fuse body on a horizontal wire; optional caption above."""
        self.c.rect(x - w / 2, y - h / 2, w, h, stroke=1, fill=0)
        self.c.line(x - w / 2 + 5, y, x - 3, y)
        self.c.line(x - 3, y, x + 3, y + 3.2)
        self.c.line(x + 3, y, x + w / 2 - 5, y)
        if label:
            if above:
                self.text(x, y + h / 2 + 4, label, 6.5, anchor="c")
            else:
                self.text(x, y - h / 2 - 10, label, 6.5, anchor="c")

    def term(self, x, y, r=3.2, **_):
        """module terminal: circle with contained TL->BR diagonal."""
        self.c.circle(x, y, r, stroke=1, fill=0)
        d = r * 0.71
        self.c.line(x - d, y + d, x + d, y - d)

    def socket(self, x, y, r=10, **_):
        """socket outlet: circle with two angled pin slots + earth slot."""
        c = self.c
        c.circle(x, y, r, stroke=1, fill=0)
        c.line(x - 6, y + 2.8, x - 2.8, y + 6)
        c.line(x + 6, y + 2.8, x + 2.8, y + 6)
        c.line(x, y - 2.8, x, y - 7)

    def resistor(self, x0, x1, y, label=None, **_):
        c = self.c
        h = 4.5
        c.rect(x0, y - h, x1 - x0, 2 * h, stroke=1, fill=0)
        if label:
            self.text((x0 + x1) / 2, y + h + 3, label, 6.5, anchor="c")

    # ------------------------------------------------------------ big text
    def bigtitle(self, x, y, s, size=34, **_):
        self.text(x, y, s, size, anchor="c")

    def table(self, x, y, widths, rows, rh=15, size=7, hsize=7.5,
              title=None, **_):
        """simple ruled table; x,y = top-left. rows[0] treated as header."""
        c = self.c
        W = sum(widths)
        n = len(rows)
        if title:
            c.rect(x, y - rh, W, rh, stroke=1, fill=0)
            self.text(x + W / 2, y - rh + 4.5, title, hsize + 1.5, anchor="c")
            y -= rh
        c.rect(x, y - rh * n, W, rh * n, stroke=1, fill=0)
        for i in range(1, n):
            c.line(x, y - rh * i, x + W, y - rh * i)
        cx = x
        for wcol in widths[:-1]:
            cx += wcol
            c.line(cx, y, cx, y - rh * n)
        for ri, row in enumerate(rows):
            cx = x
            for ci, (wcol, cell) in enumerate(zip(widths, row)):
                self.text(cx + wcol / 2, y - rh * ri - rh + 4.5, str(cell),
                          hsize if ri == 0 else size, anchor="c")
                cx += wcol


ALLOWED = {n for n in dir(R) if not n.startswith("_")}


def draw_border(c, meta):
    c.setLineWidth(1.0)
    # outer + inner frames
    c.rect(M_OUT, M_OUT, PAGE_W - 2 * M_OUT, PAGE_H - 2 * M_OUT)
    c.rect(M_OUT + BAND, M_OUT + BAND, PAGE_W - 2 * (M_OUT + BAND),
           PAGE_H - 2 * (M_OUT + BAND))
    c.setLineWidth(0.5)
    c.setFont("Helvetica", 7)
    # column refs top & bottom
    cw = (PAGE_W - 2 * (M_OUT + BAND)) / COLS
    for i in range(COLS):
        xm = M_OUT + BAND + cw * (i + 0.5)
        for yb in (M_OUT, PAGE_H - M_OUT - BAND):
            c.drawCentredString(xm, yb + 4.5, str(i + 1))
        for x in (M_OUT + BAND + cw * i,):
            if i:
                c.line(x, M_OUT, x, M_OUT + BAND)
                c.line(x, PAGE_H - M_OUT - BAND, x, PAGE_H - M_OUT)
    # row refs left & right
    rh = (PAGE_H - 2 * (M_OUT + BAND)) / ROWS
    for i in range(ROWS):
        ym = PAGE_H - M_OUT - BAND - rh * (i + 0.5)
        for xb in (M_OUT, PAGE_W - M_OUT - BAND):
            c.drawCentredString(xb + BAND / 2, ym - 2.5, chr(ord('A') + i))
        if i:
            yy = PAGE_H - M_OUT - BAND - rh * i
            c.line(M_OUT, yy, M_OUT + BAND, yy)
            c.line(PAGE_W - M_OUT - BAND, yy, PAGE_W - M_OUT, yy)
    # title block (minimal): project | sheet title | sheet no | date | rev
    x0, y0 = M_OUT + BAND, M_OUT + BAND
    x1 = PAGE_W - M_OUT - BAND
    c.setLineWidth(1.0)
    c.rect(x0, y0, x1 - x0, TB_H)
    w_proj, w_sheet, w_date = 300, 120, 120
    xa = x0 + w_proj
    xb = x1 - w_sheet - w_date
    xcut = x1 - w_sheet
    c.line(xa, y0, xa, y0 + TB_H)
    c.line(xb, y0, xb, y0 + TB_H)
    c.line(xcut, y0, xcut, y0 + TB_H)
    c.line(xb, y0 + TB_H / 2, xcut, y0 + TB_H / 2)
    c.setFont("Helvetica", 7)
    c.drawString(x0 + 6, y0 + TB_H - 12, "PROJECT")
    c.setFont("Helvetica-Bold", 11)
    c.drawString(x0 + 6, y0 + 10, meta.get("project", "FLOUR ELECTRICAL SYSTEM"))
    # sheet title (up to 2 lines), centred
    lines = meta.get("title", [])
    c.setFont("Helvetica-Bold", 10)
    mid = (xa + xb) / 2
    if len(lines) >= 2:
        c.drawCentredString(mid, y0 + TB_H - 20, lines[0])
        c.setFont("Helvetica", 9)
        c.drawCentredString(mid, y0 + 9, lines[1])
    elif lines:
        c.drawCentredString(mid, y0 + TB_H / 2 - 4, lines[0])
    c.setFont("Helvetica", 7)
    c.drawString(xb + 5, y0 + TB_H - 12, "DATE")
    c.drawString(xb + 5, y0 + TB_H / 2 - 12, "REV")
    c.setFont("Helvetica", 9)
    c.drawString(xb + 34, y0 + TB_H - 12, meta.get("date", ""))
    c.drawString(xb + 34, y0 + TB_H / 2 - 12, meta.get("rev", "A"))
    c.setFont("Helvetica-Bold", 15)
    c.drawCentredString((xcut + x1) / 2, y0 + TB_H / 2 - 5,
                        f"Sheet {meta.get('sheet', '')}")


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: render_sheet.py sheet.json out.pdf")
    layout = json.load(open(sys.argv[1]))
    c = _canvas.Canvas(sys.argv[2], pagesize=(PAGE_W, PAGE_H))
    c.setStrokeColor(black); c.setFillColor(black)
    draw_border(c, layout)
    c.setLineWidth(0.7)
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
