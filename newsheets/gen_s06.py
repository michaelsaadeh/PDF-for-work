#!/usr/bin/env python3
"""Sheet 6 - FLOUR PLANT ANALOGUE INPUTS, BIN WEIGHING (scan p4 / DWG 40633).
Analogue module TERM 01-21; pairs via [B.n] terminals and screened CABLE B
to the Gedge bin-weight 4-20mA signals."""
import json

E = []
def add(t, **kw): E.append(dict(type=t, **kw))

# module outline
MX, MW = 150, 150
MY0, MY1 = 120, 760
add("box", x=MX, y=MY0, w=MW, h=MY1 - MY0)
add("vtext", x=MX + 28, y=330, s="ANALOGUE  MODULE", size=10)

TX = MX + MW                     # terminal edge
PITCH = 29
terms = {}
for i in range(21):
    n = i + 1
    y = 730 - i * PITCH
    terms[n] = y
    add("term", x=TX, y=y)
    add("text", x=TX - 12, y=y - 2.5, s=f"TERM {n:02d}", size=6.5, anchor="r")

XB = 560                         # B.n tagbox column
XS = 640                         # screen line
XC = 720                         # caption boxes
pairs = [(1, 2, "B.1", "B.2", ["BIN 1 WEIGHT", "SIGNAL 4-20mA", "FROM GEDGE SYSTEM"]),
         (3, 4, "B.3", "B.4", ["BIN 2 WEIGHT", "SIGNAL 4-20mA", "FROM GEDGE SYSTEM"]),
         (6, 7, "B.5", "B.6", ["BIN 3 WEIGHT", "SIGNAL 4-20mA", "FROM GEDGE SYSTEM"])]
for t1, t2, b1, b2, cap in pairs:
    y1, y2 = terms[t1], terms[t2]
    for tt, bb in ((t1, b1), (t2, b2)):
        yy = terms[tt]
        add("wire", pts=[[TX + 3.2, yy], [XB - 16, yy]])
        add("tagbox", x=XB, y=yy, s=bb)
        add("wire", pts=[[XB + 16, yy], [XC, yy]])
    add("screen", x=XS, y0=y2 - 5, y1=y1 + 5)
    mid = (y1 + y2) / 2
    add("box", x=XC, y=mid - 22, w=170, h=44, lines=cap, size=6.5)

add("text", x=XS, y=756, s="CABLE B", size=7, anchor="c")
add("text", x=TX + 16, y=terms[5] - 2.5, s="NOT USED", size=6.5)
add("text", x=TX + 16, y=terms[20] - 2.5, s="MODULE COMMON", size=6.5)
add("text", x=TX + 16, y=terms[21] - 2.5, s="MODULE COMMON", size=6.5)
add("note", x=XS - 60, y=170, size=7, dy=11, lines=[
    "SCREENED CABLE", "EARTHED AT", "MAIN PANEL ONLY"])

E[:] = [e for e in E if e is not None]
meta = {"sheet": 6, "project": "FLOUR ELECTRICAL SYSTEM",
        "title": ["ANALOGUE INPUTS - BIN WEIGHING", "FLOUR PLANT  (ORIG DWG 40633)"],
        "date": "13/7/2026", "rev": "A", "elements": E}
json.dump(meta, open("sheet06.json", "w"), indent=1)
print("sheet06.json elements:", len(E))
