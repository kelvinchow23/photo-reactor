---
id: DR-002
gate: G2
ecrs: []
prepared_by: design-agent
prepared_on: 2026-12-14
---

# DR-002 review package: photoreactor rev A design freeze (G2)

G2 approves the rev A design for build: the boards are ordered and units are built from this
package. kc decided on 2026-12-14 to approve G2 before the board order, with no deviation, and
to rework the housing after the boards are tested (DEV-003 withdrawn). Fixes found while
building and testing are made in the design and re-exported under revision A, before G3
(SOP-002 section 5).

## Scope

| Item | Rev | Source version |
|---|---|---|
| PHR-A-0001 controller board | A | KiCad `electrical/designs/controller`, git 9d6a02e |
| PHR-A-0002 hub board | A | KiCad `electrical/designs/hub`, git d3f648f |
| PHR-A-0003 LED module, green | A | KiCad `electrical/designs/led_module` |
| PHR-A-0004 LED module, blue | A | KiCad `electrical/designs/led_module` |
| PHR-A-0005 LED module, deep-UV 295 nm | A | KiCad `electrical/designs/led_module_uv` |
| PHR-A-0006 photoreactor | A | Fusion PHR-A-0006 Photoreactor v9 (Base v5, Body v4, Vial insert v4, Magnet carrier v4, Shroud v4) |
| PHR-A-0007 photometer (transmission unit) | A | Fusion PHR-A-0007 Transmission unit v8 (same printed parts) |
| PHR-A-0008 controller unit | A | Fusion PHR-A-0008 Controller v3 (Tray v4, Lid v3) |

## Where to look

| Record | File |
|---|---|
| Build documents (instruction, A01 BOM, A02 make files, A03 test, A04 traveller) | `03_build_package/PHR-A-000n*` |
| Product test, one step per requirement | `02_design/test_procedures/TP-001.json`, printed in the A03 of PHR-A-0006 and PHR-A-0007 |
| Operating and service guide (outline) | `04_user_documents/PHR-A-0006_operating_and_service_guide_rev_A.md` |
| Proposed dispositions of the 57 open findings | `02_design/reviews/DR-002/finding_dispositions.csv` |
| Requirements, risks | `01_requirements/` |
| Design notes | `02_design/design_notes.md` |

## Agenda
1. Board build documents (PHR-A-0001 to 0005).
2. Housing build documents (PHR-A-0006 to 0008), from the housing session.
3. Product test TP-001 and the operating guide outline.
4. Open findings: proposed dispositions.
5. Requirements the design does not meet yet, and the other open items.

## Change group 1: board build documents
- **What:** one build document per board. JLCPCB makes and assembles all five; the in-house
  work is hand-fitting: controller J1, Pi socket, JP1 header; hub U5 thermometer; deep-UV LED
  reflowed on a hot plate with a 5 V direction check. Green and blue modules have no in-house
  steps: instruction, A01, A02 and A03 (incoming inspection) only, no traveller.
- **Who made it:** agent, directed by kc.
- **Where to look:** `03_build_package/PHR-A-0001*` to `PHR-A-0005*`; sources
  `02_design/PHR-A-000n_*/steps.json`; generator `tools/build_docs.py`.
- **Requirements and risks:** REQ-004, REQ-006 (bench checks BC-001, BC-002); RISK-008
  (deep-UV not powered); F-010, F-122.
- **Verification:** bench checks in each A03; the full test is TP-001.

## Change group 2: housing build documents
- **What:** instructions with Fusion pictures for the photoreactor (14 steps), the photometer
  (14 steps) and the controller unit (6 steps), with A01 to A04. A02 holds an STL and an
  `.f3d` backup of every printed part and the assembly STEP. Step checks cover the J4 and J5
  wiring order seen from the back, magnet polarity, cable routes and latched plugs. The A03
  adds incoming checks (printed parts, 12 V fans, cable pin order) and the tests: TP-001 for
  the photoreactor and photometer, BC-004 for the controller unit. The JP1 cap is fitted with
  the Pi (PHR-A-0008 step 4).
- **Who made it:** the housing session (agent), directed by kc; tests added by this session.
- **Not done:** the buildability checks in the CAD (tool reach, insertion paths, closing
  order) were not run; cable routes in the pictures are approximate; the magnets were added
  to the BOMs on 2026-12-14 (HWX-0010, 2 per unit); the hub model lacks C11, C12, R13 and the controller
  model predates the JP1 header. The housing is expected to change after the board test. Base v5 offsets the M6 tabs so units dock side by side at 100 mm centres (kc, 2026-12-14). Tray v4 adds an opening for a micro-B panel jack (Adafruit 3258, lab stock); the jack has no PN yet and is not modelled.

## Change group 3: TP-001 and the operating guide
- **TP-001:** one step per requirement, limits taken from each requirement's `passes_when`.
  Three numbers are the agent's proposal: 10 gripper cycles (step 2), 10 s without power
  (step 7), 1 s short (step 9). REQ-009 is verified by the first build's record.
- **Guide:** outline: use and limits, eight warnings each traced to a risk or finding,
  service tasks. Software sections are "not decided".

## Gate checklist (SOP-004-A06, G2)
- **Every requirement has a design output and a test?** Yes, all in TP-001; three are not met
  by the design (see open items).
- **Every risk's control in the design?** Yes, except RISK-022 (light through the open top: the
  capped vial is the control, kc 2026-12-11) and RISK-021 (stir PWM bench check, no record).
- **Every part has a supplier, in stock, buildable?** Boards: JLCPCB cart checked 2026-12-13.
  Controller hand-fitted parts not chosen (F-128). Violumas LED by quote.
- **Anything new or unproven?** The push-in fan terminals (F-127, pole continuity), the
  stir fan at 1.5 kHz PWM (RISK-021), the Violumas LED's heat path (F-103, not powered in rev A).
- **Buildable from the package alone?** Boards: yes once F-128 is closed. Housing: buildability checks not run.
- **Guide carries every warning a control relies on?** Yes (section 3).
- **Every independent finding dispositioned?** Proposed for all 57 open: 20 done, 18 accept,
  14 accept with an action, 4 no longer apply, 1 open (F-128).
- **Adopted design: inventory lines end as BOM lines?** Not re-checked for this package.

## Open items for the approver
1. **F-128:** closed 2026-12-14: ECJ-0022 jack, ECJ-0015 socket, ECJ-0023 header, ECJ-0024 jumper on the PHR-A-0001 BOM.
2. **Requirements not met by the rev A design:** REQ-005 at the open top (capped vial is the
   control), REQ-012 (stopped bar not sensed, only the fan), REQ-014 light sensor visible
   only. Approve with these as known gaps, or change the requirements.
3. **Control software:** not written. Not frozen at G2; TP-001 and the controller unit test
   need it.
4. **RISK-021:** the stir fan PWM bench check has no record; TP-001 step 14 covers it.
5. **TP-001 numbers** proposed by the agent (above).
6. **Magnets:** HWX-0010 (McMaster 5862K103, 1/4 x 1/8 in) added to the PHR-A-0006/0007 BOMs, 2 per unit; carrier pockets resized to suit (kc, 2026-12-14). Closed.
7. **Housing buildability checks** not run; the housing will be reworked after the board test.

## Minutes and decision (added 2026-12-14)

- **Reviewed:** the review copy 'Photoreactor rev A: G2 review' (Claude Docs, rev 16) and this
  package, with kc on 2026-12-14.
- **Decision:** G2 approved by kc on 2026-12-14, in this session, answering the approval question
  above: "yes i approve of g2". Recorded in `00_planning/plan.yaml` (gates).
- **Carried with the approval, as recommended in the review copy:** REQ-005 (open top), REQ-012
  (fan, not stir bar) and REQ-014 (visible light only) are known gaps for rev A; the TP-001
  numbers stand (10 gripper cycles, 10 s without power, 1 s short); the housing buildability
  checks are not run and move to the housing rework; the finding dispositions in
  `finding_dispositions.csv` are accepted.
- **Changed before approval:** F-128 closed (controller hand-fit parts chosen); magnets HWX-0010
  on the reactor BOMs with the carrier resized; controller tray v4 with a USB panel jack opening;
  base tabs offset for docking.
- **Order:** kc places the JLCPCB order himself, for PHR-A-0001 to PHR-A-0004. The deep-UV
  module PHR-A-0005 stays in the approved design but is not ordered now (kc, 2026-12-14: "i
  really dont see a point it just seems like a waste of money").
- **Open at approval:** control software not written (needed for TP-001 before G3); RISK-021 stir
  fan PWM bench check; the housing is expected to change after the board test (re-exported
  under rev A before G3).
