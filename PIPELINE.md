# PIPELINE.md — Schematic Reconstruction Pipeline (follow verbatim)

You are converting one sheet of a scanned 1990 electrical schematic PDF into a
clean vector PDF. **You do not design the workflow, you do not write drawing
code, and you do not invent symbols.** You execute this pipeline exactly. Your
only creative output is DATA: an inventory, a netlist, and a layout JSON. Fixed
scripts do everything else.

## Files in this folder
- `tools/render_page.py`, `tools/crop.py` — study the scan (fixed, do not edit)
- `tools/render_layout.py` — turns layout JSON into the PDF (fixed, do not edit)
- `tools/verify.py` — machine gates (fixed, do not edit)
- `layout_p10.json`, `inventory_p10.md`, `clean_p10.pdf`, `gen_p10_json.py` —
  the approved worked example for page 10. Study all four BEFORE starting.
- The source scan PDF.

## Absolute rules
1. NEVER write ReportLab/drawing code. The drawing is `layout_pN.json` only.
2. NEVER edit anything in `tools/`. If a symbol you need has no primitive in
   `render_layout.py`, STOP and report exactly what is missing.
3. Closed vocabulary: every mark on the scan must be classified as one of the
   symbol types below. If it matches none, it becomes a FLAG row — never
   improvise a look-alike.
4. Faint text that defines a connection: zoom to 3–4x with `crop.py`. If still
   unreadable, FLAG it. Never guess, never omit.
5. A phase is finished only when its gate passes. Do not look ahead.
6. Every item in the inventory must end up in the layout or in the FLAG list.
   Deleting content is the worst possible failure.

## Team of 5 — you act as each role in order
Announce the role as you switch. Each role produces its named artifact and
nothing else.

* **SURVEYOR** — studies the scan; output: structure & risk notes.
* **TRANSCRIBER** — reads everything; output: `inventory_pN.md` + `netlist_pN.md`.
* **DESTROYER (audit 1)** — attacks the transcription against the scan. No
  praise. Output: defect list; loop TRANSCRIBER until empty.
* **DRAFTER** — output: THREE layout variants `layout_pN_a/b/c.json`
  (identical connectivity from the netlist; they differ ONLY in placement and
  wire routing).
* **DESTROYER (audit 2)** — compares all three renders to the scan region by
  region. No praise. Output: defect list per variant + which variant wins.
* **FINISHER** — fixes the winning variant, passes both gates, delivers.

---

## PHASE 1 — SURVEYOR: orient
```
python3 tools/render_page.py <source.pdf> <N>
```
View `overview_pN.png`, then ALL six `zone_pN_r*c*.png`. Confirm the page is
upright (title text readable left-to-right; if not, STOP and report). Write
3–6 lines: what the sheet contains, which regions are dense/risky, where text
is faint. Do not read details yet.

## PHASE 2 — TRANSCRIBER: read everything
For every region, and again for every dense region, make targeted crops:
```
python3 tools/crop.py upright_pN.png x0 y0 x1 y1 3
```
Read coordinates off `grid_pN.png` (labels are pixel coordinates). Use zoom 3–4
for faint text. You must be able to state, for every wire, where both ends go.

Produce `inventory_pN.md` — one row per component and per text string, in this
exact table format (verify.py parses it):
```
| id | kind | text | notes |
|---|---|---|---|
| 001 | LABEL | CONTROL FUSE #2 | caption |
| 002 | WIRE | 5 | wire number, fuse 2 output |
| 003 | COMP | CA3-16 | contactor, 3 poles, row C9 |
| 004 | TERM | N | neutral termination, strip light row |
| 005 | FLAG | ? | tag on riser at ~(1990,1275): unreadable, looks like 3 |
```
kinds: LABEL, WIRE (wire numbers), COMP (component printed tag), TERM (N /
earth / off-page arrow letters), FLAG (unreadable / unclassifiable).

Produce `netlist_pN.md` — connectivity as chains, one per line, using
inventory wording:
```
R rail -> FUSE[2] -> wire 5 -> 240/110 TRANSFORMER primary -> N
240/110 secondary (wire 2) -> ALLEN BRADLEY PSU ; PSU -> earth
```
Electrical sanity check, written explicitly: every chain starts at a source
(rail/arrow) and ends at a real endpoint (N, earth, arrow, coil, motor);
transformer primaries and secondaries both accounted for; no wire with an
unexplained end.

## PHASE 3 — DESTROYER audit 1 (gate T)
Re-open the 3 densest crops plus 2 random ones. Hunt for: strings missing from
the inventory, wires missing from the netlist, chains that contradict the
pixels, guessed faint tags. List defects bluntly. If any defect: back to
TRANSCRIBER. Gate T passes only when a full re-check finds zero defects.

## PHASE 4 — DRAFTER: three layout variants
Page space: landscape A4, frame x 14–828, y 14–581 (y up). Mirror the scan's
arrangement. Write `layout_pN_a.json`, `_b.json`, `_c.json` — same netlist,
different placement/routing. You may write a short Python script that EMITS the
JSON (see `gen_p10_json.py`) — the JSON is the deliverable.

**JSON schema** — `{"page": N, "elements": [...]}`, element types (exact
parameter names; all coordinates in page points):
- `{"type":"wire","pts":[[x,y],[x,y],...]}` orthogonal segments only; add `"dashed":true` for dashed
- `{"type":"lead","x0":..,"y0":..,"x1":..,"y1":..}` short diagonal connector, max 40pt (isolator→motor leads only)
- `{"type":"jdot","x":..,"y":..}` filled junction dot — ONLY at true T/branch points
- `{"type":"node","x":..,"y":..}` open terminal circle
- `{"type":"switch","x0":..,"x1":..,"y":..}` genuine switch pole, horizontal (node-blade-node)
- `{"type":"vswitch","x":..,"y0":..,"y1":..}` genuine switch pole, vertical
- `{"type":"contact","x0":..,"x1":..,"y":..}` relay/contactor contact (circles + bar above)
- `{"type":"contactor","x":..,"gap":18,"ys":[y1,y2,y3],"label":"CA3-16"}` multi-pole block
- `{"type":"gang","x":..,"y0":..,"y1":..}` dashed mechanical link
- `{"type":"fuse","x":..,"y":..,"w":36,"h":12,"label":"3"}` wire enters left edge, exits right
- `{"type":"overload","x":..,"cy":..,"value":"TBC","label":"KT3-25"}`
- `{"type":"box","x":..,"y":..,"w":..,"h":..,"lines":["ALLEN BRADLEY","PSU"]}` x,y = bottom-left
- `{"type":"tagbox","x":..,"y":..,"s":"A.6"}` boxed rack tag centred on a wire
- `{"type":"term","x":..,"y":..}` module terminal hole (circle + diagonal)
- `{"type":"winding","x0":..,"x1":..,"y":..,"n":6}` transformer winding bumps
- `{"type":"core","x0":..,"x1":..,"y1":..,"y2":..}` transformer core lines
- `{"type":"motor","x":..,"y":..,"rating":"3KW","name":"DUST COLLECTOR FAN"}`
- `{"type":"isolator","x":..,"cy":..}` rectangle + ISOLATOR caption
- `{"type":"socket","x":..,"y":..}` outlet circle with pin slots
- `{"type":"lamp","x":..,"y":..}` circle with X
- `{"type":"coil","x":..,"y":..,"tag":"R-2"}` relay coil box on wire axis y
- `{"type":"earth","x":..,"y":..}` hangs below (x,y)
- `{"type":"arrow","x":..,"y":..,"dir":"up|down|left|right","label":"R"}` off-page connector
- `{"type":"text","x":..,"y":..,"s":"...","size":7,"anchor":"l|c|r"}`
- `{"type":"vtext","x":..,"y":..,"s":"RED"}` rotated 90°, reads upward
- `{"type":"header","x":..,"y":..,"s":"OVERLOADS"}` underlined
- `{"type":"vfuse","x":..,"y":..,"label":"1"}` fuse on a VERTICAL wire
- `{"type":"vcontact","x":..,"y0":..,"y1":..}` relay contact on a vertical wire
- `{"type":"pb_no","x0":..,"x1":..,"y":..}` normally-open pushbutton (START)
- `{"type":"pb_nc","x0":..,"x1":..,"y":..}` normally-closed pushbutton (STOP / E-STOP / RESET)
- `{"type":"resistor","x0":..,"x1":..,"y":..,"label":"10 K"}` zigzag resistor
- `{"type":"hatch","x0":..,"x1":..,"y":..}` hatched block (transformer secondary drawn as hatching)
- `{"type":"screen","x":..,"y0":..,"y1":..}` cable-screen bracket (screened cable)
- `{"type":"ladder_no","x":..,"y":..}` PLC ladder NO contact -| |-
- `{"type":"ladder_nc","x":..,"y":..}` PLC ladder NC contact -|/|-
- `{"type":"ladder_coil","x":..,"y":..}` PLC ladder output coil -( )-

**Symbol classification (closed):** KT3-xx → `overload`. CA3-xx and EVERY
relay/auxiliary/overload/counter-output contact → `contact`/`contactor` (bar
above, no blade). Genuine switches only (main switch, control power switch,
micro/selector/pressure/level switches, E-stop, isolator poles drawn as poles)
→ `switch` (blade, no bar). In-line tagged small boxes on wires → `fuse` (a
tag like X1.1 on a wire is a FUSE, not a terminal). Boxed [A.6]-style tags →
`tagbox`. Module pin circles with internal diagonal → `term`. Winding bumps +
parallel core lines → `winding`+`core`. Circle with pin slots → `socket`.
Circle with X → `lamp`. Small rect with R-x tag → `coil`. Power-row rectangle
across 3 phases → `isolator`. START / STOP / RESET / E-STOP buttons (contact
with a T actuator) → `pb_no` / `pb_nc`, NOT plain switch. Multi-position
selector switches (e.g. HOT/COLD/CHILLED) → one `switch` or `vswitch` pole per
position sharing the common wire, joined by a `gang` dashed link, position
names as `text`. Zigzag → `resistor`. Hatched winding block → `winding` +
`hatch`. Screened-cable marks → `screen` + `earth` where the screen is
earthed. PLC-ladder pages → `ladder_no` / `ladder_nc` / `ladder_coil` between
the two vertical rails, address text (I:003, O:002) above each element.
Handwritten annotations on a printed sheet → reproduce the words as `text` at
the same location AND add a FLAG row noting they were handwritten. Anything
else → FLAG.

**Layout conventions:** supply rails run continuously and end only at a real
endpoint; wire-number labels sit ON their segment, just above it, downstream
of the device; N labels in tidy columns; junction dots only at real branches,
plain crossings elsewhere; no title block. Plan text so it cannot collide with
wires (verify.py will catch overlaps).

Gate J, per variant — must PASS:
```
python3 tools/verify.py json layout_pN_a.json
```

## PHASE 5 — DESTROYER audit 2 (gate D)
Render all three and view them:
```
python3 tools/render_layout.py layout_pN_a.json out_a.pdf
pdftoppm -png -r 150 out_a.pdf ra    # then view ra-1.png, repeat for b, c
```
Compare each against `upright_pN.png` region by region: missing items, wrong
symbol type, wrong connectivity, label on wrong segment, crossings drawn as
junctions or vice versa, collisions, routing that doesn't resemble the scan.
Blunt defect list per variant. Pick the winner. If all three share a
connectivity defect, return to TRANSCRIBER.

## PHASE 6 — FINISHER: fix, gate, deliver
Fix every listed defect in the winning JSON (rename to `layout_pN.json`),
re-render, re-view, then both gates must PASS:
```
python3 tools/verify.py json layout_pN.json
python3 tools/render_layout.py layout_pN.json clean_pN.pdf
python3 tools/verify.py pdf clean_pN.pdf inventory_pN.md
```
Deliver: `clean_pN.pdf` + a short note — what the sheet is, and the FLAG rows
with your best reading of each. Nothing else. STOP and wait for approval
before the next sheet.

## STOP conditions (report instead of improvising)
- A tool errors or a gate cannot be made to pass after 3 fix attempts.
- The scan page is a cover page / not a schematic (e.g. page 1) — report it.
- The scan page is FULLY hand-drawn (pages 23-24 of this set): ask before
  starting; if told to proceed, use the ladder/switch primitives and FLAG
  liberally.
- A required symbol has no primitive in `render_layout.py`.
- The page appears sideways/upside-down after render_page.py.
