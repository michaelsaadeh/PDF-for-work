#!/usr/bin/env python3
"""Emit layout_p10.json - mechanical translation of the approved page 10."""
import json

E = []
def add(t, **kw): E.append(dict(type=t, **kw))

# ---------------- rails + arrows
busR, busW, busB = 88, 102, 116
ARW = 556
for rx, lbl in zip((busR, busW, busB), ("R", "W", "B")):
    add("arrow", x=rx, y=ARW, dir="up", label=lbl)
add("wire", pts=[[busR, ARW], [busR, 200]])
add("wire", pts=[[busW, ARW], [busW, 384]])
add("wire", pts=[[busB, ARW], [busB, 374]])

add("header", x=240, y=562, s="OVERLOADS")
add("header", x=340, y=562, s="CONTACTORS")

# ---------------- motor rows
OLX, OLW = 250, 44
CAX, GAP = 360, 18
ISOX, ISOW = 640, 36
MOTX = 715
rows = [(512, "TBC", "C9",  "TBC", "INCORPORATOR #3"),
        (448, "TBC", "C10", "TBC", "INCORPORATOR #4"),
        (384, "5A",  "C11", "3KW", "DUST COLLECTOR FAN")]
for cy, olv, ctag, kw_, name in rows:
    ys = [cy + 10, cy, cy - 10]
    for rx, yy in zip((busR, busW, busB), ys):
        add("jdot", x=rx, y=yy)
        add("wire", pts=[[rx, yy], [OLX, yy]])
    add("overload", x=OLX, cy=cy, value=olv)
    for yy in ys:
        add("wire", pts=[[OLX + OLW, yy], [CAX, yy]])
    add("contactor", x=CAX, gap=GAP, ys=ys, label="CA3-16")
    for yy in ys:
        add("wire", pts=[[CAX + GAP, yy], [ISOX, yy]])
    add("text", x=CAX + GAP + 18, y=cy - 19, s=ctag)
    add("isolator", x=ISOX, cy=cy)
    add("lead", x0=ISOX + ISOW, y0=cy + 10, x1=MOTX - 19, y1=cy + 5)
    add("wire", pts=[[ISOX + ISOW, cy], [MOTX - 19, cy]])
    add("lead", x0=ISOX + ISOW, y0=cy - 10, x1=MOTX - 19, y1=cy - 5)
    add("motor", x=MOTX, y=cy, rating=kw_, name=name)

NXL, NXR = 420, 700

# ---------------- FUSE 15A row
y15 = 336
add("jdot", x=busR, y=y15)
add("wire", pts=[[busR, y15], [150, y15]])
add("text", x=140, y=y15 + 10, s="FUSE 15A")
add("fuse", x=150, y=y15, label="3")
add("wire", pts=[[186, y15], [289, y15]])
add("jdot", x=210, y=y15)
add("socket", x=300, y=y15)
add("wire", pts=[[311, y15], [NXL, y15]])
add("text", x=NXL + 6, y=y15 - 2.5, s="N")
ysl = 308
add("wire", pts=[[210, y15], [210, ysl], [230, ysl]])
add("box", x=230, y=ysl - 6.5, w=150, h=13)
add("text", x=255, y=ysl - 16.5, s="STRIP LIGHT")
add("wire", pts=[[380, ysl], [NXL, ysl]])
add("text", x=NXL + 6, y=ysl - 2.5, s="N")

# ---------------- CONTROL FUSE #2 row + 240/110 + PSU
y2 = 268
add("jdot", x=busR, y=y2)
add("wire", pts=[[busR, y2], [150, y2]])
add("text", x=112, y=y2 + 10, s="CONTROL FUSE #2")
add("fuse", x=150, y=y2, label="2")
add("wire", pts=[[186, y2], [210, y2]])
add("text", x=196, y=y2 + 5, s="5", size=6.5)
add("winding", x0=210, x1=290, y=y2)
add("wire", pts=[[290, y2], [NXL, y2]])
add("text", x=NXL + 6, y=y2 - 2.5, s="N")
add("core", x0=205, x1=295, y1=y2 - 7, y2=y2 - 11)
ysec = 250
add("winding", x0=210, x1=290, y=ysec)
add("text", x=222, y=228, s="240/110 TRANSFORMER")
add("box", x=520, y=226, w=140, h=52, lines=["ALLEN BRADLEY", "PSU"])
add("wire", pts=[[290, ysec], [460, ysec], [460, 258], [520, 258]])
add("text", x=198, y=ysec - 8, s="2", size=6.5)
add("wire", pts=[[210, ysec], [210, 218], [490, 218], [490, 236], [520, 236]])
add("wire", pts=[[660, 252], [NXR, 252], [NXR, 214]])
add("earth", x=NXR, y=214)

# ---------------- CONTROL FUSE #1 + CONTROL POWER SWITCH
y1, y3 = 200, 164
SWL, SWR = 310, 352
add("wire", pts=[[busR, y1], [150, y1]])
add("text", x=112, y=y1 + 10, s="CONTROL FUSE #1")
add("fuse", x=150, y=y1, label="1")
add("wire", pts=[[186, y1], [SWL, y1]])
add("switch", x0=SWL, x1=SWR, y=y1)
add("text", x=292, y=y1 + 6, s="6", size=6.5)
add("text", x=358, y=y1 + 6, s="6E", size=6.5)
add("switch", x0=SWL, x1=SWR, y=y3)
add("text", x=296, y=y3 + 4, s="3", size=6.5)
add("text", x=356, y=y3 + 4, s="3", size=6.5)
add("gang", x=331, y0=y1 - 4, y1=y3 + 7)
add("text", x=200, y=182, s="CONTROL POWER")
add("text", x=214, y=172, s="SWITCH")

# wire 6 -> DIGITAL PRESET COUNTER -> N
add("jdot", x=270, y=y1)
add("wire", pts=[[270, y1], [270, 210], [415, 210], [415, 121], [430, 121]])
add("text", x=398, y=140, s="6", size=6.5)
add("box", x=430, y=108, w=130, h=26)
add("text", x=430, y=98, s="DIGITAL PRESET COUNTER", size=6.5)
add("wire", pts=[[560, 121], [NXR, 121]])
add("text", x=NXR + 6, y=118, s="N")

# 6E run, fuse [4], 230/24V transformer
add("wire", pts=[[SWR, y1], [500, y1]])
add("jdot", x=380, y=y1)
add("jdot", x=500, y=y1)
ypri = 184
add("wire", pts=[[500, y1], [500, ypri], [505, ypri]])
add("fuse", x=505, y=ypri, w=35, h=11, label="4")
add("wire", pts=[[540, ypri], [570, ypri]])
add("winding", x0=570, x1=650, y=ypri)
add("wire", pts=[[650, ypri], [NXR, ypri]])
add("text", x=NXR + 6, y=ypri - 2.5, s="N")
add("core", x0=565, x1=655, y1=ypri - 7, y2=ypri - 11)
add("winding", x0=570, x1=650, y=y3)
add("text", x=475, y=150, s="230/24 VOLT")
add("text", x=475, y=141, s="150VA/XFORMER")
add("wire", pts=[[570, y3], [SWR, y3]])
add("text", x=520, y=y3 + 4, s="3", size=6.5)
add("wire", pts=[[650, y3], [676, y3]])
add("text", x=655, y=y3 + 4, s="4", size=6.5)

# ---------------- A/B/C 24V COM
AX, BX, CX, AH = 50, 64, 78, 38
for x, lbl in zip((AX, BX, CX), ("A", "B", "C")):
    add("arrow", x=x, y=AH, dir="down", label=lbl)
add("text", x=64, y=15, s="24V COM", size=6.5, anchor="c")
add("text", x=AX - 12, y=44, s="6E", size=6.5)
add("text", x=BX - 8, y=44, s="3", size=6.5)
add("text", x=CX + 4, y=44, s="4", size=6.5)
add("vtext", x=AX - 3, y=52, s="RED")
add("vtext", x=BX - 3, y=52, s="BROWN")
add("vtext", x=CX + 9, y=52, s="BLACK")
add("wire", pts=[[380, y1], [380, 146], [AX, 146], [AX, AH]])
add("wire", pts=[[SWL, y3], [BX, y3], [BX, AH]])
add("wire", pts=[[676, y3], [676, 88], [CX, 88], [CX, AH]])
add("jdot", x=676, y=104)
add("wire", pts=[[676, 104], [704, 104]])
add("earth", x=704, y=104)

# ---------------- COUNTER OUTPUT / R-2 / R-3
yco, yr3 = 64, 42
add("jdot", x=BX, y=yco)
add("wire", pts=[[BX, yco], [210, yco]])
add("text", x=180, y=76, s="COUNTER OUTPUT")
add("text", x=196, y=yco + 6, s="3", size=6.5)
add("contact", x0=210, x1=246, y=yco)
add("text", x=252, y=yco + 6, s="3B", size=6.5)
add("wire", pts=[[246, yco], [560, yco]])
add("coil", x=560, y=yco, tag="R-2")
add("text", x=552, y=46, s="LY2-24V/AC", size=6.5)
add("wire", pts=[[604, yco], [NXR, yco]])
add("text", x=NXR + 6, y=yco - 2.5, s="N")
add("jdot", x=188, y=yco)
add("jdot", x=268, y=yco)
add("wire", pts=[[188, yco], [188, yr3], [210, yr3]])
add("contact", x0=210, x1=246, y=yr3)
add("wire", pts=[[246, yr3], [268, yr3], [268, yco]])
add("text", x=228, y=30, s="R-3", size=6.5, anchor="c")
add("text", x=185, y=22, s="COUNTER RESET")

json.dump({"page": 10, "elements": E}, open("layout_p10.json", "w"), indent=1)
print("elements:", len(E))
