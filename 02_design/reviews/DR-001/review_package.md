---
id: DR-001
gate: G0 + G1            # drafts for kc to look over; agent-driven, so they are approved together with G2
ecrs: []
prepared_by: design-agent
prepared_on: 2026-12-10
---

# DR-001 review package: photoreactor scope and requirements (G0 + G1 drafts)

Nothing here is approved. The project is agent-driven (`00_planning/plan.yaml`): G0, G1 and G2
pass in one approval, at the design review before the order. This page puts the scope and
requirements in front of kc now, so the design is checked against them before that review.
The drafts were first written on 2026-12-01 and revised through 2026-12-08; they were brought
up to date on 2026-12-10 (below).

## Where to look

| Record | File |
|---|---|
| Problem, goal, scope in and out, make or buy, decisions, gate dates | `00_planning/plan.yaml` |
| Roles | `00_planning/roles.yaml` |
| Requirements (17) | `01_requirements/requirements.yaml` |
| Risks (21; 3 out of scope with UV, 1 closed) | `01_requirements/risks.csv` |
| As found: Fusion versions, assembly STEP, inventory (33 lines: 7 modelled, 25 missing from the CAD, 1 wrong) | `02_design/as_found/` |
| Lifecycle tracker | `lifecycle.html` in the project folder (generated; open in a browser) |

## Changed on 2026-12-10

- Out of scope, added: a fan on the LED module heat sink (kc, 2026-12-09); the assembly
  instructions, operating guide and build document while the design is still moving (kc,
  2026-12-09; minimalQMS PR #82 proposes this for every project).
- Every requirement now names its item (`item: hardware`). The plan releases the hardware; the
  bring-up firmware is kept with its test procedure.
- Gate targets: G0, G1 and G2 on 2026-12-11, kc's order date. Draft.

## Decisions for kc

Each has a recommendation; accept it or change it.

1. **Problem, goal and "done" as drafted.** The as-found unit cannot be rebuilt from its files
   and failed on the bench; done is one controller, one photoreactor and one transmission unit,
   built from the package alone, passing bring-up.
   *Recommend: accept.* It is what we have been designing to since 2026-12-08.

2. **Agent-proposed test numbers (G1 asks kc to confirm each is not stricter than needed).**
   30 min at full load (REQ-004); 10 live plug cycles and a 10 s short per port (REQ-007);
   vial temperature within 3 C of a thermometer (REQ-017); 10 supply pulls while running
   (REQ-022). The 2 A per port and 5 A input (REQ-004) came from kc's headroom request.
   *Recommend: accept all.* Each is a short bench check, none sets a design choice.

3. **REQ-008 asks the module's driver parts to be rated for 700 mA.** Since an LED change is a
   module change (REQ-020), a later module chooses its own driver parts; the rating on this
   module buys nothing. The 330 uH inductor chosen on 2026-12-09 is listed at 700 to 750 mA,
   with the saturation current not yet read from its datasheet.
   *Recommend: change REQ-008 to "rated for the module's set current with margin (at least
   1.5 times)"* and drop the 700 mA. The scope line "LED driver parts for 700 mA" changes with it.

4. **LED module temperature limit (REQ-009) and cooling test duration (REQ-012), both
   undecided.** First estimate in `02_design/design_notes.md` section 3: LEDs off at 75 C at the
   thermistor (junction about 80 to 85 C against its 120 C limit, junction-to-pad resistance
   assumed).
   *Recommend: cut-off 75 C at the thermistor, and a 60 min test or to steady state,
   whichever is longer;* the cooling test confirms or lowers the limit.

5. **The as-found tag is not made yet.** `plan.yaml` says the as-found state is kept in
   `02_design/as_found/` and the git tag `as-found`; the files are there, the tag is not.
   *Recommend: tag `as-found` on the commit before adoption* (the last commit of the original
   repo history), so the unedited state is one name away.

## Gate checklist (SOP-004-A06)

**G0**
- Problem and for whom: `plan.yaml` `problem` (decision 1).
- Kept to needs: the parts named (Pi Zero 2 W, green LED, Pico-Lock) are kc's decisions with
  his words in `plan.yaml` `decisions`; this is an adopted design, so they are carried in.
- In and out of scope: `plan.yaml` `scope`; UV, the sink fan and assembly documents are out.
- Make or buy: `plan.yaml` `make_buy`.
- Who approves and builds: kc (`roles.yaml`).
- Adopted design: what exists is in `02_design/as_found/` (Fusion version list, assembly STEP,
  inventory). Kept unedited: yes, except the tag (decision 5).

**G1**
- Measurable: yes, except REQ-009 and REQ-012 (decision 4) and REQ-005's other vial sizes and
  gripper pickup, marked not decided.
- Sources: each requirement names its source; agent-proposed numbers are decision 2.
- Item named: yes (added 2026-12-10); the plan releases the hardware.
- Verification: each has a method and TP-001 or an inspection.
- Environment, power, safety: power REQ-004 to REQ-007; heat REQ-009, REQ-012, RISK-005,
  RISK-012, RISK-015. No standard applies to a lab-built bench instrument; UV safety left with UV.
- Serious risks controlled: every open risk has a control and a check. RISK-021 (stir fan at
  1.5 kHz PWM) needs a bench check before the boards are ordered.
- Unnecessary requirements: REQ-008's 700 mA (decision 3).
- Adopted design: each requirement has `as_built`, and those the unit is not known to meet say so.

## Open items carried to G2

- Bench check of the stir fan at 1.5 kHz PWM before the board order (RISK-021).
- Inductor saturation current from the datasheet (decision 3).
- Heat sink: none chosen; the housing leaves a 30 x 30 mm zone, up to about 8 mm high.
- Board findings still open in `02_design/reviews/findings.csv` (F-008 to F-013, F-034,
  F-040 to F-048), and kc's last look at the three boards.

## Minutes and decision (added 2026-12-13)

- **Reviewed:** the review copy 'Photoreactor rev A: G0 and G1 review' (Claude Docs, rev 45), revised
  with kc on 2026-12-11: goal and problem rewritten around what the photoreactor does;
  requirements cut to 15, renumbered, each with one passing test; light-tightness added
  (REQ-005); risks re-cited, RISK-022 raised to 4 x 3. The sections above this one are the
  earlier draft of 2026-12-10 and cite the old requirement numbers
  (`01_requirements/requirements.yaml` holds the mapping).
- **Decision:** G0 and G1 approved by kc on 2026-12-12, in the session 'Photoreactor housings in
  Fusion (rev A)': "approve g0/g1 and iguess do this deviation if needed". Recorded on
  2026-12-13 in `00_planning/plan.yaml` (gates). G2 is not approved.
- **Carried with the approval, as recommended in the review copy:** the cooling fan is 40 mm;
  RISK-008 reads UV-B; the stir fan PWM bench check (RISK-021) is an open item for G2; no cost
  target in rev A, the actual cost per reactor is reported at G4.
- **Open at approval:** the rev A design does not yet meet REQ-005 (open top), REQ-012 (senses
  the fan, not the stir bar) and REQ-014 (visible light only).
