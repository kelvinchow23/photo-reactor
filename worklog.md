# Work log

Check-ins and notable working decisions (SOP-003 §7). Newest at the top. Not approvals.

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
