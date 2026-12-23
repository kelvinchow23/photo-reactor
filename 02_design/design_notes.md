# Design notes: revision A electronics

Findings, calculations and open decisions for the three boards. Nothing here is a decision
until kc makes it. Written by an AI agent (Claude) with kc, 2026-12-07 and 2026-12-08, from the
as-found KiCad files, kc's PCB review of 2026-11-21 (`electrical/docs/review/`, in kc's
checkout), the bench results (`docs/bench-results.md`) and the parts' datasheets. Page numbers
are datasheet pages. "Unconfirmed" marks a value no datasheet or drawing gives; it is checked
on the bench or in the CAD.

## 1. What this draft is

Rev A is the visible (green) reactor, redrawn as three boards (`plan.yaml` decisions, kc
2026-12-08). The first draft of the same day (two-LED board on a 14-way ribbon, Pico
controller) is superseded and removed; it is in the git history (commit 7fb4559).

| Board | Folder | Size | State |
|---|---|---|---|
| Controller | `electrical/designs/controller/` | 120 x 84 mm, four layers (section 23) | Schematic passes ERC (0). **Re-routed 2026-12-10**: DRC 0 unconnected, no via-to-pad violation; 15 courtyard overlaps, all under the Pi (intended, exclusions to be written) |
| Hub | `electrical/designs/hub/` | 42 x 55 mm, four layers | Schematic passes ERC (0). **Routed** (section 17) |
| LED module | `electrical/designs/led_module/` | 42 x 55 mm, parts on both sides (section 18) | Schematic passes ERC (2 intended warnings: the LEDs' thermal pads connect to nothing). **Routed** (see below) |

- **The LED module is routed** (2026-12-08): DRC 0 errors, 0 unconnected; the routing audit
  flags only two track corners that sit on pads and one ground via into the pours. The driver
  was re-placed above the LEDs as the AL8861 layout asks (sense resistor at the chip, short
  switch node). The LED loop is on the front; 12 V, dim and the thermistor cross on the back;
  each LED's thermal pad has its own copper island on both sides joined by vias. Left to
  tidy by hand: silkscreen references that overlap, and test pads and jumpers not yet marked
  "exclude from BOM" on the board.
- **The hub and the controller are placed, not routed.** kc, 2026-12-08: the housing is
  designed around the boards, so the mounting pattern no longer holds routing back. DRC on
  each reports only unconnected items, plus on the controller 12 courtyard overlaps that are
  intended: the logic chips sit under the Pi.
- Review files: `02_design/reviews/pcb_draft_2026-12-08_hub/` (schematic PDFs, top and bottom
  renders of each board).
- Drafts for the G2 review. No project part number is allocated and nothing is ordered.
- The KiCad files were written by a script. From here on they are edited by hand in KiCad; the
  script is not part of the repository.

## 2. The system

```
12 V adapter -> CONTROLLER (Pi Zero 2 W) -- 12-wire cable --> HUB -- 4-wire cable --> LED MODULE A
                 four identical ports                          |  `-- 4-wire cable --> LED MODULE B
                                                               |-- stir fan, cooling fan (terminals)
                                                               `-- sensors facing the vial
```

- **One controller, one to four reactors, any mix** (REQ-019). Each port is switched and
  limited by itself, and has its own I2C branch, so an empty, unplugged or faulted port does
  not affect the others.
- **Per reactor:** one hub and up to two LED modules. Every cable is bought: Molex Pico-Lock
  12-way controller to hub, Pico-Lock 4-way hub to module. No harness is made (REQ-016).
- **Two housings from the same boards** (REQ-020, REQ-021): the photoreactor (two LED modules
  opposite each other, the hub at 90 degrees on the free face) and the transmission unit (one
  LED module directly opposite the hub). Hub and module have the same outline, holes and
  optical centre, so a housing face takes either.
- **A different LED is a different module.** The driver, its sense resistor and the thermistor
  are on the module; the hub and the controller do not change.

## 3. Controller as found: causes, and what this draft does

"Confirmed" follows from the circuit; "plausible" fits but was not shown.

| Item | Finding | Status | In this draft |
|---|---|---|---|
| Fans run with no controller | Fan supply went straight to every port; an undriven fan PWM input pulls itself high | Confirmed | Each port's 12 V is off until the software enables it; PWM outputs are held off while the Pi starts (section 5) |
| Damage on live plugging | 12 V and signal pins mate together; with ground late, current returns through signal pins | Plausible | Port switched and limited; every signal line has series resistance; the Pi is behind the PWM chip and the I2C switch, not on the cable |
| 5 V buck failures | TPS563200 (17 V rating) behind a clamp that limits near 26 V; fans and the Pico on one rail | Plausible | Fans on 12 V; AP63205 (32 V rating) feeds the Pi only |
| Input fuse | 2 A hold against about 2.2 A at full command | Limit | 5 A hold; part to choose |
| Reverse-polarity FET | SOT-23 part carrying the whole input current | Limit | Larger package (DMP3018SFV), same circuit |
| Custom link harness | Spliced 6-to-10 harness between boards (RISK-004) | Confirmed | Bought cables only |
| No test points | Rails could not be probed | Confirmed | Test points on every rail and each port |

## 4. LED module: heat

LED: XINGLIGHT XL-HD6070UGC-A2-BD, green, 520 to 530 nm. Limits (p.3): 350 mA, 1 W, junction
120 C, ambient 85 C.

- **Current stays at 233 mA** (0.43 ohm sense resistor). At 350 mA the forward voltage is up
  to 3.4 V (p.4), 1.19 W: over the 1 W limit. At 233 mA it is about 3.29 V (p.6), 0.77 W.
- **Two LEDs in series:** about 6.6 V, 1.53 W per module. Three do not fit 12 V.
- **Heat sink** (Same Sky HSB08-212106, p.1): 25.0 C/W in still air at 1 W; 8.0 C/W at
  200 LFM. At 1.53 W: about **35 C rise in still air**, about 12 C with air moving over it.
- **Junction:** no thermal resistance in the datasheet. Assuming 15 C/W junction to pad
  (unconfirmed) and 5 to 10 C across the board and the pad: 80 to 85 C in a 25 C room, against
  the 120 C limit.
- **New on the module:** the driver, inductor and diode add about 0.15 W on the LED side. All
  parts are on the front so the back is flat for the heat sink. (Superseded by section 18: only
  the LEDs and the thermistor are on the front.)
- **First estimate for the cut-off (REQ-009):** LEDs off at 75 C at the thermistor, which sits
  between the two LEDs. The cooling test (REQ-012) sets the number.
- **Consequences:** housing in ASA (RISK-015). The heat sink sits on copper that may be live
  (the LED's thermal pad connection is not stated), so the pad under it is insulating.
- **Reflow:** the LED allows one reflow at 220 C for 6 s (p.3). The module is single-sided,
  which the as-found board was not. (Superseded by section 18: parts on both sides, LED side
  soldered last.)

## 5. Controller

One 12 V rail. Circuits are the datasheets' application circuits (kicad-design skill, rung 2);
each schematic sheet cites the pages.

**Power at full command, four photoreactors**

| Load | Each | Count | Total |
|---|---|---|---|
| LED module, 1.53 W at about 90% | 1.7 W | 8 | 13.6 W |
| Stir fan, Wakefield DC0401012V2B-BT0, 12 V (about 0.18 A) | 2.2 W | 4 | 8.6 W |
| Cooling fan, Sunon MF40101VX-1000U-A99, 12 V, 40 mm (0.101 A max) | 1.2 W | 4 | 4.8 W |
| Hub (sensors, regulators) | 0.2 W | 4 | 0.8 W |
| Pi Zero 2 W at its peak, through the 5 V supply | 3 W | 1 | 3 W |
| **Total** | | | **about 31 W (2.6 A)** |

(Fans updated 2026-12-11, section 25; the table had the 20 mm cooling fan at 0.05 A and a total of
about 28 W.) The adapter is 36 W (3 A). A port draws about 0.6 A; its limit is 2.0 A, which leaves room for a later
module of up to about 6 W per side (section 10), but four ports at their limit would exceed
the adapter: the adapter is chosen again if that is ever built.

**Per port (sheet "Port", used four times)**

- **Switch:** TPS26600 eFuse. Off until the software enables it; a pull-down holds it off
  otherwise (REQ-006). Limit 2.0 A (6.04k). After an overload it latches off until the
  software toggles the enable. Port current is read (0.78 V per amp) by an ADS1115.
- **Signals to the hub:** two dim lines, stir PWM, cooling on/off, stir tach, I2C. Each has
  series resistance; the tach has a pull-up to 3.3 V, a clamp diode and a filter.
- **Indicator and test points** on each port.

**Pi sheet**

- **Raspberry Pi Zero 2 WH**, plugged face down onto a 2 x 20 socket; the logic chips sit in
  the space under it. Linux, so the control program, a web server and logging run on the unit
  (REQ-022).
- **I2C: one bus from the Pi.** On it: PCA9685 PWM chip (0x40), MCP23008 (0x20) for the four
  enables and four faults, ADS1115 (0x49) for the port currents, TCA9546A switch (0x71). The
  switch connects one hub at a time, because every hub has the same addresses (0x39, 0x48,
  0x5A, and 0x74 when the UV sensor is fitted). The PWM chip also answers at 0x70, which is why
  the switch is at 0x71.
- **PWM:** 16 outputs, 12 bit, one frequency for all, up to about 1.5 kHz. Per port: dim A,
  dim B, stir, cooling. The dim lines are filtered to a level at each driver, as found. The
  stir fans are specified for 25 kHz PWM (RISK-021): each port has an unfitted resistor that
  moves its stir line to one of the Pi's two hardware PWM pins (ports 1 and 2 share one, ports
  3 and 4 the other).
- **Safe when the Pi is not running** (RISK-019): two lines with resistors decide it. The PWM
  chip's output-enable is pulled off, and the expander and the I2C switch are held in reset,
  until the software drives both lines. A Pi that is starting, restarting (hardware watchdog)
  or absent leaves every port and every output off.
- **Tach:** four Pi inputs, one per port.
- **SD card** (RISK-018): the software side (read-only root) is not started.

**Bring-up and protection parts** (kc, 2026-12-08: "all the small stuff thats easy to
integrate i would do but dont overcomplicate things")

- **5 V link (JP1), open as assembled.** A 2-pin 2.54 mm header with a jumper cap (a solder
  jumper until 2026-12-12, see the last section). The board is powered without the Pi, 5 V is
  checked at TP2 (an LED shows it), and only then is the cap fitted on JP1 and the Pi fitted. Nothing clamps
  5 V if the supply chip later fails shorted: a clamp that would save the Pi needs a crowbar
  circuit, which was judged too much for this board.
- **Port override (JP101 and so on), open as assembled.** Bridging it switches that port on
  with no software, so a hub can be checked with a meter. The Pi must be plugged in: it
  supplies the 3.3 V. Left open in use.
- **ESD clamp on each port** (SRV05-4) on the tach, stir PWM and I2C lines at the connector.
- **Test pads:** LED module: 12 V, ground, dim, thermistor, LED+ and LED-. Hub: 12 V, 3.3 V,
  1.8 V, ground. Controller: 5 V before and after JP1, as well as the rails and ports.
- **Bring-up order:** (1) controller alone, no Pi, on a bench supply limited to 0.2 A: 12 V
  and 5 V at their test points; (2) fit the JP1 cap, fit the Pi, check 3.3 V, all port LEDs off;
  (3) one hub on one port, bridge that port's override: port LED on, 3.3 V and 1.8 V on the
  hub; (4) open the override, run the software: I2C scan of that branch; (5) one LED module
  at low dim, then the fans; (6) the remaining ports the same way.

**12-wire cable, controller to hub**

Changed on 2026-12-09 after the independent review (section 12).

- Hub end (J1): `1 +12V; 2 GND; 3 STIR_TACH; 4 GND; 5 STIR_PWM; 6 DIM_A; 7 DIM_B; 8 COOL_ON;
  9 SDA; 10 SCL; 11 GND; 12 +12V`
- Controller end (J101 to J401) is the mirror: `1 +12V; 2 GND; 3 SCL; 4 SDA; 5 COOL_ON;
  6 DIM_B; 7 DIM_A; 8 STIR_PWM; 9 GND; 10 STIR_TACH; 11 GND; 12 +12V`
- **Why mirrored:** Molex's drawing for this cable series (151320500, the 5-way) wires pin 1
  to pin 5. The 12-way and 4-way drawings could not be opened, so they are **taken to be the
  same, not confirmed**. Check a cable with a meter before the boards are ordered.
- **Why the power pins mirror each other:** if the cable turns out to be wired 1 to 1, the
  signals are swapped and the hub does not work, but 12 V still lands on 12 V and ground on
  ground. Nothing is damaged.
- 4-wire cable: the LED module is `1 +12V; 2 GND; 3 DIM; 4 NTC`; the hub's J2 and J3 are the
  mirror, `1 NTC; 2 DIM; 3 GND; 4 +12V`. With a 1 to 1 cable the module stays dark and is not
  damaged.

## 6. Hub

(Size and sensor positions are superseded by section 17: 42 x 55 mm.) 38 x 48 mm, parts on both sides. The front faces the vial and carries only the sensors; the
back carries the connectors and everything else. A 12 x 12 mm notch in the lower edge leaves
room for the viewing window (REQ-015).

- **Sensors, on the vial's centreline, top to bottom:**
  - MLX90614 (0x5A), infrared, reads the vial's temperature without touching it (REQ-017).
    3 V version with a 35 degree view (BCC). Through-hole, hand-soldered: it is not stocked
    by the assembler.
  - AS7341 (0x39), 11-channel visible light sensor (REQ-018). Runs at 1.8 V, so two FETs
    shift the bus.
  - AS7331 (0x74), UV: **footprint only, not fitted in rev A.**
- **LED module thermistors:** ADS1115 (0x48); 10k to 3.3 V on the hub, the thermistor on the
  module.
- **Stir fan:** four push-in terminals (12 V, ground, PWM, tach). **Cooling fan:** two
  terminals, switched by a FET with a diode across the fan. (Terminals at the lower edge, wires
  entering from below, since section 25.)
- **Supplies:** 3.3 V (HT7533-1) and 1.8 V (XC6206) from the port's 12 V; about 15 mA.
- **Qwiic socket** on the hub's bus, for a later sensor.
- **LED module connectors** A and B: `1 NTC, 2 DIM, 3 GND, 4 +12V` on the hub (the mirror of the module, section 5).

## 7. Detector position (transmission unit)

- For reading light that went through the vial, the detector is directly in line with the LED:
  the transmission unit puts one LED module opposite the hub. At 90 degrees (the photoreactor)
  the sensor sees scattered light: good for "the LEDs are on and about this bright", not for
  absorbance.
- The AS7341 has 8 visible bands about 30 to 40 nm wide plus clear and near-infrared: a colour
  sensor, not a spectrometer. With one LED colour it gives one useful band.
- Hole size in the housing wall and sensor gain are set on the bench (RISK-020).

## 8. What was checked

Every IC pin against its datasheet pin table (the AS7341, AS7331 and MLX90614 from the
datasheets read on 2026-12-08); the eFuse's UVLO pin; the expander's power-up state; the I2C
addresses, for clashes on the Pi's bus and on a hub's branch; diode and LED polarity;
assembler stock on 2026-12-08 for the AS7341, PCA9685, TCA9546A and both Pico-Lock headers.

## 9. Not done, and needed before G2

1. **Mounting pattern against the housing.** 4x M3 on 30 x 40 mm and the 38 x 48 mm outline
   are a proposal. The CAD was not reachable in this session. Check that it fits a housing
   face, that the heat sink fits between the holes, and where the sensor holes land.
2. **Pico-Lock cable:** pin order end to end with a meter on a real cable (section 5); that
   a 4-way cable of the needed length is stocked; how the latch feels after repeated plugging
   (kc's concern with small connectors).
3. **Routing:** done for all three boards (2026-12-09). Still needed: the fabricator rule
   file, written reasons for the 11 courtyard overlaps under the Pi, silkscreen clean-up,
   fiducials.
4. **AS7331 footprint:** drawn from the package drawing; the datasheet gives no land pattern.
   What to do with its unused SYN and READY pins was not found. Not fitted in rev A.
5. **MLX90614:** pin 1 against the can's tab on the real part.
6. **Parts with no number yet:** the 5 A input fuse, the 5 V supply's inductor, the hub's
   push-in terminals (chosen 2026-12-11: JILN JL212R-SMT, section 25), the barrel jack's
   current rating, and the `LCSC` field on several resistors, diodes and the FET.
7. **OTS part numbers** (`PN` field): allocated once kc accepts the part list.
8. **Bench checks:** stir fan at 1.5 kHz PWM; the LED's thermal pad (isolated or not); the
   AL8861 control pin held off; each fan at 0% PWM.
9. **Software:** the firmware in `firmware/` is the Pico's. Nothing is written for the Pi.
10. **The automation tests** in `electrical/automation/` and the outputs in
    `electrical/outputs/` describe the as-found boards.

## 10. UV, later

Out of rev A (FI-001 to FI-004). What this draft leaves ready: a UV module is a new LED
module, one LED per module, on the same four wires; the port limit is 2 A; the hub has the UV
sensor's footprint. The assembler's supplier lists a 285 nm LED (BeyondUV ZXS39E); nothing
at 295 nm, and 302 and 310 nm parts were out of stock on 2026-12-08. A bought UV module with
its own driver could be powered from a port's 12 V but would not use the LED module's
connector. Still needed: heat sink and supply for 3 to 6 W per LED, containment and an
interlock, materials, and an EHS review.

## 11. Open decisions (recommendation first)

1. **Mounting pattern, 30 x 40 mm on a 38 x 48 mm board:** check in the CAD, then accept or
   change (recommended before any routing).
2. **Routing:** kc routes the three boards in KiCad (recommended for the controller), or an
   autorouter followed by clean-up by hand.
3. **Vial temperature sensor hand-soldered** from a distributor (recommended: the assembler
   has none), or leave it out of the first build.
4. **UV sensor footprint, unfitted:** keep (recommended: no cost), or remove until the
   footprint is confirmed.
5. **Stir PWM from the shared chip at 1.5 kHz,** with the fall-back resistor (recommended), or
   from the Pi's two PWM pins from the start, which pairs the ports' stir speeds.
6. **After an overload:** latch off until the software retries (recommended), or retry
   automatically.
7. **Cooling fan:** 20 mm 12 V in the same frame (recommended), or a larger fan with a housing
   change. The hub switches it on and off only.
8. **Layers:** two for all three boards (recommended), four for the controller if routing two
   proves untidy.
9. **Still open from 2026-12-01:** several vial sizes through the insert; pickup by a gripper.

## 12. Independent review, 2026-12-09

Two reviewers with no history of the design (fresh agent sessions, one for the schematics and
one for the layouts) read all three boards. kc: "yea do all it sounds sound". What was found
and what was done:

| Finding | Done |
|---|---|
| Hub: all four cable connectors faced into the board | Each turned 180 degrees; hub re-routed |
| Cable pin order unconfirmed; a reversed 12-wire cable would put 12 V on the hub's I2C lines | Pin order made mirror-safe and set for the reversed cable Molex's drawing shows (section 5). **Still to confirm on a real cable** |
| Controller: tracks under the Pi's standoffs | No track or via within 3 mm of the Pi's four holes; 5 V to the Pi now runs above the header row |
| Controller: ground returns thinner than the supply (barrel jack on four thermal spokes; each port on one small via; one via per eFuse pad) | 1.5 mm ground track on the back from the jack with vias; one 0.8 mm via per cable ground pin; six vias in each eFuse pad |
| Controller: buck input loop long; switch node under the chip | 100 nF (C8) across the supply and ground pins; switch node leaves by the side |
| Controller: inner planes slotted under the Pi header | Plane clearance 0.2 mm; both planes are one piece with copper between the pins |
| Hub: ground pour in pieces hanging on single vias | 11 stitching vias; light-sensor grounds tied by tracks |
| LED dimming: 7 % ripple at 1.5 kHz; off below about 12 % duty | Filter now 33k / 100k / 1 uF (25 ms). The dead band stays: map duty to current in software |
| A 19 to 24 V adapter on the same plug reaches the fans and hubs | One divider to the OVP pin of all four eFuses: off above about 15.6 V. The TVS (D2) can still be damaged by such an adapter: label the jack "12 V only" |
| Light-sensor level shifter: BSS138 has no margin with its gate at 1.8 V | RUC002N05T116, specified at 1.8 V and below, same footprint |
| The Pi's USB 5 V and the 5 V buck are tied together | **Rule, no part:** no USB power while the Pi is on the controller; use Wi-Fi or a data-only cable |

**Not changed, for kc:**

- The input fuse (5 A hold) cannot open with the 3 A adapter. The adapter is the protection
  upstream of the eFuses; the fuse is not counted as a safeguard.
- The tach clamp is a 1N4148 and the tach filter is 1 us. Check on the chosen fan; a Schottky
  and 10 to 22 nF fit the same footprints.
- The LED module's sense resistor is 9 mm from the driver: about 3 % low on LED current.
- The stir PWM is 3.3 V push-pull at 1.5 kHz (RISK-021): bench check, as planned.

**Parts under the Pi:** with a standard 8.5 mm socket there is about 11 mm from the board to
the Pi's component face; the tallest part beneath is 2.0 mm and the Pi's tallest about 3.5 mm.
The socket has no part number yet. The Pi's processor faces a closed gap: check its
temperature in the housing.

A second audit, of the fixes, by two more fresh reviewers was started on 2026-12-09. Its
findings are added here when it reports.

## 13. After the second schematic audit, 2026-12-09

A second fresh reviewer read the three schematics after the fixes. Nothing found that stops the
unit working on a 12 V adapter. It opened Molex's drawings 151321200 (12-way) and 151320400
(4-way): both are wired pin 1 to pin N, as the boards assume. The 12-way chart has a typing
error (two entries read 10), so one cable is still checked with a meter before ordering.

Decided by kc:

- **Input diode D2 stays a 16 V part.** The reviewer's finding: on a 19 to 24 V adapter it
  conducts continuously and fails. kc: "cant we just not plug in over 12v? lets just not make
  that mistake." The rule is 12 V only; label the jack.
- **Hub: four layers, same 38 x 48 mm outline** (kc: "do the same for the hub. same size").
  Inner layer 1 is a ground plane and inner layer 2 a 3.3 V plane, both in one piece; signals
  and 12 V on the outer layers. The 11 stitching vias are gone: the plane does their job.
  DRC 0 errors, 0 unconnected, 0 parity; route audit, connector check and cable check with
  no flags.
- **Controller: four layers accepted** (kc: "sure thats fine").

Open, from the same audit, not yet accepted or rejected: series resistors in the I2C lines to
the cable and the ESD part's supply pin (medium); the stir fan's PWM low level through 1.1k,
to measure on the chosen fan (medium); USB on either Pi socket back-feeds the 5 V buck (rule
to widen); thermistor reading not ratiometric; hub I2C pull-ups 4k7 to 10k; a software
watchdog. The layout audit had not reported when this was written.

Sections 1, 3, 6 and 9 named an old hub connector order and two old part names (DMP3013SFV,
AL8860); corrected on 2026-12-09 to match the schematics (DMP3018SFV, AL8861WT-7).

## 14. Audit of the four-layer hub, 2026-12-09: the vial sensor does not fit as drawn

A fresh reviewer audited the four-layer hub. Planes, current paths, connectors and fabricator
limits were found sound. One finding blocks the hub order:

- **U5, the vial temperature sensor (MLX90614ESF-BCC), is bigger than its footprint.** The
  35-degree version has a 10.2 mm cap, 8.1 mm high (Melexis datasheet rev 021, figure 42); the
  9.12 mm can in figure 41 is the 90-degree version. The footprint is a generic TO-39 drawn
  at 8.5 mm. This is the design agent's error: the footprint was not checked against the
  package drawing of the exact version.
- With the real can there is 0.31 mm to C10, 0.45 mm to the light sensor and 0.23 mm to the
  solder joint of the fan terminal's PWM pin. The can is ground. Tracks and vias run on the
  front under it.
- The can also stands 8.1 mm tall 2 mm from the light sensor's window.

Not changed yet. At 38 x 48 mm the sensor column (terminal, U5, U4, the unfitted UV sensor
position, the ADC) has no spare length, so making room is a choice for kc: a slightly longer
board, giving up the unfitted UV sensor position, or the 90-degree version of the sensor.
The other findings of this audit are in `reviews/findings.csv` (F-023 to F-030).

How the route audit was run: with the critical nets named (`--critical`), which reports no
flags. Run with no options it also lists the 0.2 to 0.4 mm stubs into fine-pitch pads on
3.3 V and ground, and two vias into the planes.

## 15. Hub lengthened to 38 x 55 mm, 2026-12-09

kc, on making room for the vial sensor's real can: "sure do it. we can increase width slightly
too if it helps make it a nice number like 40 and spread it out a bit. almost tempted to go
back to 55 and 40".

- **Board 38 x 55 mm, four layers, holes 4x M3 on 30 x 45 mm.** The width stays 38 mm: the
  width was not what was short, and the connectors on both side edges would all have had to be
  re-drawn for 40 mm. Decided by the agent; kc may still ask for 40.
- The fan terminals and the parts under them stay at the top edge. Everything else is 6 mm
  lower. The notch is still 12 mm wide and now 13 mm deep.
- **U5** has the real can outline (10.2 mm) and a courtyard 0.5 mm larger. Centre (19, 17).
  Clear of the fan terminal's solder joints by 2.8 mm, of C10 by 1.4 mm, of the light sensor
  by more than 3 mm. No track or via on the front under the can. C10 is 4.5 mm from the pin
  because it has to sit outside the can; it has its own via to each plane.
- **Light sensor U4 is on the board's centre, (19, 27.5).** The UV sensor position is kept.
- DRC 0 errors, 0 unconnected, 0 parity; route audit (critical nets named): one flag, C10's
  distance, reason above; connector check no flags; cable check as before.
- **Consequences:** the hub and the LED module (38 x 48 mm, holes 30 x 40 mm) no longer share
  an outline or hole pattern, which REQ-020 and the hub's sheet note said they did. The
  requirement is to be reworded at the review. The housing gets the new outline, holes and
  sensor positions.
- Not done from the same audit: ground vias beside the light sensor and its capacitor (the
  back of the board is occupied there), thermal copper at U1, fiducials, silkscreen.

## 16. Hub: the extra length is all at the top, 2026-12-09

Section 15's board (holes on 30 x 45 mm, light sensor on the board centre) did not fit the
housing: the body is 58 mm high with the optical centre 26 mm above its bottom, on the base
plate, and the stir fan is under the vial. The board reached 1.5 mm into the base plate
(housing session's paper check). Lowering the optical centre in the housing is not possible
without moving the vial away from the stir fan.

Now: 38 x 55 mm, four layers. **The lower 48 mm is the old board**: holes 4x M3 on 30 x 40 mm
at (4, 11), (34, 11), (4, 51), (34, 51), optical centre (19, 31), light sensor 2.5 mm above
it at (19, 28.5), UV sensor position 2.5 mm below, notch 12 x 12 mm. The 7 mm is above: the
fan terminals stay at the top edge and the can (centre (19, 17)) sits between them and the
light sensor with 2.8 mm and 4.8 mm clear. The 12 V runs pass outside the upper holes'
hardware. The hole pattern is the LED module's again, so REQ-020 stands as written.

DRC 0 errors, 0 unconnected, 0 parity; route audit one flag (C10 4.5 mm from its pin, outside
the can); connector and cable checks no flags. This supersedes section 15's dimensions.
kc (same day): "in general the board seemed pretty tightly packed i wouldnt mind grwoing it
bigger": width is open, asked of the housing.

## 17. Hub: vial sensor below the optics, 42 mm wide, 2026-12-09

**Why.** The housing session's paper check (F-039): with the can above the light sensor it
sat about 30 mm above the vial's inside bottom, and in a part-filled vial it would read glass,
not liquid. kc: "thats a good idea to consider it should be lower than middle. lets say 1/3
of the way down?". The exact third is where the light sensor is (the optical centre is about
16 mm above the vial's inside bottom, housing session's figure), so the can is directly below
the optics: about 9.5 mm above the vial's inside bottom. The housing session checked this
position on paper: it fits the current body and vial insert unchanged. kc had also offered a
larger board ("i wouldnt mind grwoing it bigger"); the housing allows up to 43 mm.

**Now: 42 x 55 mm, four layers** (inner 1 ground, inner 2 3.3 V). Origin top left, y down.
- Holes 4x M3 on 30 x 40 mm at (6, 11), (36, 11), (6, 51), (36, 51): the LED module's pattern
  (REQ-020 stands). Notch x 15 to 27, y 43 to 55.
- Optical centre (21, 31). Light sensor U4 at (21, 28.5), 2.5 mm above it, as before.
- Vial sensor U5: can centre (21, 37.5), 6.5 mm below the optical centre. Real can outline
  (10.2 mm), no copper and no via on the front under it, 2.35 mm to the light sensor.
- UV sensor position U6 (not fitted): (21, 22.0), 9 mm above the optical centre. It had to
  leave the place below the optics. Not judged for a fitted UV sensor (F-040).
- 1.8 V regulator U2 and its capacitors moved to the right of the sensor's pins; the 3.3 V
  bus tracks on the back are gone (the plane carries 3.3 V), each part has its own via.
- Width: the left connector J1 stays on its edge (3.8, 31), the right connectors moved out
  4 mm (J2 (38.2, 20.9), J6 (38.6, 31), J3 (38.2, 41.1)), everything else 2 mm. Fan terminals
  J4 (12.9, 2.6), J5 (26.5, 2.6).

**Small fixes from the audit of the 38 x 55 mm board** (kc: "and fix all small changes"):
tab mark and TAB label for the can (F-031); pin 1's front pad round, 1.2 mm (F-032); fan
terminal poles labelled G + T P and + - (F-033); 12 V on the front 0.8 mm wide, two vias at
each LED-module 12 V pin (F-035); the router is now shown its vias 0.4 mm larger, so no via
ends closer than 0.2 mm to a pad (F-036); three fiducials each side (F-037).
Not done: a ground via beside C9 (no room on the back; U4's ground is 5 mm of track to its
via), silkscreen tidy-up (55 warnings, labels over pads), fabricator rule file.

**Molex Pico-Lock header footprint, checked against the manufacturer's drawing** (kc: "we
should absolutely look at the molex drwaing before we proceed"; F-038). Molex 5040500000-SD
rev B, sheets 4 and 5 (even circuit sizes), read on molex.com: pads 0.6 x 1.0 mm on 1.5 mm
pitch, span 16.5 mm (12-way) and 4.5 mm (4-way); nail pads 1.25 x 1.8 mm, inner edge 1.68 mm
from the end pad's edge, centre 5.19 mm from the signal row; body 21.75 (9.75) x 6.1 x 2 mm;
circuit 1 at the same end. The KiCad footprints used on all three boards agree on every one of
these. Mated length 8.15 mm from the header's back: the plug stands about 2 mm out of the
header's mouth before the wires. Not checked against a drawing: U1, U2, Q1, D1 packages.

**Checks.** DRC 0 errors, 0 unconnected, 0 parity (48 silkscreen warnings and the edited U5
footprint). Route audit: one acute corner, two router tracks leaving U5's pin 2 pad. No via
under the can or within 0.2 mm of a pad. Connector check: no flags. Cable check: reversed
cable ok on all three links. A fresh independent audit of this board is the next step
(skill rule: a change after an audit is audited again).

**Fifth independent audit (fresh agent, this board at 370fcfe): nothing critical or high.**
It opened the Melexis, Phoenix, ams, Torex, Holtek and AOS documents and confirmed the can
area (no via or front track inside it), U5's pin order and tab side, both planes, the 12 V
path (about 2 A at 10 C rise against 1.3 A), the regulators' capacitors and the pinouts of
the moved parts. Findings F-041 to F-048. One was fixed afterwards, on the silkscreen only
(no copper changed, so no re-audit): the fan pole labels were hidden under reference text;
the references of J4, J5, C1, D1, R1, R2 are now hidden and the labels are 1.0 mm.
Its plug arithmetic (F-042): the header mouths are 1.5 mm inside the board edge and the plug
stands 2.05 mm out of the mouth, so each plug's body ends about 0.55 mm outside the board
edge, before the wires. The housing session has 12 mm from the board edge to the shroud wall
on paper; plugs and cables are not in its model.
## 18. LED module: hub outline, parts on both sides, room for a heat sink, 2026-12-09

**Why.** kc: the plan was always LEDs and thermistor on one side and the connector on the
other; "we still need room for a large heat sink on the back. heat sink + maybe a cooling fan
on it for the uv ones"; "housing and hub should be same footprint". The single-sided 38 x 48 mm
board (section 4) was my change and is withdrawn.

**What it is now.** 42 x 55 mm, two layers, the hub's outline without its notch, the hub's
holes (4x M3 at (6, 11), (36, 11), (6, 51), (36, 51): 30 x 40 mm) and the hub's optical centre
(21, 31). Origin top-left, y down, seen from the front.

- **Front (faces the vial):** the two LEDs at (21, 25.5) and (21, 36.5), the thermistor between
  them at (21, 31), six test pads, three fiducials. Nothing else has height. The long runs
  (12 V, dimming, thermistor, the LED loop) are on the front.
- **Back:** a kept-clear **heat-sink zone 30 x 30 mm**, x 6 to 36, y 15 to 45, between the
  screw rows (1 mm from a 6 mm screw head at the top, 3 mm at the bottom). Under it are two copper islands, one per LED, each joined to the LED's thermal
  pad by 16 vias (5 of them inside the pad); no other part, track or via is in the zone.
  - Above the zone: the cable header J1 at (25.3, 7.0), lying flat, mouth facing -x (toward
    the left edge seen from the front), so the cable leaves sideways across the back.
  - Below the zone: the driver. R1 (12.6, 48.8), U1 (16.2, 48.8), D3 (19.8, 49.3), L1
    (26.0, 50.4), C1 (18.4, 53.4), C2 (15.4, 46.1). The switch node is 7.4 mm of track; the
    100 nF capacitor is 1.8 mm from the supply pin and the 10 uF capacitor is at the diode.
  - Left strip (x under 6): the dimming filter R2, R3, C3 at x 3.0, y 38 to 45.6, and an
    **unfitted** two-pin fan header J2 (JST SH, 12 V and ground, on while the port is on)
    at (3.0, 24.5), for a fan on the heat sink of a UV module.
- **Green (rev A):** two LEDs in series, as before. **UV (later):** one LED on the optical
  centre; it needs its own layout of the front, on the same outline, holes, header and driver.

**Heat sink.** The 21 x 21 x 6 mm sink of section 4 still fits; the zone takes up to
30 x 30 mm. Which sink is fitted, and whether a UV module needs the fan, is not decided here:
the estimates (my own, not from a datasheet) are about 2 W of heat for a 365 nm LED and about
3.7 W for a 285 nm one, against 1.53 W for the two green LEDs.

**Assembly.** Parts are now on both sides. The LED allows one reflow (220 C for 6 s), so the
LED side is soldered last, or the back is the assembler's first side. To confirm with the
assembler when the order is prepared.

**Checks.** DRC: 0 errors, 0 unconnected, 0 parity (12 silkscreen warnings: reference text
over neighbours in the driver group and at the thermistor). ERC: the same 2 intended warnings.
Route audit: no flags. Cable check, hub J2 or J3 to module J1 with the reversed cable: every
pin meets its counterpart (straight cable: danger, F-034). Connector check: J1 and J2 face
into the board, which is intended; the cable crosses the back above the heat sink.

**Open.**
- The housing: the module is now the hub's size, so one face pattern serves both. A sink with
  a fan (17 to 20 mm deep) needs the shroud wider; the housing session has the numbers.
- J1's cable passes the head of the screw at (6, 11) on its way to the left edge; to check in
  the housing model with the plug.
- A fresh independent audit of this board (skill rule).

**Sixth independent audit (fresh agent, this board at 2ba1c47): nothing critical.** It opened
the AL8861 datasheet and confirmed the chip's pinout, the sense resistor (233 mA), the dimming
divider (2.48 V at 3.3 V in, LEDs off with the input open), the diode's direction, the LED
footprint and chain against the LED datasheet p.8, the clear heat-sink zone and the copper
clearances. Its one high finding is the cable (F-034, already open: the bought cable must be
pin 1 to pin 4; a straight cable puts 12 V on the hub's thermistor input). New findings F-052
to F-057; none is fixed yet. Also repeated: the cable from J1 passes the screw head (F-051).

**After the sixth audit (kc: "Yes, fix them"), same day.** Changed on the layout only; the
schematic is as audited.
- F-052: the heat-sink zone is 1 mm lower (y 15 to 45) and the driver group 0.5 mm lower. The
  zone is 1 mm from the upper screw heads, not the 2 mm recommended: the driver band has no
  more room.
- F-054: nine more vias per LED, inside the thermal pad in the cross between the paste
  windows (0.3 mm holes). To ask the assembler whether they accept open vias in a pad.
- F-055: the 12 V link to the 10 uF capacitor is 0.8 mm wide and about 9 mm shorter (it
  leaves the trunk at y 51.5). It is still on the front through two vias: on the back the
  filtered dimming track is in the way. Part done.
- F-056: the zone is a rule area on the back (no track, pad or part) with a silkscreen
  outline and "HEAT SINK ON INSULATING PAD". The pad itself goes on the part list.
- F-057: no via within 0.2 mm of a pad; ground stitching added (my claim here that the driver's ground pocket has three vias to the
  rest of ground was wrong: the seventh audit found only one of them reaches it, F-059); silkscreen text 1.0 mm, pin names at J1,
  FAN and DNP at J2, crowded references hidden. Not done: net classes, part number on the
  silkscreen, R2's supplier number (part-list time).
- Checks: DRC 0 errors, 0 warnings, 0 unconnected, 0 parity. Route audit: no flags. Cable
  check: unchanged, ok. A fresh audit of the changes follows (skill rule).

**Seventh independent audit (fresh agent, the changes at c853002): nothing critical.** It
confirmed the zone and its rule area, the via counts and spacings, that no via is within
0.4 mm of another part's pad, the LED chain, and judged the 12 V link to C1 acceptable (it
carries only inductor current; the switching loop is on the back). New findings F-058 to
F-060, not fixed: the high one is that four in-pad vias per LED touch the paste and will take
solder from the joint.

**After the seventh audit (kc: "Yes, fix them"), same day.** Layout only.
- F-058: the four in-pad vias per LED that touched the paste are removed; five remain inside
  each pad (centre, and four at 2.5 mm), at least 0.12 mm of copper clear of the paste. Still
  to ask the assembler about open vias in a pad.
- F-059: a 0.4 mm ground track on the back runs under U1 from C2's ground pad past pin 2 to
  a new via at (16.2, 50.9) into the front pour (0.25 mm and 0.3 mm from the pins beside it).
  The driver's ground now joins the rest through three vias: (18.5, 51.0), (16.2, 50.9),
  (17.5, 46.1).
- F-060: no pour between the two islands. The bottom-edge distances and the 0.8 mm LED
  polarity text are left as they are.
- Checks: DRC 0 errors, 0 warnings, 0 unconnected, 0 parity; route audit no flags; no via
  within 0.2 mm of a pad; cable check ok.

**Eighth independent audit (fresh agent, the three changes at 518761b): no critical, high or
medium finding.** It confirmed 16 vias per LED with the four outer in-pad vias 0.2 mm clear of
the paste, the new ground track and via (four vias now join the driver's ground to the front
pour), no copper between the islands, and that nothing else moved; DRC 0 errors, 0
unconnected, 0 parity. Two low notes, no change made: the centre in-pad via is 0.12 mm from
the paste corners, and the new ground track is 0.25 mm from U1 pins 4 and 5.

**Inductor 330 uH in place of 68 uH (F-053; kc: "sure change inductor"), same day.** The
driver switches when the LED current has moved 13 % either side of its set value, so its
on-time shrinks as the current is dimmed. With 68 uH the on-time is about 0.8 us at 233 mA
and falls under the chip's 500 ns minimum below about 63 % (my arithmetic from the datasheet
equations p.12; the audit said about 75 %, counting the 1 MHz limit). With 330 uH it is about
3.8 us at full current (about 150 kHz) and stays above 500 ns down to about 13 %, which is
where the dimming input's dead band begins (section 12).
- Part: Changjiang FNR8040S331MT, the same series and footprint as before; the supplier
  listing gives 1.156 ohm and 700 / 750 mA (which of the two is the saturation current is not
  labelled; the peak here is about 0.26 A). To read from the manufacturer's datasheet at
  part-list time.
- Loss in the inductor rises to about 0.06 W.
- Only the value changed: tracks, vias and footprints are identical to the audited board
  (compared by script), so no further audit was run. DRC 0 errors, 0 unconnected, 0 parity.

**How audits are run from here (kc: "at some point we gotta stop going through these
cycles").** Audits 6 to 8 on this board: audit 6 found real, older problems (the inductor
was a schematic issue that two earlier schematic audits had missed); audit 7 mostly found
faults in my fixes for audit 6; audit 8 found nothing above low. From here fixes are batched
and audited once, at the end, with the other boards, before the fabrication outputs.

**UV and the sink fan are out of scope (kc, 2026-12-09):** "forget about the fan on the uv
leds that was just in case we needed more cooling. uv is out of scope anyway." The shroud is
not widened for a fan. The unfitted fan header J2 stays on the module as drawn (it costs
nothing unfitted); it is not on the part list.

## 19. LED module variants: green and blue, 2026-12-10

kc, 2026-12-10, asked for a blue and a UV module on the same board ("same footprint same heatsink
pad"), with "the same green led" as the earlier revision. For UV he wants deep UV: "i wanted the
under 300nm one for uv if theres non available then just pick a blue one or something". No LED
under 300 nm fits this board: the LED family below stops at 365 nm, and the only deep-UV part
stocked at the assembler (285 nm, FI-008) has another package and about 7.5 V, so one per
module. UV stays out of rev A, as before; rev A has green and blue modules.

- **One board, two variants.** Both LEDs are from one family (XINGLIGHT XL-HD6070, the "6070
  bracket"). The blue part's outline drawing (datasheet C48586653, page 8) gives the same land
  pattern as the green part's footprint: 2.5 x 1.8 mm leads offset 1.15 mm, a 6 mm round slug.
  No layout change. The variants differ only in D1 and D2
  (`electrical/designs/led_module/variants.csv`).
- **Parts:** green XL-HD6070UGC-A2-BD (C42458855, 520-530 nm, 350 mA, 1140 in stock at the
  assembler on 2026-12-10); blue XL-HD6070UBC-A4-BD (C48586653, 455-470 nm, 700 mA, 508 in
  stock). No blue part in the family reaches 450 nm; 455-470 nm is the band used for photoredox
  chemistry. Checked and not used: UV 365-375 nm (C48586659, in stock; not under 300 nm) and
  violet 390-405 nm (C48586658 and C48586660, 6 and 0 in stock).
- **Driver unchanged.** Both run at 233 mA (R1 0.43 ohm). Blue forward voltage is 2.8 to 3.4 V
  per LED at 700 mA, lower at 233 mA: at most 6.8 V for the string at 12 V. The 330 uH inductor
  and the on-time reasoning of section 18 hold. Heat per module is about the same (about
  1.5 W); the blue part runs at a third of its rating.
- **Marking.** The front silkscreen reads `${LED_VARIANT}` beside the draft date. The project
  sets it to `GREEN 520-530nm`; the blue fabrication outputs set it with
  `kicad-cli ... --define-var LED_VARIANT="BLUE 455-470nm"`, so each board says what it carries.
- **Light reading:** the hub's band sensor covers both (REQ-018).
- **Checks after the change:** DRC 0 violations, 0 unconnected, 0 parity; ERC the 2 intended
  warnings; tracks, vias and footprints identical to b0c0f17 (only the silkscreen text and the
  schematic note changed), so no audit (batch rule).

## 20. Deep-UV LED module, 2026-12-10

kc, 2026-12-10: "im ok with one deep uv led its higher power anyway. the pcb footprint needs to
be the same ... no i would say we include uv deep led in this scope at least to order. it should
work with the same controller". Design: `electrical/designs/led_module_uv/`, generated from the
green/blue module (section 19) with one LED.

- **LED:** BeyondUV ZXS39E-285 (C47967134, 363 in stock at the assembler on 2026-12-10, about
  4.36 USD each). Datasheet read (pages 2 to 7, 13, 14): peak 285 nm (primary bins 280 to
  300 nm), 65 mW typical at 350 mA, Vf 5.0 to 7.5 V (primary bins 5.8 to 6.6 V), If max 500 mA,
  Pd 3.75 W, **junction 85 C max**, operating -40 to +80 C; ceramic 3.9 x 3.9 x 3.1 mm with a
  central thermal pad; reflow once, peak 245 C for 10 s; the maker recommends a copper-based
  metal-core board and a heat sink. Footprint `LED_BeyondUV_ZXS39E` drawn from the solder-pad
  drawing (page 6): electrode pads 0.45 x 3.3 mm, gaps 0.53 mm, thermal pad 1.34 x 3.3 mm;
  anode left, cathode right (top view, cathode mark at the top right). Paste on the thermal pad
  in two 0.3 mm strips at its sides, so three vias run down its centre line.
- **Light, compared with the green module:** about 2 % of the electrical power comes out as
  light at 285 nm (65 mW for about 2.2 W at 350 mA). The green pair gives several times more
  optical power (estimate; the green datasheet states no radiant power). A 285 nm photon
  carries 1.8 times the energy of a 525 nm one.
- **Same outline, holes, connector, cable, driver, filter, thermistor, test pads and heat-sink
  zone** as the green/blue module; one LED at the optical centre (21, 31). The hub, the cable
  and the controller do not change (REQ-020). D1 is the only new part; R1 becomes 0.39 ohm
  (FRL1206FR390TS, C2907353): 0.1 V / 0.39 ohm = 256 mA, below the 350 mA rating. The buck
  goes from 12 V to about 6.2 V; on-time at 330 uH about 4 us; inductor peak about 0.29 A, well
  inside its rating.
- **Heat is the limit, and this FR4 board cannot run the LED at 256 mA continuously.** Heat at
  256 mA is about 1.5 W. Path from the thermal pad to the back: three 0.3 mm vias in the pad
  (about 170 C/W each, 58 C/W together) and one beside it; the thermal pad is too narrow to
  spread on the front. With an estimated 10 C/W in the package and 8 C/W for the sink with the
  cooling fan running, about 80 C/W in all: the junction stays below 85 C only up to about
  0.7 W, about 120 mA (about 25 mW of UV). Estimate, not measured. A metal-core board
  (copper or aluminium, parts on one side) would allow full current; that is a second layout.
- **Use in rev A:** not powered in a reactor (plan.yaml, RISK-008). On the bench, enclosed and
  with eyewear, the firmware holds DIM low enough for about 120 mA until the cooling test
  (REQ-012) with this module sets the limit; the thermistor sits 5 mm above the LED and reads
  below the junction.
- **Marking:** front silkscreen "PHOTOREACTOR DEEP-UV MODULE" and "UV-C 285nm EYE HAZARD", back
  "UV-C 285nm DEEP-UV MODULE".
- **Checks:** DRC 0 violations, 0 unconnected, 0 parity; ERC the 1 intended warning (the
  thermal-pad label); route audit (critical /VIN, /SW, /LED_P, /NTC) no flags; no via within
  0.2 mm of a pad of another net; ground-pour pieces the same as the audited green board.
  Renders and the schematic: `02_design/reviews/pcb_2026-12-10_deep_uv/`. No audit of its own:
  it goes into the one final audit with the other boards (batch rule).

### Change 2026-12-12: LED is the Violumas VS5252C48L6-295 (F-121)

The LED above (BeyondUV ZXS39E-285) is replaced. JLCPCB places no deep-UV LED on this board, and
kc has bought a Violumas VC1X1C48L6-295 COB module to bench-test; the VS5252C48L6-295 is the same
chip and lens as a solderable part, so the module is designed around it.

- **LED:** Violumas VS5252C48L6-295, 295 nm (UV-B), 95 mW typical at 700 mA, Vf 5.1 to 6.2 V,
  1 A max, Tj max 90 C, 0.9 C/W junction to solder joint, 5.2 x 5.2 x 3.3 mm, 60 degree lens.
  Bought from Violumas by quote. Fitted by hand, by reflow (datasheet profile, page 5).
- **Footprint:** `LED_Violumas_VS5252`, the datasheet's recommended solder pad: three strips
  4.60 mm long (anode 1.10, pillar 1.50, cathode 1.10, gaps 0.45). Anode toward R4; the silkscreen
  circle marks the cathode corner. The pillar pad stays on its own copper island (LED1_TH).
- **Moved to clear the larger body:** R4 by 1.0 mm (the 12 V track under it moved with it), TH1 by
  0.5 mm.
- **Drive current:** unchanged, 256 mA (R1 0.39 ohm). Any increase is set after the bench test and
  is not only a change of R1: the inductor's rating and the heat path are checked first (F-124).
- **Marking:** front silkscreen "UV-B 295nm".
- **Not in the JLCPCB files:** D1 has no LCSC number, so the parts list and placement file leave
  it out.
- **After the audit, 2026-12-13 (F-122, F-123, F-125):** silkscreen "A" and "K" beside D1; no
  paste openings on D1's pads, so they arrive flat for hand fitting; the driver note reads AL8861.
  The LED has no polarity mark on top (only a notch in the pillar pad underneath) and a 5 V
  reverse limit: the build document checks its direction at 5 V or less across TP5 and TP6
  before 12 V is applied.

## 21. LED modules single-sided on metal core, 2026-12-10

kc, 2026-12-10, asked for a single-sided board that keeps a clean column for the housing, laid
out first as a dummy board in CAD. The housing session's study (Fusion `scratch - single-sided
LED module` v7) gave the layout; both LED modules (green/blue and deep UV) now follow it.
Supersedes the back-side layout of sections 19 and 20 and the FR4 heat limit in section 20.

- **Board:** aluminium metal core, 1.6 mm, one copper layer, parts on the LED side only, no
  vias; the metal back lies on the heat sink directly, without an insulating pad.
- **Outline and holes as before:** 42 x 55 mm, 4x M3 on 30 x 40 mm, optical centre (21, 31).
  New: a notch x 14..28, y 0..7 at the top edge; the cable runs from J1 through it to the back.
  The hub keeps its outline and holes (REQ-020); no housing change.
- **Parts with height only in the channel x 10.5..31.5** (up to 5 mm); the housing's columns lie
  on flat copper outside it. J1 horizontal, mouth to the top edge, at (21, 14.1); DIM filter
  top left; driver at the bottom; thermistor just above the first LED (visible) or 4 mm beside
  the LED (deep UV).
- **Single-layer routing:** 12 V runs from J1 between the first LED's anode pad and its thermal
  pad, then down the right lane; LED+ runs from the sense resistor along the bottom edge and up
  the right lane; the input capacitors' ground runs under L1, between its pads. The deep-UV
  module needs one 0 ohm link (R4, 1206) where LED+ crosses 12 V.
- **Removed:** J2 (sink-fan header, not fitted) and the back-side fiducials; the visible module's
  LED- test pad (no room; probe L1 pin 1).
- **Trade-off:** C1 (10 uF) is 7.5 mm and C2 (100 nF) 12.6 mm from U1's VIN pin, as the single
  layer allows. The whole LED string is inside the switching loop anyway; listed for the final
  audit.
- **Heat, deep UV:** on metal core the LED's heat goes through about 0.1 mm of dielectric to the
  aluminium and the sink, so it can run at 256 mA (R1 0.39 ohm). Estimate, not measured: the
  cooling test (REQ-012) with this module sets the limit.
- **Checks (both boards):** DRC 0 violations, 0 unconnected, 0 parity; ERC only the intended
  thermal-pad label warnings; route audit (critical /VIN, /SW, /LED_P, /NTC): the capacitor
  distance above, nothing else. Renders and schematics:
  `02_design/reviews/pcb_2026-12-10_single_sided/`.

## 22. JLCPCB rule files on every board, 2026-12-10

Each board now has its fabricator rule file next to it (`<project>.kicad_dru`), copied from the
organization add-on: 4-layer for the controller and the hub, aluminium for both LED modules.
The files were read from JLCPCB's capabilities page on 2026-12-10. New in them: a via at least
0.20 mm from every pad, any net (tented vias, 0.10 mm mask bridge with margin), and silkscreen
text at least 1.0 mm. Earlier the boards were checked against KiCad's defaults only, so vias
touching their own pads passed.

- LED modules (both): pass. The LED footprint's polarity text and the board labels went from
  0.8 mm to 1.0 mm.
- Hub: pass. Nine vias moved.
- Controller: 91 vias moved by script, each with a short track back to where it was; DRC shows
  no new clearance or connection problem. The thermal vias in the exposed pads of U101 to U401
  are intended and excepted in the board's rule file. A second pass moved 13 of the 18 left;
  5 remain under 0.20 mm, all same net (F-061).

## 23. Controller re-placed and re-routed, 2026-12-10

The first routing left vias touching pads (section 22, F-061) because the autorouter was run
without the via rule; the hub had been routed with it and had none. The controller was placed
again and routed again with it. Not yet audited independently.

**What limited the old board**

- The autorouter put vias at the pad toes. Moving them afterwards works only where there is room.
- The four logic chips under the Pi were 10 to 11 mm apart: no lane for a fan-out at 0.65 mm pitch.
- Two hand-drawn vias per port were too close to a pad (12 V between the input capacitors, one
  ground via at C101).
- Port passives were on a 2.2 mm pitch: a via only just fits between two 0603 parts.

**What changed**

- **Board 120 x 84 mm** (was 120 x 78): 6 mm added between the port blocks and the Pi. The
  mounting holes are now 111 x 75 mm apart. Connectors and the Pi keep their places relative to
  their edges. **The housing must follow.**
- **Logic chips** still under the Pi, 13.5 mm apart. **Port passives** on a 2.6 mm pitch.
- **Router** shown its vias 0.4 mm larger (as on the hub), so every routed via is at least
  0.2 mm from every pad. Hand-drawn vias corrected.
- **Findings taken up in the same pass:** F-008 (100R in SDA and SCL at each port, R117 and
  R118; the ESD array's supply pin left open), F-019 (ground copper on the front around the
  5 V supply), F-020 (barrel jack flush with the board edge), F-021 (100 nF at each ADC input,
  C27 to C30), F-022 (three fiducials; silkscreen text 1.0 mm; references of small parts
  hidden).
- Kept from earlier findings (F-003): keep-outs at the Pi's standoffs, six vias per eFuse pad,
  the buck input loop, 0.2 mm plane clearance.

**Checked**

- ERC 0. DRC with the JLCPCB 4-layer rule file: 0 unconnected, schematic and board agree,
  0 via-to-pad violations, 15 courtyard overlaps under the Pi (intended). Warnings left:
  20 silkscreen overlaps and 12 silkscreen over pads (port labels over the connector
  references, jumper references at the ESD arrays), 3 at the jack, which now reaches the edge.
- Route audit (`pcb_route_audit.py`): no flags. 183 parts, 376 vias, 3.1 m of track on the
  front and 2.8 m on the back.
- Pictures and the schematic: `reviews/pcb_2026-12-10_controller_reroute/`.

**Not done**

- F-009 (stir PWM low level), F-010 and F-013 (software and build-document rules) are unchanged.

**Audit 9 and its fixes (same day)**

Independent audit 9 (fresh agent, at fd63ad0) found nothing that stops the order and confirmed by
its own geometry that no via is under 0.20 mm from a pad. Its findings F-063 to F-068 are fixed on
this board, except the items listed last:

- **IMON (F-067):** the eFuse datasheet (SLVSDG2G, p.25) says the IMON pin must not have a bypass
  capacitor. The 100 nF added for F-021 sat on that pin. Now a 10k (R119, one per port) is between
  the pin and the ADC line, and the capacitor is on the ADC side. 187 parts.
- **Sensitive lines drawn by hand (F-063, F-065):** on every port MODE, stir PWM, tach, SDA and SCL
  are hand tracks, the same on all four ports; the router adds nothing to them. Stir PWM and SDA run
  connector pin, ESD array pad, then the series resistor; on SCL and tach the array pad is on a
  1.1 to 1.4 mm stub beside the line (F-071). The ESD array moved to where the lines
  come down, with R117 and R118 beside it.
- **Ground at the 5 V supply (F-064):** three vias at the TVS, two at C6; the front zone has no
  sliver.
- **Silkscreen (F-066):** test points, LEDs and the jack's polarity are labelled; port connector
  references hidden so "PORT n" reads.
- **Parts under the Pi (F-068):** a rule in the board's rule file records those courtyard overlaps
  as intended, so DRC reports no errors.
- **Checked:** ERC 0. DRC 0 errors, 0 unconnected, schematic and board agree; 21 silkscreen
  warnings. Route audit: no flags. No via under 0.20 mm from a pad. 412 vias.
- **Not done:** the line from each IMON pin to R119 was left to the router and runs 30 to 48 mm
  with two to four vias (it carries a slow signal from a 10k source and is filtered after R119);
  from F-068, P2_IMON under the buck's switch node, C3's orientation and TP2's tap point were not
  looked at again after the re-route. 
- **Independent audit 10** (fresh agent, at 2bc407c): nothing that stops the board working or being
  built; it confirmed the IMON change, the via spacing (minimum 0.200 mm) and that the two board rules
  hide nothing else. Findings F-069 to F-076, not yet decided. Report:
  `reviews/pcb_2026-12-10_controller_reroute/audit10_controller.md`.
- **After audit 10 (same day):** J21 has its LCSC number (C160404); the two thermal vias in each
  eFuse pad's paste opening are removed (four remain); R119 sits beside the IMON pin and the line
  from pin to R105, R119 and the test point is a hand track; the Pi courtyard rule names its 15
  parts; "draft" text removed, J21 labelled. The line "Not done: the line from each IMON pin to
  R119 was left to the router" above no longer applies. Checked: ERC 0; DRC 0 errors, 0 unconnected,
  schematic and board agree, 17 silkscreen warnings; route audit no flags; no via under 0.20 mm
  from a pad; 366 vias. This last version has not been audited independently. (Correction 2026-12-11, audit 13: that pass also re-routed
  about 70 router-drawn nets, not only the fixes listed; audit 13 checked it, section 25.)
- **Through-hole parts are hand-fitted** (kc, 2026-12-10): J1 (barrel jack) and the Pi socket are not
  in the JLCPCB assembly order.
- **Open for the order:** no part number or revision on the silkscreen; the board's input limit is 3 A.

## 24. Hub: notch removed, 2026-12-10

The 12 x 12 mm notch in the hub's lower edge (x 15 to 27, y 43 to 55) is gone: the outline is a
plain 42 x 55 mm rectangle. Holes, parts and tracks are unchanged; the ground and 3.3 V planes
now fill the area. ERC 0; DRC 0 errors, 0 unconnected, schematic and board agree.

- The notch was there for a viewing window (REQ-015). A window, if kept, is now a matter for the
  housing alone.

**Parts spread out on the back (same day; kc: "Re-space it").** The front (sensors) and every
connector, hole and the optical centre are unchanged, so the housing is not affected.

- 1.8 V regulator (U2, C4, C5, TP5) moved to the lower edge, where the notch was.
- Thermistor filters beside the ADC (C6, C7, R5 to R8) on a wider pitch, 0.5 to 0.8 mm between
  courtyards instead of touching.
- 3.3 V regulator's capacitors and test points (C2, C3, TP3, TP6) given a gap; level-shifter
  pull-ups (R9 to R12) and TP1 moved 0.3 to 0.4 mm.
- Not moved: the parts under the fan terminals (fan current on hand tracks, no room to gain).
- Hand tracks that ended on a moved part were dropped (30 of 149: the thermistor lines, the
  regulators' stubs, 12 V to U1). Every router-drawn net is drawn again in each run, so about half
  the board's track pieces changed, including the 3.3 V side of the I2C bus, the dim lines and
  some front copper. Hand tracks now: the 12 V trunk, the sensor supplies, the 1.8 V side of the
  bus, the regulator's output capacitor, ground vias at the capacitors.
- References of resistors, capacitors, transistors and fiducials hidden; "DRAFT" text removed.
- **Independent audit 11** (fresh agent, at 76b00f3): nothing that stops the board working or being
  built; findings F-077 to F-081, all from the re-route. Reworked the same day: router keep-outs
  around the vial sensor's hand-soldered pads and between the pads of J2 and J3 (they stay in the
  board as rule areas), SCL and SDA leave the sensor's pins on hand stubs, C3 back on a 0.5 mm
  track from U1's output with its own vias, a ground via each at C6, C7 and C4, TAB text 1.0 mm,
  connectors labelled A, B, I2C, CTRL.
- **Checked after the rework:** ERC 0; DRC 0 errors, 0 unconnected, schematic and board agree;
  23 silkscreen warnings; no via under 0.20 mm from a pad; no other net's track within 0.6 mm of a
  back pad of U5, J2 or J3; route audit flags C10 (4.5 mm from the vial sensor's pin, as before) and
  one via on SDA at (28.2, 35.5) that it reads as changing no layer (not removed: the same flag was
  wrong on the controller). Pictures and the audit report: `reviews/pcb_2026-12-10_hub_respaced/`.
- The rework has not been audited independently.

## 25. Hub: fan terminals at the lower edge, 2026-12-11

F-082: the stir and cooling fan terminals (J4, J5) took their wires from above at the hub's top
edge, 1 mm under the shroud top. kc's decision (2026-12-11): a 3.5 mm pitch push-in terminal that
takes ferrules and that JLCPCB can fit, wires entering parallel to the board; fan leads cut to
length with 0.14 or 0.25 mm² ferrules.

**Terminal chosen: JILN JL212R-SMT, 3.5 mm pitch, horizontal entry, surface mount**

| Ref | Fan | Part | LCSC | Stock seen 2026-12-11 |
|---|---|---|---|---|
| J4 | stir, 4 poles | JILN JL212R-SMT-35004BP1 | C5118793 | 120 (LCSC page), JLCPCB extended part |
| J5 | cooling, 2 poles | JILN JL212R-SMT-35002BP1 | C5118791 | about 170 (JLCPCB search) |

- Datasheet (JILN, from LCSC): push-in spring, wire entry parallel to the board, 0.2 to 1.5 mm²
  (28 to 14 AWG), strip 8 to 9 mm, 12 A, 300 V, -40 to +130 °C, body 12.3 mm deep (13.8 with the
  rear latch) and 8.5 mm tall. **Ferrules are not mentioned in the datasheet** (F-086).
- Rejected: Cixi Kefa KF239-3.5 (the candidate in the brief): its drawing has the wire entering
  from the top, at right angles to the board, which is the fault being fixed. JILN JL212R-350xxB01
  (the through-hole version): the 4-pole is out of stock at LCSC. DORABO DB241R-3.5: 13.5 mm tall
  and 16 to 24 AWG only.
- Footprints and models drawn from the datasheet's drawing (`photoreactor.pretty`,
  `libraries/3dmodels/`, boxes only). Each pole has a front pad (at the wire entry) and a rear pad
  joined inside the part; KiCad treats the two as one pin ("duplicate pad numbers are jumpers").

**What moved (all on the back unless said)**

- J4 at (22.0, 52.5) and J5 at (30.5, 52.5) (front pad centres; front pads end 0.5 mm from the
  edge), wire entries 2.1 mm inside the lower edge, facing down. Poles left to right as seen from the back: cooling +12 V, - (switched
  ground); stir G(round), +12 V, T(ach), P(WM). Pole labels on the back above each terminal; "STIR FAN" and "COOL FAN" on
  the front at the lower edge.
- The bodies fit between the lower screw holes with 0.4 mm to a 6 mm M3 head (J4 body x 9.4 to
  24.1, J5 24.9 to 32.6; holes at x 6 and 36). A board rule records the overlap of their courtyards
  with the 8 mm hole courtyards as intended (F-087).
- Where the terminals were, at the top: the 3.3 V regulator (U1, C2, C3, TP3, TP6) and the 1.8 V
  regulator (U2, C4, C5, TP5). C1 (12 V bulk) to (15.65, 33.75); R1, R2 (fan signal series
  resistors) beside J4 at the left edge; fiducials FID3/FID6 to (28.25, 36.75).
- **U5, the vial sensor, turned 180 degrees** about the can's centre: its ground pin now faces the
  terminals and its TAB mark is lower right. The can's centre (the optical centre) is unchanged.
  SDA leaves upward and SCL to the right on hand stubs, as before. J4's rear latch (4.4 to 6.9 mm
  above the board) hangs over U5's ground pin, 0.16 mm from its pad (F-085). A board rule records
  the courtyard overlap as intended.
- C10 (U5's 100 nF) moved to the left of the can, 3 mm from U5's 3.3 V pin (was 9.6 mm after the
  turn), with its own vias to both planes.
- Fan current on hand tracks as before: 12 V 0.6 mm on both outer layers from the trunk to J4 and
  J5, cooling return (COOL_N) 0.5 mm from Q1 to J5, stir ground 0.6 mm to a via at J4; the power
  poles' front and rear pads joined by a track, vias at y 46.6 between the pad rows. The stir
  tach and PWM lines reach their poles' rear pads only, on hand tracks. Every other net routed
  again (Freerouting, hand tracks kept).

**Fans (now chosen)**

- Cooling: Sunon MF40101VX-1000U-A99, 40 mm, 12 V, 2-wire, 87 mA rated, 101 mA max (2026-12-17;
  replaced the Same Sky CFM-4010-13-10, 0.10 A, which was never bought; was 20 mm, 0.05 A). Q1
  (AO3400A, 5.7 A) and D1 (B5819W, 1 A) are far above this. Stir: Wakefield DC0401012V2B-BT0,
  12 V, 4-wire PWM, about 0.18 A.
- Power: about 31 W of the 36 W adapter at full command; a port about 0.6 A of its 2.0 A limit
  (section 5, table updated).

**Checked**

- ERC 0. DRC with the JLCPCB rule file: 0 errors, 0 unconnected, schematic and board agree;
  warnings: 8 silkscreen overlaps (test point references at their circles, the I2C label, as
  before), J4's outline clipped at U5's ground pad, U5's library footprint differs from KiCad's
  copy (as before).
- Route audit (`pcb_route_audit.py`): no acute corners or layer-less vias left (one router corner
  on NTC_A squared by hand); C10 within 3.9 mm; ground tracks of 0.2 to 0.25 mm at the sensors'
  fine-pitch pads, as before.
- Script fixes found on the way (KiCad 10 Python): removing a zone with `Remove()` breaks later
  calls in the same script; the routing scripts now use `Delete()`.

**Independent audits 12 to 14 (fresh agents, 2026-12-11)** Reports:
`reviews/pcb_2026-12-11_final_audits/` (with renders and the hub schematic).

- **Audit 12, hub at 77d4ecd:** nothing stops it working; one footprint error to fix before
  ordering. Findings F-089 to F-093. Fixed the same day: J4/J5 rear pads were 1.6 x 2.6 mm at
  9.95 mm (I had read the drawing's 2.60, the lead foot, as the pad); now 1.6 x 4.0 mm at 9.25 mm as
  drawn, models' rear feet corrected (F-089). Terminals 0.2 mm up so the front pads end 0.5 mm from
  the edge (F-091). The 12 V, cooling and ground vias moved from y 45.2 to 46.6, clear of the longer
  rear pads; tach and PWM redrawn to the rear pads only and the router's extra links to the front
  pads removed (F-090). Fiducials FID3/FID6 into the lower half (F-092). The auditor read the J4/U5
  board rule as doing nothing; it does silence one real check (U5's through-hole pin inside J4's
  courtyard), so it stays, with its comment corrected.
- **Audit 13, controller at 99d9a3d:** nothing stops it working; the audit 10 fixes are on the board
  and correct. 99d9a3d also re-routed about 70 router-drawn nets (46 vias removed, 183 added, about
  880 track pieces); the locked port lines are unchanged; this was not written down in section 23
  (F-094). Findings F-094 to F-099. Fixed: J1 (barrel jack) and A21 (Pi socket), both through-hole
  and hand-fitted, marked DNP for assembly (F-097).
- **Audit 14, LED modules at 77d4ecd:** neither board would light as ordered: R2 (33k, CTRL divider)
  had no LCSC number, so JLCPCB would leave it off and CTRL would sit at 0.14 V, under the 0.2 V
  off threshold. Fixed: R2 LCSC C4216 (UNI-ROYAL 0603WAF3302T5E, checked on LCSC) on both boards
  (F-100). With that, the circuits are correct; findings F-100 to F-108 (switching loop, deep-UV paste
  and junction temperature, silkscreen, UV LED datasheet, blue variant BOM, layer count).
- **Checked after the fixes:** ERC 0 errors on all four boards. DRC 0 errors, 0 unconnected,
  schematic and board agree on all four (hub: 8 silkscreen warnings, J4's outline clipped at U5's
  pad, U5's edited footprint). Hub route audit: no acute corners or layer-less vias. The fixes have
  not been audited again.

## 26. Controller: JP1 is a header with a jumper cap, 2026-12-12

Decided by kc, 2026-12-12: "sure yea do the hader and cap for jp1. as long is its not a major
reroute and breaks everything we've worked up until this point."

- **JP1** (the 5 V link from the supply to the Pi) is now a through-hole 1x02 2.54 mm pin header
  (KiCad `PinHeader_1x02_P2.54mm_Vertical`), closed with a jumper cap. Pin 1 (supply side) at
  (41.6, 60.27), pin 2 (Pi side) at (41.6, 57.73); the old solder jumper sat between them.
- **Board change, local only:** the +5V front track now ends on pin 2, the supply track was
  extended 0.62 mm to pin 1, the planes were refilled and the JP1 label moved left of the header.
  No other track, via or part moved. The pads pass through all four layers; the nearest other
  net is the back track of P2_DIM_A, 0.56 mm from pin 1.
- **Fitting:** hand-fitted with the Pi socket and the barrel jack (marked DNP for the assembler,
  on the BOM). The header and the cap are not chosen as parts yet and are not in the parts
  library. Height with the cap: about 8.5 mm above the board, unconfirmed until the part is chosen.
- **Build document rules** (not written yet): the cap is off at first power-up; check 5 V at TP2,
  then fit the cap. Pull the cap before plugging USB into the Pi: with the cap off, the Pi is cut
  off from the controller's 5 V (answers F-010).
- **JP101 to JP401** (port overrides) stay open solder jumpers.
- **Checked:** DRC 0 errors, 0 unconnected, schematic and board agree (1 warning: the barrel
  jack's library footprint, as before). ERC 0 errors. Placement check passes; the JLCPCB BOM and
  placement files are unchanged, since JP1 is not placed by the assembler. Outputs re-exported to
  `electrical/outputs/rev-A/PHR-A-0001_revA_controller`. Not audited by an independent agent.
- **JLCPCB cart:** the controller item was replaced on kc's word, 2026-12-12 (Y23 removed, Y29 saved,
  174.38 USD). Nothing ordered.

## 27. Two-corner mounting and a rectangular controller, 2026-12-18

Changes after G2, made at kc's request on 2026-12-18. No build is open.

- **Two-corner mounting.** Every part held at four points (LED modules, hub, cooling fan,
  controller board, Raspberry Pi) is now fastened at two opposite corners. The printed parts keep
  all four holes; the other two stay empty. The CAD, BOMs and build steps carry the reduced
  hardware:
  - PHR-A-0006: M3 inserts 20 to 12, M3 x 6 screws 12 to 6, M3 x 15 screws 4 to 2.
  - PHR-A-0007: M3 inserts 16 to 10, M3 x 6 screws 8 to 4, M3 x 15 screws 4 to 2.
  - PHR-A-0008: M3 inserts 8 to 6, M2.5 inserts 4 to 2, standoffs 4 to 2, M2.5 x 6 screws 4 to 2,
    M3 x 6 screws 4 to 2. The lid keeps its four screws.
- **Controller tray and lid rectangular.** The lid screw ears are gone. The tray (PHR-0010) is a
  plain 145 x 91 x 30 mm box (user parameter `tray_len`), with the four lid screw pillars inside
  its corners (lid screws on 131 x 76 mm). The lid (PHR-0011) matches. The M6 tabs moved out to
  175 mm centres (25 mm grid) to clear the wall, and have R8 ends and R4 root fillets. The board,
  the Pi and the barrel jack window did not move.
- **Consequence:** the +X wall is now 9 mm beyond the board edge. The Qwiic window moved with it,
  so the Qwiic plug is pushed 10 mm in through the window to reach the socket. Not tried with a real cable.
- **CAD versions:** PHR-0010 v6, PHR-0011 v4, PHR-A-0006 v12, PHR-A-0007 v10, PHR-A-0008 v5,
  PHR-0009 v6 (light traps for RISK-022, recorded with the re-export). No interference beyond the insert press fits.
- **Exports (2026-12-18):** shroud v6, tray v6 and lid v4 STL, STEP and f3d; the three assembly STEPs; step pictures recaptured; build documents for PHR-A-0006, 0007, 0008, 0012 and 0013 regenerated. The housing README has the light-trap details (section "2026-12-18"). The pictures still show the shroud red; it is printed black.

## 28. LED reflow: accepted risk, and a backup LED (information only), 2026-12-23

JLCPCB confirmed that its standard reflow (240 +/- 5 C) does not suit either LED (datasheet
limit 220 C, 6 s, once); kc accepted the risk for order W2026121506267887 (F-015, F-132; the JLCPCB settings
sheet in `03_build_package` has the details and kc's words). Every LED module is inspected and
tested on arrival (A03, BC-003).

**Backup LED, if the modules fail. Not an approved change; nothing ordered.** ProLight
PM2E-3LBE-SD (blue) and PM2E-3LGE-SD (green), in stock at TME on 2026-12-23. From the ProLight
datasheet:

- Reflow 260 C, up to 3 passes; MSL 1 (no baking).
- Lead offset and thermal slug match our pads; same polarity.
- Differences: 5.5 mm high (5.15 now); 130 degrees viewing angle (140 now); green roughly 30 to
  60 percent brighter; wavelength 455 to 475 nm and 515 to 535 nm, wider than the approved scope.
- Not checked: housing clearance in front of the board, and the driver at 233 mA with this LED's
  forward voltage.

Using it needs a recorded change, with both LEDs on a module replaced (no mixed pairs).

