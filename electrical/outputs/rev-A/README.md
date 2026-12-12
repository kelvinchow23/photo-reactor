# Fabrication files, rev A (2026-12-11)

For the JLCPCB order. Not released (G2 not yet approved). Part numbers allocated under DEV-001
(`03_build_package/deviations/DEV-001.md`). Made by `electrical/automation/export_fab.py`.

| Folder | Assembled board | Bare PCB | Board |
|---|---|---|---|
| `PHR-A-0001_revA_controller` | PHR-A-0001 rev A | PHR-0001 rev A | controller, 4-layer FR-4 1.6 mm |
| `PHR-A-0002_revA_hub` | PHR-A-0002 rev A | PHR-0002 rev A | hub, 4-layer FR-4 1.6 mm, parts on both sides |
| `PHR-A-0003_revA_led_module_green` | PHR-A-0003 rev A | PHR-0003 rev A | LED module, green, single-layer aluminium |
| `PHR-A-0004_revA_led_module_blue` | PHR-A-0004 rev A | PHR-0003 rev A | LED module, blue (same bare PCB as green) |
| `PHR-A-0005_revA_led_module_uv` | PHR-A-0005 rev A | PHR-0004 rev A | deep-UV LED module, single-layer aluminium |

Each bare PCB carries its part number and revision on the silkscreen (`PHR-000n rev A`).

Per folder:

- `<PCB PN>_<board>-pcb_gerbers_rev_A.zip`: Gerbers and drill files (also in `gerbers/`).
  Upload this one; JLCPCB names the order line after it.
- `<assembly PN>_<board>_bom_jlcpcb_rev_A.csv`: parts JLCPCB places (not DNP, with an LCSC number).
- `<assembly PN>_<board>_cpl_jlcpcb_rev_A.csv`: placement file, with JLCPCB rotation corrections.
- `<assembly PN>_<board>_schematic_rev_A.pdf`, `erc.json`, `drc.json`, `summary.txt`.

Rotation corrections (`JLCPCB_ROTATION` in the script): JLCPCB's library footprints for some
packages are drawn 90 or 180 degrees from KiCad's. Found by fitting JLCPCB's footprint pads to
KiCad's for each LCSC number, and from the placement preview (F-111):

- +270 degrees: controller U1, U22, U24, Q1, U101 to U401, U102 to U402; hub U3 (bottom side,
  applied as -270).
- +180 degrees: blue LED module D1, D2.
- Matched, no correction: every diode, LED (green), C1, controller U21 and U23.
- Not compared (JLCPCB's footprint data could not be downloaded): hub Q1 to Q3, U1, U2, U4;
  LED module U1; the green and deep-UV LEDs; all connectors.

Before ordering: check JLCPCB's placement preview part by part (rotation and pin 1), especially
the parts not compared and the hub's bottom side; check stock on the day; stop at the quote.

Fitted by hand, not by JLCPCB: controller J1 (barrel jack) and A21 (Pi socket); hub U5 (after
J4, F-085). The deep-UV LED is bought loose and fitted by hand (F-110); it is still in the
deep-UV module's JLCPCB BOM here, so deselect it in the cart or mark it DNP.
