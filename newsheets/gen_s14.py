#!/usr/bin/env python3
"""Sheet 14 - INGREDIENTS POWER 2 & CONTROL SUPPLY (scan p10 / DWG 4069-2).
Source data: approved inventory_p10.md worked example. C9-C11 starters,
15A socket/strip-light fuse, 240/110 TX + AB PSU, control power switch,
230/24V 150VA TX, digital preset counter, R-2 counter relay, A/B/C 24V COM."""
import json

E = []
def add(t, **kw): E.append(dict(type=t, **kw))

# ---- power: R/W/B busbars + 3 starter drops
YR, YW, YB = 762, 750, 738
for yy, lbl in zip((YR, YW, YB), ("R", "W", "B")):
    add("arrow", x=40, y=yy, dir="left", label="", ref=None)
    add("wire", pts=[[44, yy], [400, yy]])
    add("netlabel", x=48, y=yy, s=lbl)
add("text", x=44, y=778, s="FROM SHEET 13 (13.A12)", size=6)

rows = [("C9", "TBC", "TBC", "INCORPORATOR #3"),
        ("C10", "TBC", "TBC", "INCORPORATOR #4"),
        ("C11", "5A", "3KW", "DUST COLLECTOR FAN")]
for k, (tag, olv, kw_, name) in enumerate(rows):
    xc = 140 + k * 112
    xs = [xc - 11, xc, xc + 11]
    for x, yy in zip(xs, (YR, YW, YB)):
        add("jdot", x=x, y=yy)
        add("wire", pts=[[x, yy], [x, 664]])
    add("box", x=xc - 24, y=653, w=48, h=22, lines=["KT3-25"], size=6)
    add("text", x=xc, y=640, s=olv, size=6, anchor="c")
    for x in xs:
        add("wire", pts=[[x, 653], [x, 606]])
    for x in xs:
        add("vc_no", x=x, y=590)
    add("wire", pts=[[xs[0] - 4, 590], [xs[2] + 4, 590]], dashed=True)
    add("text", x=xs[2] + 4, y=600, s=tag, size=6.5)
    add("text", x=xc, y=616, s="CA3-16", size=5.5, anchor="c")
    for x in xs:
        add("wire", pts=[[x, 583], [x, 540]])
    add("box", x=xc - 22, y=498, w=44, h=42, lines=[], size=6)
    add("text", x=xc, y=488, s="ISOLATOR", size=5.5, anchor="c")
    add("wire", pts=[[xc, 498], [xc, 474]])
    add("motor", x=xc, y=458, tag="M", r=16)
    add("text", x=xc, y=432, s=kw_, size=6, anchor="c")
    add("text", x=xc, y=420, s=name, size=6, anchor="c")

# ---- control section: R-phase rail drop at x=450, N rail at x=1120
XRD, XN = 450, 1120
add("jdot", x=XRD, y=YR)
add("wire", pts=[[XRD, YR], [XRD, 180]])
add("netlabel", x=XRD + 4, y=716, s="R")
add("wire", pts=[[XN, 690], [XN, 130]])
add("text", x=XN + 6, y=694, s="N", size=8)

# fuse 15A -> socket + strip light -> N
y = 660
add("jdot", x=XRD, y=y)
add("wire", pts=[[XRD, y], [500, y]])
add("text", x=505, y=y + 10, s="FUSE 15A", size=6.5)
add("tagbox", x=516, y=y, s="3")
add("wire", pts=[[532, y], [600, y]])
add("jdot", x=560, y=y)
add("socket", x=610, y=y)
add("wire", pts=[[620, y], [XN, y]])
add("jdot", x=XN, y=y)
ysl = y - 36
add("wire", pts=[[560, y], [560, ysl], [600, ysl]])
add("box", x=600, y=ysl - 8, w=100, h=16, lines=["STRIP LIGHT"], size=6)
add("wire", pts=[[700, ysl], [XN, ysl]])
add("jdot", x=XN, y=ysl)

# control fuse #2 -> 240/110 TX -> N ; secondary -> AB PSU -> earth
y = 570
add("jdot", x=XRD, y=y)
add("wire", pts=[[XRD, y], [500, y]])
add("text", x=490, y=y + 10, s="CONTROL FUSE #2", size=6.5)
add("tagbox", x=516, y=y, s="2")
add("wire", pts=[[532, y], [620, y]])
add("netlabel", x=545, y=y, s="5")
add("winding", x0=620, x1=690, y=y, n=5)
add("wire", pts=[[690, y], [XN, y]])
add("jdot", x=XN, y=y)
add("core", x0=616, x1=694, y1=y - 8, y2=y - 12)
ysec = y - 22
add("winding", x0=620, x1=690, y=ysec, n=5)
add("text", x=600, y=ysec - 16, s="240/110 TRANSFORMER", size=6)
add("wire", pts=[[690, ysec], [790, ysec]])
add("netlabel", x=700, y=ysec, s="2")
add("box", x=790, y=ysec - 20, w=110, h=40, lines=["ALLEN BRADLEY", "PSU"], size=6.5)
add("wire", pts=[[900, ysec], [940, ysec], [940, ysec - 24]])
add("earth", x=940, y=ysec - 24)
add("wire", pts=[[620, ysec], [600, ysec], [600, ysec]])

# control fuse #1 -> control power switch (2 pole) ; counter; 230/24 TX
y = 440
add("jdot", x=XRD, y=y)
add("wire", pts=[[XRD, y], [500, y]])
add("text", x=490, y=y + 10, s="CONTROL FUSE #1", size=6.5)
add("tagbox", x=516, y=y, s="1")
add("wire", pts=[[532, y], [620, y]])
add("netlabel", x=545, y=y, s="6")
add("jdot", x=580, y=y)
add("c_no", x=632, y=y)                      # pole 1: 6 -> 6E
y2 = y - 34
add("c_no", x=632, y=y2)                     # pole 2: 3 -> 3
add("wire", pts=[[632, y - 7], [632, y2 + 13]], dashed=True)
add("text", x=560, y=y + 24, s="CONTROL POWER SWITCH", size=6)
add("netlabel", x=648, y=y, s="6E")
add("netlabel", x=598, y=y2, s="3")
add("netlabel", x=648, y=y2, s="3")
# wire 6 branch -> digital preset counter -> N
add("wire", pts=[[580, y], [580, 372], [700, 372]])
add("netlabel", x=590, y=372, s="6")
add("box", x=700, y=364, w=130, h=16, lines=["DIGITAL PRESET COUNTER"], size=5.5)
add("wire", pts=[[830, 372], [XN, 372]])
add("jdot", x=XN, y=372)
# 6E -> fuse 4 -> 230/24 TX -> N ; pole2 wire 3 from/to B bus
add("wire", pts=[[640, y], [700, y]])
add("tagbox", x=716, y=y, s="4")
add("wire", pts=[[732, y], [800, y]])
add("winding", x0=800, x1=870, y=y, n=5)
add("wire", pts=[[870, y], [XN, y]])
add("jdot", x=XN, y=y)
add("core", x0=796, x1=874, y1=y - 8, y2=y - 12)
ys24 = y - 22
add("winding", x0=800, x1=870, y=ys24, n=5)
add("text", x=790, y=ys24 - 16, s="230/24 VOLT 150VA/XFORMER", size=6)
# 24V secondary: left end -> wire 3 (B), right end -> wire 4 (C)
add("wire", pts=[[800, ys24], [770, ys24], [770, 250]])
add("netlabel", x=776, y=300, s="3")
add("wire", pts=[[870, ys24], [900, ys24], [900, 250]])
add("netlabel", x=906, y=300, s="4")
# pole2 (wire 3) connects to the 24V "3" net
add("wire", pts=[[640, y2], [770, y2]])
# switch pole 2 input side from 6E? original: pole2 switches wire 3 leg
add("wire", pts=[[624, y2], [610, y2], [610, 250]])

# A/B/C 24V COM arrows
add("text", x=610, y=214, s="6E", size=6)
add("text", x=770, y=214, s="3", size=6)
add("text", x=900, y=214, s="4", size=6)
add("vtext", x=602, y=232, s="RED", size=5.5)
add("vtext", x=762, y=232, s="BROWN", size=5.5)
add("vtext", x=892, y=232, s="BLACK", size=5.5)
for x, lbl in ((610, "A"), (770, "B"), (900, "C")):
    add("wire", pts=[[x, 250], [x, 208]])
    add("arrow", x=x, y=206, dir="down", label=lbl, ref="16.G1")
add("text", x=755, y=178, s="24V COM", size=7)

# counter output -> R-2 coil ; R-3 seal (counter reset)
yco = 300
# feed from wire 3 net (vertical at 770): tap at yco
add("jdot", x=770, y=yco)
add("wire", pts=[[770, yco], [480, yco]])
add("text", x=478, y=yco + 10, s="COUNTER OUTPUT", size=6)
add("c_no", x=466, y=yco)
add("wire", pts=[[458, yco], [430, yco]])
add("netlabel", x=436, y=yco, s="3B")
add("coil", x=404, y=yco, tag="R-2", w=40)
add("text", x=404, y=yco - 22, s="LY2-24V/AC", size=5.5, anchor="c")
add("wire", pts=[[384, yco], [340, yco], [340, 130], [XN, 130]])
add("netlabel", x=350, y=130, s="N")
# R-3 parallel contact (counter reset)
yr3 = yco - 30
add("jdot", x=500, y=yco)
add("wire", pts=[[500, yco], [500, yr3], [478, yr3]])
add("c_no", x=466, y=yr3)
add("text", x=466, y=yr3 - 14, s="R-3", size=5.5, anchor="c")
add("text", x=466, y=yr3 - 24, s="COUNTER RESET", size=5.5, anchor="c")
add("wire", pts=[[454, yr3], [430, yr3], [430, yco]])
add("jdot", x=430, y=yco)

E[:] = [e for e in E if e is not None]
meta = {"sheet": 14, "project": "FLOUR ELECTRICAL SYSTEM",
        "title": ["POWER 2 & CONTROL SUPPLY", "INGREDIENTS SYSTEM  (ORIG DWG 4069-2)"],
        "date": "13/7/2026", "rev": "A", "elements": E}
json.dump(meta, open("sheet14.json", "w"), indent=1)
print("sheet14.json elements:", len(E))
