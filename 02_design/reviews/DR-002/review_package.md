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
| PHR-A-0006 photoreactor | A | Fusion: from the housing session (pending) |
| PHR-A-0007 photometer (transmission unit) | A | Fusion: from the housing session (pending) |
| PHR-A-0008 controller unit | A | Fusion: from the housing session (pending) |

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
Pending from the housing session: the assembly instructions with Fusion renders, the
buildability checks, and the A02 make files (STL, STEP, `.f3d` backup) for PHR-A-0006,
PHR-A-0007 and PHR-A-0008. The housing is expected to change after the boards are tested.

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
- **Buildable from the package alone?** Boards: yes once F-128 is closed. Housing: pending.
- **Guide carries every warning a control relies on?** Yes (section 3).
- **Every independent finding dispositioned?** Proposed for all 57 open: 20 done, 18 accept,
  14 accept with an action, 4 no longer apply, 1 open (F-128).
- **Adopted design: inventory lines end as BOM lines?** Not re-checked for this package.

## Open items for the approver
1. **F-128:** controller BOM lines for the barrel jack, Pi socket, JP1 header and cap (kc).
2. **Requirements not met by the rev A design:** REQ-005 at the open top (capped vial is the
   control), REQ-012 (stopped bar not sensed, only the fan), REQ-014 light sensor visible
   only. Approve with these as known gaps, or change the requirements.
3. **Control software:** not written. Not frozen at G2; TP-001 and the controller unit test
   need it.
4. **RISK-021:** the stir fan PWM bench check has no record; TP-001 step 14 covers it.
5. **TP-001 numbers** proposed by the agent (above).
