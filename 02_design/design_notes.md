# Design notes: revision A electronics

Findings, calculations and open decisions for the two boards. Nothing here is a decision until
kc makes it. Written by an AI agent (Claude) with kc, 2026-12-07 and 2026-12-08, from the
as-found KiCad files, kc's PCB review of 2026-11-21 (`electrical/docs/review/`, in kc's
checkout), the bench results (`docs/bench-results.md`) and the parts' datasheets. Page numbers
are datasheet pages. "Unconfirmed" marks a value no datasheet gives; it is checked on the bench.

## 1. What this draft is

- Rev A is the visible (green) reactor. UV is out of rev A (`plan.yaml` decisions, kc
  2026-12-08) and is carried in `future_improvements.csv` (FI-001 to FI-004).
- **LED board** (`electrical/designs/led_board/`): redrawn with two green LEDs, a thermistor and
  a 14-way straight-ribbon pinout. Schematic and layout are complete and pass the checks.
- **Controller** (`electrical/designs/controller/`): schematic redrawn and passes ERC. The PCB
  has the as-found outline, holes and connector positions, and every part placed by block. It
  is **not routed**: this board is routed by a person (kicad-design skill, Layout step 17).
- Both are drafts for the G2 review. No part number is allocated and nothing is ordered.
- The KiCad files were written by a script once. From here on they are edited by hand in KiCad;
  the script is not part of the repository.

## 2. Controller as found: causes

"Confirmed" follows from the circuit; "plausible" fits but was not shown.

| Item | Finding | Status | In this draft |
|---|---|---|---|
| Fans run with no controller | Fan supply went straight to every port; the fan's PWM input pulls itself high, so an undriven fan runs at full speed | Confirmed | Each port's 12 V is off until the firmware enables it (section 4) |
| Damage on live plugging | 12 V and signal pins mate together; with ground late, current returns through signal pins into the Pico | Plausible | Port switched and limited to 1 A; every signal line has series resistance |
| 5 V buck failures | TPS563200 (17 V rating) behind a clamp that limits near 26 V; fans (about 1.8 A) and the Pico on one rail; buck layout faulted in the 2026-11-21 review | Plausible | Fans moved to 12 V; AP63205 (32 V rating) feeds the Pico only, about 0.1 A |
| Input fuse | 2 A hold against about 2.2 A at full command with two LEDs per board | Limit | 3.3 A hold, 33 V |
| Reverse-polarity FET | SOT-23 part carrying the whole input current | Limit | Larger package (DMP3013SFV), same circuit |
| Custom link harness | First board to second board by a spliced 6-to-10 harness (RISK-004) | Confirmed | Straight 14-way ribbons only (REQ-016) |
| No test points | Rails could not be probed | Confirmed | Test points on every rail and on each port |

## 3. Two LEDs per board: heat

LED: XINGLIGHT XL-HD6070UGC-A2-BD. Limits (p.3): 350 mA, 1 W, junction 120 C, ambient 85 C.

- **Current stays at 233 mA.** At 350 mA the forward voltage is up to 3.4 V (p.4), which is
  1.19 W: over the 1 W limit. At 233 mA it is about 3.29 V (read from the curve, p.6), 0.77 W.
- **Two LEDs in series on one channel:** about 6.6 V, 1.53 W per board, twice today's heat on
  the same heat sink. Light is about 0.7 of the 350 mA figure per LED (p.6), so two LEDs give
  roughly 110 to 150 lm per board against 56 to 75 lm today.
- **Three LEDs do not fit 12 V:** 9.9 V plus the driver's drops leaves no margin. Two is the
  limit on this supply.
- **Heat sink** (Same Sky HSB08-212106, datasheet p.1): 25.0 C/W in still air at 1 W, 44.3 C
  rise at 2 W; 8.0 C/W at 200 LFM. At 1.53 W: about **35 C rise in still air** (sink near 60 C
  in a 25 C room), about 12 C with air moving over it.
- **Junction:** the datasheet gives no thermal resistance. Assuming 15 C/W junction to pad
  (unconfirmed) and 5 to 10 C across the board and the insulating pad: junction about 55 to
  60 C above the room, so 80 to 85 C against the 120 C limit. Acceptable, with the sensor as
  the safeguard.
- **All of the electrical power is counted as heat** here; some leaves as light, so the real
  figure is lower.
- **First estimate for the cut-off (REQ-009):** switch the board's LEDs off at 75 C at the
  thermistor. The cooling test (REQ-012) sets the real number.
- **Consequences:** the housing is printed in ASA, not PLA (RISK-015). The heat sink sits on
  bare copper that may be live (the LED's thermal pad connection is not stated), so the pad
  under it is electrically insulating. Each LED has its own copper island for that reason.
- **Reflow:** the LED allows one reflow at 220 C for 6 s (p.3). The board is assembled on both
  sides, as found; the assembler must be told (already a note in the as-found package).

## 4. Controller design

One 12 V rail. Circuits are the datasheets' application circuits, part for part (kicad-design
skill, rung 2); each schematic sheet cites the pages.

**Power budget at full command, four reactors**

| Load | Each | Count | Total |
|---|---|---|---|
| LED channel, 1.53 W at about 90% | 1.7 W | 8 | 13.6 W |
| Stir fan, 12 V (0.17 A) | 2.0 W | 4 | 8.2 W |
| Cooling fan, 12 V, 20 mm (0.05 A max) | 0.6 W | 4 | 2.4 W |
| Pico | 0.5 W | 1 | 0.5 W |
| **Total** | | | **about 25 W (2.1 A)** |

With the largest cooling fan considered (30 mm, up to 0.17 A) the total is about 31 W. The
adapter is 36 W. Each port draws about 0.5 to 0.6 A.

**Per port (sheet "Port", used four times)**

- **Port switch:** TPS26600 eFuse, rated 60 V. Off until the firmware drives its enable; a 10k
  pull-down holds it off otherwise (REQ-006). Limit 1.0 A, set by one resistor (12k); 8k gives
  1.5 A for a later, larger LED board. Output ramps in about 2 ms, so a live plug does not
  surge. After an overload it latches off until the firmware toggles the enable; one resistor
  changes this to automatic retry. The fault line reads low when the port is off, starting or
  faulted, so the firmware ignores it on ports it has not enabled.
- **LED channels A and B:** AL8860 as found, 0.43 ohm for 233 mA, fed from the switched port
  supply. Inductor changed to one the assembler stocks (FNR8040S680MT, 1.4 A). Inductor, diode
  and driver are rated above 700 mA (REQ-008). Dimming is as found: the Pico's PWM is filtered
  to a DC level at the driver's control pin. This is level dimming, not on-off dimming; REQ-001
  says "PWM", which is true at the Pico. Removing one capacitor per channel gives on-off dimming.
- **Fans:** PWM by an open-drain FET, as found; tach with a pull-up to 3.3 V and a series
  resistor. The fan's PWM input is 5 V at most and is never pulled to 12 V.
- **Thermistors:** 10k NTC on each LED board, 10k to 3.3 V on the controller, read by two
  ADS1115 converters over I2C. A 10k series resistor protects each input.
- **Indicators and test points:** a green LED on each switched port; test points for the port
  voltage and the port current (0.78 V per amp).

**Pico sheet**

- GPIO as found, so the firmware change is small: LED 1 to 8 and fan 1 to 8 keep their pins;
  tach 8 moves from GP26 to GP28; GP26 and GP27 become I2C.
- MCP23008 port expander: four enables and four fault inputs. Every pin is an input after
  power-up, and its reset is tied to the Pico's RUN pin, so the reset button or a Pico held in
  reset switches every port off. A watchdog restart does not pull RUN low: the firmware's first
  act is to clear the enables.
- A 4-pin I2C socket for later sensors (FI-005, FI-006).

**Pinout of the 14-way ribbon** (the same at the controller and on both LED boards)

`1 +12V_B, 2 TACH_B, 3 PWM_B, 4 LEDB_N, 5 GND, 6 NTC_B, 7 LEDB_P, 8 LEDA_P, 9 NTC_A, 10 GND,
11 LEDA_N, 12 PWM_A, 13 TACH_A, 14 +12V_A`

The first board uses the A pins and passes the B pins to its OUT connector mirrored (OUT pin k
= IN pin 15 - k), so a straight ribbon gives the second board its signals on the A pins, and
one board design serves both positions. The price: some logic pins sit beside 12 V pins. A
short between neighbours puts at most 1 mA into a logic input (10k in series) and the port is
limited to 1 A.

## 5. LED board

- 55 x 55 mm, 1.0 mm, two layers, mounting holes as found.
- D1 and D2 side by side, 12 mm apart, in series; thermistor TH1 between them on the LED side.
- IN and OUT 14-way headers and the 4-pin fan connector on the back, as found (the board is
  assembled on both sides, as the as-found order was).
- Checks: ERC 0 errors and 2 warnings, both intended (the two thermal-pad nets connect to
  nothing else); DRC 0 violations, 0 unconnected, 0 schematic differences; routing audit
  (`pcb_route_audit.py`) no flags.
- The LED centres moved 6 mm either side of the old single LED. The housing's light path and
  the heat sink position are checked in the CAD before the review.

## 6. What was checked, and what was not

Checked: every IC pin against its datasheet pin table; the eFuse's UVLO pin tied to IN (tied
to ground it would never switch on at 12 V, p.19); the expander's power-up state; ADC
addresses; diode and LED polarity; connector pin numbers on both boards against the pinout.

Not done, and needed before G2:

1. **Controller routing** by a person; then DRC, the routing audit and the renders. The
   placement has silkscreen overlaps to tidy while routing. Thermal vias under each eFuse.
2. **LCSC numbers and stock** for the parts not yet looked up (FET, inductor for the 5 V
   supply, several resistor values, diodes): the `LCSC` field is empty on those symbols.
3. **OTS part numbers** (`PN` field) for every part: allocated once kc accepts the part list.
4. **Header land pattern:** KiCad's generic 2x7 footprint against the JILN drawing.
5. **Bench checks of unconfirmed values:** the LED's thermal pad (isolated or not), the
   AL8860 control pin held off by 10k, each fan's behaviour at 0% PWM.
6. **The automation tests** in `electrical/automation/` still describe the as-found boards
   and will fail until they are updated or retired.
7. **Fabricator rule file** (`.kicad_dru`) beside each board.

## 7. Cooling and viewing

- The side fan was never shown to do anything (kc). The requirement is measured: boards below
  their limit at full power, and the vial's temperature rise known (REQ-012). Air over the heat
  sinks cuts their rise from about 35 C to about 12 C, so the cooling fan is aimed at the
  sinks first.
- Viewing window (REQ-015): a housing change, not an electronics one. With the LEDs off the
  closed housing is dark, so the window is placed where room light reaches the stir bar.

## 8. UV, later

Out of rev A. What this draft leaves ready: channel parts rated for 700 mA; the port limit is
one resistor; the I2C socket takes a UV sensor. What UV still needs: a heat sink and supply
for 3 to 6 W per LED, containment and an interlock, materials, and an EHS review (FI-001 to
FI-004).

## 9. Open decisions (recommendation first)

1. **Two LEDs per board at 233 mA:** accept (recommended: about twice the light, junction
   near 85 C, sensor as the safeguard), or stay at one.
2. **Controller routing:** kc routes it in KiCad from this placement (recommended), or an
   autorouter (Freerouting; a download kc must approve) followed by clean-up by hand.
3. **Layers:** two (recommended: the lab's standard, fastest to fabricate), or four if routing
   the eFuse and LED-driver blocks on two proves untidy.
4. **Cooling fan:** 20 mm 12 V in the same frame (Same Sky CFM-2006CF-1100-189-22, low stock),
   recommended for no housing change; or a 25 or 30 mm fan with a housing change.
5. **After an overload:** latch off until the firmware retries (recommended: a shorted cable
   stays dead and is reported), or retry automatically.
6. **Dimming:** keep level dimming as found (recommended: proven on the bench), or on-off
   dimming, which keeps the LED's colour constant at low settings.
7. **I2C socket for later sensors:** keep (recommended: one part), or remove.
8. **Still open from 2026-12-01:** several vial sizes through the insert; pickup by a gripper.
