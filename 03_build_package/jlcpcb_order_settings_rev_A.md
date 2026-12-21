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

- "Bake Components No" (SMT026121466313; the email does not name the board, presumably the blue
  module PHR-A-0004). Baking was specified (F-132) but not done.
- "Special parts for cleaning No" (SMT026121466333).

kc contacted JLCPCB support and reports that it is fine and they are going ahead. Support's reply
is not on file. Not confirmed: whether "Confirm parts placement" took effect on this order.

Consequences: PHR-A-0004 has incoming checks for its LEDs (lenses, light output), and every PHR
board ordered has an incoming check of polarized parts and connector direction. Baking stays the
setting for later orders of PHR-A-0004.
