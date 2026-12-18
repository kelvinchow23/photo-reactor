# Audit 14: photoreactor LED modules (green/blue and deep UV) at 77d4ecd (independent, read-only)

Auditor: fresh agent session, no part in the design. Date 2026-12-11. Files taken with
`git archive 77d4ecd electrical` into a scratch folder; nothing in the repo was changed except
this report. Boards: `electrical/designs/led_module/` (green/blue, variants in `variants.csv`)
and `electrical/designs/led_module_uv/` (deep UV, 285 nm).

## Verdict

- **Green/blue module:** **will not light as ordered.** R2 (33k, the dimming-input resistor) has
  no LCSC number, so JLCPCB leaves it off and the driver's VSET pin sits below its 0.2 V off
  threshold (finding 1). Fix that one field and nothing else found stops it working. Open
  finding F-015 (the LED allows 220 C for 6 s, once) still has to be settled with JLCPCB before
  the order.
- **Deep-UV module:** **will not light as ordered,** for the same reason (R2). With R2 fitted the
  circuit is correct. The heat margin to the LED's 85 C junction limit is thin (findings 3 and 4).

## Check results

| Check | Green/blue | Deep UV |
|---|---|---|
| ERC (`--severity-all`) | 0 errors, 2 warnings: `LED1_TH`, `LED2_TH` labels on one pin each (the isolated thermal pads, intended) | 0 errors, 1 warning: `LED1_TH` (intended) |
| ERC checks set to ignore in the project | 4: global label used once, four-way junction, SPICE model, footprint filter. No written reason | same 4 |
| DRC (`--schematic-parity --refill-zones --severity-all`, board's JLCPCB aluminium rules) | 0 violations, 0 unconnected, 0 parity, 0 footprint errors | same |
| Route audit (`--critical /VIN,/SW,/LED_P,/NTC`) | 2 flags: C1 7.5 mm and C2 12.6 mm from U1 VIN (finding 2). /SW 5.7 mm direct; /VIN 1.45x shortest; /LED_P 1.42x; no off-angle tracks, no vias | same 2 flags; /LED_P 1.49x, /NTC 1.11x |
| Smallest copper gap between different nets (measured) | 0.40 mm (U1 pin to pin; L1 pad to the 12 V track) | 0.40 mm; R4 pad to the 12 V track it bridges 0.40 mm |
| Copper to board edge | 0.55 mm (LED+ track along the bottom edge); pour 0.5 mm | same |
| Back side | no copper, no parts (B.Cu rule area over the whole board) | same |
| Net classes | Default only (0.2 mm); power tracks drawn 0.5 mm by hand, not enforced by DRC (F-057, open) | same |

Circuit against the AL8861 datasheet (Diodes DS39435 rev 5-2, read for this audit):

- **Pinout (p.2):** TSOT25 1 LX, 2 GND, 3 VSET, 4 ISENSE, 5 VIN. Board: 1 /SW, 2 GND, 3 /CTRL_F,
  4 /LED_P, 5 /VIN. Correct, both boards. Verified.
- **LED current (p.2, p.4: 0.1/RS, VSENSE 96 to 104 mV):** green/blue R1 0.43 ohm: 233 mA
  (223 to 242 mA). Green rated 350 mA, blue 700 mA. UV R1 0.39 ohm: 256 mA (246 to 267 mA),
  UV rated 500 mA. Verified.
- **Sense connection:** U1 pin 5 and pin 4 each meet R1 at its own pad, and the supply and LED
  currents enter and leave R1 by separate tracks: a Kelvin connection. Old finding F-018 is
  resolved by this layout. Verified.
- **VSET / dimming (p.2, p.4, p.10):** 33k / 100k / 1 uF. 3.3 V in gives 2.48 V plus about
  35 mV from the pin's 1.4 uA pull-up current through 24.8k: full current. With the input open,
  the pull-up current into 100k gives 0.14 V, under the 0.2 V off threshold: LEDs off. Ripple at
  1.5 kHz PWM well under 1 %. Correct, if R2 is fitted (finding 1).
- **Inductor (p.12):** 330 uH, FNR8040S331MT. The datasheet recommends 33 to 100 uH; 330 uH is
  outside that range, but its own equations give on-time 4.0 us and off-time 2.7 us at 233 mA
  (about 150 kHz, duty 0.6, inside 25 to 75 %), and 5.5 us on-time for the UV LED's worst 7.5 V.
  Peak current about 0.27 A against a 0.7 A rating. No problem found; the choice is recorded in
  design notes section 18.
- **Input capacitor (p.2, p.11):** 10 uF 50 V 1206 X5R (datasheet asks 10 uF X7R or X5R,
  "close to device"). Value acceptable; about 5 uF left at 12 V bias (typical for 1206). Placement:
  finding 2.
- **Schottky:** B5819W, 40 V 1 A, cathode on VIN, anode on LX. Correct. Verified.
- **Driver heat:** U1 about 10 mW, D3 about 45 mW, R1 about 25 mW, L1 about 65 mW. No part near
  0.25 W.
- **J1 pinout against the hub (hub at 77d4ecd, J2/J3):** module J1 1 +12V, 2 GND, 3 DIM, 4 NTC;
  hub 1 NTC, 2 DIM, 3 GND, 4 +12V. Every pin meets its counterpart with a pin-1-to-pin-4
  (reversed) cable, and only with that cable (F-034, still open). Verified.
- **0 ohm link R4 (UV):** 1206 jumper (1206W4F0000T5E) carries LED+ over the 12 V track, which
  runs between its pads 0.40 mm and 0.90 mm from them, under the resistor body and the mask.
  Acceptable at 12 V and 0.26 A. Verified.
- **Isolation from the aluminium:** no copper on the back; holes are non-plated with 8 x 8 mm
  copper keep-outs; the LED thermal pads are on their own nets, joined to nothing. Nothing on
  the board needs insulating from the metal back at 12 V. Verified from the file; dielectric
  rating to confirm on the JLCPCB order page.
- **LED heat, green/blue:** 0.77 W per LED into 53 and 68 mm2 islands: about 1 to 2 C across the
  dielectric (estimate, 1 W/m.K, 0.1 mm). Not a concern.
- **Silkscreen:** LED polarity `A+`/`K-` at both green LEDs; D3 cathode bar; U1 pin-1 mark; UV
  LED cathode dot beside its cathode pad; "UV-C 285nm EYE HAZARD" on the UV board. Labels are
  missing: finding 5.

Open findings that still apply: **F-015** (green/blue LED reflow limit, settle with JLCPCB before
ordering), **F-034** (the cable must be reversed), **F-057** (net classes, part number, R2
supplier number, now finding 1). Made obsolete by the metal-core layout, and could be closed:
F-017 and F-054 (thermal vias), F-018 (Kelvin sense, now done), F-056 (insulating pad: the metal
back is insulated by the dielectric).

## Findings (most severe first)

### 1. R2 has no LCSC number: JLCPCB will not fit it, and the LEDs never turn on. High. Verified.

- **Where:** both boards, R2 (33k 0603, `0603WAF3302T5E`), between DIM and VSET.
- **Evidence:** the schematic BOM export of both boards has an empty `LCSC` field for R2 and no
  other part. Without R2, VSET is held by R3 (100k) and the pin's 1.4 uA pull-up current at
  0.14 V, below the 0.2 V off threshold (datasheet p.2 and p.4). Already listed in F-057 as
  "R2 supplier number", still not done at 77d4ecd.
- **Why it matters:** an assembled board from JLCPCB stays dark at any dimming setting. The
  organization rule is that JLCPCB places every SMT part.
- **Fix:** add the LCSC number for 0603WAF3302T5E (a JLCPCB basic part) to R2 on both
  schematics. In the placement preview, check that R2 appears.

### 2. Input capacitors far from the driver: the switching loop is about 100 mm2. Medium. Verified (geometry).

- **Where:** both boards, U1, D3, C1, C2.
- **Evidence:** the fast-switching loop runs U1 LX, U1 GND, the ground pour, the 8.6 mm ground
  track under L1, C1, the 12 V track along the bottom edge, then D3 back to LX. It spans about
  x 15 to 25 by y 41 to 53, about 100 mm2. C1 is 7.5 mm and C2 12.6 mm from U1 VIN (route
  audit). The datasheet asks for the input capacitor "as close as possible to the IC" (p.11) and
  "close to device" (p.2). Design notes section 21 records this as a single-layer trade-off.
- **Why it matters:** this is a loop of about 40 to 60 nH, switching about 0.26 A in tens of
  nanoseconds: roughly 0.5 to 1.5 V spikes on LX and 12 V, and radiated noise near the hub's
  light and temperature sensors. Probably not damaging (the chip is rated 40 V), but it is the
  one part of the layout a careful engineer would redo. This is a suspicion, not a measurement.
- **Fix (feasible on one layer; DRC to confirm):** run a 0.4 mm ground stub from U1 pin 2 down
  between pins 4 and 5 (the measured gap is 1.3 mm, giving 0.45 mm of clearance) and put a
  100 nF 0402 or 0603 below U1, from that stub to the pin 5 track. Then join D3's cathode pad
  straight to that track: there is about 1.4 mm of free copper at y 48.5. That makes the loop
  about 4 x 4 mm. Otherwise, accept it and look at LX with a scope at bring-up.

### 3. Deep UV: the LED's thermal pad is pasted only 42 %, a pattern left over from the via layout. Medium. Verified (geometry); thermal effect suspected.

- **Where:** UV board, D1 footprint `LED_BeyondUV_ZXS39E`, pad 3 (1.34 x 3.3 mm).
- **Evidence:** the paste is two 0.3 x 3.1 mm strips at the pad's sides (1.86 of 4.42 mm2).
  Design notes section 20 gives the reason: "so three vias run down its centre line". The
  metal-core board has no vias, so the reason is gone, and the centre of the pad, the LED's main
  heat path, gets no solder.
- **Why it matters:** the LED makes about 1.5 W and has an 85 C junction limit (notes,
  section 20). Voids under the slug add thermal resistance where there is the least margin.
- **Fix:** one central paste window of about 1.0 x 3.0 mm (about 70 %), or the maker's stencil
  recommendation if the datasheet gives one. Footprint change only.

### 4. Deep UV: the junction can pass 85 C before any board cut-off planned so far would act. Medium. Suspected (estimate).

- **Where:** UV module, with REQ-009's cut-off (first estimate 75 C at the thermistor; DR-001
  recommends 75 C).
- **Evidence (my estimate, not measured):** 256 mA x about 6.2 V = 1.6 W. Sink HSB08-212106 at
  25 C/W in still air: about 40 C rise. Dielectric under a small pad, with spreading through
  1 oz copper: about 3 to 5 C/W, about 5 to 8 C. Package, about 10 C/W assumed (notes section
  20): about 16 C. In a 25 C room: about 85 to 90 C junction in still air, about 60 C with air
  moving over the sink (8 C/W). The thermistor sits on ground copper 4.6 mm from the LED and
  reads near the board temperature, so it reads about 20 C below the junction.
- **Why it matters:** a 75 C cut-off at the thermistor protects a 120 C green LED, not an 85 C
  UV-C LED. Overheating shortens UV-C LED life quickly.
- **Fix:** give the UV module its own limit in REQ-009 (about 55 C at the thermistor until the
  REQ-012 cooling test sets it), keep the reduced DIM on the bench as section 20 says, and put
  thermal paste or a thin thermal pad between the metal back and the sink. Section 21 says the
  back sits on the sink "directly"; the housing BOM still lists the GP1500R pad.

### 5. Test points, connector pins and most references are not labelled; no part number. Low. Verified.

- **Where:** both boards, front silkscreen.
- **Evidence:** the only visible references are D1, J1 and R1. TP1 to TP6 have circles but no
  names (+12V, GND, DIM, NTC, LED+, LED-). J1 has no pin names. The labels added after F-057 on
  the earlier layout did not survive the single-sided re-layout. `draft` and the date print;
  there is no part number or revision (F-057).
- **Why it matters:** bring-up probes these points (skill: test points and connectors labelled,
  tier 4). An unlabelled 12 V pad beside a DIM pad is easy to short with a probe.
- **Fix:** print a 1.0 mm name beside each test pad and `12V GND DIM NTC` at J1. There is room
  on the flat copper outside the channel. Add the part number and revision once allocated.

### 6. Deep UV: LED pinout and polarity rest on a datasheet not kept in the repo; the MPN field is incomplete. Low. Suspected.

- **Where:** UV board, D1; `electrical/docs/references/`.
- **Evidence:** the ZXS39E datasheet is not in the references folder, and I could not find it
  online, so pad 1 = anode and the cathode-dot position could not be checked independently
  (the footprint agrees with itself and with section 20). The `MPN` field says `ZXS39E`; the
  value says `ZXS39E-285`.
- **Why it matters:** reversed, the driver sees an open LED and stops (datasheet p.12), but the
  LED takes up to 12 V in reverse, far beyond the few volts a UV-C LED usually tolerates.
- **Fix:** add the datasheet PDF to the references, check page 6 against the footprint, set the
  full MPN, and check D1's rotation in JLCPCB's placement preview.

### 7. Blue variant: the design carries only the green LED's part number. Low. Verified.

- **Where:** green/blue schematic, D1 and D2; `variants.csv`.
- **Evidence:** D1 and D2 carry `XL-HD6070UGC-A2-BD`, `C42458855` (green). Blue exists only
  in `variants.csv` and in the silkscreen variable `LED_VARIANT`. There is no KiCad design
  variant and no blue BOM file.
- **Why it matters:** a blue order made from the plugin's BOM gets green LEDs and a board printed
  "BLUE".
- **Fix:** use a KiCad 10 design variant for blue, or keep a checked blue BOM (C48586653) beside
  the release outputs, and name the swap in the A02 README.

### 8. Fabrication files: the board is drawn as two-layer; ignored ERC checks have no written reasons. Low. Verified.

- **Where:** both boards' `.kicad_pcb` and `.kicad_pro`.
- **Evidence:** 2 copper layers are enabled, with B.Cu, B.Mask and B.Paste in use; the mounting
  holes open B.Mask. JLCPCB aluminium is one layer with no back mask. ERC has 4 checks set to
  ignore with no reason recorded (skill, pre-fab audit 1). Power widths are not net classes
  (F-057).
- **Why it matters:** extra back-layer gerbers are the kind of thing JLCPCB stops to ask about,
  which stops the clock (add-on, "Getting boards fast").
- **Fix:** upload front layers, Edge.Cuts and the drill file only. Write one line per ignored
  ERC check, or turn the checks back on.

## Not checked

- 3D fit of the plug and cable in the notch (housing session, F-083).
- Saturation current of the inductor from the manufacturer's datasheet (F-053 note).
- Whether JLCPCB assembles this aluminium board with a profile within the green LED's limit
  (F-015).
