#!/usr/bin/env python3
"""Emit layout_p12_{a,b,c}.json - three placement variants of the SAME netlist
(Ingredients System, Sheet 4, DWG 4069-4). Data-only: builds the element list and
json.dump()s it, exactly like gen_p10_json.py. No drawing code, no tools/ edits.

Netlist is identical across variants; only y-spacing, N-rail x, lamp routing and
the valve-name style differ (a=name below box, b=name inside box, c=wider gaps).
"""
import json

# ---- shared horizontal geometry (page points, y up) --------------------------
XA        = 34            # left rail A
XF1       = 64           # fuse #1 (X5-35/39/43/47)
FW        = 46           # fuse width (fits "X5-nn")
RSTOP0, RSTOP1 = 128, 158  # REMOTE STOP pb
XF2       = 176          # fuse #2 (X5-36/40/44/48)
STOP0, STOP1   = 236, 266  # STOP pb
XNB       = 286          # seal-in left node (nB)
XF3       = 300          # fuse #3 (X5-37/41/45/49)
RST0, RST1     = 358, 388  # REMSTART pb
XF4       = 400          # fuse #4 (X5-38/42/46/50)
XNC       = 458          # seal-in right node (nC)
ILK0, ILK1     = 472, 508  # interlock contact
DL0, DL1       = 522, 558   # D/L overload contact
XP        = 566          # node after D/L (lamp tap)
XCOIL     = 582          # coil left
CW        = 48           # coil width
XLAMP     = 606          # indicator lamp (coil rungs)

# per C-rung data (top->bottom = rungs 4..7)
CRUNGS = [
    dict(x5=("X5-35","X5-36","X5-37","X5-38"), stop=False, ilk=None,
         dl="D/L C3", coil="C3", lamp="AUGER #1",  wn=("15","15A","15B","15C","15E")),
    dict(x5=("X5-39","X5-40","X5-41","X5-42"), stop=False, ilk="C3",
         dl="D/L C5", coil="C5", lamp="SIFTER #1", wn=("16","16A","16B","16C","16E")),
    dict(x5=("X5-43","X5-44","X5-45","X5-46"), stop=True,  ilk=None,
         dl="D/L C4", coil="C4", lamp="AUGER #2",  wn=("17","17A","17B","17C","17E")),
    dict(x5=("X5-47","X5-48","X5-49","X5-50"), stop=True,  ilk="C4",
         dl="D/L C6", coil="C6", lamp="SIFTER #2", wn=("18","18A","18B","18C","18E")),
]

VALVES = [
    ("REFRIDGE VALVE TANK#1", "12", "X5-?", "REFRIDGE VALVE #2"),   # rung1 fuse FLAGGED
    ("REFRIDGE VALVE TANK#3", "13", "X5-33", "REFRIDGE VALVE #3"),
    ("REFRIDGE VALVE TANK#4", "14", "X5-34", "REFRIDGE VALVE #4"),
]


def build(S):
    E = []
    def add(t, **kw): E.append(dict(type=t, **kw))
    mains = S["mains"]; xN = S["xN"]
    lamp_dy = S["lamp_dy"]; vname_mode = S["vname"]
    ybot, ytop = 44, 570

    # ---- left rail A (live) + off-page arrows
    add("wire", pts=[[XA, ybot], [XA, 562]])
    add("arrow", x=XA, y=564, dir="up", label="A")
    add("arrow", x=XA, y=ybot - 4, dir="down", label="A")

    # ---- N neutral bus: top horizontal + right vertical (one net), "BY OTHER"
    add("wire", pts=[[60, ytop], [xN, ytop], [xN, ybot]])
    add("text", x=xN + 4, y=ytop - 14, s="N", size=8)
    add("vtext", x=xN + 6, y=455, s="BY OTHER", size=7)

    # ================= valve rungs 1-3 =================
    for i, (cap, wn, fuse, vname) in enumerate(VALVES):
        y = mains[i]
        add("jdot", x=XA, y=y)
        add("wire", pts=[[XA, y], [110, y]])
        add("text", x=XA + 6, y=y + 3, s="6A", size=6.5)
        # manual valve switch
        add("switch", x0=110, x1=150, y=y)
        add("text", x=130, y=y - 12, s=cap, size=6.5, anchor="c")
        # wire -> fuse
        add("wire", pts=[[150, y], [360, y]])
        add("text", x=156, y=y + 4, s=wn, size=6.5)
        add("fuse", x=360, y=y, w=FW, label=fuse)
        # fuse -> valve box, with a lamp tap node in between
        add("wire", pts=[[360 + FW, y], [610, y]])
        boxcx = 642
        add("jdot", x=560, y=y)               # indicator-lamp tap
        # valve box
        if vname_mode == "inside":
            add("box", x=610, y=y - 15, w=64, h=30, lines=[vname], size=6.5)
        else:
            add("box", x=610, y=y - 15, w=64, h=30)
            add("text", x=boxcx, y=y - 15 - 9, s=vname, size=6.5, anchor="c")
        # box right side -> N bus, riser routed to the RIGHT of the box column
        # (x=680) so it never crosses the interiors of the boxes below it
        add("wire", pts=[[674, y], [680, y], [680, ytop]])
        add("jdot", x=680, y=ytop)
        # indicator lamp: tap -> down -> lamp -> N rail
        ly = y + lamp_dy
        add("wire", pts=[[560, y], [560, ly], [552, ly]])
        add("lamp", x=540, y=ly)
        add("wire", pts=[[546, ly], [xN, ly]])
        add("jdot", x=xN, y=ly)

    # ================= C-rungs 4-7 =================
    for j, r in enumerate(CRUNGS):
        y = mains[3 + j]
        ys = y - 26          # START branch
        yc = y - 48          # seal (Cn) contact branch
        wn = r["wn"]
        # A tap + fuse1
        add("jdot", x=XA, y=y)
        add("wire", pts=[[XA, y], [XF1, y]])
        add("text", x=XA + 6, y=y + 3, s="6A", size=6.5)
        add("fuse", x=XF1, y=y, w=FW, label=r["x5"][0])
        # -> REMOTE STOP (pb_nc)
        add("wire", pts=[[XF1 + FW, y], [RSTOP0, y]])
        add("text", x=XF1 + FW + 2, y=y + 4, s=wn[0], size=6.5)
        add("pb_nc", x0=RSTOP0, x1=RSTOP1, y=y)
        add("text", x=(RSTOP0 + RSTOP1) / 2, y=y - 12, s="REMOTE STOP", size=6, anchor="c")
        # -> fuse2
        add("wire", pts=[[RSTOP1, y], [XF2, y]])
        add("text", x=RSTOP1 + 4, y=y + 4, s=wn[1], size=6.5)
        add("fuse", x=XF2, y=y, w=FW, label=r["x5"][1])
        # -> STOP (pb_nc; caption only on rungs 6,7)
        add("wire", pts=[[XF2 + FW, y], [STOP0, y]])
        add("pb_nc", x0=STOP0, x1=STOP1, y=y)
        if r["stop"]:
            add("text", x=(STOP0 + STOP1) / 2, y=y - 12, s="STOP", size=6, anchor="c")
        # -> nB
        add("wire", pts=[[STOP1, y], [XNB, y]])
        add("text", x=XNB - 10, y=y + 4, s=wn[2], size=6.5)   # 15B
        add("jdot", x=XNB, y=y)

        # --- parallel seal-in block between nB and nC ---
        # main: nB -> X5-37 -> REMSTART -> X5-38 -> nC
        add("wire", pts=[[XNB, y], [XF3, y]])
        add("fuse", x=XF3, y=y, w=FW, label=r["x5"][2])
        add("wire", pts=[[XF3 + FW, y], [RST0, y]])
        add("pb_no", x0=RST0, x1=RST1, y=y)
        add("text", x=(RST0 + RST1) / 2, y=y - 12, s="REMSTART", size=6, anchor="c")
        add("wire", pts=[[RST1, y], [XF4, y]])
        add("fuse", x=XF4, y=y, w=FW, label=r["x5"][3])
        add("wire", pts=[[XF4 + FW, y], [XNC, y]])
        add("jdot", x=XNC, y=y)
        # vertical rails of the parallel block
        add("wire", pts=[[XNB, y], [XNB, yc]])
        add("wire", pts=[[XNC, y], [XNC, yc]])
        # START branch (pb_no)
        add("wire", pts=[[XNB, ys], [RST0, ys]])
        add("pb_no", x0=RST0, x1=RST1, y=ys)
        add("text", x=(RST0 + RST1) / 2, y=ys - 11, s="START", size=6, anchor="c")
        add("wire", pts=[[RST1, ys], [XNC, ys]])
        # seal Cn contact branch (NO)
        add("wire", pts=[[XNB, yc], [RST0, yc]])
        add("contact", x0=RST0, x1=RST1, y=yc)
        add("text", x=(RST0 + RST1) / 2, y=yc - 10, s=r["coil"], size=6, anchor="c")
        add("wire", pts=[[RST1, yc], [XNC, yc]])

        # --- nC -> (interlock) -> D/L -> nodeP -> coil -> N ---
        add("text", x=XNC - 12, y=y + 4, s=wn[3], size=6.5)   # 15C
        x = XNC
        if r["ilk"]:
            add("wire", pts=[[x, y], [ILK0, y]])
            add("contact", x0=ILK0, x1=ILK1, y=y)
            add("text", x=(ILK0 + ILK1) / 2, y=y - 11, s=r["ilk"], size=6, anchor="c")
            x = ILK1
        add("wire", pts=[[x, y], [DL0, y]])
        add("contact", x0=DL0, x1=DL1, y=y)          # D/L overload (NC)
        add("text", x=(DL0 + DL1) / 2, y=y - 11, s=r["dl"], size=6, anchor="c")
        add("wire", pts=[[DL1, y], [XCOIL, y]])
        add("jdot", x=XP, y=y)                        # lamp tap
        add("coil", x=XCOIL, y=y, tag=r["coil"])
        add("wire", pts=[[XCOIL + CW, y], [xN, y]])
        add("jdot", x=xN, y=y)
        # indicator lamp (parallel, below)
        ly = y + lamp_dy
        add("wire", pts=[[XP, y], [XP, ly], [XLAMP - 8, ly]])
        add("text", x=XP + 4, y=ly + 3, s=wn[4], size=6)      # 15E
        add("lamp", x=XLAMP, y=ly)
        add("wire", pts=[[XLAMP + 8, ly], [xN, ly]])
        add("jdot", x=xN, y=ly)
        add("text", x=XLAMP, y=ly - 15, s=r["lamp"], size=6.5, anchor="c")

    return E


STYLES = {
    "a": dict(mains=[548, 486, 424, 360, 275, 190, 105], xN=690, lamp_dy=-30, vname="below"),
    "b": dict(mains=[550, 488, 426, 362, 278, 194, 110], xN=705, lamp_dy=-24, vname="inside"),
    "c": dict(mains=[554, 492, 430, 372, 286, 200, 114], xN=676, lamp_dy=-34, vname="below"),
}

for key, S in STYLES.items():
    E = build(S)
    json.dump({"page": 12, "elements": E}, open(f"layout_p12_{key}.json", "w"), indent=1)
    print(f"layout_p12_{key}.json  elements: {len(E)}")
