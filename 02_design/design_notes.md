# Design notes: scope of revision A

Findings and open questions for the scope and requirements. Nothing here is a decision until kc
makes it. Written by an AI agent (Claude) with kc, 2026-12-07, from kc's notes of his meeting
of 2026-12-04, the as-found PCB files and the Violumas quotation VL01081 of 2026-12-01 (prices
on request; they are not public).

## 1. Two configurations (kc: "we may do this in parallel")

- **V, visible:** the current green LED board on a fixed controller.
- **U, ultraviolet:** UV LEDs in the same reactor. Two ways to get the LED: a UV-A LED (365 or
  395 nm) on our own LED board, assembled by the PCB house; or a Violumas 1x1 COB module
  (395, 365, 340 or 295 nm) mounted in place of the LED board.
- **Standalone test,** apart from the product: Violumas modules with their own heat sink and
  driver kits on the bench, to learn what the wavelengths do before the reactor carries them.

One controller serves both configurations; what differs is the LED board, the LED current, the
vial and the housing liner.

## 2. Controller as found: causes and limits

From the netlist (`electrical/automation/netlists/photoreactor_quad.net`) and the BOM.
"Confirmed" means it follows from the circuit; "plausible" means it fits but was not shown.

| Item | Finding | Status |
|---|---|---|
| Fans run with no controller | `FAN_V` goes straight to pin 7 of every port, with no switch. The PWM stage is an open-drain 2N7002 that pulls PWM low only while the Pico drives its gate; unpowered, PWM floats high and a 4-wire fan runs at full speed. | Confirmed |
| Damage when a ribbon is plugged in live | The port has two 12 V pins (LED+), one ground pin and four signal pins that reach the Pico, all the same length. If 12 V mates before ground, the current returns through the signal pins. | Plausible |
| 5 V buck failures | TPS563200, rated 3 A and 17 V input. Fan load 4 x 0.4 A + 4 x 0.06 A = 1.84 A running, more at start-up, and the Pico runs from the same rail. The input clamp (SMAJ16A) limits near 26 V, above the buck's rating. | Plausible; cause not established |
| Input fuse F1 | 2 A hold. The present full load is about 1.4 A at 12 V. | Limit for UV |
| Reverse-polarity FET | SOT-23 P-FET carrying the whole input current. | To check above 3 A |
| LED drivers | AL8860 (up to 1.5 A, 40 V) set to 233 mA by 0.43 ohm. Inductor and diode are rated near 1 A. | Fine today; to resize for 700 mA |
| 12 V adapter | 36 W. | Limit for UV |

## 3. What UV LEDs ask of the electronics

The quoted modules run at 700 mA (395, 365, 295 nm) or 350 mA (340 nm). The quoted driver
kits are mains-powered and not dimmable, so they suit the standalone test only; in the reactor
our own driver sets the current and dims by PWM.

| | Green today | 365 / 395 nm | 340 nm | 295 nm |
|---|---|---|---|---|
| Current | 233 mA | 700 mA | 350 mA | 700 mA |
| Power per LED, upper bound from the kit rating | 0.7 W | 3 W | 3 W | 6 W |
| Rise on today's heat sink (25.4 C/W, still air) | 18 C | 76 C | 76 C | 152 C |
| Eight LEDs on one controller | 6 W | 24 W | 24 W | 48 W |

The LED voltages are upper bounds, to be confirmed on the datasheets. With fans (about 10 W)
the 365 nm case is at the 36 W adapter's limit and over the 2 A fuse; 295 nm is far over both.
Two LEDs in series per board fit a 12 V supply at 365 nm, not at 295 nm.
Today's passive heat sink is not enough for any of the UV LEDs: a larger sink, a fan on it, or
both.

## 4. Sensing (all three are new)

- **LED board temperature:** a sensor beside the LED on each board.
- **Reaction temperature:** without touching the liquid, since a gripper may lift the vial: an
  infrared sensor aimed at the vial wall, or a sensor in the insert wall.
- **Light:** a small spectral sensor per reactor gives a relative reading that shows an LED
  that has dimmed or failed. It is not a dose measurement unless calibrated. UV needs a UV
  sensor (e.g. AS7331, UV-A/B/C channels); a visible-light sensor (e.g. AS7341) does not see it.

These are I2C parts with fixed addresses. The Pico has few analogue inputs and the 10-pin
ribbon has no spare pin, so the controller and the ribbon change: this is the largest
electronics change after the power stage.

## 5. Cooling

- kc: the 20 mm side fan was never shown to do anything. The requirement is a measured one:
  hold the vial below a set temperature at full LED power (REQ-012), not "a bigger fan".
- The LED heat sinks need forced air at UV power (section 3).

## 6. UV safety and materials (agent's reading; to confirm with the university's EHS office)

- **Hazard:** 365 and 395 nm are UV-A (eye lens and retina; 365 nm is nearly invisible, so
  there is no blink reflex). 340 nm is UV-A; 295 nm is UV-B, which burns skin and cornea at
  doses reached within seconds near an open LED. Exposure limits are published by ICNIRP and
  ACGIH; the numbers are to be taken from EHS, not from this note.
- **Controls to require:** no UV out of the housing with the vial and cover in place; LEDs
  cannot turn on with the cover off, by a hardware interlock and not only firmware; LEDs off
  by default (REQ-006); a visible "UV on" indicator; a warning label; UV-blocking eyewear for
  service.
- **Conflicts with the current design:** the top is open around the vial, and the two light
  pipes are windows. A cover that a gripper must remove is a design question.
- **Viewing window (REQ-015, kc 2026-12-07):** kc wants to see that stirring works. The fan
  tach already shows the fan turns; nothing shows the stir bar follows it, so the window is
  aimed at the stir bar. It is a hole in the containment: in configuration U it is a filter
  that blocks the LED wavelength, chosen from its transmission curve and checked with the UV
  meter (clear acrylic or polycarbonate is not enough at 395 nm). A window only helps while
  someone is looking; a sensor that detects the stir bar turning is a future improvement.
- **Ozone** forms below about 240 nm; none of the quoted LEDs is that short.
- **Vial:** borosilicate passes 365 and 395 nm and little at 295 nm. Quartz is needed for 295
  and 340 nm only.
- **Housing:** ASA or ABS is acceptable at 365 and 395 nm and degrades at 295 nm. A liner of
  aluminium foil or tape reflects all four wavelengths and shields the print (kc's notes
  suggested foil); PTFE sheet also works. The light pipes, wire insulation, connector housings
  and the fan under the vial are also in the light.

## 7. Open decisions (recommendation first)

1. **What rev A carries.** Recommended: the fixed controller sized for UV (700 mA channels,
   larger supply and fuse, sensors, interlock input), configuration V, and configuration U at
   365 or 395 nm with a borosilicate vial. 340 and 295 nm stay in the standalone test and
   follow as a change after rev A. Reason: 295 nm alone brings quartz, a liner, six times the
   heat and an EHS review, which is the "way too complicated" case.
2. **UV-A LED source for configuration U:** our own board with a 365 nm LED from the PCB
   house's catalogue (recommended: one supplier, assembled, dimmable by our driver), or the
   Violumas COB on an adapter.
3. **The Violumas order:** the LEDs are a small part of the quote and the driver kits most of
   it. For a standalone test one or two kits per driver type are enough; the reactor does not
   use them.
4. **One or two LEDs per board:** one for rev A (kc), with the driver and supply sized so two
   in series are possible at 365 nm.
5. **Supply voltage:** stay at 12 V with a larger adapter (recommended for rev A), or move to
   24 V for headroom, which needs a different 5 V converter.
6. **Still open from 2026-12-01:** several vial sizes through the insert; pickup by a gripper.
7. **Viewing window:** a fixed tinted filter window, the same part in both configurations
   (recommended: nothing to forget to close, and it also cuts the visible glare kc wanted
   contained on 2026-12-01), or a clear window behind an opaque flap. With the LEDs off the
   closed housing is dark, so the window is placed where room light reaches the stir bar.
