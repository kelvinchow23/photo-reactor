"""Export fabrication files for the rev A boards (JLCPCB), named by part number and revision.

Usage: python export_fab.py <output folder>

Each board goes in <assembly PN>_rev<X>_<name>/. The Gerber zip is named by the bare PCB's PN
(JLCPCB names the order line after it); the BOM, placement file and schematic by the assembled
board's PN (02_design/PHR-A-000n_*/bom.csv).

Placement rotations: JLCPCB's library footprints are not all drawn at the same zero angle as
KiCad's. JLCPCB_ROTATION adds a correction per LCSC number, found by fitting JLCPCB's (EasyEDA)
footprint pads to KiCad's pads. A top-side part gets KiCad's rotation plus the correction; a
bottom-side part gets 180 minus KiCad's rotation, plus the correction. After every export run
check_jlcpcb_placement.py, and check the placement preview before ordering.

Per board: Gerbers and drill files (zipped), a JLCPCB BOM and placement file made from
KiCad's own exports (column names changed in the exported files only), the schematic PDF
and the ERC and DRC reports. Nothing in the designs is changed.

A part is placed by JLCPCB when it is not DNP and has an LCSC number. Parts that are not
DNP and have no LCSC number are listed in summary.txt: check them before ordering.
"""
import csv
import io
import json
import os
import subprocess
import sys
import zipfile

KICAD = r"C:\Program Files\KiCad\10.0\bin\kicad-cli.exe"
HERE = os.path.dirname(os.path.abspath(__file__))
DESIGNS = os.path.join(HERE, "..", "designs")

CU4 = ["F.Cu", "In1.Cu", "In2.Cu", "B.Cu"]
BOTH = ["F.Paste", "B.Paste", "F.SilkS", "B.SilkS", "F.Mask", "B.Mask", "Edge.Cuts"]
TOP = ["F.Cu", "F.Paste", "F.SilkS", "F.Mask", "Edge.Cuts"]

# Degrees added to KiCad's rotation for JLCPCB, per LCSC number (see the docstring).
JLCPCB_ROTATION = {
    # Every entry is checked by check_jlcpcb_placement.py (pad fit against JLCPCB's footprint).
    "C2071056": 270,   # AP63205WU-7, TSOT-23-6
    "C37593": 270,     # ADS1115IDGSR, MSOP-10
    "C201653": 270,    # TCA9546APWR, TSSOP-16
    "C461075": 270,    # DMP3018SFV, PowerDI3333-8
    "C544399": 270,    # TPS26600PWPR, HTSSOP-16
    "C558418": 270,    # SRV05-4, SOT-23-6
    "C2649486": 270,   # hub U4, TFLGA-8
    "C177235": 180,    # Molex Pico-Lock 504050-0491: JLCPCB draws it facing the other way
    "C581338": 180,    # AL8861WT-7, TSOT-25
    "C20917": 180,     # AO3400A, SOT-23
    "C347373": 180,    # XC6206P182MR, SOT-23
    "C510014": 180,    # RUC002N05, SOT-23
    "C14289": 180,     # HT7533-1, SOT-89
    # Pads are symmetric, so the pad fit cannot tell which way these face: direction taken from
    # JLCPCB's 3D placement preview. 2026-12-13: with 180 the preview showed the scalloped back
    # and solder feet at the board edge, so the wire entry faced inward (the 2026-12-11 reading
    # was wrong). 0 puts the wire entry and lever buttons at the board edge, as kc wants (F-126).
    "C5118793": 0,     # JILN JL212R-SMT-35004BP1 push-in terminal
    "C5118791": 0,     # JILN JL212R-SMT-35002BP1 push-in terminal
    "C47967134": 180,  # deep-UV LED (fitted by hand; kept right in case it is ever placed)
    "C48586653": 180,  # blue LED XL-HD6070UBC: JLCPCB pad 1 is the cathode, KiCad pad 1 the anode (F-111)
}
# Parts JLCPCB places by the centre of their pads, where the KiCad footprint's origin is
# somewhere else (found 2026-12-11: fan terminals J4, J5 on the hub sat 5 mm off their pads).
# Their Mid X / Mid Y is taken from the pads' bounding box, not from KiCad's position file.
JLCPCB_PAD_CENTRE = {
    "C5118793",  # JILN JL212R-SMT-35004BP1, 4-way push-in terminal
    "C5118791",  # JILN JL212R-SMT-35002BP1, 2-way push-in terminal
}
KICAD_PY = r"C:\Program Files\KiCad\10.0\bin\python.exe"
PAD_CENTRE_SCRIPT = """
import sys, pcbnew
b = pcbnew.LoadBoard(sys.argv[1])
for ref in sys.argv[2:]:
    f = b.FindFootprintByReference(ref)
    xs, ys = [], []
    for p in f.Pads():
        bb = p.GetBoundingBox()
        xs += [bb.GetLeft(), bb.GetRight()]; ys += [bb.GetTop(), bb.GetBottom()]
    print("PADCENTRE %s %.4f %.4f" % (ref, (min(xs) + max(xs)) / 2e6, -(min(ys) + max(ys)) / 2e6))
"""
REV = "A"

# name, PCB PN, assembly PN, folder, project, layers, text variables, LCSC swaps, note
BOARDS = [
    ("controller", "PHR-0001", "PHR-A-0001", "controller", "photoreactor_quad", CU4 + BOTH, {}, {},
     "4-layer FR-4 1.6 mm. J1 (barrel jack) and A21 (Pi socket) are DNP: fitted by hand."),
    ("hub", "PHR-0002", "PHR-A-0002", "hub", "photoreactor_hub", CU4 + BOTH, {}, {},
     "4-layer FR-4 1.6 mm, parts on both sides (Standard PCBA). U5 is fitted by hand, after J4."),
    ("led_module_green", "PHR-0003", "PHR-A-0003", "led_module", "photoreactor_led_module", TOP,
     {"LED_VARIANT": "GREEN 520-530nm"}, {},
     "Single-layer aluminium. Green variant (variants.csv)."),
    ("led_module_blue", "PHR-0003", "PHR-A-0004", "led_module", "photoreactor_led_module", TOP,
     {"LED_VARIANT": "BLUE 455-470nm"}, {"D1": "C48586653", "D2": "C48586653"},
     "Single-layer aluminium. Blue variant: LED number and value from variants.csv, "
     "changed in the exported BOM only."),
    ("led_module_uv", "PHR-0004", "PHR-A-0005", "led_module_uv", "photoreactor_led_module_uv", TOP, {}, {},
     "Single-layer aluminium. Deep-UV module."),
]
BLUE_VALUE = "XL-HD6070UBC-A4-BD"


def run(*args):
    r = subprocess.run([KICAD, *args], capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def read_csv(path):
    with io.open(path, encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, header, rows):
    with io.open(path, "w", encoding="utf8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def export(out_root, name, pcb_pn, asm_pn, folder, project, layers, variables, swaps, note):
    pcb = os.path.join(DESIGNS, folder, project + ".kicad_pcb")
    sch = os.path.join(DESIGNS, folder, project + ".kicad_sch")
    out = os.path.join(out_root, "%s_rev%s_%s" % (asm_pn, REV, name))
    stem = "%s_%s" % (asm_pn, name)
    gdir = os.path.join(out, "gerbers")
    os.makedirs(gdir, exist_ok=True)
    lines = ["%s rev %s: %s (bare PCB %s rev %s)" % (asm_pn, REV, name, pcb_pn, REV), note, ""]
    defs = []
    for k, v in variables.items():
        defs += ["-D", "%s=%s" % (k, v)]

    code, msg = run("pcb", "export", "gerbers", "-o", gdir + os.sep, "--layers", ",".join(layers),
                    "--no-x2", "--subtract-soldermask", "--check-zones", *defs, pcb)
    lines.append("gerbers: exit %d" % code)
    code, msg = run("pcb", "export", "drill", "-o", gdir + os.sep, "--format", "excellon",
                    "--excellon-units", "mm", "--excellon-separate-th", "--drill-origin", "absolute", pcb)
    lines.append("drill: exit %d" % code)
    files = sorted(os.listdir(gdir))
    zpath = os.path.join(out, "%s_%s-pcb_gerbers_rev_%s.zip" % (pcb_pn, name.replace("_green", "").replace("_blue", ""), REV))
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for fn in files:
            z.write(os.path.join(gdir, fn), fn)
    lines.append("gerber zip: %d files: %s" % (len(files), ", ".join(files)))

    # BOM: one line per part first, to know DNP and LCSC per reference.
    raw = os.path.join(out, "_bom_raw.csv")
    run("sch", "export", "bom", "-o", raw, "--fields", "Reference,Value,Footprint,LCSC,MPN,${DNP}",
        "--labels", "Reference,Value,Footprint,LCSC,MPN,DNP", sch)
    parts = read_csv(raw)
    os.remove(raw)
    info = {}
    for p in parts:
        ref = p["Reference"]
        lcsc = swaps.get(ref, p["LCSC"].strip())
        value = BLUE_VALUE if ref in swaps else p["Value"]
        info[ref] = dict(value=value, fp=p["Footprint"].split(":")[-1], lcsc=lcsc,
                         dnp=p["DNP"].strip() != "")
    placed = {r: i for r, i in info.items() if not i["dnp"] and i["lcsc"]}
    groups = {}
    for ref, i in placed.items():
        # One line per LCSC number: JLCPCB drops a number that appears on two lines.
        groups.setdefault((i["lcsc"], i["fp"]), []).append(ref)
    rows = []
    for (lcsc, fp), refs in groups.items():
        refs.sort(key=refkey)
        values = []
        for r in refs:
            if placed[r]["value"] not in values:
                values.append(placed[r]["value"])
        rows.append([" / ".join(values), ",".join(refs), fp, lcsc])
    rows.sort(key=lambda r: refkey(r[1].split(",")[0]))
    write_csv(os.path.join(out, "%s_bom_jlcpcb_rev_%s.csv" % (stem, REV)),
              ["Comment", "Designator", "Footprint", "LCSC Part #"], rows)

    # Placement file from KiCad's own export, JLCPCB column names, placed parts only.
    raw = os.path.join(out, "_pos_raw.csv")
    run("pcb", "export", "pos", "-o", raw, "--format", "csv", "--units", "mm", "--side", "both",
        "--exclude-dnp", pcb)
    pos = read_csv(raw)
    os.remove(raw)
    prow, corrected, moved = [], [], []
    centre_refs = [p["Ref"] for p in pos
                   if p["Ref"] in placed and placed[p["Ref"]]["lcsc"] in JLCPCB_PAD_CENTRE]
    centres = {}
    if centre_refs:
        res = subprocess.run([KICAD_PY, "-c", PAD_CENTRE_SCRIPT, pcb] + centre_refs,
                             capture_output=True, text=True)
        for line in res.stdout.splitlines():
            if line.startswith("PADCENTRE "):
                _, ref, x, y = line.split()
                centres[ref] = (x, y)
        missing = [r for r in centre_refs if r not in centres]
        if missing:
            raise SystemExit("pad centre not found for %s: %s" % (missing, res.stderr[-400:]))
    for p in pos:
        if p["Ref"] not in placed:
            continue
        if p["Ref"] in centres:
            moved.append("%s (%s, %s) -> (%s, %s)" % (p["Ref"], p["PosX"], p["PosY"], *centres[p["Ref"]]))
            p["PosX"], p["PosY"] = centres[p["Ref"]]
        corr = JLCPCB_ROTATION.get(placed[p["Ref"]]["lcsc"], 0)
        if p["Side"] == "bottom":
            # JLCPCB looks at a bottom part from the bottom: its rotation runs the other way.
            rot = (180 - float(p["Rot"]) + corr) % 360
        else:
            rot = (float(p["Rot"]) + corr) % 360
        if corr:
            corrected.append("%s %+d" % (p["Ref"], corr))
        prow.append([p["Ref"], p["Val"], p["Package"], p["PosX"], p["PosY"], "%g" % rot, p["Side"]])
    write_csv(os.path.join(out, "%s_cpl_jlcpcb_rev_%s.csv" % (stem, REV)),
              ["Designator", "Val", "Package", "Mid X", "Mid Y", "Rotation", "Layer"], prow)
    on_board = {p["Ref"] for p in pos}

    run("sch", "export", "pdf", "-o", os.path.join(out, "%s_schematic_rev_%s.pdf" % (stem, REV)), *defs, sch)
    run("sch", "erc", "--format", "json", "--severity-all", "-o", os.path.join(out, "erc.json"), sch)
    run("pcb", "drc", "--format", "json", "--severity-all", "--schematic-parity",
        "-o", os.path.join(out, "drc.json"), pcb)
    d = json.load(io.open(os.path.join(out, "drc.json"), encoding="utf8"))
    e = json.load(io.open(os.path.join(out, "erc.json"), encoding="utf8"))
    errs = sum(1 for v in d["violations"] if v["severity"] == "error")
    lines.append("DRC: %d errors, %d warnings, %d unconnected, %d parity" % (
        errs, len(d["violations"]) - errs, len(d["unconnected_items"]),
        len(d.get("schematic_parity", []))))
    ev = [v for s in e["sheets"] for v in s["violations"]]
    lines.append("ERC: %d errors, %d warnings" % (
        sum(1 for v in ev if v["severity"] == "error"), sum(1 for v in ev if v["severity"] != "error")))

    front = sum(1 for r in prow if r[6] == "top")
    lines.append("placed by JLCPCB: %d parts in %d BOM lines (%d front, %d back)" % (
        len(prow), len(rows), front, len(prow) - front))
    dnp = sorted((r for r, i in info.items() if i["dnp"]), key=refkey)
    lines.append("DNP (not placed): %s" % (", ".join(dnp) or "none"))
    nolcsc = sorted((r for r, i in info.items() if not i["dnp"] and not i["lcsc"]), key=refkey)
    lines.append("NOT DNP AND NO LCSC NUMBER (check): %s" % (", ".join(
        "%s (%s)" % (r, info[r]["value"]) for r in nolcsc) or "none"))
    missing = sorted((r for r in placed if r not in on_board), key=refkey)
    lines.append("in the BOM but not in the placement file (check): %s" % (", ".join(missing) or "none"))
    lines.append("JLCPCB rotation corrections: %s" % (", ".join(corrected) or "none"))
    lines.append("JLCPCB position set to the pad centre: %s" % ("; ".join(moved) or "none"))
    for k, v in swaps.items():
        lines.append("exported BOM only: %s -> %s %s" % (k, BLUE_VALUE, v))
    with io.open(os.path.join(out, "summary.txt"), "w", encoding="utf8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines) + "\n")


def refkey(ref):
    head = ref.rstrip("0123456789")
    return head, int(ref[len(head):] or 0)


if __name__ == "__main__":
    root = os.path.abspath(sys.argv[1])
    for b in BOARDS:
        export(root, *b)
