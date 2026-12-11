# Draft fabrication files, 2026-12-11

Drafts for the G2 review. Not released, and not yet named by part number and revision.
Made by `electrical/automation/export_fab.py` from the designs at commit 19224fa.

Per board folder:

- `<board>_gerbers.zip`: Gerbers and drill files (the same files are in `gerbers/`).
- `<board>_bom_jlcpcb.csv`: parts JLCPCB places (not DNP, with an LCSC number).
- `<board>_cpl_jlcpcb.csv`: placement file for those parts.
- `<board>_schematic.pdf`, `erc.json`, `drc.json`, `summary.txt`.

Boards: controller and hub are 4-layer FR-4, 1.6 mm. The hub has parts on both sides.
The LED modules (green, blue, deep-UV) are single-layer aluminium; green and blue are one
design with a different LED (`designs/led_module/variants.csv`).

Fitted by hand, not by JLCPCB: controller J1 (barrel jack) and A21 (Pi socket); hub U5
(after J4, finding F-085).

Before ordering: check stock on the day, check JLCPCB's placement preview part by part
(rotation and pin 1), and stop at the quote.
