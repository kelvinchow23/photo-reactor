# PHR-A-0006 Photoreactor (and PHR-A-0007 photometer): operating and service guide

| | |
|---|---|
| Product | `PHR-A-0006` photoreactor and `PHR-A-0007` photometer, rev `A`, each run from a `PHR-A-0008` controller |
| Guide status | Draft (G2 outline), 2026-12-14 |
| Software it runs with | Not written yet. Runs on the controller's Raspberry Pi Zero 2 W; kept in `02_design/software/` once started |
| Written from | `00_planning/plan.yaml`, `01_requirements/requirements.yaml`, `01_requirements/risks.csv`, `02_design/design_notes.md`, `02_design/reviews/findings.csv` |

## 1. What it is for
The photoreactor lights a reaction in a vial from two sides at one wavelength (green 520 to
530 nm or blue 455 to 470 nm), stirs it and reports the vial temperature and the light. The
photometer is the same unit with one LED module, and reports the light passing through the
vial. Both are set and read over the network, and a lab gripper loads the vial. One controller
runs up to four units. For scientists running photochemistry in a self-driving lab.

## 2. What it is not for
- UV work. The deep-UV module (PHR-A-0005, 295 nm, UV-B) is built and kept, but it is not
  powered in a unit in rev A (RISK-008, RISK-010, RISK-013).
- Reactions that must be held at a set temperature: the unit reports the vial temperature but
  does not control it (RISK-012).
- Unattended operation with an open vial: the capped vial closes the light path at the top.
- A certified safety or alarm function.

## 3. Warnings and conditions of use

| Condition or warning | Why | Label on the unit | Source |
|---|---|---|---|
| Run only with the vial capped and seated; do not look into the top opening. | The capped vial closes the top; bright green or blue light escapes otherwise | not decided | RISK-022, REQ-005 |
| Do not power the deep-UV module in a unit, or on the bench at 12 V, without an EHS review. | UV-B harms eyes and skin | yes, on the module | RISK-008 |
| Use only the 12 V fans named on the BOM. | A 5 V fan on a 12 V port burns out | no | RISK-003 |
| Fan leads go in the hub terminals in the labelled order (stir: P T + G; cooling: - +, left to right from the back). | Wrong poles: the fan does not run or is damaged | labelled on the board | RISK-004, F-135 |
| Run the stirrer only with the base closed. | Magnets on the stir fan hub could come off | no | RISK-007 |
| Watch the reported vial temperature; the unit does not cool the reaction itself. | The LEDs warm the vial | no | RISK-012, REQ-014 |
| Before plugging USB into the Pi, pull the jumper cap on the controller's JP1. | USB and the controller's 5 V would be tied together | yes, on the controller board silkscreen | F-129 |
| The housing is ASA. Do not replace printed parts with PLA. | LED modules may reach about 70 °C; PLA softens near 55 °C | no | RISK-015 |

## 4. Setting up and starting
- Fix the unit to the deck with two M6 screws; fix the controller beside it.
- Connect the unit to a controller port with the 12-way cable, and the 12 V adapter to the
  controller. Connect the controller to the network.
- Power: 12 V, 3 A at most into the controller (the board's input limit, F-073). Use the
  adapter on the BOM.
- Everything is off at power-up until the software commands it (REQ-004).
- Not decided: software setup, network name and how a user reaches the unit.

## 5. Normal operation
- Not decided (software not written). Expected: set wavelength module, intensity 0 to 100 %
  and stir speed; read vial temperature, LED module temperature, light reading and fan status.
- After a power cut the unit restarts with everything off (REQ-006).

## 6. If something is wrong

| What you see | Likely cause | What to do |
|---|---|---|
| An LED module switches off during a run | Over-temperature switch-off (REQ-007) | Check the cooling fan runs and the shroud vents are clear |
| Stir stopped reported | Stir fan stalled | Check the fan and its leads; a bar that has slipped off the magnets is not reported in rev A |
| A port stays off | Port shut off after a short or overload | Remove the cause, switch the port on again from the software |
| Port LED on the controller off, others on | Cable unplugged at either end | Reseat the 12-way cable |

## 7. Service

| Task | When | Steps | Check afterwards |
|---|---|---|---|
| Change wavelength | To run another colour | Swap both LED modules for the other colour; nothing else changes (REQ-008) | TP-001 step 13 |
| Change vial size | To run another vial | Swap the vial insert | TP-001 step 1 |
| Replace the cooling fan | Fan fails | Remove the shroud screws; fan is screwed to the shroud; leads in hub terminal J5 | Fan runs on command |
| Replace the stir fan | Fan fails | Not decided: access through the base | TP-001 step 14 |
| Replace a cable | Damaged | Unplug both ends; Pico-Lock latches | Port works |
| Replace the SD card | Card fails | Open the controller lid | Controller boots |

A change to a unit after release is entered in `builds/unit_history.csv` (SOP-006).

## 8. Software
Not written yet. It runs on the controller's Pi and drives the ports, the LEDs and the fans,
and reads the hub sensors. Its version is recorded with each unit's test.

## 9. Disposal
Electronics recycling; erase the controller's SD card. Printed parts: general waste.
