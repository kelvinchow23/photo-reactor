# Audit 11: photoreactor hub at 76b00f3 (independent, read-only)

**Verdict: nothing found that would stop the ordered board working or being built.** ERC 0; DRC 0 errors, 0 unconnected, 0 parity, 25 silkscreen-class warnings. Five low-severity findings, all from the re-route, none blocking.

Work was done on a copy (`git archive` of 76b00f3 and a1bcea0) in `C:/Users/kthch/AppData/Local/Temp/claude/s/280382279550/scratchpad/audit11/`. Nothing in the repo was touched.

## Findings (most severe first)

### 1. Router tracks 0.20 to 0.24 mm from U5's hand-soldered pads: five passes now, two before. Low to medium. Verified.
- Where (back, B.Cu, around the MLX90614 pins):
  - /DIM_B, x 17.51, y 35.0 to 38.6: 0.221 mm from pin 1 (SCL) pad at (18.46, 37.5).
  - /SCL, loop under pin 2 (SDA) at (21.0, 40.04): 0.203 and 0.241 mm (segments (18.46, 38.81)-(20.65, 41.0)-(22.03, 41.0)-(23.56, 39.48)).
  - /SCL, (22.23, 37.5)-(25.78, 33.95): 0.202 mm from pin 3 (+3V3) at (23.54, 37.5); /SDA, (28.41, 33.96)-(22.33, 40.04): 0.213 mm from pin 3.
  - Same class: /SCL threads between J3 pad 1 (NTC_B) and pad 2 (DIM_B) at y 39.48, 0.20 mm from pad 1.
- Evidence: my own pad-to-track distances; at a1bcea0 only two such passes existed (SDA 0.202 at pin 1, SCL 0.231 at pin 3). DRC passes because the limit is 0.20 mm.
- Why it matters: U5 is soldered by hand from this side, mask openings are 1:1 with the pads, so 0.2 mm of mask is all that separates the iron from SCL/SDA/DIM_B copper. A nicked mask or a fat fillet bridges 3.3 V to SCL or SDA (bus stuck high) or SCL to the dim line. F-043 already records this class as open; the re-route made it worse.
- Fix: a 0.5 mm track keepout ring around U5's four back pads (pin 4 already has the `spokes` zone) and re-route those four tracks; the back is empty there. Move the SCL track at J3 out from between the pads.

### 2. 3.3 V regulator U1: output capacitor C3 is no longer joined to the output pin by a track. Low. Geometry verified; effect suspected small.
- Where: U1 pin 3 (14.7, 36.45) now leaves on 6.8 mm of 0.25 mm track to a plane via at (8.40, 35.72). C3 pad 1 (14.18, 33.5) reaches the plane by 3.2 mm of 0.25 mm track to the via at (10.85, 33.6). C3 pad 2 reaches ground by 5.9 mm of 0.25 mm track to the via at (11.75, 34.75), which is J1 pin 4's return via.
- Evidence: at a1bcea0, U1 pin 3 to C3 was 2.35 mm of 0.5 mm track and C3's ground had its own via 1.6 mm away at (16.6, 32.4) (now deleted). Loop pin-capacitor-ground is now about 16 mm of 0.25 mm track plus two plane hops (about 30 milliohm, 15 to 20 nH).
- Why it matters: the whole 3.3 V load and the regulator's output capacitor loop go through thin router track. At 15 to 65 mA it will regulate; transient response and margin are worse than the hand route, for no gain.
- Fix: delete the C3 ground track along y 34.75 (it blocks the direct path), give C3 pad 2 a ground via beside it, and draw 0.5 mm from U1 pin 3 straight to C3 pad 1 (about 3 mm), with the plane via at C3.

### 3. Four ground vias were lost; filter and regulator capacitors now share thin tracks to ground. Low. Verified.
- Where: C6 pad 2 to ground is 4.5 mm of 0.25 mm (through U3 pin 3's pad to the via at (25.6, 29.0)); was 1.0 mm of 0.5 mm to its own via. C7 pad 2 is 3.9 mm to the via at (26.4, 31.0), which is also the only ground via of the light sensor U4 and C9 (F-026, still 9.2 mm of front track). C4 pad 2 is 3.9 mm to the via it shares with U2 pin 1 at (24.34, 46.75).
- Evidence: ground vias 20 before, 16 now; deleted ones at (16.6, 32.4), (28.87, 26.87), (29.0, 33.74) and one of U2's three. Ground stubs went from 0.5 mm to 0.25 mm.
- Why it matters: all DC or slow, so the readings will not move measurably; it removes margin and makes U4's single ground via busier.
- Fix: one ground via at each of C6 pad 2, C7 pad 2 and C4 pad 2 (and the one at C9 from F-026 while there).

### 4. The re-route was much larger than "30 tracks", and front copper did change. Low (scope of what needs a look). Verified.
- Evidence: 187 of the 351 segments at a1bcea0 are gone and 170 new ones exist. Fully redrawn: /SDA, /SCL (now 96 mm, 3 vias; was 73.5 mm), /DIM_A, /DIM_B, /COOL_ON, /STIR_PWM, /STIR_TACH, most 3.3 V and ground stubs (0.5 to 0.25 mm), the 1.8 V run on the back (0.4 to 0.25 mm). Front copper: /DIM_B and /COOL_ON left the front for the back; /NTC_A now has 5.5 mm on the front (x 33.3 to 33.8, y 20.3 to 25.6) with two vias; /SCL has a new front piece (24.7, 28.1)-(27.1, 33.9); the 0.5 mm 3.3 V front feed to J6 and R5 is gone (each now has its own plane via).
- Front footprints, all connectors, holes, fiducials, outline, keepouts and the optical centre are identical (positions, rotations, pads); only reference visibility changed.
- Why it matters: "the level-shifted bus is still hand tracks" holds only for the 1.8 V side; the 3.3 V bus and the dim lines are router work and are what findings 1 to 3 come from. /DIM_B now crosses the back between U5's pins and runs 5.5 mm beside /SCL at 0.23 mm (x 20.4 to 22.4, y 41): coupling estimate is a few millivolts on SCL, not a fault.
- Fix: none beyond 1 to 3; correct the description.

### 5. Silkscreen legibility. Low. Verified.
- "TAB" at (14.6, 31.0) front is 0.8 mm high, 0.12 mm stroke: below the fabricator's 1.0 / 0.15 mm, and it is the orientation cue for the hand-soldered sensor.
- Fan pole labels at y 10.35 (back): "G" is clipped by C1 pad 2's mask opening and "T" by R1 pad 2's; J4's outline (y 9.92) runs through the top of G + T P; D1's outline is 0.04 mm from the cooling fan's + and -. Readable, untidy.
- "TP2" is printed over U5 pin 4's pad (will be clipped). J2 and J3 (identical 4-way sockets, LED module A and B) and J1, J6 carry only their references, no A/B or function.
- Fix: TAB to 1.0 / 0.15 mm; pole labels 0.5 mm lower or beside the parts; move TP2's text; add "A", "B", "CTRL", "I2C" at the connectors.

## Checked and found correct
- ERC: 0. DRC (`--severity-all --schematic-parity`): 0 errors, 0 unconnected, 0 parity; 25 warnings = silk_overlap 15, silk_edge_clearance 4 (J4/J5 outline past the top edge), silk_over_copper 3, text_height 1, text_thickness 1, lib_footprint_mismatch 1 (U5, the deliberate 10.2 mm can). Was 71 warnings at a1bcea0.
- Outline is a plain 42 x 55 mm rectangle, four lines, no notch. Both planes are one piece each and fill the former notch; no slots (only single antipads; the fan-terminal pad rows merge along the row, with solid plane between the rows under the 12 V trunk). U5 pins 3 and 4 join their planes by four spokes.
- Smallest via-to-pad gap on outer layers: 0.219 mm (ground via (14.62, 45.30) to C2 pad 2, same net); smallest to a different net 0.284 mm (ground via (11.75, 37.75) to U1's 12 V pad). All vias tented. No stranded vias, no dangling track ends (three zero-length leftovers under 0.05 mm, harmless).
- Under the U5 can on the front: no track, no via, no foreign pad. Nearest front copper is the 1.8 V track at x 14.9, 0.75 mm outside the can edge (unchanged).
- 1.8 V: U2 pin 2 to C5 2.2 mm; U2 to C9/U4 31.7 mm, one via (was 32.1 mm): 13.8 mm of 0.25 mm on the back, then the old 0.5 mm front track; C9 1.9 mm from U4 pin 1. About 45 milliohm at well under 1 mA: the move did not hurt it. U2 input: plane via, C4, pin, 2.6 mm. U2 ground via 1.1 mm from pin 1.
- Thermistor paths in the right order: J2 pin 1, R5 pull-up node, R6, C6, U3 pin 4 (10.1 + 2.0 + 2.4 + 2.0 mm); J3 pin 1, R7, R8, C7, U3 pin 5 (5.4 + 2.0 + 2.4 + 2.9 mm). Neither runs within 0.6 mm of 12 V or a PWM/dim line on its layer (the old route ran 2.9 mm beside DIM_A).
- Decoupling: U3 C8 2.1 mm; U4 C9 1.9 mm; U5 C10 4.5 mm with its own plane vias (known, outside the can).
- 12 V: trunk still 0.8 mm on the front, 0.6 mm stubs, 0.8/0.4 vias at J1 pins 1 and 12, two vias at each LED-module pin. Router-drawn 12 V is only the 0.5 mm branch to U1, C2 and TP3 (regulator current only). Longest path J1 pin 1 to J3 pin 4 is 108 mm, about 70 milliohm.
- Mounting holes: 8 x 8 mm keepouts intact, no track within 1.5 mm of a 6 mm head at the lower holes; nearest part to a head is J3 (0.9 mm, unchanged); the U2 group is 2.9 mm or more clear (C5). TP5's pad is 2.3 mm from the lower edge. Back courtyard gaps at the moved parts are 0.25 mm or more; the 0.03 to 0.08 mm gaps are the unmoved parts under the fan terminals. Three fiducials each side, 3 mm or more from the edges.
- Schematic: identical to a1bcea0 except an LCSC number added to J6. Pin orders re-read against the netlist (U1, U2, Q1 to Q3, D1, U3 to U5, J1 to J6): no error found. F-043 (C4 beside U5 pin 3) is resolved by the move.
- `pcb_route_audit.py`: no off-angle, acute or doubled-back tracks, no via without a layer change; one flag as before (C10 4.5 mm from U5). With `--power-min 0.5` it also lists 74 thin 3.3 V / ground / 1.8 V stubs (0.2 to 0.4 mm, milliamps).
- Still open and unchanged, not re-raised: F-026 (U4 ground), F-027/F-046 (U1 heat with a Qwiic load).

## Not checked
- No datasheet or drawing was opened in this audit (U1 stability with a remote capacitor, land patterns): judged from memory of the parts.
- Housing fit of the U2 group now at the lower edge on the back (parts up to about 1.25 mm high near the base plate), plug and cable clearances.
- The dim lines' PWM frequency and edge rate (crosstalk estimate assumes 3.3 V logic edges).
- JLCPCB stock of the listed parts, and the assembler's edge-rail requirement for connectors within 0.8 mm of the edge.
