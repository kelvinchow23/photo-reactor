"""Export draft fabrication files for the rev A boards (JLCPCB).

Usage: python export_fab.py <output folder>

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

# name, folder, project, layers, text variables, LCSC swaps (reference -> number), note
BOARDS = [
    ("controller", "controller", "photoreactor_quad", CU4 + BOTH, {}, {},
     "4-layer FR-4 1.6 mm. J1 (barrel jack) and A21 (Pi socket) are DNP: fitted by hand."),
    ("hub", "hub", "photoreactor_hub", CU4 + BOTH, {}, {},
     "4-layer FR-4 1.6 mm, parts on both sides (Standard PCBA). U5 is fitted by hand, after J4."),
    ("led_module_green", "led_module", "photoreactor_led_module", TOP,
     {"LED_VARIANT": "GREEN 520-530nm"}, {},
     "Single-layer aluminium. Green variant (variants.csv)."),
    ("led_module_blue", "led_module", "photoreactor_led_module", TOP,
     {"LED_VARIANT": "BLUE 455-470nm"}, {"D1": "C48586653", "D2": "C48586653"},
     "Single-layer aluminium. Blue variant: LED number and value from variants.csv, "
     "changed in the exported BOM only."),
    ("led_module_uv", "led_module_uv", "photoreactor_led_module_uv", TOP, {}, {},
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


def export(out_root, name, folder, project, layers, variables, swaps, note):
    pcb = os.path.join(DESIGNS, folder, project + ".kicad_pcb")
    sch = os.path.join(DESIGNS, folder, project + ".kicad_sch")
    out = os.path.join(out_root, name)
    gdir = os.path.join(out, "gerbers")
    os.makedirs(gdir, exist_ok=True)
    lines = [name, note, ""]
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
    zpath = os.path.join(out, name + "_gerbers.zip")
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
    write_csv(os.path.join(out, name + "_bom_jlcpcb.csv"),
              ["Comment", "Designator", "Footprint", "LCSC Part #"], rows)

    # Placement file from KiCad's own export, JLCPCB column names, placed parts only.
    raw = os.path.join(out, "_pos_raw.csv")
    run("pcb", "export", "pos", "-o", raw, "--format", "csv", "--units", "mm", "--side", "both",
        "--exclude-dnp", pcb)
    pos = read_csv(raw)
    os.remove(raw)
    prow = [[p["Ref"], p["Val"], p["Package"], p["PosX"], p["PosY"], p["Rot"], p["Side"]]
            for p in pos if p["Ref"] in placed]
    write_csv(os.path.join(out, name + "_cpl_jlcpcb.csv"),
              ["Designator", "Val", "Package", "Mid X", "Mid Y", "Rotation", "Layer"], prow)
    on_board = {p["Ref"] for p in pos}

    run("sch", "export", "pdf", "-o", os.path.join(out, name + "_schematic.pdf"), *defs, sch)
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
