# Flour Electrical System redraw - progress tracker

Task: redraw all 24 scan pages of Flour_Electrical_System_20230822.pdf as ONE
unified modern package in the style of the user's Ian_Example.pdf. User-approved
conventions (do not re-ask):
- A3 landscape, grid border 1-12/A-G, MINIMAL title block (project, title,
  sheet no, date 13/7/2026, rev A). No logos.
- Renderer: newtools/render_sheet.py (mine, extendable). Verifier:
  newtools/verify_sheet.py (gate json + gate pdf must PASS per sheet).
- Generators: newsheets/gen_*.py emit sheetNN.json; render to out_sNN.pdf.
- Hybrid tags: keep ALL original wire numbers / X-tags / C-tags verbatim;
  add net labels + (sheet.grid) cross-refs. Real voltages (24V AC control!).
- Power sheets: horizontal R/W/B busbars top, vertical starter drops.
  Control sheets: vertical rail or fused drops - my choice per sheet.
- Illegible/ambiguous items -> verification register on SHEET 2 (gen_pilot.py)
  + batch-ask the user at section checkpoints ("ask me about it" policy).
- SPARE sheets scattered (12, 28, 29). Orig 4069-15/16 not in scan.
- Commit + push each sheet to branch claude/approach-2-ex42xq (orphan storage).

## Sheet map (new no. <- scan page / orig DWG)  [x]=done, gates PASS
- [x] 1  TITLE                      (gen_pilot.py)
- [x] 2  GENERAL NOTES + V-register (gen_pilot.py)  V1-V5 so far
- [x] 3  DRAWING LIST (draft)       (gen_pilot.py)
- [x] 4  <- p2  40631 QB power 1    (gen_s04.py)
- [x] 5  <- p3  40632 QB power 2 + control supply (gen_s05.py)
- [ ] 6  <- p4  40633 QB analogue inputs (bin weighing)
- [ ] 7  <- p5  40634 QB PLC inputs 1
- [ ] 8  <- p6  40635 QB PLC inputs 2
- [ ] 9  <- p7  40636 QB PLC outputs 1 (handwritten mods p7!)
- [ ] 10 <- p8  40637 QB PLC outputs 2
- [ ] 11 <- p24 hand-drawn 2020 E-stop / wash bay circuit
- [ ] 12 SPARE
- [ ] 13 <- p9  4069-1 ING power 1
- [ ] 14 <- p10 4069-2 ING power 2 + control (inventory_p10.md has full data!)
- [ ] 15 <- p11 4069-3 ING control incorporators (handwritten WASH BAY notes)
- [x] 16 <- p12 4069-4 ING control refrig/augers/sifters (gen_pilot.py; also
        inventory_p12.md + netlist_p12.md at repo root = full transcription)
- [ ] 17 <- p13 4069-5 ING PLC outputs 1 (selector valves, 240V module)
- [ ] 18 <- p14 4069-6 ING PLC outputs 1 cont (pumps, SV1-7, PV1)
- [ ] 19 <- p15 4069-7 ING PLC outputs 2 (PV2-10, status lamps)
- [ ] 20 <- p16 4069-8 ING PLC outputs 3 (status lamps, CIP)
- [ ] 21 <- p17 4069-9 ING PLC inputs 1 (R-1 estop, Liquiphants FTL160)
- [ ] 22 <- p18 4069-10 ING PLC inputs 2 (water source sel, pump pb's)
- [ ] 23 <- p19 4069-11 ING PLC inputs 3 (dest selectors, CIP)
- [ ] 24 <- p20 4069-12 ING product valve microswitches 1 (PV1-6, X5-11..24)
- [ ] 25 <- p21 4069-13 ING product valve microswitches 2 (PV8-10, X5-25..30)
- [ ] 26 <- p22 4069-14 ING counter & flow transducer (S/W 117N, prescaler)
- [ ] 27 <- p23 hand-drawn PLC ladder rung (flour plant fault O:002)
- [ ] 28 SPARE
- [ ] 29 SPARE
- [ ] final: renumber cross-refs, regenerate sheet 3 drawing list, pdfunite all
      -> flour_electrical_system.pdf, deliver + final commit.

## Verification register so far (sheet 2)
V1 s16 X5-32* inferred; V2 s16 STOP captions added; V3 s4 dup C4/C5/C6 on
2-speed group; V4 s5 X1.1/X1.2 vs XL.1/XL.2; V5 s5 open control-fuse supply.
Pending user batch-ask at QB checkpoint: V3, V4.

## Study workflow per sheet
cd scratchpad/study && python3 tools/render_page.py <scanpdf> N
view zone_pN_r*.png (6), crop.py for fine text. Scan pdf path:
/root/.claude/uploads/7e6b14a5-aa15-5bb8-ad1e-1570d7b0064c/78ecf45d-Flour_Electrical_System_20230822.pdf
