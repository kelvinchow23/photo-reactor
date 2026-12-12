# Audit 10: controller board at 2bc407c (independent, read-only)

**Verdict:** nothing found that would stop the ordered board working or being built. One thing to settle before ordering: three parts carry no LCSC number (finding 1), so JLCPCB will not fit them as the files stand. Everything else is small.

Worked on a copy (scratchpad `audit10/`); the repo was not touched. The worktree HEAD was 2bc407c.

## Tool results

- **ERC** (`--severity-all`): 0 violations. (Netlist export prints "schematic has annotation errors"; already recorded in F-068.)
- **DRC** (`--severity-all --schematic-parity`): 0 errors, 0 unconnected, 0 parity. 21 warnings: silk_overlap 10, silk_over_copper 8, silk_edge_clearance 3 (all three are J1's outline at the bottom edge).
- **DRC with the two board-specific rules removed:** 60 violations = the same 21, plus 24 via-to-pad (exactly the 6 vias in pad 17 of each of U101 to U401) and 15 courtyard overlaps (A21 against U21, U22, U23, U24, C21, C22, C23, C24, C25, C27, C28, C29, C30, R21, R22). The custom rules hide nothing else.
- **pcb_route_audit.py:** no flags. 1998 segments, 412 vias, 187 footprints; 9 decoupling capacitors, median 2.0 mm, worst 2.9 mm; C8 1.6 mm from U1's +12V pin.

## Findings (most severe first)

1. **J1, J21 and the Pi socket (A21) have no LCSC number. Verified (schematic fields).**
   J1 has MPN 694106301002 only, J21 has SM04B-SRSS-TB only, A21 has a text description only. Every other fitted part has an LCSC number. With JLCPCB assembly these three arrive unpopulated: the board then has no power input and no Pi socket until hand-soldered.
   Fix: add LCSC numbers (or decide they are hand-fitted and say so in the BOM). I could not check LCSC stock or that the existing numbers match their MPNs.

2. **Two of the six thermal vias in each eFuse pad are open to solder. Verified (measured).**
   U101 pad 17 copper is 3.4 x 5.0 mm, the mask opening 2.66 x 2.46 mm, paste two apertures 2.14 x 0.99 at y 14.88 and 16.11. Vias (0.6/0.3) at (17.9, 15.5) and (19.7, 15.5) sit inside the mask opening in the 0.24 mm gap between the two paste apertures; the 0.3 mm hole overlaps both apertures by about 0.03 mm. The other four (y 14.0 and 17.0) are under mask. Same on U201, U301, U401. Solder will wick into those two holes per part; with 0.3 mm holes this usually costs a little solder, not a joint. Same class as F-058.
   Fix: accept and tell the assembler, or move those two vias to y 14.0/17.0 rows (under mask) or drop them (four tented vias are enough for 0.6 W worst case).

3. **On two of the four clamped lines per port the ESD pad is on a short stub, not in line. Verified (traced copper, all four ports identical).**
   - STIR_PWM: pin 8 -> U102 pad 3 centre (21.76, 24.95) -> R110/R109. In line. J to clamp 18.6 mm.
   - SDA_C: pin 4 -> via (24.04, 26.10) -> U102 pad 4 -> R117. In line. 20.8 mm.
   - SCL_C: pin 3 -> via (25.35, 23.20), which lands between U102 pad 6 and R118: 1.37 mm of track left to the clamp pad, 1.12 mm right to R118.
   - STIR_TACH: pin 10 -> via (21.76, 21.90); the clamp (U102 pad 1) is a 1.15 mm front-layer stub from that via, and the line carries on along the back to R112/D103/R113.
   About 1 to 2 nH of stub; no practical loss of protection, and far better than the 19 to 57 mm branches of F-065. But the design notes' statement "each cable line runs connector pin, ESD array pad, then its series resistor" is not true for SCL and tach.
   Fix: accept and correct the note, or move the SCL via to the left of pad 6 and bring the tach back-layer track up through the pad.

4. **IMON pin to R119: 32 to 51 mm for parts 7 mm apart. Verified (measured).**
   /Port n/IMON_PIN: P1 34.1 mm total (pin to R119 29.8 mm, 2 vias), P2 32.2 mm (2 vias), P3 50.7 mm (pin to R119 50.3 mm, 2 vias), P4 36.5 mm (4 vias). Router-drawn (unlocked), mostly on the back. P3 runs 27.9 mm beside P3_FLT_N at 0.20 mm; P1 14.4 mm beside P1_FLT_N and 5.5 mm beside STIR_TACH. Only U?01 pin 10, R?05, R?19 and TP?02 are on these nets: no capacitor (C27 to C30 are on /Pn_IMON with R?19 pad 2 and the ADC pin, as intended). Track capacitance is a few pF: not a "bypass capacitor" in the datasheet's sense (10k x 5 pF = 50 ns). FLT only switches at a fault. Not a functional problem.
   Fix (tidy): draw pin 10 -> R105 -> R119 by hand on the front, about 8 mm, and lock.

5. **Input path is sized for the 3 A adapter, not for 8 A. Verified (measured widths; IPC-2221 estimate).**
   VIN_RAW and VIN_FUSED are 2.0 mm front tracks (16.8 and 5.7 mm): about 4 A for 10 C rise, about 17 C at 5 A (F1's hold current), about 50 C at 8 A. +12V leaves Q1 on a 1.5 mm trunk into the plane through six 0.8/0.4 vias; Q1's three source pads are joined by 0.4 mm links with the trunk on pad 2 only. Each port: two 0.8/0.4 vias from the plane, 0.8 mm to the IN pins; PORT_12V 0.8 mm (about 2 A for 10 C rise), pin 12 fed through two vias in series along a 17.5 mm back track. All fine for 0.55 A per port typical, 2 A limit, 3 A adapter.
   Fix: none for this order. If four ports at 2 A is ever wanted, widen VIN to a pour and change the jack and fuse.

6. **The Pi courtyard rule is wider than it needs to be. Verified.**
   `A.Reference == 'A21' || B.Reference == 'A21'` with severity ignore hides any future part placed under or into the Pi outline, including a tall one. Today it hides only the 15 listed above, all 0603/1206/TSSOP/SSOP (tallest C25, 1206, about 1.8 mm).
   Fix (optional): name the 15 references in the rule, or leave it and re-run DRC without the rule after any placement change.

7. **Silkscreen, cosmetic. Verified (DRC + positions).**
   - "draft 2026-12-10" at (76.0, 81.8) will be printed on the ordered board; still no part number or revision.
   - U102/U202/U302/U402 references overlap their own pin-1 triangle (21.4, 22.5 on port 1).
   - "PORT n" is clipped by C104/C204/C304/C404 pad 2 (24.3, 10.6 on port 1).
   - U1 reference over C4 pad 1; U22 over C22's pads; U24 over C24 pad 2; "5V" (30.9, 76.2) touches C1's outline.
   - J21 has a reference but no function label (I2C / 3V3).
   Labels checked and correct: TP1 12V, TP2 5VB, TP3 3V3, TP4 GND, TP5 GND, TP6 5V, TP?01 12V, TP?02 IMON, D3 12V, D4 5V, port LEDs ON, "12V IN CENTRE +". All text is 1.0 mm or more, stroke 0.15 mm or more.

8. **eFuse RTN is tied to GND. Verified (schematic and datasheet SLVSDG2G 9.3.5.5 and "Do's and Don'ts"). Information, no change needed.**
   The datasheet says not to: it disables the eFuse's own reverse-polarity protection and the part is destroyed by a reversed input. Here Q1 (P-FET, D1 10 V gate clamp) blocks reverse input ahead of everything, so the eFuses never see it. The consequence to remember: Q1 is the only reverse protection for the ports.

## Checked and found correct

- **Via to pad:** smallest gap on the outer layers, any net, by my own polygon geometry: 0.200 mm (via at (28.00, 59.50) to D2 pad 1); next 0.207 mm. None under 0.20 mm apart from the 24 intended eFuse pad vias.
- **IMON change:** R119/R219/R319/R419 (10k) sit between /Port n/IMON_PIN and /Pn_IMON; C27 to C30 are on the ADC side at U22 (95 to 103, 68.6). R?05 10k to ground gives 0.784 V/A (gain 78.4 uA/A typ), 1.57 V at 2 A, under the 4 V linear limit and the ADC's 3.3 V supply. 20k source into the ADS1115 costs about 0.3 %, against the IMON's own +/-8.5 %.
- **eFuse against the datasheet (text read from the TI PDF):** pinout matches (IN 1,2; UVLO 3; OVP 5; MODE 6; SHDN 7; RTN 8; GND 9; IMON 10; ILIM 11; dVdT 12; FLT 14; OUT 15,16; NC 4,13). MODE 402k to RTN = current limit with latch-off, as the notes say. ILIM 6.04k is about 2.0 A (5.36k = 2.23 A typ). UVLO tied to IN is within rating (62 V). OVP divider 100k / (10k || 47k) trips at about 15.6 V (1.19 V threshold), 0.91 V at 12 V. SHDN: 10k pull-down holds it under the 0.55 V minimum threshold against the 10 uA internal pull-up; 3.3 V drive is fine. FLT 10k to 3.3 V. MODE nets are 13.3 mm on the front, locked, no via, on all four ports.
- **Other pinouts and addresses (from memory of the datasheets, not re-read):** PCA9685 0x40 (all-call 0x70), TCA9546A 0x71, MCP23008 0x20, ADS1115 0x49; SRV05-4 pins against SOT-23-6 pads (IO 1,3,4,6; GND 2; VP 5 open); AP63205 TSOT-26; Q1 orientation (drain to input, source to load); D1, D2, D101, D103 and LED polarities on the board; Qwiic pin order; barrel jack centre = pad 1 = VIN. Pi header: odd row at y 49.0, even row at y 46.46 nearer the Pi's edge, as a face-down Pi needs.
- **Level compatibility:** everything on the Pi's GPIO and I2C is at 3.3 V; the tach is pulled to 3.3 V, clamped by D103 and passes 1k + 1 nF.
- **Planes:** In1 GND and In2 +12V are each one piece; largest voids are the four corner keep-outs, the Pi's four 2.75 mm holes and J1's pads (4.5 x 2.5 mm). No slot under any track. Back-layer tracks run over the +12V plane.
- **Buck:** nets crossing under the switch node on the back (P1_EN, P3_COOL, P1_SCL, P1_SDA, P2_DIM_A, P1_FLT_N) have both planes between; P2_IMON no longer passes there. C8 1.2 mm of track from VIN; U1 ground and C8 share two vias; C3, C5, C6 two ground vias each.
- **Front ground zone:** two pieces, six vias each (three at D2 pad 2, two at C6 pad 2); no sliver.
- **5 V path:** 0.8 mm from L1 to JP1, 1.0 mm (0.8 minimum) on the back to the Pi's pins, about 79 mm, about 40 mV at 1 A.
- **Manufacturability:** three fiducials, asymmetric, clear of copper by 2 mm or more; nearest fitted pad to an edge is J21 (0.92 mm) and J101 to J401 (1.10 mm), all connectors meant to be there; vias tented both sides in the board setup; nothing within 3.1 mm of a Pi standoff hole centre; Pi outline with its connector bumps is on the silkscreen; J21 opens toward the right edge, the port connectors toward the top edge.

## Not checked

- LCSC stock, and whether each LCSC number is the stated MPN.
- Datasheets other than the TPS2660 (not re-read this session).
- Part heights from 3D models; socket height (no part number); the SD card and USB access in the housing.
- The hub end, the cable pin order on a real cable, the fan's tach and PWM levels.
- No rendered images were inspected; silkscreen judged from coordinates and DRC only.
- Thermal behaviour, EMC, and anything needing the built board.
