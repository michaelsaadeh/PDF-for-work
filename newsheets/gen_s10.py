#!/usr/bin/env python3
"""Sheet 10 - FLOUR PLANT PLC OUTPUTS 2 (scan p8 / DWG 40637).
AB OMD module #2: screw feeder / discharge contactor coils with aux &
overload interlocks, overload-fault lamp, glycol relays 1-8. -> NEUTRAL."""
import json

E = []
def add(t, **kw): E.append(dict(type=t, **kw))

MX, MW = 60, 34
add("box", x=MX, y=110, w=MW, h=600)
add("vtext", x=MX + 22, y=180, s="ALLEN BRADLEY OMD MODULE", size=8)
TXe = MX + MW
XN = 1085
XCOIL = 830

def contact(x, y, tag, cap=None):
    add("c_no", x=x + 11, y=y)
    add("text", x=x + 11, y=y + 9, s=tag, size=5.5, anchor="c")
    if cap:
        add("text", x=x + 11, y=y + 18, s=cap, size=5.5, anchor="c")
    return x + 22

def coilbox(y, lines):
    add("box", x=XCOIL, y=y - 11, w=140, h=22, lines=lines, size=6)
    add("wire", pts=[[XCOIL + 140, y], [XN, y]])
    add("jdot", x=XN, y=y)

y0, pitch = 680, 34
def rowterm(i, tn, wn=None):
    y = y0 - i * pitch
    add("term", x=TXe, y=y)
    add("text", x=TXe + 8, y=y + 4, s=f"TERM {tn}", size=5.5)
    if wn:
        add("netlabel", x=126, y=y, s=wn)
    return y

# row 00: OVERLOAD C11 -> C16 AUX -> AUX C10 -> C11 coil
y = rowterm(0, "00", "400")
add("wire", pts=[[TXe + 3.2, y], [200, y]])
x = contact(200, y, "OVERLOAD", "C11")
add("wire", pts=[[x, y], [x + 40, y]]); add("netlabel", x=x + 6, y=y, s="400A")
x = contact(x + 40, y, "C16", "AUX")
add("wire", pts=[[x, y], [x + 40, y]]); add("netlabel", x=x + 6, y=y, s="400B")
x = contact(x + 40, y, "AUX", "C10")
add("wire", pts=[[x, y], [XCOIL, y]]); add("netlabel", x=x + 6, y=y, s="400C")
coilbox(y, ["SCREW FEEDER", "CONTACTOR C11"])

# row 01: AUX C11 -> C10 -> C11A coil
y = rowterm(1, "01", "401")
add("wire", pts=[[TXe + 3.2, y], [200, y]])
x = contact(200, y, "AUX", "C11")
add("wire", pts=[[x, y], [x + 60, y]]); add("netlabel", x=x + 8, y=y, s="401A")
x = contact(x + 60, y, "C10")
add("wire", pts=[[x, y], [XCOIL, y]]); add("netlabel", x=x + 8, y=y, s="401B")
coilbox(y, ["SCREW FEEDER", "CONTACTOR C11A"])

# rows 02/03 unused
for i, tn in ((2, "02"), (3, "03")):
    rowterm(i, tn)

# row 04: OVERLOAD C9 -> [C10 || C11] -> C9 coil
y = rowterm(4, "04", "404")
add("wire", pts=[[TXe + 3.2, y], [200, y]])
x = contact(200, y, "OVERLOAD", "C9")
add("wire", pts=[[x, y], [430, y]]); add("netlabel", x=x + 8, y=y, s="404A")
add("jdot", x=430, y=y)
x2 = contact(442, y, "C10")
add("jdot", x=x2 + 22, y=y)
yb = y + 22
add("wire", pts=[[430, y], [430, yb], [442, yb]])
add("c_no", x=453, y=yb)
add("text", x=453, y=yb + 9, s="C11", size=5.5, anchor="c")
add("wire", pts=[[464, yb], [x2 + 22, yb], [x2 + 22, y]])
add("wire", pts=[[x2 + 22, y], [XCOIL, y]]); add("netlabel", x=x2 + 34, y=y, s="404B")
coilbox(y, ["BIN 1 DISCH", "CONTACTOR C9"])

# row 05: OVERLOAD -> C20 coil
y = rowterm(5, "05", "405")
add("wire", pts=[[TXe + 3.2, y], [340, y]])
x = contact(340, y, "OVERLOAD")
add("wire", pts=[[x, y], [XCOIL, y]]); add("netlabel", x=x + 8, y=y, s="405A")
coilbox(y, ["BIN 3 ROT/SEAL", "CONTACTOR C20"])

# row 06: OVERLOAD -> C20 -> C19 coil
y = rowterm(6, "06", "406")
add("wire", pts=[[TXe + 3.2, y], [200, y]])
x = contact(200, y, "OVERLOAD")
add("wire", pts=[[x, y], [x + 60, y]]); add("netlabel", x=x + 8, y=y, s="406A")
x = contact(x + 60, y, "C20")
add("wire", pts=[[x, y], [XCOIL, y]]); add("netlabel", x=x + 8, y=y, s="406B")
coilbox(y, ["SCREW FEEDER", "CONTACTOR C19"])

# row 07: OVERLOAD -> C19 -> C18 coil
y = rowterm(7, "07", "407")
add("wire", pts=[[TXe + 3.2, y], [200, y]])
x = contact(200, y, "OVERLOAD")
add("wire", pts=[[x, y], [x + 60, y]]); add("netlabel", x=x + 8, y=y, s="407A")
x = contact(x + 60, y, "C19")
add("wire", pts=[[x, y], [XCOIL, y]]); add("netlabel", x=x + 8, y=y, s="407B")
coilbox(y, ["BIN 3 DISCH", "CONTACTOR C18"])

# row 10: overload fault lamp
y = rowterm(8, "10", "410")
add("wire", pts=[[TXe + 3.2, y], [500, y]])
add("lamp", x=508, y=y)
add("text", x=508, y=y + 14, s="OVERLOAD FAULT", size=6, anchor="c")
add("wire", pts=[[516, y], [XN, y]])
add("jdot", x=XN, y=y)

# rows 11-17 + blank: glycol relays 1-8
for k in range(8):
    tn = ["11", "12", "13", "14", "15", "16", "17", ""][k]
    y = rowterm(9 + k, tn)
    add("wire", pts=[[TXe + 3.2, y], [XCOIL, y]])
    coilbox(y, ["GLYCOL RELAY", f"No {k + 1}"])

# NEUTRAL bus
ytop, ybot = y0, y0 - 16 * pitch
add("wire", pts=[[XN, ytop], [XN, ybot]])
add("wire", pts=[[XN, 420], [XN + 36, 420]])
add("text", x=XN + 40, y=417.5, s="NEUTRAL", size=6.5)

meta = {"sheet": 10, "project": "FLOUR ELECTRICAL SYSTEM",
        "title": ["PLC OUTPUTS 2", "FLOUR PLANT  (ORIG DWG 40637)"],
        "date": "13/7/2026", "rev": "A", "elements": E}
json.dump(meta, open("sheet10.json", "w"), indent=1)
print("sheet10.json elements:", len(E))
