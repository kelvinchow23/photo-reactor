# Work log

Check-ins and notable working decisions (SOP-003 §7). Newest at the top. Not approvals.

## 2026-12-07: design-agent (Claude Code) with kc
- **Changed:** as-found CAD captured (`02_design/as_found/`, version list and exports of
  `SDL4/Photoreactor`, no Fusion design saved). Then, at kc's request, `PR_RevB_assembly`
  brought towards the unit, saved as v15 and v16 with `[agent]` descriptions:
  `magnet-holder` v2 rigidly jointed on the stir-fan hub (kc: carrier and magnets are glued to
  the fan); 8x HWN-0008 M3 heat-set inserts from the shared OTS library in the LED-board holes
  of base and tower, jointed flush at the hole entry. The rest of the assembly is unchanged.
- **From kc:** the stir fan was swapped for the Wakefield 40 mm because the 20 mm fan could not
  turn the magnets; the 20 mm fan stays for side cooling. Both are on the unit.
- **Found in the CAD (to settle with kc):**
  - Magnets: the carrier's holes are 5.3 mm, 8 mm apart; the assembly has 6x2 mm magnets 10 mm
    apart on the fan. The magnets on the unit may be 5 mm: to be measured.
  - The stir fan has no screw holes in the base at its 32 mm hole pattern, while the housing
    README says 4x M3x15 into base inserts: how is the fan held on the unit?
  - Screw head types for the LED boards (M3x6) not recorded; the M3x15 is pan head in the
    BOM but the library has flat and button head.
  - HWN-0006 (M2 insert) is in `models.csv` but its design is not in the Fusion OTS library
    folder (parts-library finding).
  - Two Capture Position steps (insert, vial) remain in the timeline; the browser tree is not
    yet grouped by kind; no light pipe model (Bivar PLP2-1200 STEP to download).
  - `PR_RevB_assembly` needs a row in the private playbook's `agent-models.csv` (edited); not
    added, because that checkout is on another session's branch.
- **For the change after rev A (kc, 2026-12-07):** rework the controller PCB so it works, to the
  KiCad skill as kc revises it. Problems seen: (1) no defined fan start-up or shutdown: with
  power plugged in and no controller, the fans spin; plugging in another reactor ribbon then
  seemed to damage something and the controller no longer received 12 V; (2) on the second
  board the 5 V line failed, the buck converter was removed and 5 V supplied externally.
  Further improvements to come from kc, to allow UV LEDs.
- **Rev A scope (kc, 2026-12-07):** the PCB fixes and UV compatibility go into rev A, not a
  later change (`plan.yaml` decisions). kc's notes of his 2026-12-04 meeting then added: two
  configurations, possibly in parallel (improve the current board; UV LEDs); a standalone test
  of Violumas modules; temperature sensing on the board and of the reaction; a light reading;
  real cooling; UV safety; quartz labware; a liner for the print; one LED per board for now.
- **Drafted for one review:** `02_design/design_notes.md` (causes and limits of the as-found
  controller, what UV asks of it, safety and materials, six open decisions with
  recommendations), `requirements.yaml` (REQ-008 to REQ-014 new; REQ-003 folded into REQ-012),
  `risks.csv` (13 lines).
- **Viewing window (kc, same day):** "i want a viewing window to check that the fan/stirring
  works. sometimes im not certain". Added as REQ-015 and RISK-014; in configuration U the
  window is a UV filter and is measured under REQ-013 (open decision 7).
- **Not done:** the cost of the current reactor. The 2026-10-15 DigiKey order is known; the PCB
  house order, the Wakefield fans, light pipes, magnets and inserts are not in the repo.
- **Time:** agent about 2.5 h (scope 1 h, requirements 1 h, design 0.5 h on the CAD); human
  hands-on about 30 to 45 min on scope and requirements. All product time.

## 2026-12-01: design-agent (Claude Code) with kc
- **Changed:** minimalQMS skeleton generated with Copier into the existing repo (in place,
  branch `qms/g0-adoption`), project code PHR, `origin: existing`, involvement agent-driven
  for iteration 1. Drafted `plan.yaml` and started `02_design/as_found/inventory.csv` from the
  housing BOM and the PCB packages. Existing folders not moved or edited.
- **Decided in conversation:** kc: rev A is the design as built, PCB flaw included, brought up
  to standard ("we should still try to build that and call it rev A"). PHR accepted.
- **Template's `.gitattributes` left out:** its Git LFS rules turn the committed STEP, STL and
  ZIP outputs into modified files. Add it when the outputs move, after the as-found tag.
- **Next:** kc reviews the G0 draft. After that: commit the open edits on
  `codex/firmware-handoff-2026-11-23`, tag `as-found`, photos of the unit, Fusion `as found`
  versions and assembly STEP into `02_design/as_found/`, then check the inventory against the
  Fusion assembly.
- **Decided:** rev A controller is built as designed, buck fitted (kc: "Build as designed").
  The buck failure risk goes into `risks.csv` at G1 and is checked by the rebuild at G3.
- **From kc:** the 2026-10-15 DigiKey cart was purchased (purchase records captured after the
  fact, SOP-005, with a deviation note). The as-built units have no magnets or vials: added in
  iteration 2 (magnets 6x2 mm per the Fusion model). Tower2 is the tower used.
- **Correction (kc):** the hub magnets are fitted, in a printed carrier on the stir-fan hub.
  Vials and magnetic stir bars are test equipment, not product parts.
- **Idea for iteration 2 (kc):** rethink the magnet carrier: magnets touching each other is
  fine for small stir bars, but the pair must be centred on the housing.
- **Requirements raised by kc for the improved design (not met by the as-built unit):** bigger
  cooling fan, as was done for the stir fan; several vial sizes through the insert; picked up
  by an external gripper (how not decided); no visible stray light out of the housing (safety).
- **Blocked / unsure:** Pico H or Pico WH on the unit; the adapter label; the Mouser order
  (light pipes, Wakefield fans, M2 inserts) not found; target dates.
- **For the next review:** inventory lines marked "not identified".
- **Time:** agent ~0.5 h on scope; human hands-on ~10-15 min on scope. Counted as product
  time, not qms: correct me if you see it differently.

## 2026-12-08: design-agent (Claude Code) with kc
- **Decided (kc):** UV is out of rev A; same wavelength first; look at two LEDs per board and
  the heat. Carried: `future_improvements.csv` FI-001 to FI-007.
- **Changed:** requirements, risks and plan for the visible-only scope. LED board redrawn: two
  green LEDs in series, thermistor, 14-way straight-ribbon pinout; ERC, DRC and the routing
  audit pass. Controller schematic redrawn: one 12 V rail, an eFuse per port (off by default,
  1 A limit), 5 V supply for the Pico only, port expander, thermistor ADCs; ERC passes. The
  controller PCB is placed, not routed. Design notes rewritten (heat, power budget, open
  decisions in section 9). Review files in `02_design/reviews/pcb_draft_2026-12-08/`.
- **Done ahead of the gate:** G0 is not approved yet; this is design-stage work drafted so
  G0 to G2 can be reviewed in one pass (kc's way of working). No part number allocated,
  nothing ordered.
- **Blocked / unsure:** controller routing needs a person (or kc's approval to download an
  autorouter); LCSC numbers missing on some parts; unconfirmed values listed in design notes
  section 6; `electrical/automation/` tests still describe the as-found boards.
- **For the next review:** design notes section 9, eight decisions with recommendations.
- **Time:** agent about 5 h (research 1 h, LED board 1.5 h, controller 2 h, notes 0.5 h);
  human hands-on about 15 to 25 min (scope and questions). Product time, activity design:
  correct me if you see it differently.

## 2026-12-08 (second entry): design-agent (Claude Code) with kc
- **Decided (kc):** one controller with four ports, each reactor a hub plus up to two LED
  modules; Raspberry Pi Zero 2 W in place of the Pico; sensors on the hub facing the vial;
  the transmission unit is part of rev A; a controller runs one to four reactors in any mix;
  UV later, one LED per module. Quotes in `plan.yaml`.
- **Decided by the agent, for kc to accept or change:** "done" includes building one
  transmission unit; light pipes removed; UV sensor as an unfitted footprint; vial temperature
  sensor hand-soldered; 3 C as the vial temperature target.
- **Changed:** plan, requirements (REQ-017 to REQ-022), risks (RISK-017 to RISK-021), future
  improvements. Boards redrawn: controller (120 x 78 mm), hub and LED module (38 x 48 mm).
  All three schematics pass ERC. All three are placed and **not routed**: the mounting pattern
  is not yet checked against the housing. The first draft of this morning (two-LED board,
  Pico controller) is removed. Design notes rewritten. Review files in
  `02_design/reviews/pcb_draft_2026-12-08_hub/`.
- **Added later the same day (kc: "all the small stuff thats easy to integrate i would do but
  dont overcomplicate things"):** 5 V link and LED, a port override jumper and an ESD clamp per
  port, test pads on the hub and the LED module, a bring-up order in the design notes. kc: the
  housing is designed around the boards, so the mounting pattern is no longer a blocker.
- **Done ahead of the gate:** G0 is not approved yet; drafted so G0 to G2 can be reviewed in
  one pass. No project part number allocated, nothing ordered.
- **Blocked / unsure:** the CAD was not reachable, so the housing fit is unchecked; Pico-Lock
  pin order; several parts without numbers; nothing written for the Pi (design notes
  section 9).
- **For the next review:** design notes section 11, nine decisions with recommendations.
- **Time:** agent about 4 h (architecture and part research 1.5 h, boards 2 h, documents
  0.5 h); human hands-on about 45 to 60 min (architecture discussion). Product time, activity
  design: correct me if you see it differently.

## 2026-12-09: design-agent (Claude Code) with kc
- **Decided (kc):** hub and controller redrawn with the power nets by hand; version 2 of each
  replaces version 1 ("Yes, use v2", "yes use v2"). An independent review of schematic and
  layout, then all of its recommended fixes ("yea do all it sounds sound"). The independent
  review becomes mandatory in the KiCad skill.
- **Done:** hub, controller and LED module routed and passing DRC (controller: 11 intended
  courtyard overlaps under the Pi, not yet excluded), route audit with no flags. Two
  independent reviewers found the hub's cable connectors facing into the board, tracks under
  the Pi's standoffs and thin ground returns; all fixed (design notes section 12).
- **Decided by the agent, for kc to accept or change:** cable pin order set for a cable wired
  1 to 12, from Molex's drawing of the 5-way cable, with power pins that are safe either way;
  one over-voltage divider shared by the four eFuses, made from values already on the board
  (about 15.6 V); the 33k resistor for the LED module's filter has no LCSC number yet.
- **Blocked / unsure:** the 12-way and 4-way cable drawings could not be opened: a cable must
  be checked with a meter before the boards are ordered. The second independent audit (of the
  fixes) was still running when this was written.
- **Not done:** fabricator rule file, courtyard exclusions, silkscreen clean-up, fiducials,
  part list and OTS numbers, BOM, build document, make files, the G0 to G2 review.
- **Time:** agent about 7 h (boards 5 h, reviews and fixes 2 h); human hands-on about 20 to
  30 min (decisions by message). Product time, activity design. Separately about 20 min of
  agent time on the KiCad skill and branch clean-up: qms time. Correct me if you see it
  differently.

- **Later the same day:** connector-direction and cable pin-order checks written and added to
  the KiCad skill (qms time, about 40 min agent). Second independent schematic audit: no
  blocking finding; Molex's 12-way and 4-way drawings confirm the reversed cable. kc: D2 stays
  ("lets just not make that mistake"); hub to four layers at the same size ("do the same for
  the hub. same size"); housing with four columns and no cuts (passed to the housing session).
  Hub re-routed on four layers and a fresh layout audit of it started. Open: six findings of
  the schematic audit (design notes section 13), the layout audits, whether the LED module's
  connector moves to the back (housing session's question to kc). Product time, activity
  design: agent about 1.5 h, human about 10 to 15 min.

- **Afternoon, hub again:** a fresh audit found the vial sensor's real can (10.2 mm) did not
  fit the footprint I had used (my error); the hub was lengthened to 55 mm, first with new
  holes (did not fit the housing), then with all the length at the top. Fourth independent
  audit: no blocking finding, eight small ones. The housing session found the sensor would
  sit above the liquid in a part-filled vial; kc: "it should be lower than middle". Hub
  re-laid at 42 x 55 mm with the sensor below the optics and the audit's small fixes; Molex
  header footprint checked against Molex's drawing (design notes section 17, findings F-023
  to F-040). Open: fresh audit of this hub, then fabrication outputs. Product time, activity
  design: agent about 3 h, human about 15 to 25 min (my estimate from the messages).

- **Evening, LED module:** kc pointed out the module had been made single-sided, which was
  never the plan. Re-laid on the hub's outline (42 x 55 mm): LEDs and thermistor on the
  front; connector, driver, a 30 x 30 mm heat-sink zone and an unfitted fan header on the
  back (design notes section 18, findings F-049 to F-051). Fifth hub audit recorded
  (F-041 to F-048). Open: fresh audit of the module, housing update. Product time, activity
  design: agent about 1.5 h, human about 10 min (my estimate from the messages).
  Sixth audit (F-052 to F-057) and its layout fixes: agent about 45 min more, human about
  5 min.


- **Evening, QMS:** the project moved from the pre-release template (731bab2) to minimalQMS
  1.0.0 (QMS-rev-A) with `copier update`, before G0: lifecycle tracker (`tools/lifecycle.py`),
  current forms, README in the template's structure (kc: "i still want the lifecycle tracker
  and all these documents immediately even as im designing this"). qms time: agent about
  30 min, human about 2 min.

- **2026-12-10, late, controller:** JLCPCB rule files written (4-layer, aluminium) and put on
  all four boards; they had been checked against KiCad's defaults only (my omission). The
  controller had 173 vias under 0.20 mm from a pad; scripted moves left 5. kc asked for the
  board to be placed and routed again: now 120 x 84 mm, routed with the via rule, no via
  under 0.20 mm, earlier findings F-008 and F-019 to F-022 taken up (design notes sections 22
  and 23). Independent audit 9: nothing blocking, findings F-063 to F-068. One of them is
  real and mine: the 100 nF I added sits on the eFuse's IMON pin, which the datasheet
  forbids. **Open, in progress when the session stopped:** the fixes for F-063 to F-067 are
  written into the generator and a re-route was running; that board is not checked and not
  committed. The committed controller (fd63ad0) must not be ordered. Product time, activity
  design: agent about 3.5 h, human about 20 to 30 min (my estimate from the messages).
  qms time (rule files, private playbook PR 27): agent about 30 min, human about 5 min.
  Later the same day: the audit fixes finished and committed (design notes section 23). The
  controller in the repo no longer has the capacitor on IMON. Open: independent audit of
  this version, the rest of F-068, the housing (F-062). Agent about 1.5 h more (mostly
  routing runs), human about 5 min.
  Independent audit 10 (nothing blocking, F-069 to F-076) and its fixes on the board: agent
  about 1 h more, human about 5 min.
  Hub: notch removed, parts on the back spread out (kc: "Re-space it"), independent audit 11
  (F-077 to F-081) and its rework. Housing session briefed on the new controller, the hub
  and the wiring sketch kc asked for. Agent about 1.5 h, human about 5 min.

- **2026-12-11, hub fan terminals and final audits (side session started by the design session):**
  F-082 fixed on the hub: stir and cooling fan terminals moved to the lower edge, wires entering
  from below. KF239 rejected (top entry); JILN JL212R-SMT chosen (4-pole C5118793, 2-pole
  C5118791). Regulators to the top, vial sensor turned 180 degrees, re-routed; fans and power
  budget updated (design notes section 25, F-085 to F-088). Independent audits 12 (hub), 13
  (controller since audit 10) and 14 (both LED modules): nothing blocking on the controller; two
  clear defects fixed the same day: the terminals' rear pads were drawn too short and too far back
  (my misreading of the drawing, F-089), and R2 on both LED modules had no LCSC number, so the
  modules would not have lit (F-100). Also fixed: terminal edge distance, fiducials, tach/PWM links,
  controller J1/A21 marked DNP. Open for kc: F-085 to F-088, F-091, F-093, F-095 to F-099,
  F-101 to F-108. The fixes are not audited again. Hub STEP for the housing exported (untracked).
  Product time, activity design: agent about 5 h (much of it routing runs and the audits), human
  none in this session (driven by the design session; my reading).

- **2026-12-11, draft fabrication files (design session):** after the hub and audit session's
  commits (77d4ecd, 19224fa), ERC and DRC re-run on all four boards: 0 errors, 0 unconnected,
  0 parity. Draft JLCPCB files exported with `electrical/automation/export_fab.py` into
  `electrical/outputs/rev-A-draft_2026-12-11/`: Gerbers and drill zip, parts list, placement
  file, schematic PDF and reports for the controller, the hub, the green and blue LED modules
  and the deep-UV module. The blue module's LED number is set in the exported parts list only
  (from variants.csv, F-106). Every placed part has an LCSC number; the LED modules have no
  plated holes. Not done: stock check on the day, JLCPCB's placement preview (rotations), part
  numbers and revisions in the file names (none allocated yet). These are drafts for the G2
  review, not a release. New finding F-109 (hub U5 not marked DNP). Product time, activity
  design: agent about 40 min, human about 2 min (my estimate from the messages).
  Later the same day, JLCPCB quotes on kc's account (nothing saved to a cart, nothing ordered),
  USD, before shipping: controller 142.95 (5 boards, 2 assembled, Economic); hub 166.82
  (5 assembled, Standard, both sides; quoted without J2 and J3); green LED module 69.65
  (5 assembled; aluminium boards get Standard assembly only). Blue and deep-UV modules not
  quoted. Found in the quote: JLCPCB drops a part number that is on two parts-list lines
  (hub J2, J3); the export now writes one line per LCSC number. Agent about 40 min, human
  about 5 min.
  Quotes repeated at kc's quantities (USD, before shipping, nothing in a cart): green LED
  module 10 assembled 80.62; blue 10 assembled 73.80 without its LED; deep-UV 10 assembled
  75.49 without its LED (the LED is 37.29 for ten); hub 5 assembled with J2 and J3 172.61.
  Controller: Economic assembly offers 2 or 5 boards only, Standard 2 to 5; 3 not quoted.
  JLCPCB would not let the deep-UV LED be selected on the aluminium board, and left the blue
  LED unselected (F-110). Agent about 40 min, human about 5 min.
  Trial for kc's question on a UV-A module: JLCPCB accepts the 365 nm 3 W LED (C48586659) on
  the aluminium board when it is selected by hand; it is flagged difficult to process and
  reviewed after ordering (F-110). No design change yet. Agent about 20 min, human about 3 min.
  JLCPCB cart built on kc's account, nothing ordered (USD, before shipping): controller 5 PCBs,
  3 assembled Standard 173.95; hub 5 assembled both sides 172.61; LED module green 10 at 80.62;
  blue 10 at 81.37 (LED selected by hand); deep-UV 10 at 75.49 without its LED. Total 584.04.
  Product description set to DIY (HS 902300) on each. New findings F-111 (blue LED polarity in
  the preview) and F-112 (surface finish). Agent about 45 min, human about 10 min.

  Placement and polarity re-check on all five boards (F-115, F-116, F-117, F-105, F-111, F-113):
  placement export corrected against JLCPCB's own footprints, with a check script kept in
  `electrical/automation/`; LED footprints checked against the three datasheets; silkscreen
  warnings cleared; serial-number boxes and rev A title blocks added; all five re-exported and
  uploaded to JLCPCB as new projects named by part number, each preview checked. Quotes (USD,
  before shipping): controller 3 assembled 174.41; hub 10 at 225.67; green 10 at 79.77; blue 10
  at 80.52; deep-UV 10 at 74.65 without its LED. Total 635.02. Nothing saved to the cart or
  ordered; the cart still holds the five earlier uploads. Product time, activity design: agent
  about 3 h, human about 20 min (estimate from the session).
  JLCPCB cart replaced on kc's instruction: the five earlier uploads removed, the five rev A
  projects saved in their place (Y23 to Y27), 635.02 USD before shipping; nothing ordered. All
  five are at the default finish, HASL with lead (F-112 open). Agent about 30 min, human about 2 min.
  Hub cart item changed to ENIG on kc's decision (F-112): 243.37 USD; cart total for the five
  rev A items 652.72 USD before shipping. Nothing ordered. Agent about 10 min, human about 1 min.
  Finish decided by kc for the other four boards (F-112): leaded HASL stays on the controller
  and the three LED modules; cart unchanged. Agent about 5 min, human about 1 min.
  2026-12-12: controller JP1 changed to a 2-pin header with a jumper cap on kc's decision
  (F-118), re-exported; hub sensor change held, neither sensor in stock at JLCPCB (F-119).
  Agent about 40 min, human about 2 min (estimate; kc's words came through the housing session).
  Hub sensors (F-119): kc keeps the hub as it is; no pre-order, no board change. Agent about 5 min.
  JLCPCB cart: controller item replaced with the JP1 header version on kc's word (Y29, 174.38 USD);
  five rev A items 652.69 USD before shipping. Nothing ordered. Agent about 15 min, human about 1 min.
  Deep-UV LED: sources checked (F-120), then the module redesigned around the Violumas VS5252C48L6-295
  on kc's word (F-121): new footprint, R4 and TH1 moved, checks clean, rev A outputs re-exported. Not audited;
  cart item not replaced. Agent about 60 min, human about 5 min (estimate). Activity: design.
  JLCPCB cart: deep-UV board replaced with the Violumas version on kc's word (Y30, 74.41 USD; Y25 removed);
  five rev A items 652.45 USD before shipping. Nothing ordered. Agent about 15 min, human about 1 min.
  Independent audit of the deep-UV LED change (commit 65e2502): no defect in the footprint, nets, tracks or
  exports; findings F-122 to F-125 open. Agent about 10 min, human about 1 min.
- 2026-12-13: deep-UV audit fixes applied (kc: 'Apply the fixes'): A/K silkscreen, no paste on the LED pads,
  driver note; DRC 0/0/0, placement check passes; re-exported. JLCPCB cart item Y30 not replaced: the
  browser was signed out of JLCPCB. Agent about 25 min, human about 1 min.
  JLCPCB cart after kc signed in: deep-UV board replaced (Y31, same options, 12 of 12 parts matched, 74.41 USD;
  Y30 removed); cart total 652.45 USD, nothing ordered. Three independent reviewers started on all five
  boards at kc's request. Agent about 15 min, human about 2 min.
  G0 and G1: kc's approval of 2026-12-12 (given in the housing session) recorded; plan.yaml, requirements.yaml
  (15, renumbered, mapping in its header) and risks.csv written from the reviewed copy; DR-001 minutes added.
  Agent about 25 min (planning, requirements).
  Final independent check of all five boards (three fresh agents): no electrical defect found on any board.
  One drawing error: the hub's fan terminals are drawn back to front in the footprint and STEP (F-126); pads and
  placement are right, the real body overhangs the board edge by 1.43 mm. Checked in JLCPCB's placement preview
  with a trial quote that was not saved; cart unchanged (six items, 652.45 USD, nothing ordered). Findings
  F-126 to F-130 recorded, none decided. Agent about 40 min (design review).
- 2026-12-13: controller silkscreen marks added on kc's word (9d6a02e); JLCPCB cart: controller item replaced
  (Y32, 174.08 USD; Y29 removed; same options, 31 of 31 parts matched). Cart total 652.15 USD, nothing ordered.
  Hub fan connector choice raised by kc (F-131). Agent about 35 min (design).
- 2026-12-13: kc keeps the push-in fan terminals (F-131). Hub: terminal outline redrawn, back silkscreen marks
  added (92e24e6); JLCPCB cart: hub item replaced (Y33, 242.98 USD; Y28 removed). Cart total 651.76 USD,
  nothing ordered. Agent about 45 min (design).
- 2026-12-13: kc: "actually change all leds to 5". JLCPCB cart, edited through Edit Order: green Y35 (69.92 USD),
  blue Y34 (70.29), deep-UV Y36 (67.40), each 5 boards / 5 assembled; replaced Y27, Y26, Y31. Cart total 624.67 USD,
  nothing ordered. Agent about 15 min (design).
- 2026-12-13: kc: green and blue back to 10, deep-UV stays at 5 ("uv keep to 5 i think those are dangerous").
  Hub: C11, C12, R13 fitted (F-119). JLCPCB cart: hub Y39 (244.82 USD, 21 of 21 parts), green Y37 (79.53),
  blue Y38 (80.28), deep-UV Y36 (67.40), controller Y32 (174.08); total 646.11 USD, nothing ordered.
  Agent about 25 min (design).
- 2026-12-13: JLCPCB reply on MSL 4 LEDs: baking turned on for the blue module (Y40, F-132). Agent about 15 min (design).
- 2026-12-13: hub fan terminals J4, J5 turned to face the board edge in the JLCPCB placement file (F-126); hub cart item now Y41. Agent about 20 min (design).
- 2026-12-15: two system top assemblies (kc's decision, relayed by the housing session): PHR-A-0012 Photoreactor system and PHR-A-0013 Photometer system, each controller + 1 to 4 units + 12 V adapter + one 12-way cable per unit. Cable (ECW-0010) taken off PHR-A-0006/0007, its step moved to the system instructions; adapter moved off the controller. New cable PNs ECW-0011 (450 mm), ECW-0012 (600 mm), parts library PR #51. Cable layout not chosen. Req 4323 split into PCB and assembly lines; organization JLCPCB cart Y12 to Y16 checked against the settings sheet. Agent about 60 min (design, purchasing).
