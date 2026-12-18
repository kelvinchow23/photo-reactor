# Photoreactor housing, rev A draft (2026-12-08)

Draft for the G0 to G2 review. Made by an AI agent (Claude) in Autodesk Fusion; no human check
yet. Part numbers were allocated on 2026-12-12 (DEV-002, approved 2026-12-12) and the designs are
named by them; sections dated before that use the earlier descriptive names. Nothing here is released.

## What it is

One set of printed parts builds both housings. All four faces of the body take either board
(both 42 x 55 mm, 4x M3 on 30 x 40 mm centred on the optical centre, which is 31 from the board's top edge).

- **Photoreactor:** LED modules on +X and -X, hub on -Y.
- **Transmission unit:** one LED module on +Y, directly opposite the hub on -Y.

## Fusion designs

Hub `AC`, project `Tech`, folder `General/minimal-qms/Photoreactor`. Versions at export
(2026-12-12, after the designs were renamed by part number):

| Design | Version | Files here |
|---|---|---|
| PHR-0005 Base | v5 | `PHR-0005_base_rev_A` STL, STEP, f3d |
| PHR-0006 Body | v4 | `PHR-0006_body_rev_A` STL, STEP, f3d |
| PHR-0007 Vial insert 8 mL | v4 | `PHR-0007_vial_insert_8_mL_rev_A` STL, STEP, f3d |
| PHR-0008 Magnet carrier | v4 | `PHR-0008_magnet_carrier_rev_A` STL, STEP, f3d |
| PHR-0009 Shroud | v6 | `PHR-0009_shroud_rev_A` STL, STEP, f3d |
| PHR-0010 Controller tray | v6 | `PHR-0010_controller_tray_rev_A` STL, STEP, f3d |
| PHR-0011 Controller lid | v4 | `PHR-0011_controller_lid_rev_A` STL, STEP, f3d |
| PHR-A-0001 Controller PCBA (board model) | v2 | in the assembly STEP |
| PHR-A-0002 Hub PCBA (board model) | v4 | in the assembly STEPs |
| PHR-A-0003 LED module PCBA green (board model; stands in for blue and deep-UV) | v3 | in the assembly STEPs |
| PHR-A-0006 Photoreactor | v12 | `PHR-A-0006_photoreactor_rev_A.step` |
| PHR-A-0007 Transmission unit (the photometer) | v10 | `PHR-A-0007_transmission_unit_rev_A.step` |
| PHR-A-0008 Controller | v5 | `PHR-A-0008_controller_rev_A.step` |

The table gives the versions of the latest exports (2026-12-18 for the shroud, tray, lid and the
three assembly STEPs). Earlier dated sections below describe earlier versions.

Each PHR design is a copy ("save as") of the earlier un-numbered design with the same geometry;
its v1 is the copy and the later versions only set the Part Number property. The earlier designs
(`Photoreactor base` v5, `body` v9, `vial insert 8 mL` v3, `magnet carrier` v2, `shroud` v9,
`controller tray` v4, `controller lid` v3, the three `(KiCad draft)` board models, the three
assemblies v30, v23 and v6, and the unused `window plug` v2) are in the subfolder `Obsolete` of
the product folder, with their version history. `Obsolete` also holds a first copy of
`PHR-A-0001 Controller PCBA` whose saves would not upload; it is not used. The old window plug
STL and STEP are still in this folder for the record.

`bom_from_cad.csv` is what the playbook's `fusion_bom.py` reads from the three assemblies. Read on
2026-12-12 from PHR-A-0006 v5, PHR-A-0007 v4 and PHR-A-0008 v2; every line's part number comes
from the Part Number property. Nothing is hidden in any of them.

Board models: `../../board_steps/` (kicad-cli, hub at commit 370fcfe, LED module at b0c0f17,
controller at fb577f4 and reduced to parts of 3 mm and larger for Fusion).

## Key dimensions (mm, from the underside of the base)

| | |
|---|---|
| Envelope | 116 (over the M6 tabs) x 87 x 76; shroud 70 x 87 |
| M6 mounting holes | 2x, at (+50, -25) and (-50, +25), on a 25 mm grid, countersunk for M6 flat head (as found: 75 apart on X). The tabs are offset in Y so reactors dock side by side at 100 mm pitch with neighbouring tabs interleaved (base v5, 2026-12-14). The controller docks at 150 mm from the nearest reactor with its tray unchanged (its lid pillars stop a closer fit). |
| Vial seat (inside bottom of the insert) | z = 25 |
| Optical centre (board centre) | z = 41, 16 above the vial seat (as found: 14.5) |
| Board front plane to vial axis | 22 on +X and -X, 27 on +Y and -Y |
| Board mounting | 4x M3 heat-set insert (hole 5.23 x 7 deep) on 30 x 40, in four plain corner columns that reach the board planes (body outline 44 x 54, 58 high), no cuts in the columns |
| Room in front of a board | 5.5 in the centre channel (22 wide); nothing with height outside it |
| Room behind a board | 7.4 on +X and -X where the vent channels thicken the wall (9.9 elsewhere; heat sink 6 + pad), 10.5 on +Y and -Y, to the shroud wall |
| Viewing port | none (removed 2026-12-11) |
| Magnets to vial seat | 2 (as found) |
| Vial top | z = 85 (17 x 60 vial assumed), 9 above the shroud |

## Print

ASA, no supports. Shroud black, because its inside faces are part of the light trap (2026-12-18); every other printed part red (decided 2026-12-12; the body, vial insert and magnet carrier were black until then because they face the light path).

| Part | Orientation |
|---|---|
| Base | flat side down |
| Body | upright, bottom on the bed |
| Vial insert | upright, floor on the bed |
| Shroud | top face down |
| Magnet carrier | flat, hub recess up |
| Window plug | dropped 2026-12-12 (no window); files removed |

## Controller enclosure

Tray and lid around the controller board (120 x 84, 4x M3 on 111 x 75; finding F-062). Choices made by the agent:

| Item | Value |
|---|---|
| Envelope | 191 (over the M6 tabs) x 91 x 33; tray and lid 145 x 91, tray 30 high, lid 3 thick |
| Board | on four corner seats, underside 8 above the tray underside, 1 clearance all round; M3 inserts in two opposite seats (2026-12-18) |
| Lid | 4x M3 flat head into inserts in four pillars in the tray corners (131 x 76) |
| Reactor ports | the +Y wall is open above the board for 104 along the four Pico-Lock headers; a skirt on the lid closes it down to 6.4 above the board |
| Barrel jack | window 14 x 13.4 in the -Y wall, bridged top |
| Raspberry Pi | on 12 mm standoffs (HWS-0006) through the board's NPTH holes into M2.5 inserts in two opposite posts of the four built into the tray floor (58 x 23) |
| Qwiic socket | window 9 x 7.4 in the +X wall, bridged top; the wall is about 9 from the board edge, so the plug reaches about 10 in (not tried) |
| Room above the board | 20.4 |
| Lid openings | six vent slots over the Pi, a hole over each port light, a slot over the power lights |
| Mounting | 2x M6 at 175 on tabs with R8 ends and R4 roots, countersunk |
| USB panel jack | Adafruit 3258 in the -X wall, centre 22 above the tray underside: opening 11.6 x 10.5 for its 11.1 x 10 body (size from the plate-resort model, unconfirmed), two 3.4 holes 17.3 apart for its M3 ears (Adafruit drawing). The jack is not modelled in the assembly (tray v4, 2026-12-14). |
| Test pads, solder jumpers, microSD, Pi USB and HDMI | reached with the lid off |

Print: tray floor down; lid top face down. ASA, red, no supports.

## Checks done

- Every sketch fully constrained, the shroud's `Cooling fan insert holes` included (fixed in v3).
- No timeline errors. Nothing hidden at export. Joints and joint origins are hidden.
- Outside the centre channel (22 wide), the body is flush with the board fronts:
  no part with height may sit there. Checked against the three board files on 2026-12-08; the hub's
  back-side connectors face away from the body.
- Interference check in the three assemblies: none between parts. What is reported is inside the
  hub board's and the Raspberry Pi's own models.
- Base or tray grounded; every other part held by a rigid joint; each board and the Pi rigid-grouped.

## Not in the CAD yet

- **Heat-set inserts and screws are in the CAD since 2026-12-12** (see the last section).
- **No OTS part number and no model in the shared library:** heat sink Same Sky HSB08-212106,
  thermal pad, magnets, 12 V supply and the Pi's 2 x 20 socket. The magnets, pad, supply and
  socket are not chosen yet (maker's part number), so no number can be allocated. As-found
  models of the heat sink and a 6 x 2 magnet are in Fusion project `SDL4`.
- In the controller assembly from the library: ECM-0004 Raspberry Pi Zero 2 W, ECX-0001 microSD (ghost).

## Unconfirmed

- Vial outside diameter (17 assumed) and height.
- Magnet pockets: 6.6 dia x 3.3 deep at 7.8 centres, for 1/4 x 1/8 in discs (HWX-0010, McMaster 5862K103; kc 2026-12-14). Carrier v4. Fit not yet tried on a print.
- Heights of parts with no KiCad 3D model: LEDs, Pico-Lock connectors and plugs, MLX90614 can,
  push-in terminals. The channel and cable band depths are sized on estimates.
- Fan lead lengths: the cooling fan is on the shroud and its lead goes to the hub; the stir fan
  lead runs from the base groove up behind the hub.
- Fans: both models are drawn from the makers' drawings (frame and holes); bore, hub, blades and lead
  exit are not on the drawings. The cooling fan's air direction (blowing in) is assumed.
- Ferrule insertion room under J4/J5: 12.5 mm (0.14 mm2 insulated ferrule, DigiKey listing) assumed
  straight below the terminal; the terminal's datasheet does not say it takes ferrules (F-086).
- Insert iron access and the thinnest insert wall need a test piece: about 1.4 between each board insert
  hole and the centre channel. Narrowing the channel from 22 to 20 would make it 2.4, if nothing on a
  board front is wider than 20 (not checked).
- The STEP boards are 1.51 thick; the board is specified 1.6.
- Controller: no 3D model for the Pico-Lock headers, barrel jack, fuse, Pi socket or Pi in the board
  STEP. The Pi sits 11 above the board in the assembly: assumed, the socket is not chosen. Jack and
  plug heights, and whether the port and power lights show through the lid holes, are not checked.

## State on 2026-12-09 (evening)

Hub and LED module now share one footprint (42 x 55, holes 30 x 40), LED module at b0c0f17 with its
connector and driver on the back.

- Body v7: 30 x 40 pattern, 58 high, four plain columns with no cable notch. The two base lugs moved
  outward (y 21.5 to 29.5) so a 42 wide board clears them by 0.5 on every face. Base v3: body screw
  inserts moved with them to (26, 25.5) and (-26, -25.5); fan block 60 deep (was 57).
- Both reactor assemblies v12: no interference between parts. The LED module on the -X face is now
  upright (it was mounted upside down while the board was symmetric).
- The vial temperature sensor can on the hub is added by hand as a cylinder, sizes unconfirmed.
- Not in the board models (no KiCad solid): LEDs, Pico-Lock headers, fan terminals, light sensor.
  Plugs and cables are not checked in CAD.
- Shroud v3 is unchanged and fits these boards as they are (9.4 behind an LED module, tallest part there
  4). A heat sink with a fan is out of scope, so it stays as it is.
- An interim body v5/v6 (30 x 48 pattern, 64 high) was made on a misreading of candidate (B) and is
  replaced by v7; nothing was printed from it.

Open on the housing side (2026-12-09), none of it modelled:

- Heat sink on the LED module: the shroud leaves 9.4 behind the board (30 x 30 zone), so a sink up to about
  8 high fits; no sink is chosen or modelled. A fan on the sink and UV are out of scope (kc, 2026-12-09), so
  the shroud is not widened.
- J1's cable on the LED module passes over the screw head at (6, 11); no plug or cable solids to check it.
- Hub plugs end about 0.55 outside the board edge (F-042): 12 from that edge to the shroud wall, 1 to the
  base lug below, on paper.
- Hub fan terminals overhang the top edge by 0.2 (F-045): the board's top edge is 1 under the shroud
  ceiling, so 0.8 remains, on paper.

## State on 2026-12-10

The viewing port moved off the hub side so the hub needs no bottom notch (kc, 2026-12-10: one window
is enough as long as there is room for a big fan).

- Shroud v4: viewing port moved from the -Y wall (hub side) to the +Y wall, same size and height. The
  +Y exhaust slots now run 25 to 53 above the rim (were 20.5 to 50.5) to clear it. In the transmission
  unit the LED module sits behind this port, so the window plug there is the blank (black) one.
- Base v4: stir fan lead groove lengthened to y -31 so it opens into the lower floor behind the hub;
  the leads come up behind the hub instead of through its notch.
- Both reactor assemblies v13 (window plug in the +Y port): no interference between parts. The hub
  model in them is still 370fcfe, with its notch.
- Cooling fan on the -Y wall: with no port there, the wall takes a fan up to 50 x 50 without touching
  the controller cable notch (60 x 60 would cover its top 1.5). The grille and M2 insert holes are
  still for the 20 x 20 fan; they change when the fan is chosen.

## Wiring sketch (2026-12-10, evening)

Each assembly has a component `Wiring sketch (not a part)`, with no bodies, so it is not on the
BOM. It holds one sketch per cable: the centreline, and the plug envelope as construction lines.
Its sketches are hidden on save, like all sketches. To see the wiring, turn on that component's
Sketches folder. Pictures: `wiring_controller.png` (lid off), `wiring_reactor_hub_side.png` and
`wiring_transmission_unit.png` (shroud hidden). Every route was checked for interference with
temporary cable and plug bodies (then deleted). Plug envelopes and bundle sizes are assumed, not
measured (listed in the component's description). Cable part numbers and lengths are not set.

| Assembly | Cable | Route | Fit |
|---|---|---|---|
| Controller | 4x Pico-Lock 12-way, ports 1-4 | out of the +Y opening, straight back | clear |
| Controller | 12 V plug into J1 | from -Y through the jack window | clear |
| Controller | Qwiic into J21 | from +X through the Qwiic window | clear (no cable defined) |
| Reactor, transmission unit | Controller to hub J1 | in through the shroud notch (-Y wall, x 6 to 28), up the 10 mm cavity behind the hub, into J1 from +X | clear |
| Reactor | LED +X to hub J2, LED -X to hub J3 | up out of LED J1, through the board notch, behind the board, across the hub back, into J2/J3 from -X | clear: cable relief in body v8 (F-083) |
| Transmission unit | LED +Y to hub J2 | the same, round the +X/+Y corner | clear: cable relief in body v8 (F-083) |
| Both | Stir fan leads to hub J4 | out of the base groove, under J4, up into it from below | clear (2026-12-11, see below) |
| Both | Cooling fan lead to hub J5 | fan on the +Y wall: from the fan's lower -X corner down outside the wall, in through the fan lead notch at the rim, up to z 21, along the inside of the -X wall, down behind the hub, up into J5 from below; about 170 mm | clear (2026-12-12, probed as a 2.5 mm round); the fan's lead exit is unconfirmed |
| Both | Qwiic at hub J6 | plug room only | clear (no cable defined) |

**Cable relief (body v8, F-083).** The LED cable leaves the plug on LED J1 (2 mm in front of the
board, plug top at z 67.7) and bends out through the board notch at about z 69. On body v7 that bend
touched the chamfered roof of the board channel and the 2 mm lip above it. Body v8 has a slot 14 wide
(the notch width, centred on the face) and 3.5 deep from the board plane, cut from the channel roof
through the top lip, on all four faces (the body is the same on every face). The cable now has 1.5 mm
to the slot wall on the vial side and 3 mm to the shroud ceiling above it (z 73). Nothing else on the
body changed. The cable checks in both reactor assemblies find no contact between a cable and the body.

**Spare cable zone.** Both reactor assemblies have a sketch `Spare cable zone` in the wiring
component: a box x -28 to 28, y -38.5 to -32, z 33 to 65 (assembly frame, about 12 cm3; it was z 20 to 65 before the fan terminals moved down, 2026-12-11), where
cable slack is coiled. Ready-made Pico-Lock cables and fan leads come longer than the routes (87 to
121 mm), so the slack has to go somewhere. The box starts at y -32, not at the hub back (y -28.5):
the hub's back-side parts stand up to 1.7 mm off the board, and the Qwiic socket J6 3.1 mm (to
y -31.6). No part intrudes into the box (interference check). The cables that run through the
cavity pass through it, which is expected.

Checks on 2026-12-10, late: reactor and transmission unit assemblies v15, controller assembly v6
(it does not use the body, so it was not saved again). Every cable is clear except the stir and
cooling-fan leads at hub J4/J5 (F-082, waiting on a board change).

## State on 2026-12-11

Hub v5 (commit 19224fa) has the fan terminals J4 (stir, 4-pole) and J5 (cooling, 2-pole) on its
lower edge, wire entry facing down at z 19.1. The cooling fan is now a 40 mm fan.

- Shroud v5: the 20 mm fan grille and M2 holes are replaced by a 44 x 44 x 2 pad on the outside of
  the -Y wall, a grille to the fan's 38 bore and 4 M3 insert holes on 32 (hole 5.23, 6 deep). Eight
  more exhaust slots on the +Y wall, beside the LED heat sinks.
- Base v5: the floor behind the hub is recessed 4.5 mm (26 x 6, under J4 and J5; parameter
  `terminal_recess_depth`) so a ferruled lead can be pushed straight up into the terminal.
- Both reactor assemblies v16: rebuilt with the new hub, shroud and base, the stir fan ECF-0003 in
  the base pocket and the cooling fan ECF-0002 on the shroud pad (outside the wall, blowing in), each
  held by a rigid joint. Interference check: none between parts; what is reported is inside the hub
  board's SOT-89 model.
- Fan leads: cut to length, 0.14 mm2 ferrules, pushed up into J4/J5 from below. The wiring check
  (temporary cable, plug and ferrule bodies) finds no contact other than each lead entering its
  terminal. Route lengths to the terminal: stir about 19 mm from the base groove, cooling about
  57 mm from the fan corner.
- `housing_fan_wall_-Y.png` shows the fan on the -Y wall; `wiring_reactor_hub_side.png` now shows
  the fan leads, the ferrule envelopes and the spare cable zone (shroud and cooling fan hidden).

## State on 2026-12-11 (requirements review)

Changes from kc's G0/G1 requirements review (drafts, not approved). The "transmission unit" is now
the **photometer**: two configurations of one product, each with its own top assembly number (not
allocated yet). The Fusion designs keep their old names until then, because a design's root name
cannot be changed; the new top designs get the new names.

- **Window removed.** Shroud v6: the +Y viewing port and its sketch are deleted; the +Y wall is solid
  apart from the exhaust slots. The window plug and its joint are out of both assemblies (v17). The
  plug design is no longer used.
- **Connector check views.** Both assemblies v18 have six named views (browser: Named Views):
  Check 1 hub back with all connectors, Check 2 hub J2/J3/J6, Check 3 hub J1 and the controller
  cable notch, Check 4 fan terminals J4/J5 and the ferrule room, Check 5 and 6 the LED module
  connectors and their cables over the top. To use them: hide the shroud, the body and the cooling
  fan with their eye icons, and turn on the sketches of "Wiring sketch (not a part)". Pictures of
  each view, made that way: `connector_checks/`.
- **Pico-Lock connectors now modelled (later the same day).** Molex STEP models, added to the OTS
  library as ECJ-0018 (4-way header), ECJ-0019 (12-way header), ECJ-0020 and ECJ-0021 (the 4- and
  12-way plug housings on the bought cables). The headers are in the board designs (hub board v8:
  J1, J2, J3; LED module board v10: J1), jointed at the KiCad footprint positions and orientations.
  The KiCad board STEPs lacked them because the footprints point at KiCad's own 3D library, which
  was not found at export. The plugs are in each assembly's Electronics group, jointed face to face
  into their headers (plug front on the header's cavity wall; the plug sits 0.04 mm high, from face
  centres). The photometer has plugs in hub J1, J2 and its one LED module; hub J3 is empty there.

### Light-tight in operation: options (kc to choose)

The light leaves the enclosure by these paths now:

| Opening | Path | Leaks? |
|---|---|---|
| Top: insert opening around the vial | the vial glass stands about 9 mm above the shroud; light runs up the glass and out of it and the cap | yes |
| Cooling fan grille, -Y | straight through the fan blades | yes |
| Exhaust slots, +Y | straight slots | yes |
| Controller cable notch, -Y | open notch around the cable | yes |
| Stir fan pocket and base groove | below the body bore, through the magnet carrier hole | probably; not checked |
| Shroud to base joint and screw holes | seams | probably small; not checked |

Options for the top (the gripper must load and unload with no manual step, in both configurations):

1. **Collar to the cap (recommended).** The vial insert grows a collar that covers the vial glass up
   to the cap, and the vial has an opaque (black) cap. The gripper takes the vial by its cap. Nothing
   moves; the lights are off during loading by software, using the vial-present reading. Needs: the
   cap height and the gripper's finger room confirmed.
2. **Cap the gripper places.** A separate black cover over the opening, which the gripper lifts off
   and puts back. Two extra moves per load, and somewhere to park the cover.
3. **Open top, lights interlocked off.** Leave the top open and switch the LEDs off whenever the vial
   is out or a cover sensor is open. Fails "no light escapes in operation" as worded, because light
   still leaves the vial glass while it runs.

For the side openings in every option: light-trap vents (chevron or offset baffle) behind the fan
grille and the exhaust slots, a foam or printed grommet in the cable notch, and black parts on every
inside face. A baffle costs airflow; it is sized with the fan's pressure curve.

### Vial sizes

8 mL (17 mm OD, 61 mm tall) and 20 mL (28 mm OD, 61 mm tall, typical scintillation vial; both sizes
unconfirmed against the vials kc uses). Only the **vial insert** changes: the body bore (34.8 mm since 2026-12-14) and the
shroud top opening (35.8 mm) fit both, and the optical centre stays where it is. If option 1 above is
chosen, the collar is part of the insert, so it changes with it. A 20 mL insert is not modelled.

### Gripper loading and deck mounting

Both configurations share the base, body, shroud and vial insert, so the top is the same for the
gripper. The base bolts to the deck through its lugs, so the unit does not move when the gripper
pulls the vial. Not checked: the gripper's finger size and approach, which set the room needed
around the cap.

### Top closed by the capped vial (kc, 2026-12-11), and the side light paths

kc accepted the capped vial as the light shield at the top for now; no cover or lid part.

- Vial insert (8 mL): bore 17.5 for a 17 mm vial (0.25 mm per side), top at z 79, 3 mm above the
  shroud. Insert 31.6 in the 33 shroud opening (0.7 mm per side) and the 32 body bore.
- Whether the cap closes the top depends on the vial and cap, which are not measured. If the cap
  sits above z 79, the glass between z 79 and the cap bottom shows light. If the cap reaches below
  z 79, it has to fit the 17.5 bore, and a typical 15-425 cap (about 18 to 19 OD) does not: the vial
  would not seat.
- **Decided (kc, 2026-12-12): no collar.** As on the previous version, the cap rests on the
  insert's top face, and the vial hangs in the bore with a small gap below it. The insert's bore
  depth sets that gap, so the vial insert is the part that is adjusted (per vial size) if the cap
  does not sit down on it. The vial's height to the cap and the 8 mL insert's bore depth have not
  been compared yet.

Straight-through openings left in the shroud (no baffles yet; kc to decide):

| Opening | Size | Open area | Line of sight into the cavity |
|---|---|---|---|
| Exhaust slots, +Y wall | 17 slots, 2.4 x 28, through 4.5 mm | about 1140 mm2 | yes, straight; the largest leak |
| Fan intake grille, -Y wall | 9 slots, 2.4 wide, 18 to 27 long | about 620 mm2 | partly blocked by the fan hub and blades |
| Controller cable notch, -Y wall | 24 x 8 | about 190 mm2, less the cable | yes, around the cable |
| Insert to shroud opening | 0.7 mm per side | about 70 mm2 | only by reflection down the insert to body gap; small |

### Connector check, 2026-12-11 (with the Molex models)

- **Orientation checked against the KiCad pads, not by eye.** The Molex 504050 model is hollow
  from y 2 to 6.5 at mid-height (it opens toward low y), its signal tails are at the rear wall
  (y 7.8 to 8.4) and its fitting nails beside the opening (y 2.2 to 3.7). Each header is placed
  so its tails sit on the footprint's signal pads and its nails on the mounting pads, within
  0.07 mm (hub board v8, LED module board v10).
- **Hub J1, J2, J3:** open toward their board edges.
- **LED module J1:** opens toward the top-edge notch; the plug enters from the notch side and the
  cable leaves straight up through the notch, as the cable sketches show. (LED module board v9
  had it reversed in error; v10 corrects it.)
- Both assemblies updated on 2026-12-12 (Photoreactor assembly v27, photometer v21): plugs
  follow their headers, Check pictures refreshed, assembly STEPs re-exported. kc: the exact
  connector details are not critical, especially on the LED modules. Room for the LED plug and
  cable between the LED board and the body has not been checked.

## 2026-12-12: cooling fan to the +Y wall, all parts red, art from RevB

Decided by kc on 2026-12-12. Earlier sections describe the fan on the -Y wall and the exhaust on
+Y; this section replaces them.

- **Shroud v8.**
  - Cooling fan mount (44 x 44 x 2 pad, 9-slot grille, four M3 insert holes on 32 x 32) moved from the
    -Y wall to the +Y wall: the open side, opposite the hub, so the air enters where nothing is in the
    way. New parameter `fan_centre_height` (35.5 above the rim).
  - Exhaust: the +Y slots are gone. 8 slots on the -Y wall (four each side, outside the hub, x 16.8 to
    26.4), 7 slots on the +X wall and 7 on the -X wall (y -12 to 12, behind the LED modules), each
    2.4 x 28, 25 to 53 above the rim. About 1480 mm2 in all (was about 1140).
  - Fan lead notch, 6 x 6, at the rim of the +Y wall (x -19 to -13), below the pad. With the fan on
    +Y the lead had no way into the shroud.
  - Art carried over from PR_RevB_Tower2 (SDL4 > Photoreactor > RevB), both on the -Y wall: the
    smile (an arc slot, r 5.25 to 6.5, cut through, so it is also an exhaust slot; centre 38 above
    the rim) and the lightning bolt (raised `art_height` 0.8, 46 to 62 above the rim). On RevB the
    bolt was on the +Y face; the fan pad now takes that place. Same outlines as RevB.
  - Every sketch fully constrained, timeline healthy.
- **Colour.** Body v9, magnet carrier v2 and vial insert v3 changed from black to red; geometry
  unchanged. The STLs are the same; the STEPs were re-exported for the colour.
- **Both assemblies** (Photoreactor assembly v29, photometer v22): shroud v8, the cooling fan
  re-jointed on the +Y pad, the fan lead route redrawn (table above), nothing hidden at save.
  Interference check of the printed parts and both fans: none. In the photometer the fan faces
  the back of the +Y LED module, 11 mm away.
- **Light paths.** The tables above describe shroud v6. Now: fan grille on +Y (about 620 mm2,
  partly behind the fan), exhaust slots on -Y, +X and -X (straight, about 1480 mm2), the smile
  slot on -Y (about 21 mm2), the fan lead notch on +Y (36 mm2, the base step behind it) and the
  controller cable notch on -Y as before. The +X and -X slots are behind the LED boards. The
  inside faces are now red, not black.
- **Unconfirmed:** the fan's lead exit corner and lead length (about 170 mm needed); the air
  direction (blowing in) is assumed; the LED heat sinks are not modelled, so the room between
  them and the fan lead (x -31, 21 above the base bottom) is not checked.
- Pictures: `shroud_+Y_fan_side.png`, `shroud_-Y_hub_side.png`,
  `connector_checks/*_7_cooling_fan_on_+Y_wall.png`, `connector_checks/*_8_cooling_fan_lead_route.png`.
  `housing_fan_wall_-Y.png` is out of date.

## 2026-12-12 (later): bigger face on the -Y wall

Supersedes the art and the -Y exhaust slots in the section above.

- **Shroud v9.** The -Y wall now carries a face, sized to the free width between the slots:
  - Glasses: two raised rings (`art_height` 0.8), centres 9.5 either side of the middle, 47 above
    the rim, inside diameter 15.5, outside 18, with a raised bridge. The wall inside each ring is
    flat for a stick-on googly eye. The ring size is for 15 mm eyes (confirmed by kc, 2026-12-12).
  - Smile: arc slot r 10.5 to 13 about a centre 34 above the rim, kept below 32, cut through
    (about 82 mm2, was 21). It is also an exhaust slot.
  - Lightning bolt: the RevB outline at 0.45 scale (about 6 x 7), raised 0.8, on the forehead
    over the wearer's right eye (centre x -8, 62 above the rim).
  - -Y exhaust slots: 6 (was 8); the inner pair was removed to make room for the glasses.
    Exhaust is now about 1430 mm2 in all (was about 1480).
  - Every sketch fully constrained, timeline healthy. STL and STEP re-exported.
- **Assemblies:** Photoreactor assembly v30 and photometer v23 reference shroud v9; no other
  change. Interference check of the printed parts and both fans: none. Nothing hidden at save.
  STEPs re-exported, `connector_checks` pictures 1 to 8 refreshed.
- Pictures: `shroud_-Y_face.png` (new), `shroud_-Y_hub_side.png`, `shroud_+Y_fan_side.png`.

## 2026-12-12 (night): part numbers, fasteners and cable ghosts

kc: name the parts by part number as for Plate Resort, add the fasteners, and add the cables as
ghosts with a first guess of each length.

- **Part numbers** (DEV-002, `03_build_package/deviations/`, approved by kc 2026-12-12):
  PHR-0005 to PHR-0011 for the printed parts, PHR-A-0006 to PHR-A-0008 for the assemblies. The
  board models take the board assembly numbers of DEV-001 (PHR-A-0001 to PHR-A-0003). They are
  recorded in the BOM sources `02_design/PHR-A-0006_photoreactor/`,
  `02_design/PHR-A-0007_transmission_unit/` and `02_design/PHR-A-0008_controller/` (`bom.csv`,
  `steps.json`), which were written from `bom_from_cad.csv` and the parts library.
- **Fasteners, each with a joint to its hole** (group OTS parts > Fasteners):
  - Photoreactor: 20 HWN-0008 M3 inserts (2 base, 12 body board faces, 2 body top, 4 fan pad),
    12 HWB-0011 M3 x 6 button head (boards), 4 HWB-0007 M3 x 10 flat head (2 body to base,
    2 shroud to body), 2 HWB-0028 M6 x 10 flat head (mounting), 4 HWB-0013 M3 x 15 button head
    (cooling fan).
  - Transmission unit: 16 HWN-0008, 8 HWB-0011, 4 HWB-0007, 2 HWB-0028, 4 HWB-0013.
  - Controller: 8 HWN-0008 (4 board, 4 lid), 4 HWB-0011 (board), 4 HWB-0007 (lid),
    2 HWB-0028 (mounting), and for the Raspberry Pi 4 HWN-0007 M2.5 inserts in the tray posts,
    4 HWS-0006 M2.5 x 12 standoffs through the board and 4 HWB-0003 M2.5 x 6 pan head.
  - The stir fan has no screws: it sits in the base pocket.
- **Cable ghosts** (group OTS parts > BOM only), with the fan leads. Lengths are first guesses
  from the CAD routes; none is measured on a unit.

  | Cable | From, to | Route in CAD | Buy or cut |
  |---|---|---|---|
  | ECW-0010 Pico-Lock 12-way | controller to hub J1 | not in CAD (bench layout) | buy 300 mm |
  | ECW-0008 Pico-Lock 4-way | hub J2 to the near LED module (photoreactor) | about 87 mm | buy 100 mm |
  | ECW-0009 Pico-Lock 4-way | hub J3 to the far LED module (photoreactor) | about 121 mm | buy 150 mm |
  | ECW-0009 Pico-Lock 4-way | hub J2 to the +Y LED module (transmission unit) | not measured | buy 150 mm |
  | ECF-0002 cooling fan lead | fan on +Y, inside the -X wall, to hub J5 | 168 mm | cut to 170 mm plus 8 mm stripped; 2 ferrules ECJ-0012 |
  | ECF-0003 stir fan lead | fan in the base, base groove, to hub J4 | about 20 mm from the groove; the run from the fan body is not worked out | cut to 80 mm plus 8 mm stripped (guess); 4 ferrules ECJ-0012 |

- **Checks.** No occurrence moved when the designs were replaced; every timeline item and joint
  is healthy; nothing hidden. Interference among the printed parts, fans and fasteners: only
  each insert in its hole (intended press fit: 7.38 mm3 per M3 insert, 3.84 mm3 per M2.5
  insert) and two bodies inside the supplier's own M3 flat head and M6 screw models. No screw
  touches a printed part. Not checked: the boards, the Pi and the plug housings against the
  fasteners. Each assembly STEP names every part number of its BOM.
- **Differences between the CAD and the BOM sources, for kc:**
  - The plug housings ECJ-0020 (4-way) and ECJ-0021 (12-way) from the connector fit check are
    still in the two reactor assemblies. They are part of the bought cable assemblies, so they
    are left out of the `bom.csv` files; `bom_from_cad.csv` lists them.
  - PHR-A-0003 is in the CAD for every LED module position; the build uses PHR-A-0003, -0004
    or -0005 as needed.
- **Unconfirmed:** the M3 x 15 fan screws against the real fan flange (open or closed), the
  M6 x 10 length against the table, every cable length above, and the controller board model,
  which predates the JP1 header.
- **Export names:** part files are `<PN>_<name>_rev_A`; the earlier `Photoreactor_*_rev-A-draft`
  files of the same parts were removed.

## 2026-12-13/14: hub fan terminals face the board edge; fan wire pocket in the base

The hub's fan terminals J4 and J5 are placed with the wire openings and lever buttons toward the
lower board edge (F-126; kc: "Yes, flip both"). The board's own 3D model was corrected at commit
d3f648f, and the housing follows it. Assembly frame, mm.

- **PHR-A-0002 Hub PCBA v4:** J4 and J5 replaced from the board at d3f648f (kicad-cli STEP export
  of the board with those two parts only; the rest of the model is still from commit 19224fa, so
  C11, C12 and R13 are missing). Terminal bodies z 16.85 to 29.15, y -37.5 to -29.0; buttons
  down to z 15.35, which is 1.65 below the board edge (1.43 by the JILN drawing; the model is a
  box). By the JILN drawing the wire openings sit about 1 to 4 off the board (y -29.5 to -32.4)
  and the buttons 4 to 7 off it.
- **PHR-0005 Base v4:** new feature `Fan wire pocket`. The step under the terminals is opened,
  x -13 to 13, y -31.5 to -27.5, from the step top (z 15) down to the recess floor (z 2.5, extent
  "to object"). Before, the wire openings sat over the step (1.85 below the entry) and over the
  z 7 floor strip, so a ferruled lead could not go straight up. Now it is clear to z 2.5 under
  every opening: 14.35 below the entry face, against 12.5 assumed for a ferruled lead. 7.25 of
  wall is left to the stir fan pocket.
- **PHR-A-0006 v6, PHR-A-0007 v5:** references updated, nothing moved; the hub's rigid group was
  remade because the old terminal models were deleted. Timeline healthy.
- **Checks (PHR-A-0006 v6):** terminal to the hub's M3 button head screws 0.60, to the shroud
  -Y wall 1.51, to the body 2.00, to the base 2.32, to the Pico-Lock headers 2.45 and their plugs
  2.78. Interference (printed parts, fans, fasteners, terminals): only the heat-set inserts in
  their holes and bodies inside the suppliers' screw models; none with the terminals.
  PHR-A-0007 v5: same terminal position, clear to the recess floor, same interference result
  (distances not measured separately).
- **Exports redone:** `PHR-0005_base_rev_A` STEP and STL (v4), both assembly STEPs. The BOM from
  the CAD is unchanged (only the assembly versions in `bom_from_cad.csv`).
- **Not done:** fan lead routes were not redrawn; the lengths in the cable table stand. The
  buttons face the base and can be reached only with the shroud off.

## 2026-12-14: largest vial insert

kc asked for the vial insert to be as large as the housing allows, so inserts for other vial sizes
fit the same body, without touching cables or connectors. The limits, measured from the vial axis
in PHR-A-0006: the LED modules' inductors (FNR8040, 17.9 from the axis, z 22 to 30), the two shroud
screw countersinks (18.6), the hub's MLX90614 can (18.9), the LED modules' Pico-Lock plugs and
cables (20.0) and the body's insert holes (19.5 and more).

| | Before | Now | Parameter |
|---|---|---|---|
| Vial insert outside diameter (PHR-0007 v4) | 31.6 | 34.4 | `insert_od` |
| Body bore (PHR-0006 v4) | 32 | 34.8 | `bore_d` |
| Shroud top opening (PHR-0009 v4) | 33 | 35.8 | `insert_opening_d` (new) |
| Shroud screws and their body inserts | (15.2, 17), (-15.2, -17) | (16.5, 18.5), (-16.5, -18.5) | sketch dimensions |

- The +Y anti-rotation flats now follow the diameters: `bore_flat_inset` and `flat_inset`, 0.8.
  Clearances stay as before: 0.2 per side insert to bore, 0.7 per side insert to shroud opening.
- The screws moved so the bigger opening does not cut into their countersinks: 3.9 of plastic is
  left between the opening and each countersink (0.5 if they had stayed).
- Insert clearances (PHR-A-0006 v7): shroud opening 0.70, LED module inductors 0.71, MLX90614 can
  2.63, LED plugs 2.78, Pico-Lock headers 3.00, shroud screws 4.59. A larger insert needs the
  inductors moved on the LED module board.
- With a 1 mm insert wall, vials up to about 32 mm OD fit (29.6 before). The 8 mL insert keeps its
  17.5 vial bore; only its wall is thicker.
- Both assemblies updated (PHR-A-0006 v7, PHR-A-0007 v6): only the two shroud screws and their
  inserts moved, on their joints. Interference: only the heat-set inserts in their holes and
  bodies inside the suppliers' screw models. Timelines healthy, sketches fully constrained.
- Exports redone: body, vial insert and shroud STEP and STL; both assembly STEPs.

## 2026-12-18: light traps, two-corner mounting, rectangular controller

A change after the G2 approval, made on kc's words "Yes, light traps first" (2026-12-18), then
"Inner hood, Z-path" for the cable notch, then the two-corner mounting and the rectangular
controller (kc, 2026-12-18). The light-path tables in the 2026-12-11 and 2026-12-12 sections above
describe the shroud before this change.

**Shroud v5 and v6 (PHR-0009): no straight line of sight from the LED cavity to outside.**

| Opening | Now |
|---|---|
| Side exhaust vents, +X and -X | 7 chevron channels per side, 1.2 wide, 45 degrees, 28 high; the wall is 4.5 thick over the vent area only |
| Exhaust vents, -Y (cable wall) | the same channels, 3 each side of the hub |
| Fan grille, +Y | a 2 mm baffle plate hung from the ceiling 5 mm inside the fan wall, 2.5 clear of the body, 0.3 above the base |
| Fan lead notch | behind the same baffle |
| Controller cable notch, -Y | 16 x 8, moved toward +X; an inner hood (45 degree roof, end wall, V-topped plate 4.5 in from the wall) makes the cable take a Z path; opening over the plate about 12 x 6 |
| Smile | a 2 mm deep groove, no longer cut through |
| Top | the capped vial, as accepted on 2026-12-11 |

- Printable top face down without supports: every new face is vertical or at 45 degrees; the only
  bridges are the 1.2 mm channel tops.
- Cooling, estimated from the Sunon fan's 62 Pa maximum pressure and a simple orifice model: about
  1.6 L/s, down from about 2.4, an air temperature rise of about 1.7 degrees C for the LEDs' 3.4 W.
  Not measured.
- The hood roof covers the lowest 2 mm of the -Y vents on the inside.
- The shroud is printed black so its inside faces do not scatter light toward the openings.
- Not tried: the 12-way cable through the hood. If it does not bend through, raise the roof.

**Two-corner mounting.** Each LED module, the hub, the cooling fan, the controller board and the
Raspberry Pi is fastened at two opposite corners; the printed parts keep all four holes. Hardware per
unit: photoreactor 12 M3 inserts, 6 M3 x 6, 2 M3 x 15; transmission unit 10 M3 inserts, 4 M3 x 6,
2 M3 x 15; controller 6 M3 inserts, 2 M3 x 6, 2 each of the M2.5 insert, standoff and screw. The
controller lid keeps 4 screws.

**Controller tray v6 and lid v4.** Plain 145 x 91 rectangles; the lid pillars moved inside the tray
corners. The M6 tabs moved to 175 so the countersunk heads clear the wall, with R8 ends and R4
roots. See the controller table above.

- Assemblies: PHR-A-0006 v12, PHR-A-0007 v10, PHR-A-0008 v5. Interference: only the heat-set inserts
  in their holes and bodies inside the suppliers' models.
- Exports redone: shroud, tray and lid STL, STEP and f3d; all three assembly STEPs. Step pictures
  recaptured for PHR-A-0006, PHR-A-0007 and PHR-A-0008. The pictures still show the shroud red.
