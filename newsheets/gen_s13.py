#!/usr/bin/env python3
"""Sheet 13 - INGREDIENTS POWER, MOTOR STARTERS 1 (scan p9 / DWG 4069-1).
Mainswitch -> R/W/B busbars -> 8 DOL starters (KT3-25 + CA3-16 + isolator):
pumps, augers, sifters, incorporators 1-2. Rails continue to sheet 14."""
import json

E = []
def add(t, **kw): E.append(dict(type=t, **kw))

YR, YW, YB = 762, 750, 738
add("text", x=38, y=772, s="MAINSWITCH", size=7)
for yy, lbl in zip((YR, YW, YB), ("R", "W", "B")):
    add("wire", pts=[[38, yy], [96, yy]])
    add("c_no", x=104, y=yy)
    add("wire", pts=[[112, yy], [1076, yy]])
    add("netlabel", x=122, y=yy, s=lbl)
    add("arrow", x=1080, y=yy, dir="right", label=lbl, ref="14.A1")
add("wire", pts=[[104, YB + 5], [104, YR + 9]], dashed=True)

add("header", x=300, y=712, s="OVERLOADS", size=8)
add("header", x=440, y=712, s="CONTACTORS", size=8)

rows = [
    ("C1", "4.8",  "2.2KW", "PUMP #1"),
    ("C2", "4.8",  "2.2KW", "PUMP #2"),
    ("C3", "3.0",  "1.1KW", "AUGER #1"),
    ("C4", "3.0",  "1.1KW", "AUGER #2"),
    ("C5", "0.45", ".25KW", "SIFTER #1"),
    ("C6", "0.45", ".25KW", "SIFTER #2"),
    ("C7", "TBC",  "5.5KW", "INCORPORATOR #1"),
    ("C8", "TBC",  "5.5KW", "INCORPORATOR #2"),
]
for k, (tag, olv, kw_, name) in enumerate(rows):
    xc = 175 + k * 118
    xs = [xc - 11, xc, xc + 11]
    for x, yy in zip(xs, (YR, YW, YB)):
        add("jdot", x=x, y=yy)
        add("wire", pts=[[x, yy], [x, 660]])
    add("box", x=xc - 24, y=649, w=48, h=22, lines=["KT3-25"], size=6)
    add("text", x=xc, y=636, s=olv, size=6, anchor="c")
    for x in xs:
        add("wire", pts=[[x, 649], [x, 600]])
    for x in xs:
        add("vc_no", x=x, y=584)
    add("wire", pts=[[xs[0] - 4, 584], [xs[2] + 4, 584]], dashed=True)
    add("text", x=xs[2] + 4, y=594, s=tag, size=6.5)
    add("text", x=xc, y=610, s="CA3-16", size=5.5, anchor="c")
    for x in xs:
        add("wire", pts=[[x, 577], [x, 520]])
    add("box", x=xc - 22, y=478, w=44, h=42, lines=[], size=6)
    add("text", x=xc, y=468, s="ISOLATOR", size=5.5, anchor="c")
    add("wire", pts=[[xc, 478], [xc, 452]])
    add("motor", x=xc, y=436, tag="M", r=16)
    add("text", x=xc, y=410, s=kw_, size=6, anchor="c")
    add("text", x=xc, y=398, s=name, size=6, anchor="c")

E[:] = [e for e in E if e is not None]
meta = {"sheet": 13, "project": "FLOUR ELECTRICAL SYSTEM",
        "title": ["POWER - MOTOR STARTERS 1", "INGREDIENTS SYSTEM  (ORIG DWG 4069-1)"],
        "date": "13/7/2026", "rev": "A", "elements": E}
json.dump(meta, open("sheet13.json", "w"), indent=1)
print("sheet13.json elements:", len(E))
