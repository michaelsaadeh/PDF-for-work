#!/usr/bin/env python3
"""Sheet 7 - FLOUR PLANT PLC INPUTS 1 (scan p5 / DWG 40634).
IND input module TERM 00-17 (octal), fused rack rows to field switches,
E-stop relay + contactor status contacts, overload-tripped parallel bank,
all returning to the switched 24V AC feed A."""
import json

E = []
def add(t, **kw): E.append(dict(type=t, **kw))

# ---- module (left)
MX, MW = 120, 130
add("box", x=MX, y=100, w=MW, h=660)
add("vtext", x=MX + 30, y=250, s="IND  INPUT  MODULE", size=10)
TXe = MX + MW

XBUS = 820                        # 24VAC feed A bus
def tags(y, f1, slot, f2):
    """X1.n - [slot] - second-fuse chain starting at x=420"""
    add("tagbox", x=438, y=y, s=f1)
    add("wire", pts=[[456, y], [488, y]])
    add("tagbox", x=504, y=y, s=slot)
    if f2 is None:                    # no second fuse at all (feed rows 1-2)
        return 520
    add("wire", pts=[[520, y], [552, y]])
    add("tagbox", x=568, y=y, s=f2 or " ")
    return 586

def sw(x, y, label=None):
    add("c_no", x=x + 11, y=y)
    if label:
        add("text", x=x + 11, y=y + 10, s=label, size=5.5, anchor="c")
    return x + 22

# ---- top: unswitched 24V AC feeds to remote racks
feeds = [(740, "X1.24", "G.2", None), (712, "X1.22", "H.2", None),
         (684, "X1.17", "J.1", "X4.1"), (656, "X1.11", "A.5", "X2.5")]
for y, f1, slot, f2 in feeds:
    add("text", x=330, y=y - 2.5, s="24V AC FEED", size=6.5)
    add("wire", pts=[[408, y], [420, y]])
    xe = tags(y, f1, slot, f2)
    add("wire", pts=[[xe, y], [700, y]])
    add("text", x=704, y=y - 2.5, s="TO REMOTE RACK", size=5.5)

# ---- NOT USED terms
for i in range(4):
    y = 622 - i * 16
    add("term", x=TXe, y=y)
add("text", x=TXe + 10, y=596, s="NOT USED", size=6)

# ---- input rows
rows = [
    ("00", "100", "X1.12", "A.6", "X2.6",  [(None, "BIN 1 HI LEVEL")]),
    ("01", "101", "X1.13", "A.7", "X2.7",  [(None, "BIN 2 HI LEVEL")]),
    ("02", "102", "X1.14", "A.8", "X2.8",  [(None, "BIN 3 HI LEVEL")]),
    ("03", "103", "X1.15", "A.9", "X2.9",  [(None, "TUBE SELECTOR POS BIN 1")]),
    ("04", "104", "X1.16", "A.10", "X2.10", [(None, "TUBE SELECTOR POS BIN 2")]),
    ("05", "105", "X1.18", "J.2", "",      [(None, "HOSE MICROSW BIN 1")]),
    ("06", "106", "X1.19", "J.3", "",      [(None, "HOSE MICROSW BIN 2")]),
    ("07", "107", "X1.20", "J.4", "",      [(None, "HOSE MICROSW BIN 3")]),
    ("10", "110", "X1.21", "H.1", "",      [("FLOUR", None), (None, "BLOWER 1 PRESS SW")]),
    ("11", "111", "X1.23", "G.1", "",      [(None, "BLOWER 2 PRESS SW"), ("MEAL", None)]),
]
y0, pitch = 560, 26
for i, (tn, wn, f1, slot, f2, sws) in enumerate(rows):
    y = y0 - i * pitch
    add("term", x=TXe, y=y)
    add("text", x=TXe - 8, y=y - 2.5, s=f"TERM {tn}", size=6, anchor="r")
    add("wire", pts=[[TXe + 3.2, y], [420, y]])
    add("netlabel", x=270, y=y, s=wn)
    xe = tags(y, f1, slot, f2)
    x = xe
    add("wire", pts=[[x, y], [640, y]])
    x = 640
    for lbl, cap in sws:
        x2 = sw(x, y, lbl or cap)
        add("wire", pts=[[x2, y], [x2 + 20, y]])
        x = x2 + 20
    add("wire", pts=[[x, y], [XBUS, y]])
    add("jdot", x=XBUS, y=y)

# ---- status rows (module side only; contacts near bus)
srows = [("12", "112", "R.1", "EMERGENCY STOP RELAY"),
         ("13", "113", None, "OVERLOAD TRIPPED"),
         ("14", "114", "C.3", "BLOWER 1 STAR ON"),
         ("15", "115", "C.2", None),
         ("16", "116", "C.1", None),
         ("17", "117", "C.6", None)]
ys0 = y0 - 10 * pitch
for i, (tn, wn, tag, cap) in enumerate(srows):
    y = ys0 - i * pitch
    add("term", x=TXe, y=y)
    add("text", x=TXe - 8, y=y - 2.5, s=f"TERM {tn}", size=6, anchor="r")
    add("netlabel", x=270, y=y, s=wn)
    if tag:                                   # contact row
        add("wire", pts=[[TXe + 3.2, y], [489, y]])
        add("c_no", x=500, y=y)
        add("text", x=500, y=y + 10, s=tag, size=6, anchor="c")
        if cap:
            add("text", x=524, y=y + 10, s=cap, size=6)
        add("wire", pts=[[511, y], [XBUS, y]])
        add("jdot", x=XBUS, y=y)
    else:                                     # overload tripped row -> bank
        add("wire", pts=[[TXe + 3.2, y], [850, y]])
        add("text", x=460, y=y + 5, s=cap, size=6)

# ---- overload bank: 13 parallel contacts between TERM13 net and A bus
yb = ys0 - 1 * pitch                          # term 13 y
BL, BR = 850, 1000
ols = ["C1", "C4", "C7", "C8", "C9", "C10", "C20",
       "C11", "C12", "C16", "C17", "C18", "C19"]
ytop, p2 = yb, 21
add("wire", pts=[[BL, yb], [BL, yb + (len(ols) - 1) * p2]])
add("wire", pts=[[BR, yb], [BR, yb + (len(ols) - 1) * p2]])
for k, tag in enumerate(ols):
    yy = yb + k * p2
    if k:
        add("jdot", x=BL, y=yy)
        add("jdot", x=BR, y=yy) if k != len(ols) - 1 else None
    add("wire", pts=[[BL, yy], [908, yy]])
    add("c_no", x=919, y=yy)
    add("text", x=919, y=yy + 6.5, s=f"OVERLOAD {tag}", size=5, anchor="c")
    add("wire", pts=[[930, yy], [BR, yy]])
# bank output joins A bus at top (term13 row already at bus level? no - tie at yb)

# ---- A bus + feed arrow
ybus_top, ybus_bot = 560, 120
add("wire", pts=[[XBUS, ybus_top], [XBUS, ybus_bot]])
add("arrow", x=XBUS, y=ybus_bot - 2, dir="down", label="A  24VAC FEED", ref="5.F5")
# bank right bus ties down to the A bus
add("wire", pts=[[BR, yb], [BR, 150], [XBUS, 150]])
add("jdot", x=XBUS, y=150)
add("jdot", x=BR, y=yb)

E[:] = [e for e in E if e is not None]
meta = {"sheet": 7, "project": "FLOUR ELECTRICAL SYSTEM",
        "title": ["PLC INPUTS 1", "FLOUR PLANT  (ORIG DWG 40634)"],
        "date": "13/7/2026", "rev": "A", "elements": E}
json.dump(meta, open("sheet07.json", "w"), indent=1)
print("sheet07.json elements:", len(E))
