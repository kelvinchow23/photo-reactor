# JLCPCB order settings, photoreactor rev A boards

For rebuilding the JLCPCB cart in another account (2026-12-14). The cart was first checked
in kc's own account (items Y45, Y47, Y48, Y49), then rebuilt from these settings in the
organization's account on 2026-12-14: controller Y12, hub Y13, green module Y14, blue
module Y15, same prices; purchase req 4323. Each board's files are in its make-files
zip in this folder: unzip `<PN>-A02_make_files_rev_A.zip`, then upload the inner
`*_gerbers_rev_A.zip` as the Gerber file, and the `*_bom_jlcpcb_*.csv` and `*_cpl_jlcpcb_*.csv`
at the assembly step.

## Every board

- PCB Assembly: on, Standard PCBA, solder paste high temperature.
- Mark on PCB: serial number, number only, at the specified position.
- Confirm parts placement: yes; automatic confirmation off.
- Customs description: DIY (HS 902300).
- Leave any option not listed here at JLCPCB's default.

## Per board

| Board | Files (A02 zip) | Board options | Quantity | Assembly |
|---|---|---|---|---|
| PHR-A-0001 Controller | PHR-A-0001-A02 | 4 layers, FR-4, 1.6 mm, green, HASL with lead | 5 PCBs | 3 assembled, top side |
| PHR-A-0002 Hub | PHR-A-0002-A02 | 4 layers, FR-4, 1.6 mm, green, ENIG | 10 | 10 assembled, both sides |
| PHR-A-0003 LED module, green | PHR-A-0003-A02 | aluminium, 1 layer, 1.6 mm, white, HASL with lead | 10 | 10 assembled, top side |
| PHR-A-0004 LED module, blue | PHR-A-0004-A02 | aluminium, 1 layer, 1.6 mm, white, HASL with lead | 5 | 5 assembled, top side; Bake Components: yes, remark "Please bake C48586653 (LED D1, D2, MSL 4) before assembly." (not done on order W2026121506267887; see below) |

PHR-A-0003 and PHR-A-0004 use the same bare board (PHR-0003); only the parts list differs.
PHR-A-0005 (deep-UV module) is not ordered now (DR-002 minutes).

## Checks before paying

- Parts: every line matched (controller 31, hub 21, LED modules 12 each).
- Price within a few dollars of the checked cart: controller C$249.83, hub C$351.34, green
  C$114.14, blue C$100.87 (5 boards, baking included).
- At JLCPCB's placement confirmation: on the hub, J4 and J5 (fan terminals) face the board
  edge, white lever buttons outward (F-126, F-133). Every LED's cathode matches the board mark.

## Order W2026121506267887 (placed 2026-12-15)

Recorded 2026-12-21. The payment timed out, and the order went to production without the PCBA
options that were unpaid. JLCPCB's production email lists:

- "Bake Components No" (SMT026121466313, the blue module PHR-A-0004: the email naming C48586653
  carries that number in its subject). Baking was specified (F-132) but not done.
- "Special parts for cleaning No" (SMT026121466333).

kc contacted JLCPCB support and reports that it is fine and they are going ahead. Support's reply
is not on file. Not confirmed: whether "Confirm parts placement" took effect on this order.

**Standard reflow is technically incompatible with both LEDs: an accepted risk on this order.**
JLCPCB's standard reflow is 240 +/- 5 C. The LED datasheet limit is 220 C for 6 s, once, for both
the blue (C48586653) and the green (C42458855) LED (F-015). JLCPCB flagged the blue LED as not
heat-resistant and, asked about the green, confirmed that neither suits standard reflow: the
cover above the LED may shrink and damage it. JLCPCB advised low-temperature paste for both
orders (USD 82.71 per order plus packaging); not taken. Baking (blue) was not paid either.

Acceptance, kc 2026-12-23: "i told them i accept the risk and tell them to proceed as is. maybe make this note that the process is technically inocmpatible and we should do a more thorough incoming inspection." On baking: "we will proceed without it ... we cant pay for this
before the break i would rather just have it with me".

JLCPCB's latest email asks for explicit confirmation for the blue order; its acceptance is not on
file. kc looked at earlier green boards built the same way (PCBA SMT026100960914-6189614A): they
look fine, visual only, no light measurement. The blue module has not been built before.

Consequences:

- Every LED module, green (PHR-A-0003, 10) and blue (PHR-A-0004, 5), is inspected on arrival:
  magnified lens check with a photo per board, LED seating and joints (A03), and bench test
  BC-003 (current, string voltage, light output at low and full current, light again after 4 h).
- Every PHR board ordered has an incoming check of polarized parts and connector direction.
- For later orders: low-temperature paste for both LED modules, and baking for the blue module;
  or a backup LED rated for standard reflow (design notes section 28), which needs a recorded
  change.
