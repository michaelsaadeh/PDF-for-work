# Inventory - page 12  (Ingredients System, Sheet 4 of 16, DWG 4069-4, dated 4-10-1990)

Control-voltage ladder. Left vertical rail **A** (wire 6A, off-page arrow top & bottom)
feeds seven horizontal rungs to the right vertical/top **N** neutral bus ("BY OTHER").
Rungs 1-3 = manual refrigerant-valve circuits; rungs 4-7 = remote start/stop
latch circuits for contactors C3-C6 (augers & sifters).

| id | kind | text | notes |
|---|---|---|---|
| 001 | TERM | A | off-page arrow, dir up, top-left (supply feed) |
| 002 | TERM | A | off-page arrow, dir down, bottom-left (rail continues off-page) |
| 003 | WIRE | 6A | left supply rail wire number; tapped at every rung |
| 004 | TERM | N | neutral return bus - top horizontal bus + right vertical rail |
| 005 | LABEL | BY OTHER | vertical note beside N rail (valve wiring by others) |
| 006 | LABEL | REFRIDGE VALVE TANK#1 | rung1 manual switch caption |
| 007 | WIRE | 12 | rung1, switch output to tag box |
| 008 | LABEL | REFRIDGE VALVE #2 | rung1 solenoid-valve box (top-right), sits on N bus |
| 009 | LABEL | REFRIDGE VALVE TANK#3 | rung2 manual switch caption |
| 010 | WIRE | 13 | rung2, switch output to X5-33 |
| 011 | COMP | X5-33 | rung2 in-line fuse tag |
| 012 | LABEL | REFRIDGE VALVE #3 | rung2 solenoid-valve box |
| 013 | LABEL | REFRIDGE VALVE TANK#4 | rung3 manual switch caption |
| 014 | WIRE | 14 | rung3, switch output to X5-34 |
| 015 | COMP | X5-34 | rung3 in-line fuse tag |
| 016 | LABEL | REFRIDGE VALVE #4 | rung3 solenoid-valve box |
| 017 | COMP | X5-35 | rung4 (C3) fuse tag, A-rail side |
| 018 | WIRE | 15 | rung4, X5-35 to REMOTE STOP |
| 019 | LABEL | REMOTE STOP | rung4 pushbutton, normally-closed (pb_nc) |
| 020 | WIRE | 15A | rung4, REMOTE STOP to X5-36 |
| 021 | COMP | X5-36 | rung4 fuse tag |
| 022 | LABEL | STOP | rung4 2nd pushbutton, pb_nc - SYMBOL ONLY, caption NOT printed on this rung (see notes below) |
| 023 | WIRE | 15B | rung4, 2nd STOP to seal-in node |
| 024 | COMP | X5-37 | rung4 fuse tag, remote-start branch |
| 025 | LABEL | REMSTART | rung4 remote-start pushbutton, normally-open (pb_no) |
| 026 | COMP | X5-38 | rung4 fuse tag, remote-start branch |
| 027 | LABEL | START | rung4 local start pushbutton, pb_no (seal-in branch) |
| 028 | LABEL | C3 | rung4 seal-in auxiliary contact (NO), latches C3 |
| 029 | WIRE | 15C | rung4, seal-in node to D/L contact |
| 030 | LABEL | D/L C3 | rung4 overload aux contact, normally-closed (overlined on scan) |
| 031 | COMP | C3 | rung4 contactor coil (AUGER #1) |
| 032 | WIRE | 15E | rung4, indicator-lamp tap (parallel to coil) |
| 033 | LABEL | AUGER #1 | rung4 indicator lamp caption |
| 034 | COMP | X5-39 | rung5 (C5) fuse tag, A-rail side |
| 035 | WIRE | 16 | rung5, X5-39 to REMOTE STOP |
| 036 | LABEL | REMOTE STOP | rung5 pushbutton, pb_nc |
| 037 | WIRE | 16A | rung5, REMOTE STOP to X5-40 |
| 038 | COMP | X5-40 | rung5 fuse tag |
| 039 | LABEL | STOP | rung5 2nd pushbutton, pb_nc - SYMBOL ONLY, caption NOT printed on this rung |
| 040 | WIRE | 16B | rung5, 2nd STOP to seal-in node |
| 041 | COMP | X5-41 | rung5 fuse tag, remote-start branch |
| 042 | LABEL | REMSTART | rung5 remote-start pushbutton, pb_no |
| 043 | COMP | X5-42 | rung5 fuse tag, remote-start branch |
| 044 | LABEL | START | rung5 local start pushbutton, pb_no |
| 045 | LABEL | C5 | rung5 seal-in auxiliary contact (NO), latches C5 |
| 046 | WIRE | 16C | rung5, seal-in node to interlock |
| 047 | LABEL | C3 | rung5 interlock contact (NO) - C5 requires C3 (auger#1) running |
| 048 | LABEL | D/L C5 | rung5 overload aux contact, normally-closed |
| 049 | COMP | C5 | rung5 contactor coil (SIFTER #1) |
| 050 | WIRE | 16E | rung5, indicator-lamp tap |
| 051 | LABEL | SIFTER #1 | rung5 indicator lamp caption |
| 052 | COMP | X5-43 | rung6 (C4) fuse tag, A-rail side |
| 053 | WIRE | 17 | rung6, X5-43 to REMOTE STOP |
| 054 | LABEL | REMOTE STOP | rung6 pushbutton, pb_nc |
| 055 | WIRE | 17A | rung6, REMOTE STOP to X5-44 |
| 056 | COMP | X5-44 | rung6 fuse tag |
| 057 | LABEL | STOP | rung6 2nd pushbutton, pb_nc - caption printed |
| 058 | WIRE | 17B | rung6, STOP to seal-in node |
| 059 | COMP | X5-45 | rung6 fuse tag, remote-start branch |
| 060 | LABEL | REMSTART | rung6 remote-start pushbutton, pb_no |
| 061 | COMP | X5-46 | rung6 fuse tag, remote-start branch |
| 062 | LABEL | START | rung6 local start pushbutton, pb_no |
| 063 | LABEL | C4 | rung6 seal-in auxiliary contact (NO), latches C4 |
| 064 | WIRE | 17C | rung6, seal-in node to D/L contact |
| 065 | LABEL | D/L C4 | rung6 overload aux contact, normally-closed |
| 066 | COMP | C4 | rung6 contactor coil (AUGER #2) |
| 067 | WIRE | 17E | rung6, indicator-lamp tap |
| 068 | LABEL | AUGER #2 | rung6 indicator lamp caption |
| 069 | COMP | X5-47 | rung7 (C6) fuse tag, A-rail side |
| 070 | WIRE | 18 | rung7, X5-47 to REMOTE STOP |
| 071 | LABEL | REMOTE STOP | rung7 pushbutton, pb_nc |
| 072 | WIRE | 18A | rung7, REMOTE STOP to X5-48 |
| 073 | COMP | X5-48 | rung7 fuse tag |
| 074 | LABEL | STOP | rung7 2nd pushbutton, pb_nc - caption printed |
| 075 | WIRE | 18B | rung7, STOP to seal-in node |
| 076 | COMP | X5-49 | rung7 fuse tag, remote-start branch |
| 077 | LABEL | REMSTART | rung7 remote-start pushbutton, pb_no |
| 078 | COMP | X5-50 | rung7 fuse tag, remote-start branch |
| 079 | LABEL | START | rung7 local start pushbutton, pb_no |
| 080 | LABEL | C6 | rung7 seal-in auxiliary contact (NO), latches C6 |
| 081 | WIRE | 18C | rung7, seal-in node to interlock |
| 082 | LABEL | C4 | rung7 interlock contact (NO) - C6 requires C4 (auger#2) running |
| 083 | LABEL | D/L C6 | rung7 overload aux contact, normally-closed |
| 084 | COMP | C6 | rung7 contactor coil (SIFTER #2) |
| 085 | WIRE | 18E | rung7, indicator-lamp tap |
| 086 | LABEL | SIFTER #2 | rung7 indicator lamp caption |
| 087 | FLAG | ? | rung1 in-line tag box on wire 12 reads "X5 ." - numeric suffix illegible/absent; by X5-33/X5-34 sequence it is most likely X5-32, but NOT legible so flagged, not asserted |
| 088 | FLAG | ? | top N-bus is drawn as a busbar with regularly spaced downward terminal "teeth" (comb); no primitive for the teeth - reproduced as a plain horizontal N bus line. Marked BY OTHER on scan |

Notes:
- REFRIDGE is spelled as printed on the 1990 scan (not "REFRIGE").
- Unlabelled 2nd STOP buttons (rungs 4 & 5, ids 022 & 039): the pb_nc symbol is
  unambiguous and identical to the labelled STOP buttons on rungs 6 & 7 (ids 057,
  074). The "STOP" caption is simply not printed on the top two rungs; the symbol
  is still drawn in the layout. No caption is invented at those two locations.
- 3 unlabelled indicator lamps sit below REFRIDGE VALVE #2/#3/#4 (rungs 1-3); their
  only caption is the valve name above them, so they carry no separate text row.
- All wire numbers are unique except 6A (rail) and N (bus), which recur.
