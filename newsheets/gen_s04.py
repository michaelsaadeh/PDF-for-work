#!/usr/bin/env python3
"""Sheet 4 - FLOUR PLANT POWER, MOTOR STARTERS 1 (redraw of scan p2 / DWG 40631).
Modern layout: horizontal R/W/B busbars at top fed via the 125A isolator,
one vertical 3-phase drop per starter group. Original tags kept verbatim."""
import json

DATE = "13/7/2026"
E = []
def add(t, **kw): E.append(dict(type=t, **kw))

YR, YW, YB = 762, 750, 738            # R/W/B busbar y
BUS_X1 = 1150

# ---------------- incoming mains -> 125A isolator -> busbars
add("text", x=38, y=772, s="INCOMING MAINS", size=7)
add("text", x=64, y=712, s="ISOLATOR 125 AMP", size=6.5)
for yy, lbl in zip((YR, YW, YB), ("RED", "WHITE", "BLUE")):
    add("wire", pts=[[38, yy], [96, yy]])
    add("c_no", x=104, y=yy)
    add("wire", pts=[[112, yy], [BUS_X1, yy]])
    add("netlabel", x=122, y=yy, s=lbl)
add("wire", pts=[[104, YB + 5], [104, YR + 9]], dashed=True)
add("text", x=126, y=720, s="FEED TO MOTOR STARTERS", size=6.5)

# ---------------------------------------------------------------- helpers
def drop3(xc, ybot, pitch=13):
    """three vertical phase wires from the busbars, centred on xc"""
    xs = [xc - pitch, xc, xc + pitch]
    for x, yy in zip(xs, (YR, YW, YB)):
        add("jdot", x=x, y=yy)
        add("wire", pts=[[x, yy], [x, ybot]])
    return xs

def spanbox(xc, y, label, w=54, h=22):
    """box spanning the 3 drop wires (fuse set / overload block)"""
    add("box", x=xc - w / 2, y=y - h / 2, w=w, h=h, lines=[label], size=6)

def poles3(xs, y, tag=None):
    for x in xs:
        add("vc_no", x=x, y=y)
    add("wire", pts=[[xs[0] - 4, y], [xs[2] + 4, y]], dashed=True)
    if tag:
        add("text", x=xs[2] + 6, y=y - 2, s=tag, size=6.5)

def starbar(xs, ypoles, label="STAR"):
    """star contactor poles + shorting bar below"""
    poles3(xs, ypoles, tag=label)
    ybar = ypoles - 15
    for x in xs:
        add("wire", pts=[[x, ypoles - 7], [x, ybar]])
    add("wire", pts=[[xs[0], ybar], [xs[2], ybar]])

def motor6(xc, ytop, terms, name_lines):
    """6-terminal motor box; terms = [(x, label)], box top at ytop"""
    w = 104
    add("termbox", x=xc - w / 2, y=ytop - 30, w=w, h=30,
        tt=[[tx - (xc - w / 2), lbl] for tx, lbl in terms], tsize=5)
    for i, s in enumerate(name_lines):
        add("text", x=xc, y=ytop - 44 - i * 9, s=s, size=6, anchor="c")

# ------------------------------------------------- star/delta blower groups
def stardelta(xc, cap_lines, motor_name, tags):
    xs = drop3(xc, 652)
    spanbox(xc, 700, "160 AMP")               # 3 x 160A fuses
    poles3(xs, 636, tag=tags[0])              # MAIN contactor
    for x in xs:
        add("wire", pts=[[x, 629], [x, 615]])
    spanbox(xc, 604, "D/L 38A")               # overload
    for x in xs:                              # main to motor terms A1 B1 C1
        add("wire", pts=[[x, 593], [x, 414]])
    xd = xc + 58                              # delta/star sub-drop
    xds = [xd - 13, xd, xd + 13]
    for i, (x0, x1) in enumerate(zip(xs, xds)):
        ytee = 575 - i * 9
        add("jdot", x=x0, y=ytee)
        add("wire", pts=[[x0, ytee], [x1, ytee], [x1, 505]])
    poles3(xds, 489, tag=tags[1])             # DELTA contactor
    for x in xds:
        add("wire", pts=[[x, 482], [x, 414]])
    for x in xds:
        add("jdot", x=x, y=462)
        add("wire", pts=[[x, 462], [x, 449]])
    starbar(xds, 442, label=tags[2])          # STAR contactor + bar
    for i, s in enumerate(cap_lines):
        add("text", x=xc - 46, y=545 - i * 10, s=s, size=6.5)
    terms = list(zip(xs, ["A1", "B1", "C1"])) + list(zip(xds, ["C2", "A2", "B2"]))
    motor6((xc + xd) / 2, 410, terms, motor_name)

stardelta(190, ["MAIN = C1", "DELTA = C2", "STAR = C3"],
          ["FLOUR BLOWER No 1", "38 AMPS"], ("C1", "C2", "C3"))
stardelta(365, ["MAIN = C4", "DELTA = C5", "STAR = C6"],
          ["MEAL BLOWER No 2", "38 AMPS"], ("C4", "C5", "C6"))

# ------------------------------------------------- 2-speed screw feeder
def twospeed(xc):
    xs = drop3(xc, 676)                       # slow winding feed
    xf = xc + 58
    xfs = [xf - 13, xf, xf + 13]
    for i, (x0, x1) in enumerate(zip(xs, xfs)):
        ytee = 726 - i * 9
        add("jdot", x=x0, y=ytee)
        add("wire", pts=[[x0, ytee], [x1, ytee], [x1, 676]])
    spanbox(xc, 662, "KT3-25")
    spanbox(xf, 662, "KT3-25")
    for x in xs + xfs:
        add("wire", pts=[[x, 651], [x, 600]])
    poles3(xs, 584, tag="SLOW")
    poles3(xfs, 584, tag="FAST")
    for x in xs:                              # slow -> A1 B1 C1
        add("wire", pts=[[x, 577], [x, 414]])
    for x in xfs:                             # fast -> C2 A2 B2
        add("wire", pts=[[x, 577], [x, 414]])
    for x in xfs:                             # star teed off fast outputs
        add("jdot", x=x, y=490)
        add("wire", pts=[[x, 490], [x, 477]])
    starbar(xfs, 470, label="STAR")
    add("text", x=xc - 46, y=545, s="MAIN = C4", size=6.5)
    add("text", x=xc - 46, y=535, s="STAR = C5", size=6.5)
    add("text", x=xc - 46, y=525, s="DELTA = C6", size=6.5)
    add("text", x=xc - 46, y=513, s="(SIC - SEE V3)", size=5.5)
    terms = list(zip(xs, ["A1", "B1", "C1"])) + list(zip(xfs, ["C2", "A2", "B2"]))
    motor6((xc + xf) / 2, 410, terms,
           ["SCREW FEEDER", "3.0 / 1.5 HP", "4.3 / 4.1 AMPS", "1390 / 700 RPM"])

twospeed(540)

# ------------------------------------------------- DOL drops
dols = [
    ("C7",  ["DUST COLLECTOR", "FAN BIN 1", "2.2 KW 4.0 AMP"]),
    ("C8",  ["DUST COLLECTOR", "FAN MEAL BIN", "2.2 KW 4.0 AMP"]),
    ("C9",  ["BIN 1 DISCHARGE", "AUGER", "2.2 KW 4.0 AMP"]),
    ("C12", ["BIN 2 DISCHARGE", "AUGER", "3.0 HP / 4.5 AMPS"]),
    ("C13", ["BIN 2 SCREW", "FEEDER"]),
    ("C16", ["REDRESSER", "2.0 HP"]),
    ("C17", ["BIN 1 AND 2", "ROTARY SEAL"]),
]
for k, (tag, name) in enumerate(dols):
    xc = 705 + k * 66
    xs = drop3(xc, 676, pitch=11)
    spanbox(xc, 662, "KT3-25", w=46)
    for x in xs:
        add("wire", pts=[[x, 651], [x, 600]])
    poles3(xs, 584, tag=tag)
    for x in xs:
        add("wire", pts=[[x, 577], [x, 440]])
    for x, lbl in zip(xs, ("A1", "B1", "C1")):
        add("node", x=x, y=436)
        add("text", x=x + 3, y=426, s=lbl, size=5)
    add("wire", pts=[[xs[1], 434], [xs[1], 416]])
    add("motor", x=xs[1], y=402, tag="M")
    for i, s in enumerate(name):
        add("text", x=xs[1], y=372 - i * 9, s=s, size=6, anchor="c")

meta = {"sheet": 4, "project": "FLOUR ELECTRICAL SYSTEM",
        "title": ["POWER - MOTOR STARTERS 1", "FLOUR PLANT  (ORIG DWG 40631)"],
        "date": DATE, "rev": "A", "elements": E}
json.dump(meta, open("sheet04.json", "w"), indent=1)
print("sheet04.json elements:", len(E))
