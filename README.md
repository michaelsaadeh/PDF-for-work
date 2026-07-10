# Sonnet pack — scanned schematic -> vector PDF pipeline

## Setup (once)
Put this folder's contents next to the source scan PDF. Ensure deps:
    sudo apt install poppler-utils   (or brew install poppler on macOS)
    pip install opencv-python reportlab

## Kickoff message to paste into Claude Code
    Read PIPELINE.md in this folder and follow it verbatim. The source scan
    is <filename>.pdf. Convert page <N>. Announce each role as you enter it,
    and stop at every gate until it passes.

## What the model is allowed to produce
Only: inventory_pN.md, netlist_pN.md, layout_pN_*.json (optionally via a
script that emits the JSON). Everything else is done by the fixed tools.
If it starts writing ReportLab code or editing tools/, say:
    "Stop. Rule 1 and 2 of PIPELINE.md."

## Regression check (optional, proves the renderer is intact)
    python3 tools/render_layout.py layout_p10.json check.pdf
    python3 tools/verify.py pdf check.pdf inventory_p10.md   -> PASS
