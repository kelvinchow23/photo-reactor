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
