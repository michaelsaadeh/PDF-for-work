#!/usr/bin/env python3
"""Emit pilot sheet JSONs for the unified 'Flour Electrical System' package:
  sheet01 TITLE / sheet02 GENERAL NOTES / sheet03 DRAWING LIST (draft)
  sheet16 CONTROL - REFRIG VALVES, AUGERS & SIFTERS  (redraw of scan p12)
Data-only generators; newtools/render_sheet.py does the drawing."""
import json

DATE = "13/7/2026"
PROJECT = "FLOUR ELECTRICAL SYSTEM"


def sheet(n, title, els):
    return {"sheet": n, "project": PROJECT, "title": title,
            "date": DATE, "rev": "A", "elements": els}


def dump(obj, name):
    json.dump(obj, open(name, "w"), indent=1)
    print(name, "elements:", len(obj["elements"]))


# frame: x 34..1156, y 80..808  (content area)
CX = (34 + 1156) / 2

# ============================================================ sheet 1 TITLE
E = []
E.append(dict(type="bigtitle", x=CX, y=520, s="FLOUR ELECTRICAL SYSTEM", size=40))
E.append(dict(type="bigtitle", x=CX, y=455, s="ELECTRICAL SCHEMATICS", size=30))
E.append(dict(type="text", x=CX, y=330, s="FLOUR PLANT  &  INGREDIENTS SYSTEM  -  QB AUST. BURLEIGH GARDENS",
              size=12, anchor="c"))
E.append(dict(type="text", x=CX, y=300,
              s="REDRAWN FROM 1990 SCANNED ORIGINALS (JOB 4063 / J-N.4069) AND HAND-DRAWN ADDENDA",
              size=10, anchor="c"))
dump(sheet(1, ["TITLE"], E), "sheet01.json")

# ===================================================== sheet 2 GENERAL NOTES
E = []
E.append(dict(type="header", x=CX, y=770, s="GENERAL NOTES", size=11))
E.append(dict(type="note", x=70, y=720, size=8, dy=13, lines=[
    "1. WIRE COLOUR ALLOCATION (AS ORIGINAL 1990 DRAWINGS)",
    "      - 3 PHASE:  RED / WHITE / BLUE",
    "      - NEUTRAL:  BLACK",
    "      - 24V AC CONTROL:  A = RED,  B = BROWN,  C = BLACK  (24V COM)",
    "",
    "2. CONTROL SUPPLIES",
    "      - 240/110V CONTROL TRANSFORMER  (RACK SUPPLY VIA CONTROL FUSE No 2)",
    "      - 230/24V 150VA TRANSFORMER  (24V AC CONTROL RAILS A / B / C)",
    "",
    "3. TAGS:  X5-nn FUSE/TERMINAL TAGS, C-n CONTACTORS, D/L = OVERLOAD CONTACT,",
    "      R-n RELAYS AND ORIGINAL WIRE NUMBERS ARE RETAINED UNCHANGED FROM THE",
    "      1990 DRAWINGS SO THE PANEL AS WIRED CAN BE CROSS-CHECKED DIRECTLY.",
    "      MODERN NET LABELS AND SHEET.GRID CROSS-REFERENCES ARE ADDED.",
    "",
    "4. CROSS-REFERENCES ARE SHOWN AS (SHEET.GRID), E.G. (14.B3).",
    "",
    "5. SPARE SHEETS ARE DISTRIBUTED THROUGH THE SET FOR FUTURE CIRCUITS.",
    "",
    "6. ITEMS ILLEGIBLE IN THE SOURCE SCAN ARE LISTED IN THE VERIFICATION",
    "      REGISTER BELOW AND MARKED ON THE AFFECTED SHEET; CONFIRM ON SITE.",
]))
E.append(dict(type="table", x=70, y=380, title="VERIFICATION REGISTER",
              widths=[60, 110, 430, 320], rh=16,
              rows=[["ITEM", "SHEET", "DESCRIPTION", "STATUS"],
                    ["V1", "16", "RUNG 1 FUSE TAG ILLEGIBLE - DRAWN AS X5-32* (INFERRED FROM SEQUENCE)",
                     "CONFIRM ON SITE"],
                    ["V2", "16", "2ND STOP BUTTONS RUNGS C3/C5 UNLABELLED ON ORIGINAL",
                     "CAPTIONED 'STOP' (ADDED)"],
                    ["V3", "4", "2-SPEED SCREW FEEDER GROUP CAPTIONED MAIN=C4 STAR=C5 DELTA=C6 -",
                     "PENDING - CHECK ON SITE"],
                    ["", "", "SAME TAGS AS MEAL BLOWER GROUP (DUPLICATION IN 1990 ORIGINAL)", ""],
                    ["V4", "5", "RACK ROW FUSE TAGS: ROWS 1-2 COULD READ 'XL.1/XL.2' OR 'X1.1/X1.2'",
                     "DRAWN X1.1/X1.2 - CONFIRM"],
                    ["V5", "5", "CONTROL FUSE SUPPLY SIDE NOT DRAWN ON 1990 ORIGINAL",
                     "LEFT OPEN, AS ORIGINAL"],
                    ["V6", "7", "IN-LINE COMPONENT IN 24VAC RETURN BUS UNLABELLED ON ORIGINAL",
                     "NOT DRAWN - CHECK ON SITE"],
                    ["V7", "8", "TERM 05 STATUS CONTACT UNTAGGED ON ORIGINAL (LIKELY C19)",
                     "DRAWN UNTAGGED"],
                    ["V8", "8", "BLOWER 2 STATUS TAGS (C5 DELTA / C4 STAR / C12 MAIN) CONTRADICT",
                     "AS ORIGINAL - CHECK SITE"],
                    ["", "", "POWER SHEET 4 (MAIN=C4, DELTA=C5, STAR=C6; C12=BIN 2 DISCH AUGER)", ""]]))
dump(sheet(2, ["GENERAL NOTES"], E), "sheet02.json")

# ===================================================== sheet 3 DRAWING LIST
E = []
rows = [["SHEET", "TITLE", "ORIGINAL DWG"],
        ["1", "TITLE", "-"],
        ["2", "GENERAL NOTES", "-"],
        ["3", "DRAWING LIST", "-"],
        ["4", "FLOUR PLANT - POWER, MOTOR STARTERS 1", "40631"],
        ["5", "FLOUR PLANT - POWER 2 & CONTROL SUPPLY", "40632"],
        ["6", "FLOUR PLANT - ANALOGUE INPUTS, BIN WEIGHING", "40633"],
        ["7", "FLOUR PLANT - PLC INPUTS 1", "40634"],
        ["8", "FLOUR PLANT - PLC INPUTS 2", "40635"],
        ["9", "FLOUR PLANT - PLC OUTPUTS 1", "40636"],
        ["10", "FLOUR PLANT - PLC OUTPUTS 2", "40637"],
        ["11", "FLOUR PLANT - E-STOP CIRCUIT (2020 ADDENDUM)", "HAND-DRAWN"],
        ["12", "SPARE", "-"],
        ["13", "INGREDIENTS - POWER, MOTOR STARTERS 1", "4069-1"],
        ["14", "INGREDIENTS - POWER 2 & CONTROL SUPPLY", "4069-2"],
        ["15", "INGREDIENTS - CONTROL, INCORPORATORS", "4069-3"],
        ["16", "INGREDIENTS - CONTROL, REFRIG VALVES / AUGERS / SIFTERS", "4069-4"],
        ["17", "INGREDIENTS - PLC OUTPUTS 1, SELECTOR VALVES", "4069-5"],
        ["18", "INGREDIENTS - PLC OUTPUTS 1 CONT, PUMPS & WATER", "4069-6"],
        ["19", "INGREDIENTS - PLC OUTPUTS 2, PRODUCT VALVES", "4069-7"],
        ["20", "INGREDIENTS - PLC OUTPUTS 3, STATUS LAMPS", "4069-8"],
        ["21", "INGREDIENTS - PLC INPUTS 1", "4069-9"],
        ["22", "INGREDIENTS - PLC INPUTS 2", "4069-10"],
        ["23", "INGREDIENTS - PLC INPUTS 3", "4069-11"],
        ["24", "INGREDIENTS - PRODUCT VALVE MICROSWITCHES 1", "4069-12"],
        ["25", "INGREDIENTS - PRODUCT VALVE MICROSWITCHES 2", "4069-13"],
        ["26", "INGREDIENTS - COUNTER & FLOW TRANSDUCER", "4069-14"],
        ["27", "INGREDIENTS - PLC LOGIC, FLOUR PLANT FAULT", "HAND-DRAWN"],
        ["28", "SPARE", "-"],
        ["29", "SPARE", "-"]]
E.append(dict(type="table", x=200, y=795, title="DRAWING LIST",
              widths=[70, 550, 170], rh=21, size=8, hsize=8.5, rows=rows))
E.append(dict(type="text", x=200, y=115,
              s="NOTE: ORIGINAL SHEETS 4069-15 AND 4069-16 WERE NOT IN THE SCAN - COVERED BY SPARE SHEETS.",
              size=8))
dump(sheet(3, ["DRAWING LIST"], E), "sheet03.json")

# ============================================ sheet 16 - redraw of scan p12
# Vertical 24V AC rail (A) on left, N rail on right, 7 rungs.
E = []
XR, XN = 70, 1120                       # 24V rail / N rail x
RTOP, RBOT = 782, 110

# rails + continuation arrows (cross-refs finalised at assembly)
E.append(dict(type="arrow", x=XR, y=RTOP + 6, dir="up", label="A  24V~", ref="15.F1"))
E.append(dict(type="wire", pts=[[XR, RTOP + 4], [XR, RBOT]]))
E.append(dict(type="arrow", x=XR, y=RBOT - 2, dir="down", label="A", ref="17.B1"))
E.append(dict(type="arrow", x=XN, y=RTOP + 6, dir="up", label="N", ref="14.A10"))
E.append(dict(type="wire", pts=[[XN, RTOP + 4], [XN, 122]]))

Y1, Y2, Y3 = 740, 665, 590              # valve rungs
YC = [500, 385, 270, 155]               # C3, C5, C4, C6 rungs

# ---------------- valve rungs 1-3
valves = [(Y1, "REFRIDGE VALVE TANK#1", "12", "X5-32*", "REFRIDGE VALVE #2"),
          (Y2, "REFRIDGE VALVE TANK#3", "13", "X5-33", "REFRIDGE VALVE #3"),
          (Y3, "REFRIDGE VALVE TANK#4", "14", "X5-34", "REFRIDGE VALVE #4")]
for y, sw, wn, fuse, valve in valves:
    E.append(dict(type="jdot", x=XR, y=y))
    E.append(dict(type="netlabel", x=XR + 8, y=y, s="6A"))
    E.append(dict(type="wire", pts=[[XR, y], [192, y]]))
    E.append(dict(type="c_no", x=200, y=y))
    E.append(dict(type="text", x=200, y=y - 16, s=sw, size=6.5, anchor="c"))
    E.append(dict(type="wire", pts=[[208, y], [545, y]]))
    E.append(dict(type="netlabel", x=250, y=y, s=wn))
    E.append(dict(type="tagbox", x=560, y=y, s=fuse))
    E.append(dict(type="wire", pts=[[575, y], [880, y]]))
    E.append(dict(type="jdot", x=840, y=y))
    E.append(dict(type="box", x=880, y=y - 17, w=110, h=34))
    E.append(dict(type="text", x=935, y=y - 27, s=valve, size=6.5, anchor="c"))
    E.append(dict(type="text", x=935, y=y + 21, s="BY OTHER", size=5.5, anchor="c"))
    E.append(dict(type="wire", pts=[[990, y], [XN, y]]))
    E.append(dict(type="jdot", x=XN, y=y))
    # indicator lamp branch
    yl = y - 34
    E.append(dict(type="wire", pts=[[840, y], [840, yl], [1023, yl]]))
    E.append(dict(type="lamp", x=1030, y=yl))
    E.append(dict(type="wire", pts=[[1037, yl], [XN, yl]]))
    E.append(dict(type="jdot", x=XN, y=yl))

# ---------------- C rungs
crungs = [
    dict(x5=("X5-35", "X5-36", "X5-37", "X5-38"), wn=("15", "15A", "15B", "15C", "15E"),
         stoplbl="STOP", ilk=None, dl="D/L C3", coil="C3", lamp="AUGER #1"),
    dict(x5=("X5-39", "X5-40", "X5-41", "X5-42"), wn=("16", "16A", "16B", "16C", "16E"),
         stoplbl="STOP", ilk="C3", dl="D/L C5", coil="C5", lamp="SIFTER #1"),
    dict(x5=("X5-43", "X5-44", "X5-45", "X5-46"), wn=("17", "17A", "17B", "17C", "17E"),
         stoplbl="STOP", ilk=None, dl="D/L C4", coil="C4", lamp="AUGER #2"),
    dict(x5=("X5-47", "X5-48", "X5-49", "X5-50"), wn=("18", "18A", "18B", "18C", "18E"),
         stoplbl="STOP", ilk="C4", dl="D/L C6", coil="C6", lamp="SIFTER #2"),
]
XT1, XPB1, XT2, XPB2, XNB = 150, 250, 345, 440, 490
XT3, XPB3, XT4, XNC = 550, 645, 740, 795
XILK, XDL, XP, XCOIL = 845, 915, 965, 1010
for r, y in zip(crungs, YC):
    wn = r["wn"]
    E.append(dict(type="jdot", x=XR, y=y))
    E.append(dict(type="netlabel", x=XR + 8, y=y, s="6A"))
    E.append(dict(type="wire", pts=[[XR, y], [XT1 - 22, y]]))
    E.append(dict(type="tagbox", x=XT1, y=y, s=r["x5"][0]))
    E.append(dict(type="wire", pts=[[XT1 + 22, y], [XPB1 - 8, y]]))
    E.append(dict(type="netlabel", x=XT1 + 32, y=y, s=wn[0]))
    E.append(dict(type="pb_nc", x=XPB1, y=y))
    E.append(dict(type="text", x=XPB1, y=y - 16, s="REMOTE STOP", size=6, anchor="c"))
    E.append(dict(type="wire", pts=[[XPB1 + 8, y], [XT2 - 22, y]]))
    E.append(dict(type="netlabel", x=XPB1 + 18, y=y, s=wn[1]))
    E.append(dict(type="tagbox", x=XT2, y=y, s=r["x5"][1]))
    E.append(dict(type="wire", pts=[[XT2 + 22, y], [XPB2 - 8, y]]))
    E.append(dict(type="pb_nc", x=XPB2, y=y))
    if r["stoplbl"]:
        E.append(dict(type="text", x=XPB2, y=y - 16, s=r["stoplbl"], size=6, anchor="c"))
    E.append(dict(type="wire", pts=[[XPB2 + 8, y], [XNB, y]]))
    E.append(dict(type="netlabel", x=XNB - 24, y=y, s=wn[2]))
    E.append(dict(type="jdot", x=XNB, y=y))
    # parallel block main path
    E.append(dict(type="wire", pts=[[XNB, y], [XT3 - 22, y]]))
    E.append(dict(type="tagbox", x=XT3, y=y, s=r["x5"][2]))
    E.append(dict(type="wire", pts=[[XT3 + 22, y], [XPB3 - 8, y]]))
    E.append(dict(type="pb_no", x=XPB3, y=y))
    E.append(dict(type="text", x=XPB3 + 12, y=y - 16, s="REMSTART", size=6))
    E.append(dict(type="wire", pts=[[XPB3 + 8, y], [XT4 - 22, y]]))
    E.append(dict(type="tagbox", x=XT4, y=y, s=r["x5"][3]))
    E.append(dict(type="wire", pts=[[XT4 + 22, y], [XNC, y]]))
    E.append(dict(type="jdot", x=XNC, y=y))
    E.append(dict(type="netlabel", x=XNC + 6, y=y, s=wn[3]))
    # START branch
    yb1, yb2 = y - 25, y - 48
    E.append(dict(type="wire", pts=[[XNB, y], [XNB, yb2]]))
    E.append(dict(type="wire", pts=[[XNC, y], [XNC, yb2]]))
    E.append(dict(type="wire", pts=[[XNB, yb1], [XPB3 - 8, yb1]]))
    E.append(dict(type="pb_no", x=XPB3, y=yb1))
    E.append(dict(type="text", x=XPB3 - 30, y=yb1 - 8, s="START", size=6, anchor="c"))
    E.append(dict(type="wire", pts=[[XPB3 + 8, yb1], [XNC, yb1]]))
    E.append(dict(type="jdot", x=XNB, y=yb1)); E.append(dict(type="jdot", x=XNC, y=yb1))
    # seal-in contact branch
    E.append(dict(type="wire", pts=[[XNB, yb2], [XPB3 - 8, yb2]]))
    E.append(dict(type="c_no", x=XPB3, y=yb2))
    E.append(dict(type="text", x=XPB3 - 30, y=yb2 - 6, s=r["coil"], size=6, anchor="c"))
    E.append(dict(type="wire", pts=[[XPB3 + 8, yb2], [XNC, yb2]]))
    # interlock (C5/C6 rungs only) then D/L then coil
    x = XNC
    if r["ilk"]:
        E.append(dict(type="wire", pts=[[x, y], [XILK - 8, y]]))
        E.append(dict(type="c_no", x=XILK, y=y))
        E.append(dict(type="text", x=XILK, y=y - 16, s=r["ilk"], size=6, anchor="c"))
        x = XILK + 8
    E.append(dict(type="wire", pts=[[x, y], [XDL - 8, y]]))
    E.append(dict(type="c_nc", x=XDL, y=y))
    E.append(dict(type="text", x=XDL, y=y - 16, s=r["dl"], size=6, anchor="c"))
    E.append(dict(type="wire", pts=[[XDL + 8, y], [XCOIL - 15, y]]))
    E.append(dict(type="jdot", x=XP, y=y))
    E.append(dict(type="coil", x=XCOIL, y=y, tag=r["coil"]))
    E.append(dict(type="wire", pts=[[XCOIL + 15, y], [XN, y]]))
    E.append(dict(type="jdot", x=XN, y=y))
    # lamp branch
    yl = y - 30
    E.append(dict(type="wire", pts=[[XP, y], [XP, yl], [XCOIL + 8, yl]]))
    E.append(dict(type="netlabel", x=XP + 6, y=yl, s=wn[4]))
    E.append(dict(type="lamp", x=XCOIL + 15, y=yl))
    E.append(dict(type="text", x=XCOIL + 15, y=yl - 22, s=r["lamp"], size=6.5, anchor="c"))
    E.append(dict(type="wire", pts=[[XCOIL + 22, yl], [XN, yl]]))
    E.append(dict(type="jdot", x=XN, y=yl))

E.append(dict(type="text", x=70, y=88, s="* INFERRED READING - SEE VERIFICATION REGISTER, SHEET 2", size=7))

dump(sheet(16, ["CONTROL CIRCUIT", "REFRIG VALVES / AUGERS / SIFTERS"], E),
     "sheet16.json")
