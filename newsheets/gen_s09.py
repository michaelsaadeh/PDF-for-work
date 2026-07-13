#!/usr/bin/env python3
"""Sheet 9 - FLOUR PLANT PLC OUTPUTS 1 (scan p7 / DWG 40636).
AB OMD output module: latched-stop / reset interface to the Ingredients
panel (incl. hand-drawn R1 LY4 24V latching relay mod), pulse units, and
contactor coils with interlock chains. Returns to NEUTRAL (as printed)."""
import json

E = []
def add(t, **kw): E.append(dict(type=t, **kw))

def tag3(x, y, a, b, c):
    """[a]-[b]-[c] tagbox chain at x; returns exit x"""
    add("tagbox", x=x, y=y, s=a)
    add("wire", pts=[[x + 18, y], [x + 46, y]])
    add("tagbox", x=x + 64, y=y, s=b)
    add("wire", pts=[[x + 82, y], [x + 110, y]])
    add("tagbox", x=x + 128, y=y, s=c)
    return x + 146

# ================= top block: latched stop / reset (incl. hand mod R1)
yA, y8, yR1, ySeal, yK4, yK5, yCom = 745, 700, 662, 662, 620, 585, 550
add("text", x=48, y=yA + 8, s="24V SUPPLY", size=7)
add("arrow", x=44, y=yA, dir="left", label="A")
add("wire", pts=[[48, yA], [232, yA]])
add("netlabel", x=120, y=yA, s="3")
add("pb_nc", x=244, y=yA)
add("text", x=244, y=yA - 16, s="LATCHED STOP", size=6, anchor="c")
add("wire", pts=[[252, yA], [420, yA]])
add("netlabel", x=280, y=yA, s="7")
x = tag3(438, yA, "X1.25", "K.1", "X5.1")
add("wire", pts=[[x, yA], [700, yA]])
add("pb_nc", x=712, y=yA)
add("text", x=712, y=yA - 16, s="INGRED PANEL STOP", size=6, anchor="c")
add("wire", pts=[[720, yA], [880, yA], [880, y8]])
# return row 8: back through K.2
add("wire", pts=[[880, y8], [604, y8]])
x = tag3(440, y8, "X1.26", "K.2", "X5.2")   # drawn left-to-right; loop enters from right
add("wire", pts=[[380, y8], [422, y8]])
add("netlabel", x=830, y=y8, s="8")
add("jdot", x=380, y=y8)
add("wire", pts=[[380, y8], [380, ySeal - 30]])
# local RESET pb + R.1 seal, parallel bridges 8 -> 9
add("wire", pts=[[380, yR1], [412, yR1]])
add("pb_no", x=424, y=yR1)
add("text", x=424, y=yR1 - 15, s="RESET", size=6, anchor="c")
add("wire", pts=[[432, yR1], [520, yR1]])
ySl = yR1 - 30
add("jdot", x=380, y=ySl)
add("wire", pts=[[380, ySl], [412, ySl]])
add("c_no", x=424, y=ySl)
add("text", x=424, y=ySl - 14, s="R.1", size=6, anchor="c")
add("wire", pts=[[432, ySl], [520, ySl], [520, yR1]])
add("jdot", x=520, y=yR1)
# node 9 -> R1 coil (hand mod) -> 24V common
add("wire", pts=[[520, yR1], [560, yR1]])
add("netlabel", x=536, y=yR1, s="9")
add("coil", x=585, y=yR1, tag="R1", w=36)
add("text", x=585, y=yR1 - 22, s="LY4 24V (HAND MOD)", size=5.5, anchor="c")
add("wire", pts=[[603, yR1], [640, yR1], [640, yCom]])
add("netlabel", x=628, y=yR1 - 22, s="4")
# remote reset via K.3: parallels bridges between 9-node and 8-loop
yK3 = yR1 + 0
add("wire", pts=[[520, yR1], [520, yK4 + 18]])
add("jdot", x=520, y=yR1)
x = tag3(560, yK4 + 18, "X1.27", "K.3", "X5.3")
add("wire", pts=[[520, yK4 + 18], [542, yK4 + 18]])
add("wire", pts=[[x, yK4 + 18], [750, yK4 + 18]])
add("pb_no", x=762, y=yK4 + 18)
add("text", x=762, y=yK4 + 4, s="RESET (INGRED PANEL)", size=5.5, anchor="c")
add("wire", pts=[[770, yK4 + 18], [880, yK4 + 18], [880, y8]])
add("jdot", x=880, y=y8)
# reset lamps: R.1 (2nd) from supply -> K.4 -> remote lamp -> K.5 -> local lamp -> common
add("jdot", x=140, y=yA)
add("wire", pts=[[140, yA], [140, yK5]])
add("wire", pts=[[140, yK5], [172, yK5]])
add("c_no", x=184, y=yK5)
add("text", x=184, y=yK5 - 14, s="R.1", size=6, anchor="c")
add("wire", pts=[[192, yK5], [260, yK5]])
x = tag3(278, yK5, "X1.28", "K.4", "X5.4")
add("wire", pts=[[x, yK5], [500, yK5]])
add("lamp", x=508, y=yK5)
add("text", x=508, y=yK5 - 20, s="RESET INGRED PANEL", size=5.5, anchor="c")
add("wire", pts=[[516, yK5], [560, yK5]])
x = tag3(578, yK5, "X5.5", "K.5", "X1.29")
add("wire", pts=[[x, yK5], [770, yK5]])
add("lamp", x=778, y=yK5)
add("text", x=778, y=yK5 - 20, s="RESET (LOCAL)", size=5.5, anchor="c")
add("wire", pts=[[786, yK5], [820, yK5], [820, yCom]])
# 24V COMMON row
add("text", x=48, y=yCom + 4, s="24V COMMON", size=7)
add("wire", pts=[[48, yCom], [900, yCom]])
add("netlabel", x=140, y=yCom, s="4")
add("jdot", x=640, y=yCom)
add("jdot", x=820, y=yCom)

# ================= module + output rows
MX, MW = 60, 34
add("box", x=MX, y=88, w=MW, h=420)
add("vtext", x=MX + 22, y=110, s="ALLEN BRADLEY OMD MODULE", size=8)
TXe = MX + MW
XN = 1075                                   # NEUTRAL bus

rows = [
    ("00", "200", None, [], "PULSE UNIT", True),
    ("01", "201", None, [], "PULSE UNIT", True),
    ("02", "202", None, [], "PULSE UNIT", True),
    ("03", "203", "OVERLOAD BLOWER 1", [], ["BLOWER 1 MAIN", "CONTACTOR  C.1"], False),
    ("04", "204", "BLOWER 1 DELTA INTERLOCK", [], ["BLOWER 1 STAR", "CONTACTOR  C.3"], False),
    ("05", "205", "BLOWER 1 STAR INTERLOK", [], ["BLOWER 1 DELTA", "CONTACTOR  C.2"], False),
    ("06", "206", "OVERLOAD BLOWER 2", [], ["BLOWER 2 MAIN", "CONTACTOR  C.4"], False),
    ("07", "207", "BLOWER 2 DELTA INTERLOCK", [], ["BLOWER 2 STAR", "CONTACTOR  C.6"], False),
    ("10", "210", "BLOWER 2 STAR INTERLOCK", [], ["BLOWER 2 DELTA", "CONTACTOR  C.5"], False),
    ("11", "211", "OVERLOAD D/COLLECT 1", [], ["DC FAN BIN 1", "CONTACTOR  C.7"], False),
    ("12", "212", "OVERLOAD D/COLLECT 3", [], ["DC FAN BIN 3", "CONTACTOR  C.8"], False),
    ("13", "213", "OVERLOAD ROTARY SEAL BIN 1/2", [], ["ROTARY SEAL", "CONTACTOR  C.17"], False),
    ("14", "214", "OVERLOAD REDRESSER", [], ["ROTARY SEAL", "CONTACTOR  C.16 (SIC-V9)"], False),
    ("15", "215", "OVERLOAD SCREW FEEDER BIN 2", ["C.16", "C.14"], ["CONTACTOR", ""], False),
    ("16", "216", "OVERLOAD DISHARGER BIN 2", ["C.13"], ["CONTACTOR", ""], False),
    ("17", "217", "OVERLOAD SCREW FEEDER SLOW", ["C.16", "C.11"], ["CONTACTOR", ""], False),
]
y0, pitch = 500, 26
for i, (tn, wn, olcap, extra, load, pulse) in enumerate(rows):
    y = y0 - i * pitch
    add("term", x=TXe, y=y)
    add("text", x=TXe + 8, y=y + 4, s=f"TERM {tn}", size=5.5)
    add("wire", pts=[[TXe + 3.2, y], [230, y]])
    add("netlabel", x=150, y=y, s=wn)
    x = 230
    if pulse:
        # blank fuse - blank slot - blank fuse -> PULSE UNIT
        x = tag3(560, y, " ", " ", " ")
        add("wire", pts=[[230, y], [542, y]])
        add("wire", pts=[[x, y], [780, y]])
        add("text", x=786, y=y - 2.5, s="PULSE UNIT", size=6.5)
        continue
    # overload / interlock contact (caption left, above wire)
    add("text", x=195, y=y + 3.5, s=olcap, size=5.5)
    add("wire", pts=[[230, y], [549, y]])
    x = 549
    add("c_no", x=x + 11, y=y)
    x += 22
    add("wire", pts=[[x, y], [x + 18, y]])
    x += 18
    for tagc in extra:
        add("c_no", x=x + 11, y=y)
        add("text", x=x + 11, y=y + 9, s=tagc, size=5.5, anchor="c")
        x += 22
        add("wire", pts=[[x, y], [x + 16, y]])
        x += 16
    add("wire", pts=[[x, y], [828, y]])
    lines = [s for s in load if s]
    add("box", x=828, y=y - 10, w=132, h=20, lines=lines, size=5.5)
    add("wire", pts=[[960, y], [XN, y]])
    add("jdot", x=XN, y=y)

add("wire", pts=[[XN, y0 - 3 * pitch], [XN, y0 - 15 * pitch]])
add("wire", pts=[[XN, y0 - 9 * pitch], [XN + 40, y0 - 9 * pitch]])
add("text", x=XN + 44, y=y0 - 9 * pitch - 2.5, s="NEUTRAL", size=6.5)

add("text", x=48, y=95, size=6.5,
    s="NOTE: TOP BLOCK INCORPORATES THE HAND-DRAWN (PEN) LATCHING RELAY R1 MODIFICATION FROM THE 1990 ORIGINAL - SEE ALSO SHEET 11.")

meta = {"sheet": 9, "project": "FLOUR ELECTRICAL SYSTEM",
        "title": ["PLC OUTPUTS 1", "FLOUR PLANT  (ORIG DWG 40636)"],
        "date": "13/7/2026", "rev": "A", "elements": E}
json.dump(meta, open("sheet09.json", "w"), indent=1)
print("sheet09.json elements:", len(E))
