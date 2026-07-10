# Netlist - page 12 (DWG 4069-4, Ingredients System Sheet 4)

Source = left rail **A** (wire 6A, off-page arrow). Sink = **N** neutral bus
(top busbar + right vertical rail, "BY OTHER"). pb_nc = normally-closed button,
pb_no = normally-open button, (NO)/(NC) = relay/overload contact state.
"[ a || b || c ]" = the three paths are in parallel between the two named nodes.

## Rungs 1-3  — manual refrigerant valves
```
A rail (6A) -> REFRIDGE VALVE TANK#1 switch -> wire 12 -> node12
node12 -> X5[?FLAG] -> REFRIDGE VALVE #2 solenoid -> N (top bus)
node12 -> REFRIDGE VALVE #2 indicator lamp -> N
A rail (6A) -> REFRIDGE VALVE TANK#3 switch -> wire 13 -> node13
node13 -> X5-33 -> REFRIDGE VALVE #3 solenoid -> N
node13 -> REFRIDGE VALVE #3 indicator lamp -> N
A rail (6A) -> REFRIDGE VALVE TANK#4 switch -> wire 14 -> node14
node14 -> X5-34 -> REFRIDGE VALVE #4 solenoid -> N
node14 -> REFRIDGE VALVE #4 indicator lamp -> N
```

## Rung 4 — C3 / AUGER #1
```
A rail (6A) -> X5-35 -> wire 15 -> REMOTE STOP (pb_nc) -> wire 15A -> X5-36
   -> STOP (pb_nc, unlabelled) -> wire 15B == node15B
node15B -> [ (X5-37 -> REMSTART pb_no -> X5-38)  ||  START pb_no  ||  C3 (NO) ] -> node15C
node15C (wire 15C) -> D/L C3 (NC) -> nodeP4
nodeP4 -> C3 coil -> N
nodeP4 -> wire 15E -> AUGER #1 lamp -> N
```

## Rung 5 — C5 / SIFTER #1   (interlocked by C3)
```
A rail (6A) -> X5-39 -> wire 16 -> REMOTE STOP (pb_nc) -> wire 16A -> X5-40
   -> STOP (pb_nc, unlabelled) -> wire 16B == node16B
node16B -> [ (X5-41 -> REMSTART pb_no -> X5-42)  ||  START pb_no  ||  C5 (NO) ] -> node16C
node16C (wire 16C) -> C3 (NO interlock) -> D/L C5 (NC) -> nodeP5
nodeP5 -> C5 coil -> N
nodeP5 -> wire 16E -> SIFTER #1 lamp -> N
```

## Rung 6 — C4 / AUGER #2
```
A rail (6A) -> X5-43 -> wire 17 -> REMOTE STOP (pb_nc) -> wire 17A -> X5-44
   -> STOP (pb_nc) -> wire 17B == node17B
node17B -> [ (X5-45 -> REMSTART pb_no -> X5-46)  ||  START pb_no  ||  C4 (NO) ] -> node17C
node17C (wire 17C) -> D/L C4 (NC) -> nodeP6
nodeP6 -> C4 coil -> N
nodeP6 -> wire 17E -> AUGER #2 lamp -> N
```

## Rung 7 — C6 / SIFTER #2   (interlocked by C4)
```
A rail (6A) -> X5-47 -> wire 18 -> REMOTE STOP (pb_nc) -> wire 18A -> X5-48
   -> STOP (pb_nc) -> wire 18B == node18B
node18B -> [ (X5-49 -> REMSTART pb_no -> X5-50)  ||  START pb_no  ||  C6 (NO) ] -> node18C
node18C (wire 18C) -> C4 (NO interlock) -> D/L C6 (NC) -> nodeP7
nodeP7 -> C6 coil -> N
nodeP7 -> wire 18E -> SIFTER #2 lamp -> N
```

## Electrical sanity check (explicit)
- Every chain starts at a real source (A rail / 6A) and ends at a real endpoint (N).
- All four contactor coils C3, C4, C5, C6 reach N through their D/L (overload NC) contact.
- Each coil self-latches: its own NO aux contact (C3/C4/C5/C6) parallels its start
  buttons between nodes nB and nC — a standard seal-in.
- Two start paths per rung (REMSTART remote + START local), both pb_no, both sealed.
- Two series stops per rung (REMOTE STOP + STOP), both pb_nc — de-energise the coil.
- Interlocks: C5 (SIFTER #1) needs C3 (AUGER #1); C6 (SIFTER #2) needs C4 (AUGER #2).
  Realised by a C3 NO contact in rung 5 and a C4 NO contact in rung 7.
- Indicator lamps (AUGER/SIFTER #n) sit in parallel with their coil across nodeP->N.
- No transformer/motor on this sheet (control ladder only); no wire has an
  unexplained end. Only two items are unresolved and are FLAGGED, not guessed:
  the illegible rung-1 tag (id 087) and the top-bus terminal "teeth" ornament (id 088).
```
