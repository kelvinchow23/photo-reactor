# Audit 12: photoreactor hub at 77d4ecd (independent, read-only)

Date: 2026-12-11. Auditor: fresh agent session with no part in the design. Board: `electrical/designs/hub/photoreactor_hub.kicad_pcb` at commit 77d4ecd (4 layers, 42 x 55 mm), extracted with `git archive` into a scratch folder. Compared with 3cea980 (the layout audit 11 saw before its rework). Nothing in the repository was changed apart from this report.

**Verdict: nothing stops the board working, and it can be built as drawn. One footprint error should be fixed before ordering: the rear pads of both fan terminals (J4, J5) are 1.4 mm shorter than the JILN land pattern and sit 0.7 mm too far back, so the rear solder joints of the two wire terminals will be weak. The fix moves four vias and one track.**

## Scorecard

| Tier | Result | Evidence |
|---|---|---|
| 1. Correct | pass | ERC 0 errors, 0 warnings. Parity 0. Netlist: J4 1 GND, 2 VIN12, 3 TACH_F, 4 PWM_F; J5 1 VIN12, 2 COOL_N; U5 1 SCL, 2 SDA, 3 +3V3, 4 GND. These match the silkscreen labels and the design notes. |
| 2. Within physical limits | pass | Fan 12 V: 0.6 mm on both outer layers. COOL_N: 0.5 mm. Stir ground: 0.6 mm to a via. All are far above 0.18 A and 0.10 A. U1 and U2 input and output capacitors have their own tracks and vias (below). |
| 3. Makeable | **fail, one item** | DRC: 0 errors, 0 unconnected, 10 warnings (8 silkscreen, J4 outline clipped at U5's pad, U5's library copy). But the J4/J5 land pattern is not the manufacturer's (finding 1), and the J4/J5 pads are 0.3 mm from the board edge (finding 3). |
| 4. Testable | pass | Test points on 12 V, 3.3 V, 1.8 V, ground, AIN2 and AIN3. |
| 5. Drawn with care | minor | Route audit: no off-angle tracks, no acute corners, no layer-less vias. There are 2 short jogs and 6 redundant vertices. A redundant router branch on PWM_F runs between R1's pads (finding 2). |
| 6. Works | not yet | Needs bring-up. |

## Checks run

- **ERC** (`kicad-cli sch erc --severity-all`): 0 errors, 0 warnings. Ignored checks are KiCad's defaults (single global label, four-way junction, SPICE, footprint filters).
- **DRC** (`kicad-cli pcb drc --schematic-parity --refill-zones --severity-all`, JLCPCB 4-layer rule file): 0 errors, 0 unconnected pads, 0 parity issues, 10 warnings:
  - 8 silkscreen-to-silkscreen overlaps;
  - J4's outline clipped by solder mask at U5 pad 4;
  - U5's footprint differs from the library copy (local edit, as before).
- **The two new rule exceptions** (verified by deleting them in a scratch copy and running DRC again):
  - The H3/H4 exception hides exactly two courtyard overlaps, J4 with H3 and J5 with H4. It hides nothing else.
  - The J4/U5 exception has no effect. J4's courtyard is on B.CrtYd and U5's only on F.CrtYd, and KiCad does not compare courtyards on opposite sides. DRC reports nothing for this pair with or without the rule.
  - Consequence: DRC does not check the real conflict at all, which is U5's lead and solder joint under J4's latch on the back. The rule is harmless, but its comment overstates what it does.
- **Route audit** (`pcb_route_audit.py --power-min 0.5 --drc`):
  - DRC clean.
  - Decoupling capacitors: median 3.1 mm, worst 3.9 mm (C10).
  - The 50 "thin power track" flags are all ground stubs of 0.2 to 0.4 mm at the sensors' fine-pitch pads, as before.
  - Critical-net ratios: COOL_N 1.12, TACH_F 1.02, PWM_F 1.40, VIN12 1.55.
- **J4/J5 against the JILN drawing** (JL212R-SMT-350XXBP1 rev A, PCB LAYOUT view, measured off the drawing at 34.9 px/mm):
  - Correct: pitch 3.5 mm; body 3.5 x (N-1) + 4.2 = 14.7 mm (4-pole) and 7.7 mm (2-pole); pin 1 at 2.1 mm from the body end; body depth 12.3 mm, 13.8 mm with the latch; wire-entry face 0.4 mm ahead of the front pad centre; the courtyard is 0.25 mm clear of pads and body.
  - Wrong: the rear pads (finding 1).
  - Wire entry faces the lower edge: the entry face is at y 53.1, 1.9 mm inside the edge, as the design notes say.
  - 3D model: feet 0.4 mm thick, body to 8.9 mm, latch from 4.4 to 6.9 mm. The model's rear foot follows the same misreading as the pads.
- **Pole order** (verified pad by pad, viewed from the back): G, +, T, P over J4 pads 1 to 4 at x 22.0, 18.5, 15.0, 11.5; + and - over J5 pads 1 and 2 at x 30.5 and 27.0. These match the netlist.
- **Fan paths**:
  - 12 V: J1 pin 1, then the 0.8 mm front trunk, then 0.6 mm to J4 pin 2 and J5 pin 1, with a via at each.
  - COOL_N: Q1 drain, 0.5 mm back, a via, 0.5 mm front, a via, J5 pin 2. Q1 pins 1 G, 2 S, 3 D are correct for AO3400A.
  - D1: cathode (pad 1) on VIN12 and anode on COOL_N, beside Q1. Correct.
- **Regulator loops**:
  - U1 (HT7533-1, SOT-89: 1 GND, 2 VIN, 3 VOUT): C2 on 12 V with a 0.6 mm track to the tab and a ground via. C3 on a 0.5 mm track from pin 3, with a 3.3 V via and a ground via.
  - U2 (XC6206: 1 VSS, 2 VOUT, 3 VIN): C4 at VIN on 0.5 mm, C5 at VOUT on 0.5 mm, each with its own ground via.
  - Both are LDOs, so they have no switching loop.
- **U5 after the turn** (verified):
  - Pads: 1 SCL (23.54, 37.5), 2 SDA (21.0, 34.96), 3 +3V3 (18.46, 37.5), 4 GND (21.0, 40.04). The can centre is unchanged at (21, 37.5).
  - Pin order and tab: the order is the same as before the turn, and the tab mark is between pins 1 and 4.
  - Plane connections: all pads use thermal reliefs (THT_THERMAL).
  - Clearance: no other net's track or via is within 0.6 mm of any U5 pad on either outer layer.
  - C10: on +3V3 and GND, each through its own plane via. It is 3.9 mm (centre to centre) from pin 3.
- **U5 pin 4 under J4's latch** (F-085, measured):
  - The latch covers y 39.3 to 40.8, which covers the whole pad (39.44 to 40.64). The main body wall is 0.16 mm from the pad.
  - The pad cannot be seen from above in the back render, so the joint cannot be inspected once J4 is fitted.
  - F-085 already covers the assembly instruction. Not raised again.
- **Fiducials**: three per side, at (3, 16.5), (13, 16.5) and (38.5, 3) (finding 4).
- **Silkscreen**: text 1.0 mm high with 0.15 mm lines throughout. Fan pole labels are clear of pads (closest: G at 0.19 mm from U5 pad 4) (finding 5).

## Findings

### 1. J4/J5 rear pads do not follow the JILN land pattern (high, verified)

- **Where:** footprints `JILN_JL212R-SMT-35004BP1_1x04...` and `...35002BP1_1x02...`, all rear pads. On the board they are at y 42.75.
- **Evidence:**
  - The JILN PCB LAYOUT view draws both rows of pads the same size: 1.60 x 4.00 mm, 13.25 mm over both rows, so the row centres are 9.25 mm apart. The 2.60 mm dimension points at the hatched lead foot inside the pad, not the pad. The side view agrees: two feet, each 2.60 long, 11.85 mm tip to tip.
  - The footprint has the rear pad at 1.6 x 2.6 mm, 9.95 mm behind the front pad (spanning 8.65 to 11.25). The outer edge is right, but the inner 1.4 mm is missing.
  - By the drawing, the rear foot (7.95 to 10.55 mm) overhangs the pad's inner end by 0.7 mm. By the project's own 3D model, it overhangs by 0.45 mm.
  - The overhang is at the heel, where the foot bends down from the body. The heel fillet is the strongest part of a gull-wing joint.
- **Why it matters:**
  - These are wire terminals with no locating pegs. Every push-in and every release puts load on the solder joints alone, and half of those joints are short of pad.
  - JLCPCB's inspection may also query the pattern.
- **Fix:**
  - Rear pads to 1.6 x 4.0 mm at 9.25 mm behind the front pad. Correct the 3D models' rear feet to match.
  - Tried on a scratch copy, this gives 1 short and 4 via errors:
    - TACH_F's track at y 44.5 then crosses J4 pin 4's rear pad (PWM_F);
    - the vias at (22.0, 45.2) GND, (18.5, 45.2) and (30.5, 45.2) VIN12, and (27.0, 45.2) COOL_N then sit inside the pads.
  - Move those vias to about y 46.5 (there is 5 mm free between the rows) and reroute TACH_F. Then run DRC and the audit again.

### 2. Redundant router branches on the stir-fan signals; PWM_F runs between R1's pads (low, verified)

- **Where:** PWM_F and TACH_F, between R1, R2 and J4.
- **Evidence:**
  - Each J4 pole has two pads joined inside the part, and Freerouting routed to both pads. PWM_F leaves R2 twice: once to the front pad and once around R1 to the rear pad.
  - The second branch runs at x 5.56, between R1's pads under its body. It is 0.24 mm from R1 pad 2 (TACH_F) and 0.36 mm from pad 1 (STIR_TACH).
  - TACH_F has a similar extra branch (13.81, 44.5) to (15.0, 45.69).
- **Why it matters:**
  - A track under an 0603 between its pads risks a bridge when R1 is reworked.
  - The extra loops do nothing, since the part joins the pads.
- **Fix:** when rerouting for finding 1, route each signal to one pad of its pole only, and keep PWM_F out from under R1.

### 3. Fan terminal pads 0.3 mm from the lower board edge (medium, verified)

- **Where:** J4 and J5 front pads, y 50.7 to 54.7. The board edge is at y 55.0.
- **Evidence:**
  - Measured from the pads to Edge.Cuts. The next closest copper is the J1/J2/J3 mounting pads, at 0.51 mm.
  - JLCPCB's 0.20 mm rule passes. The skill's 0.5 mm comfortable value does not, nor does JLCPCB's 0.4 mm copper-to-V-cut, if a panel rail is cut along this edge.
  - Two-sided assembly (Standard PCBA) needs rails.
- **Why it matters:** with routing tolerance or a V-cut rail on this edge, the pad ends can be nicked or exposed at the edge.
- **Fix:**
  - Shorten the outer end of each front pad by 0.3 mm. The model's foot tip is at 1.1 mm from the pad centre, so the pad still runs 0.6 mm past it.
  - Or move J4/J5 0.2 mm up.
  - In either case, ask JLCPCB for rails on the left and right edges only.

### 4. All fiducials sit in the top third of the board (low, verified)

- **Where:** FID1 to FID6.
- **Evidence:**
  - Both sides use (3, 16.5), (13, 16.5) and (38.5, 3). FID3 and FID6 moved there from (11.5, 48.5) when J4 took the lower edge.
  - The triangle covers y 3 to 16.5 of a 55 mm board, and two of its corners are only 10 mm apart.
  - The fine-pitch parts lie outside it: U3 (TSSOP, 0.5 mm) at y 29 on the back and U4 (OLGA, 0.8 mm) at y 28.5 on the front.
- **Why it matters:** placement of the fine-pitch parts is extrapolated from a thin triangle. JLCPCB's rail fiducials limit the effect if they panelize.
- **Fix:** move FID3 and FID6 to a free spot in the lower half (not under J4/J5, clear of the hole keep-outs), with 1 mm clear around the mask opening. Check with DRC.

### 5. Silkscreen: J6's reference printed over the I2C label (low, verified)

- **Where:** back, at (34.0 to 34.6, 31.0).
- **Evidence:**
  - DRC reports 0.04 mm between them, and in the back render "J6" and "I2C" merge into one illegible mark.
  - TP1, TP3, TP4, TP5 and TP6 references touch their own circles (0.08 to 0.13 mm).
  - The B label is 0.13 mm from J5's outline.
- **Why it matters:** bring-up and wiring read these labels.
- **Fix:** hide J6's reference (the I2C label names it) or move one of the two. Nudge the TP references 0.1 mm off their circles.

## Checked and correct (not findings)

- J4 and J5 bodies clear 6 mm M3 heads at H3 and H4 by 0.4 mm. Their pads are outside the hole keep-outs. R2 is 4.3 mm from H3's centre (F-087 stands).
- Every net that touches a moved part is connected (0 unconnected, parity 0).
- The 12 V trunk and the LED-module feeds are unchanged from 3cea980; only the fan stubs are new.
- C1 (12 V bulk) is next to J1's 12 V via. Its ground goes through a 0.25 mm stub to a via, which is acceptable for a bulk capacitor.
- C10 now sits on the front (vial side) at (14.6, 37.5), 0.8 mm outside the can's outline. **Not verified:** the housing's fit around it. The housing is to be checked from the new board STEP (F-082).
