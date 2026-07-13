#!/usr/bin/env python3
"""Sheet 5 - FLOUR PLANT POWER 2 & CONTROL SUPPLY (redraw of scan p3 / DWG 40632).
Left: C18/C19/C20 DOL starters (C18 feeds two motors). Right: utility/control
fuses, 24V TX, AB rack PSU, control power switch, fused rack rows, A/B/C."""
import json

E = []
def add(t, **kw): E.append(dict(type=t, **kw))

# ================= LEFT: power drops (R/W/B rails from sheet 4)
YR, YW, YB = 762, 750, 738
for yy, lbl in zip((YR, YW, YB), ("RED", "WHITE", "BLUE")):
    add("arrow", x=40, y=yy, dir="left", label="", ref=None)
    add("wire", pts=[[44, yy], [340, yy]])
    add("netlabel", x=48, y=yy, s=lbl)
add("text", x=44, y=778, s="FROM SHEET 4 (4.A12)", size=6)

def drop3(xc, ybot, pitch=11):
    xs = [xc - pitch, xc, xc + pitch]
    for x, yy in zip(xs, (YR, YW, YB)):
        add("jdot", x=x, y=yy)
        add("wire", pts=[[x, yy], [x, ybot]])
    return xs

def spanbox(xc, y, label, w=46, h=22):
    add("box", x=xc - w / 2, y=y - h / 2, w=w, h=h, lines=[label], size=6)

def poles3(xs, y, tag=None):
    for x in xs:
        add("vc_no", x=x, y=y)
    add("wire", pts=[[xs[0] - 4, y], [xs[2] + 4, y]], dashed=True)
    if tag:
        add("text", x=xs[2] + 5, y=y + 8, s=tag, size=6.5)

def terms_motor(xs, ytop, name, xoff=0):
    for x, lbl in zip(xs, ("A1", "B1", "C1")):
        add("node", x=x + xoff, y=ytop)
        add("text", x=x + xoff + 3, y=ytop - 10, s=lbl, size=5)
    add("wire", pts=[[xs[1] + xoff, ytop - 2], [xs[1] + xoff, ytop - 18]])
    add("motor", x=xs[1] + xoff, y=ytop - 32, tag="M")
    for i, s in enumerate(name):
        add("text", x=xs[1] + xoff, y=ytop - 62 - i * 9, s=s, size=6, anchor="c")

# C18: one starter, two motors
xs18 = drop3(90, 600)
spanbox(90, 662, "KT3-25")
poles3(xs18, 584, tag="C18")
for x in xs18:
    add("wire", pts=[[x, 577], [x, 440]])
for i, x in enumerate(xs18):                    # tee to motor B
    ytee = 520 - i * 9
    add("jdot", x=x, y=ytee)
    add("wire", pts=[[x, ytee], [x + 92, ytee], [x + 92, 440]])
terms_motor(xs18, 436, ["DISCHARGER", "MOTOR", "A  0.6 AMP"])
terms_motor(xs18, 436, ["DISCHARGER", "MOTOR", "B  0.6 AMP"], xoff=92)

for xc, tag, name in ((250, "C19", ["BIN 3 SCREW", "FEEDER", "0.55 KW  1.7 AMP"]),
                      (340, "C20", ["BIN 3 ROTARY", "SEAL", "0.5 HP  1.07 AMP"])):
    xs = drop3(xc, 600)
    spanbox(xc, 662, "KT3-25")
    poles3(xs, 584, tag=tag)
    for x in xs:
        add("wire", pts=[[x, 577], [x, 440]])
    terms_motor(xs, 436, name)

# ================= RIGHT: control section (open supply ends, as original)
XA0 = 430

# --- utility fuse -> panel light + socket outlet
y = 706
add("wire", pts=[[XA0, y], [473, y]])
add("hfuse", x=490, y=y, label="UTILITY FUSE")
add("wire", pts=[[507, y], [640, y]])
add("jdot", x=590, y=y)
add("box", x=640, y=y - 8, w=76, h=16, lines=["PANEL LIGHT"], size=6)
add("wire", pts=[[716, y], [750, y]])
add("text", x=754, y=y - 2.5, s="NEUTRAL", size=6.5)
add("wire", pts=[[590, y], [590, 666]])
add("socket", x=590, y=656)
add("wire", pts=[[600, 656], [750, 656]])
add("text", x=754, y=653.5, s="NEUTRAL", size=6.5)
add("wire", pts=[[590, 646], [590, 634]])
add("earth", x=590, y=634)

# --- control fuse 2 -> AB rack PSU
y = 600
add("wire", pts=[[XA0, y], [473, y]])
add("hfuse", x=490, y=y, label="CONTROL FUSE No 2")
add("wire", pts=[[507, y], [880, y]])
add("box", x=880, y=y - 26, w=110, h=52,
    lines=["ALLEN BRADLEY", "RACK POWER", "SUPPLY"], size=6.5)
add("wire", pts=[[990, y + 12], [1040, y + 12]])
add("text", x=1044, y=y + 9.5, s="NEUTRAL", size=6.5)
add("wire", pts=[[990, y - 12], [1020, y - 12]])
add("earth", x=1020, y=y - 12)

# --- control fuse 1 -> TX primary; 24V secondary
y = 520
add("wire", pts=[[XA0, y], [473, y]])
add("hfuse", x=490, y=y, label="CONTROL FUSE No 1")
add("wire", pts=[[507, y], [600, y]])
add("winding", x0=600, x1=670, y=y, n=5)
add("text", x=608, y=y + 11, s="TX PRIMARY", size=6.5)
add("wire", pts=[[670, y], [750, y]])
add("text", x=754, y=y - 2.5, s="NEUTRAL", size=6.5)
add("core", x0=596, x1=674, y1=y - 8, y2=y - 12)
ysec = y - 22
add("winding", x0=600, x1=670, y=ysec, n=5)
add("text", x=608, y=ysec - 16, s="TX SECONDARY  24V~", size=6.5)
# secondary terminal 2 (right): earthed common, feeds B
add("wire", pts=[[670, ysec], [700, ysec], [700, 462]])
add("jdot", x=700, y=474)
add("wire", pts=[[700, 474], [724, 474]])
add("earth", x=724, y=474)
add("wire", pts=[[700, 462], [700, 300], [584, 300], [584, 160]])
add("arrow", x=584, y=158, dir="down", label="B", ref="7.A2")
# secondary terminal 1 (left): 24V live, up/over to switch pole 2
add("wire", pts=[[600, ysec], [560, ysec], [560, 380], [560, 380]])
add("netlabel", x=548, y=450, s="24V~")

# --- control fuse 3 -> control power switch (2 pole) -> C bus + A
y = 420
add("wire", pts=[[XA0, y], [473, y]])
add("hfuse", x=490, y=y, label="CONTROL FUSE No 3")
add("wire", pts=[[507, y], [560, y]])
add("text", x=596, y=y + 22, s="CONTROL POWER SWITCH", size=6.5)
add("c_no", x=568, y=y)                        # pole 1: 240V
y2 = 380
add("c_no", x=568, y=y2)                       # pole 2: 24V
add("wire", pts=[[568, y - 7], [568, y2 + 13]], dashed=True)
add("wire", pts=[[576, y], [640, y]])
add("jdot", x=640, y=y)
add("wire", pts=[[576, y2], [612, y2], [612, 160]])
add("arrow", x=612, y=158, dir="down", label="A", ref="7.A2")
add("wire", pts=[[640, y], [640, 160]])        # C bus
add("arrow", x=640, y=158, dir="down", label="C", ref="6.B2")
add("text", x=548, y=130, s="TO SHEETS 6 / 7  (ORIG: TO DWG 40633)", size=6.5)

# --- fused rack rows off C bus
rows = [(340, "X1.1", "A.1", "X2.1", "BIN 1 BINDICATOR MOTOR"),
        (305, "X1.2", "A.2", "X2.2", "BIN 2 BINDICATOR MOTOR"),
        (270, "X1.3", "A.3", "X2.3", "BIN 3 BINDICATOR MOTOR"),
        (235, "X1.4", "C.1", "X3.1", "GEDGE LOAD CELL UNITS")]
for yy, f1, slot, f2, cap in rows:
    add("jdot", x=640, y=yy)
    add("wire", pts=[[640, yy], [716, yy]])
    add("tagbox", x=734, y=yy, s=f1)
    add("wire", pts=[[752, yy], [790, yy]])
    add("tagbox", x=806, y=yy, s=slot)
    add("wire", pts=[[822, yy], [860, yy]])
    add("tagbox", x=878, y=yy, s=f2)
    add("wire", pts=[[896, yy], [920, yy]])
    add("text", x=926, y=yy - 2.5, s=cap, size=6.5)
# A.4 spare row (stub, as original)
yy = 375
add("wire", pts=[[770, yy], [790, yy]])
add("tagbox", x=806, y=yy, s="A.4")
add("wire", pts=[[822, yy], [860, yy]])
add("tagbox", x=878, y=yy, s="X2.4")
add("text", x=926, y=yy - 2.5, s="(SPARE)", size=6)

add("text", x=40, y=95, size=6.5,
    s="NOTE: CONTROL FUSE SUPPLY SIDE NOT SHOWN ON 1990 ORIGINAL - LEFT ENDS OPEN AS DRAWN (SEE V5, SHEET 2).")

meta = {"sheet": 5, "project": "FLOUR ELECTRICAL SYSTEM",
        "title": ["POWER 2 & CONTROL SUPPLY", "FLOUR PLANT  (ORIG DWG 40632)"],
        "date": "13/7/2026", "rev": "A", "elements": E}
json.dump(meta, open("sheet05.json", "w"), indent=1)
print("sheet05.json elements:", len(E))
