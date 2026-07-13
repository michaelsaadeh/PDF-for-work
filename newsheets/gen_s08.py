#!/usr/bin/env python3
"""Sheet 8 - FLOUR PLANT PLC INPUTS 2 (scan p6 / DWG 40635).
IND input module #2: contactor status contacts to 24VAC feed A."""
import json

E = []
def add(t, **kw): E.append(dict(type=t, **kw))

MX, MW = 150, 130
add("box", x=MX, y=180, w=MW, h=560)
add("vtext", x=MX + 30, y=280, s="IND  INPUT  MODULE", size=10)
TXe = MX + MW
XBUS = 860

for i in range(4):                       # NOT USED bank
    add("term", x=TXe, y=700 - i * 16)
add("text", x=TXe + 10, y=676, s="NOT USED", size=6)

rows = [("00", "300", "C5",  "BLOWER 2 DELTA ON"),
        ("01", "301", "C4",  "BLOWER 2 STAR ON"),
        ("02", "302", "C12", "BLOWER 2 MAIN ON"),
        ("03", "303", "C9",  "BIN 2 DISCHARGER"),
        ("04", "304", "C18", "BIN 1 DISCHARGER"),
        ("05", "305", None,  "BIN 3 DISCHARGER")]
y0, pitch = 600, 40
for i, (tn, wn, tag, cap) in enumerate(rows):
    y = y0 - i * pitch
    add("term", x=TXe, y=y)
    add("text", x=TXe - 8, y=y - 2.5, s=f"TERM {tn}", size=6, anchor="r")
    add("wire", pts=[[TXe + 3.2, y], [549, y]])
    add("netlabel", x=330, y=y, s=wn)
    add("c_no", x=560, y=y)
    if tag:
        add("text", x=560, y=y + 10, s=tag, size=6, anchor="c")
    add("text", x=584, y=y + 10, s=cap, size=6)
    add("wire", pts=[[571, y], [XBUS, y]])
    add("jdot", x=XBUS, y=y)

# unused terms 06,07,10-17
unused = ["06", "07", "10", "11", "12", "13", "14", "15", "16", "17"]
for i, tn in enumerate(unused):
    y = y0 - 6 * pitch - i * 24
    if y < 190: break
    add("term", x=TXe, y=y)
    add("text", x=TXe - 8, y=y - 2.5, s=f"TERM {tn}", size=6, anchor="r")

add("wire", pts=[[XBUS, y0], [XBUS, 160]])
add("arrow", x=XBUS, y=158, dir="down", label="A  24VAC FEED", ref="5.F5")

meta = {"sheet": 8, "project": "FLOUR ELECTRICAL SYSTEM",
        "title": ["PLC INPUTS 2", "FLOUR PLANT  (ORIG DWG 40635)"],
        "date": "13/7/2026", "rev": "A", "elements": E}
json.dump(meta, open("sheet08.json", "w"), indent=1)
print("sheet08.json elements:", len(E))
