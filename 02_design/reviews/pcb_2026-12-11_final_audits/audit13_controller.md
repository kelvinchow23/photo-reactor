# Audit 13: photoreactor controller at 99d9a3d (independent, read-only)

**Verdict:** nothing found that stops the board working or being built. The fixes for audit 10 are on the board and correct. The commit also re-ran the autorouter over about 70 nets, and the design notes do not say so. I checked that re-route and it broke nothing. The open items are the same ones as before: J1 and the Pi socket are hand-fitted and not marked that way, and there is no part number or revision on the silkscreen.

I worked on a copy made with `git archive` (scratchpad `audit13/`, with 2bc407c beside it for the diff). Nothing in the repo was touched except this report.

## Check results (scorecard)

| Tier | Result | Numbers |
|---|---|---|
| 1. Correct | pass | ERC `--severity-all`: 0. DRC schematic parity: 0. Schematic change from 2bc407c: only J21 gains `LCSC C160404`. |
| 2. Within physical limits | pass (as before) | Power track widths are unchanged apart from +12V, which got wider (below). Decoupling: 9 capacitors, median 2.0 mm, worst 2.9 mm. C8 is 1.6 mm from U1's VIN. The 3 A input limit (F-073) still applies. |
| 3. Makeable | pass, with open BOM items | DRC (`--severity-all --schematic-parity --refill-zones`): 0 errors, 0 unconnected, 17 warnings (silk_overlap 7, silk_over_copper 7, silk_edge_clearance 3, all at J1). |
| 4. Testable | pass | All test points are labelled. TP?02 now sits on the hand-drawn IMON line. |
| 5. Drawn with care | pass, minor tidy items | Route audit: no flags. 1795 segments, 366 vias. Tidy-up only: 27 short jogs, 16 redundant vertices. |

- **DRC with the two board rules removed:** 49 violations. These are the 17 warnings, plus exactly 16 via-to-pad (four vias in pad 17 of each of U101 to U401), plus exactly 15 courtyard overlaps with A21 (the 15 parts the rule names). One lib_footprint_issues entry is an artefact of my copy. The rules hide nothing else.
- **Via-to-pad spacing, my own measurement** (pad shape to via ring, all pads on the outer layers): smallest is 0.208 mm (new via at (20.46, 43.19) to TP4). Next are 0.216 mm (TP5) and 0.26 mm (TP2). The only vias closer than that are the 16 intended eFuse vias.
- **Edge and holes:** nearest track is 2.48 mm from the edge and the nearest via 2.31 mm. Every track is at least 7.5 mm from a mounting-hole centre.

## What changed from 2bc407c to 99d9a3d (measured)

- **Parts:** only R119, R219, R319 and R419 moved, from (17.2, 22.3) to (25.6, 18.4) on port 1, and the same on each port. J21 gained its LCSC number. The U102 to U402 references are now hidden. No part was added or removed (187 in total).
- **Zones:** the same, apart from the order of the rule areas in the file.
- **Rule file:** the Pi courtyard rule now names its 15 parts. The logic is correct: A21 against one of the listed references.
- **Silkscreen text:** "draft 2026-12-10" is removed. "I2C 3V3" is added by J21. "PORT n" moved 1.4 mm left.
- **Tracks and vias:** 1998 segments became 1795, and 412 vias became 366. 46 vias left the board and 183 were added, so most vias were redrawn. 73 nets have changed copper: every Pi-side and port control net (EN, FLT_N, COOL, DIM, STIR, the channel SDA and SCL, P?_IMON), plus +3V3, GND stubs, OVP_SET, the 5V_BUCK LED and test-point branch, and the thin +12V branches. **This was a full re-route by the router, not only the listed fixes.**
- **Locked (hand-drawn) copper:** the only locked tracks removed are the four short IMON_PIN stubs. The only ones added are 5 per port on IMON_PIN. MODE, stir PWM, tach, SDA_C and SCL_C keep identical copper on all four ports (route audit: the same lengths and vias as at 2bc407c).

## The audit 10 fixes in design notes section 23, one by one

- **F-069, J21's LCSC number. Verified.** C160404 is in the schematic and on the board. The parts library has ECJ-0005 = JST SM04B-SRSS-TB(LF)(SN), LCSC C160404, an Extended part. J21 is surface-mount on the top side, so JLCPCB places it.
- **F-070, thermal vias. Verified.** Each pad 17 keeps four GND vias at y 14.0 and 17.0 (port 1: x 17.9 and 19.7), all locked. The mask opening is 2.66 x 2.46 mm (y 14.27 to 16.73). Each via's 0.3 mm hole ends 0.12 mm outside that opening, and the paste apertures are 0.24 mm from the hole. The via ring reaches 0.03 mm into the opening. The tenting web is 0.12 mm, just above JLCPCB's 0.10 mm bridge. That is acceptable, with little margin for mask registration.
- **F-072, IMON line. Verified.** On all four ports the route is pin 10, then R105, R119 and TP?02, hand-drawn and locked on the front. It is 7.3 mm long with no vias (it was 32 to 51 mm with 2 to 4 vias). Nothing else runs between the pin and R119. Nearest neighbour: the ILIM track is 0.64 mm from R119's ADC-side track.
- **F-074, Pi courtyard rule. Verified** (see the DRC check above).
- **F-075, silkscreen. Partly done.** "Draft" is gone and J21 is labelled. But "PORT 1", "PORT 2" and "PORT 4" still overlap the GND pad 2 of C104, C204 and C404 (DRC), so "PORT n moved" did not clear it. See finding 3.
- **Claimed numbers:** ERC 0, DRC 0 errors / 0 unconnected / parity clean, 17 silkscreen warnings, 366 vias, no via under 0.20 mm from a pad. **All reproduced.**

## Findings (most severe first)

1. **Medium (records). The commit re-routed most of the board, and the design notes do not say so. Verified (board diff).**
   - Where: `design_notes.md` section 23, "After audit 10"; 73 nets on the board.
   - Evidence: 46 vias left the board and 183 were added, and about 880 segments changed. The re-route covers every port control and Pi-side net, +3V3, OVP_SET, and branches of +12V and 5V_BUCK. The note lists only the R119 move, the via removal, the rule and the silkscreen.
   - Why it matters: audit 10's measurements of the autorouted nets no longer describe the board. These include which nets pass under the buck, the P?_IMON lengths, and the +3V3 vias (1 then, 8 now). A reviewer reading the notes would not know a re-check was needed. I re-checked the main ones and the result is good. Back-layer nets under U1/L1's switch area went from 7 (P1_EN, P1_FLT_N, P1_SCL, P1_SDA, P2_DIM_A, P2_EN, P3_COOL) to 2 (P2_DIM_A, P2_DIM_B), with both planes in between. The +12V branches to TP1, D1, R4 and R2 changed from 0.2 mm tracks (44 mm in total) to 1.5 mm stubs into the In2 plane.
   - Fix: add one line to section 23 saying the router was re-run over the unlocked nets, and that the locked nets were kept.

2. **Low. The ADC-side IMON lines got longer and two of them run side by side. Verified (measured).**
   - Where: /P2_IMON and /P3_IMON, from R219/R319 to U22.
   - Evidence:
     - Routed lengths, old to new: P1 172 to 129 mm, P2 109 to 150 mm, P3 127 to 114 mm, P4 85 to 67 mm.
     - P2_IMON goes along the top on the front at y 4.92, 45 mm across ports 3 and 4 between the connector pins and the board edge. It then runs down the right side on the back at x 114.25 for 46 mm.
     - P3_IMON runs beside it at x 113.59 (0.66 mm pitch) for about 44 mm.
   - Why it matters: very little. Each line has a 10k source and its 100 nF capacitor at the ADC (corner about 160 Hz), so coupling from neighbouring lines is filtered. Crosstalk between two slow, filtered channels is negligible. It is untidy, not a fault.
   - Fix: none needed for this order. If routing is done again, draw the four P?_IMON lines by hand and lock them, as was done for IMON_PIN.

3. **Low (cosmetic). Silkscreen. Verified (DRC and positions).**
   - Where: F.Silkscreen.
   - Evidence:
     - "PORT 1", "PORT 2" and "PORT 4" (y 9.4) overlap the GND pad 2 of C104, C204 and C404. The design note says "PORT n moved", but it moved only 1.4 mm.
     - The new "I2C 3V3" label (111.0, 57.2) and the J21 reference (112.3, 62.0) both cross A21's outline line at x 112.43.
     - The U102 to U402 references are hidden, so the ESD arrays have no designator on the board (skill, Layout 17).
     - U1's reference is over C4 pad 1, U22's over C22's pads, and U24's over C24 pad 2. "5V" touches C1's outline. J1's outline crosses the board edge.
     - Still no part number or revision on the board (F-075 is open).
   - Why it matters: JLCPCB clips silkscreen off pads, so the result is only missing or cut text. The PN and revision are needed for traceability once allocated.
   - Fix: move "PORT n" about 1.5 mm further left or up. Move "I2C 3V3" and the J21 reference right of x 112.6. Show the U?02 references somewhere clear. Add the PN and revision when allocated.

4. **Low. The two hand-fitted through-hole parts are not marked for assembly, and no symbol carries an OTS part number. Verified (board and schematic fields).**
   - Where: J1 (Würth 694106301002) and A21 (2x20 socket). PN fields on all four sheets.
   - Evidence: J1 and A21 have through-hole pads and no LCSC number, and are not marked DNP or excluded from the BOM. Every other fitted part has an LCSC number. A count of `property "PN"` over the four sheets gives 0. Neither the barrel jack nor the socket has an OTS PN or LCSC field to say how it is supplied.
   - Why it matters: the add-on says through-hole parts are marked DNP for JLCPCB and fitted by kc. As the files stand, the JLCPCB BOM and placement export will list J1 and A21 with no part number, and that becomes a question from the assembler, which stops the clock. Skill section 3.2 asks for a `PN` field on every symbol for the BOM read-out. F-069's open half (the BOM note) covers part of this.
   - Fix: mark J1 and A21 DNP (or exclude them from the JLCPCB BOM and placement file) with an MPN and a supplier for hand-fitting. Add the OTS PN field to the symbols before the build-document BOM is drawn from them.

5. **Low (information). The eFuse thermal vias have little tenting margin. Verified (measured).**
   - Where: U101 to U401, pad 17, vias at y 14.0 and 17.0.
   - Evidence: the via ring is 0.03 mm inside the mask opening. The mask web from the hole edge to the opening is 0.12 mm, against JLCPCB's 0.10 mm minimum mask bridge.
   - Why it matters: with mask misregistration of 0.05 mm or more, a sliver of the hole edge may be exposed, and a little solder can wick into it. There is no short (same net) and the joint is not at risk.
   - Fix: none needed. Or move the via rows to y 13.85 and 17.15, which puts the rings fully under mask.

6. **Low (tidiness). The router's cable-dimming lines have small stair-steps and the four ports are no longer routed alike. Verified (route audit and segments).**
   - Where: /Port n/DIM_A_C and /Port n/DIM_B_C near the connectors, e.g. port 1 around (16.0 to 17.4, 8.4 to 9.2).
   - Evidence: bends per connection on port 1 DIM_A_C went from 4 to 14, and on DIM_B_C from 6 to 11. Short 0.5 mm jogs appear on the back. Port 3 DIM_A_C now has 0 vias while the other ports have 2.
   - Why it matters: tier 5 only. These are slow logic-level lines; the route audit flags nothing.
   - Fix: optional clean-up pass. Not needed for this order.

## Whole-board pass (lighter): checked and found correct

- **Power:** J1, F1 (2.0 mm), Q1, then +12V into In2, are as at audit 10. Q1's source pads are joined by 0.4 mm links, with a 1.5 mm trunk on pad 2. D1 is now fed from the plane through a via 1.2 mm from its pad. The OVP divider (R4 100k, R5 10k, R6 47k, C7 1 nF) is one shared net to all four OVP pins (unchanged). The trip point is about 15.6 V, as audit 10 computed.
- **Buck:** U1 VIN reaches C8 on 0.5 mm. The SW node was widened from 0.2 to 0.5 mm on the L1 leg. The FB tap at U1 pin 1 is unchanged. TP2 and the 5 V LED now take 5V_BUCK through a 0.2 mm back-layer branch: a sense-only and LED-only load, which is fine.
- **Planes:** In1 GND and In2 +12V are each a single zone, unchanged. The new vias add only small holes.
- **Hand-drawn port lines:** lengths and vias are identical to audit 10 on all four ports. F-071's stubs remain, as accepted.

## Not checked

- LCSC stock today, and that every other LCSC number matches its MPN (only J21 was checked).
- Datasheets were not re-read. Pinouts were taken as audit 10 checked them; ERC and parity are clean.
- Mechanical fit against the housing (F-062), part heights under the Pi, and thermal or EMC behaviour on a built board.
- Back-side render. Only the top 3D render was inspected.
