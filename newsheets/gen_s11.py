#!/usr/bin/env python3
"""Sheet 11 - FLOUR PLANT E-STOP CIRCUIT (2020 addendum, scan p24 hand-drawn).
'ESTOP CIRCUIT FLOUR SYSTEM' - DS 06/11/20. Wire numbers match the pen
modification on sheet 9 (3/4/7/8/9) and PLC input 112 on sheet 7."""
import json

E = []
def add(t, **kw): E.append(dict(type=t, **kw))
Y4 = 200                                   # 24V common rail (net 4)

# row 1: supply -> tranny -> fuse -> control switch -> panel stop -> 7
y = 690
add("text", x=60, y=y - 2.5, s="240V~", size=7)
add("wire", pts=[[100, y], [150, y]])
add("box", x=150, y=y - 22, w=80, h=44, lines=["TRANNY", "(CONTROL TX)"], size=6)
add("wire", pts=[[230, y], [320, y]])
add("netlabel", x=250, y=y, s="35")
add("text", x=250, y=y + 12, s="WHITE - TOP OF FUSE", size=5.5)
add("hfuse", x=337, y=y, label="35")
add("wire", pts=[[354, y], [420, y]])
add("c_no", x=432, y=y)
add("text", x=432, y=y - 16, s="CONTROL SWITCH", size=6, anchor="c")
add("wire", pts=[[440, y], [540, y]])
add("netlabel", x=470, y=y, s="3")
add("jdot", x=520, y=y)
add("pb_nc", x=552, y=y)
add("text", x=552, y=y - 16, s="PANEL STOP", size=6, anchor="c")
add("wire", pts=[[560, y], [700, y]])
add("netlabel", x=600, y=y, s="7")
add("jdot", x=640, y=y)
add("arrow", x=704, y=y, dir="right", label="7", ref="9.A3")
# panel stop indication lamp: 7 -> lamp -> 4
add("wire", pts=[[640, y], [640, 620], [700, 620]])
add("lamp", x=708, y=620)
add("wire", pts=[[716, 620], [1010, 620], [1010, Y4]])
add("netlabel", x=740, y=620, s="4")
# net 3 tap down for R1-2 / R1-3 rows
add("wire", pts=[[520, y], [520, 380]])

# row 2: 7 -> wash bay stop -> 8 -> (reset contact || R1-1) -> 9 -> R1 -> 4
y = 540
add("arrow", x=64, y=y, dir="left", label="7", ref="9.A3")
add("wire", pts=[[68, y], [200, y]])
add("pb_nc", x=212, y=y)
add("text", x=212, y=y - 16, s="WASH BAY STOP", size=6, anchor="c")
add("wire", pts=[[220, y], [330, y]])
add("netlabel", x=250, y=y, s="8")
add("jdot", x=330, y=y)
add("c_no", x=356, y=y)
add("text", x=356, y=y - 15, s="(RESET)", size=5.5, anchor="c")
add("wire", pts=[[364, y], [470, y]])
add("jdot", x=470, y=y)
add("netlabel", x=490, y=y, s="9")
# R1-1 seal parallel
yb = y - 30
add("wire", pts=[[330, y], [330, yb], [344, yb]])
add("c_no", x=356, y=yb)
add("text", x=356, y=yb - 15, s="R1-1", size=5.5, anchor="c")
add("wire", pts=[[364, yb], [470, yb], [470, y]])
add("wire", pts=[[470, y], [530, y]])
add("coil", x=555, y=y, tag="R1", w=36)
add("wire", pts=[[573, y], [1010, y]])
add("netlabel", x=600, y=y, s="4")

# row 3: 3 -> R1-2 -> 112 -> ESTOP HEALTHY (PLC)
y = 380
add("wire", pts=[[520, y], [560, y]])
add("netlabel", x=524, y=y, s="3")
add("c_no", x=572, y=y)
add("text", x=572, y=y - 15, s="R1-2", size=5.5, anchor="c")
add("wire", pts=[[580, y], [700, y]])
add("netlabel", x=610, y=y, s="112")
add("arrow", x=704, y=y, dir="right", label="I:3.10  (ESTOP HEALTHY)", ref="7.F1")
add("jdot", x=520, y=y)

# row 4: 3 -> R1-3 -> 10 -> reset lamps -> 4
y = 310
add("wire", pts=[[520, 380], [520, y], [560, y]])
add("c_no", x=572, y=y)
add("text", x=572, y=y - 15, s="R1-3", size=5.5, anchor="c")
add("wire", pts=[[580, y], [700, y]])
add("netlabel", x=610, y=y, s="10")
add("jdot", x=660, y=y)
add("lamp", x=708, y=y)
add("text", x=708, y=y + 14, s="PANEL RESET", size=6, anchor="c")
add("wire", pts=[[716, y], [1010, y]])
yb = y - 46
add("wire", pts=[[660, y], [660, yb], [700, yb]])
add("lamp", x=708, y=yb)
add("text", x=708, y=yb + 14, s="WASH BAY RESET", size=6, anchor="c")
add("wire", pts=[[716, yb], [1010, yb]])

# common rail 4 (right side)
add("wire", pts=[[1010, 620], [1010, Y4]])
add("jdot", x=1010, y=540)
add("jdot", x=1010, y=310)
add("jdot", x=1010, y=264)
add("wire", pts=[[1010, Y4], [1050, Y4]])
add("text", x=1054, y=Y4 - 2.5, s="4  (24V COMMON)", size=6.5)

add("note", x=60, y=130, size=7, dy=11, lines=[
    "REDRAWN FROM HAND-DRAWN ADDENDUM 'ESTOP CIRCUIT FLOUR SYSTEM' (DS, 06/11/20).",
    "SAME CIRCUIT AS THE PEN MODIFICATION INCORPORATED ON SHEET 9 - WIRE NUMBERS 3/4/7/8/9",
    "AND PLC INPUT 112 (SHEET 7, TERM 12) MATCH. UNLABELLED RESET CONTACT DRAWN AS '(RESET)'."])

E[:] = [e for e in E if e is not None]
meta = {"sheet": 11, "project": "FLOUR ELECTRICAL SYSTEM",
        "title": ["E-STOP CIRCUIT (2020 ADDENDUM)", "FLOUR PLANT  (HAND-DRAWN ORIGINAL)"],
        "date": "13/7/2026", "rev": "A", "elements": E}
json.dump(meta, open("sheet11.json", "w"), indent=1)
print("sheet11.json elements:", len(E))
