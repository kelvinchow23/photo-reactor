"""Generate the build documents in 03_build_package/ from their sources in 02_design/.

One build document per assembly (SOP-006 section 4, SOP-004 section 9):
  <PN>_assembly_instructions_rev_<X>.pdf   the instruction
  <PN>-A01_bom_rev_<X>.csv                 BOM, from 02_design/<PN>_*/bom.csv
  <PN>-A02_make_files_rev_<X>.zip          make files listed in steps.json "make_files", with a README
  <PN>-A03_test_rev_<X>.pdf                incoming, in-process and final checks, and tests
  <PN>-A04_traveller_rev_<X>.pdf and .csv  one per unit (only if the assembly has in-house steps)

Source per assembly: 02_design/<PN>_<name>/steps.json and bom.csv. Pictures: a step names
either an image file (relative to the assembly folder) or a board drawing
{"board": <kicad_pcb>, "side": "top"|"bottom", "highlight": {"REF": "callout"}}, drawn here
from the board file. Test procedures named in "tests" are read from 02_design/test_procedures/.

Run with KiCad's Python (it has pcbnew for the board drawings):
  "C:/Program Files/KiCad/10.0/bin/python.exe" tools/build_docs.py PHR-A-0001 [PHR-A-0002 ...]
Each PDF is printed by Microsoft Edge (headless).
"""
import csv, html, io, json, os, subprocess, sys, zipfile, glob, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "03_build_package")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
TMP = os.path.join(os.environ.get("TEMP", "/tmp"), "phr_build_docs")

CSS = """
@page { size: A4; margin: 14mm 12mm; }
body { font-family: Arial, Helvetica, sans-serif; font-size: 10pt; color: #111; }
h1 { font-size: 16pt; margin: 0 0 4mm 0; } h2 { font-size: 12.5pt; margin: 6mm 0 2mm 0; }
h3 { font-size: 11pt; margin: 4mm 0 1.5mm 0; }
table { border-collapse: collapse; width: 100%; margin: 1mm 0 3mm 0; }
td, th { border: 0.3mm solid #888; padding: 1.2mm 1.6mm; vertical-align: top; text-align: left; }
th { background: #eee; }
table.tb td { font-size: 8.5pt; } table.tb td.k { width: 26mm; background: #f4f4f4; font-weight: bold; }
.step { page-break-inside: avoid; border: 0.4mm solid #333; padding: 2mm 3mm; margin: 0 0 4mm 0; }
.num { display: inline-block; font-size: 20pt; font-weight: bold; width: 12mm; }
.stitle { font-size: 13pt; font-weight: bold; }
.box { border: 0.3mm solid #999; padding: 1mm 2mm; margin: 1.5mm 0; background: #fafafa; }
.check { color: #a00; font-weight: bold; }
.note { font-style: italic; }
img, svg.pic { max-width: 100%; max-height: 120mm; display: block; margin: 2mm auto; }
.cover img { max-height: 150mm; }
.pb { page-break-before: always; }
td.blank { width: 14mm; } td.wide { width: 40mm; }
.small { font-size: 8.5pt; color: #444; }
"""

def esc(s):
    return html.escape(str(s if s is not None else ""))

def git_commit(paths):
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%h %cd", "--date=short", "--"] + paths,
                             cwd=ROOT, capture_output=True, text=True).stdout.strip()
        return out or "not committed"
    except Exception:
        return "unknown"

def title_block(sd, doc_no, title):
    rows = [("Title", title), ("Document", doc_no), ("Revision", sd["rev"]),
            ("Assembly", "%s %s" % (sd["assembly"], sd["title"])), ("Status", sd["status"]),
            ("Date", sd["date"]), ("Approval", sd.get("approval") or "not approved"),
            ("Design source", sd["design_source"])]
    return "<table class='tb'>" + "".join(
        "<tr><td class='k'>%s</td><td>%s</td></tr>" % (esc(k), esc(v)) for k, v in rows) + "</table>"

def board_svg(pcb, side="top", highlight=None, show_refs=None):
    """Plan view of a board, parts as outlines, highlighted parts filled, with callout bubbles."""
    import pcbnew
    highlight = highlight or {}
    show_refs = set(show_refs or [])
    b = pcbnew.LoadBoard(os.path.join(ROOT, pcb))
    bb = b.GetBoardEdgesBoundingBox()
    x0, y0, w, h = bb.GetLeft() / 1e6, bb.GetTop() / 1e6, bb.GetWidth() / 1e6, bb.GetHeight() / 1e6
    m = 8.0
    want = pcbnew.F_Cu if side == "top" else pcbnew.B_Cu
    def X(x):
        return (x - x0) if side == "top" else (x0 + w - x)
    parts = []
    for fp in b.GetFootprints():
        on_side = fp.GetLayer() == want
        th = any(p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH for p in fp.Pads())
        ref = fp.GetReference()
        if not (on_side or th or ref in highlight):
            continue
        r = fp.GetBoundingBox(False)
        xa, xb = sorted((X(r.GetLeft() / 1e6), X(r.GetRight() / 1e6)))
        ya, yb = r.GetTop() / 1e6 - y0, r.GetBottom() / 1e6 - y0
        hl = ref in highlight
        fill = "#ffb3b3" if hl else ("#e8e8e8" if on_side else "none")
        stroke = "#c00000" if hl else "#777"
        dash = "" if on_side or hl else " stroke-dasharray='0.6,0.6'"
        parts.append("<rect x='%.2f' y='%.2f' width='%.2f' height='%.2f' fill='%s' stroke='%s' "
                     "stroke-width='%s'%s/>" % (xa, ya, xb - xa, yb - ya, fill, stroke,
                                               "0.5" if hl else "0.15", dash))
        if hl or ref in show_refs:
            parts.append("<text x='%.2f' y='%.2f' font-size='2.2' text-anchor='middle' fill='#000'>%s"
                         "</text>" % ((xa + xb) / 2, (ya + yb) / 2 + 0.8, esc(ref)))
    bubbles = []
    for ref, call in highlight.items():
        fp = b.FindFootprintByReference(ref)
        if fp is None or not call:
            continue
        r = fp.GetBoundingBox(False)
        cx = (X(r.GetLeft() / 1e6) + X(r.GetRight() / 1e6)) / 2
        cy = r.GetTop() / 1e6 - y0
        bx = cx
        by = -m / 2 - 0.5
        bubbles.append("<line x1='%.2f' y1='%.2f' x2='%.2f' y2='%.2f' stroke='#c00000' stroke-width='0.3'/>"
                       "<circle cx='%.2f' cy='%.2f' r='3' fill='#fff' stroke='#c00000' stroke-width='0.4'/>"
                       "<text x='%.2f' y='%.2f' font-size='2.6' font-weight='bold' text-anchor='middle'>%s</text>"
                       % (cx, cy, bx, by + 3, bx, by, bx, by + 0.9, esc(call)))
    vb = "%.1f %.1f %.1f %.1f" % (-m, -m - 4, w + 2 * m, h + 2 * m)
    label = "Top side" if side == "top" else "Bottom side (seen from below)"
    return ("<svg class='pic' xmlns='http://www.w3.org/2000/svg' viewBox='%s' "
            "style='width:100%%;max-height:110mm'>"
            "<rect x='0' y='0' width='%.2f' height='%.2f' fill='#f6fbf6' stroke='#060' stroke-width='0.5'/>%s%s"
            "</svg><p class='small' style='text-align:center'>%s, %.0f x %.0f mm. Grey: parts on this side;"
            " dashed: through-hole parts on the other side; red: this step.</p>"
            % (vb, w, h, "".join(parts), "".join(bubbles), label, w, h))

def picture(sd, folder, pic):
    if not pic:
        return ""
    if isinstance(pic, dict):
        return board_svg(pic["board"], pic.get("side", "top"), pic.get("highlight"), pic.get("refs"))
    path = os.path.join(folder, pic)
    return "<img src='file:///%s'/>" % path.replace("\\", "/")

def print_pdf(html_text, pdf):
    os.makedirs(TMP, exist_ok=True)
    src = os.path.join(TMP, os.path.basename(pdf) + ".html")
    io.open(src, "w", encoding="utf8").write(html_text)
    subprocess.run([EDGE, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    "--print-to-pdf=" + pdf, "file:///" + src.replace("\\", "/")],
                   capture_output=True, timeout=120)
    if not os.path.exists(pdf):
        raise SystemExit("PDF not written: " + pdf)

def page(title, body):
    return ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>%s</title><style>%s</style>"
            "</head><body>%s</body></html>" % (esc(title), CSS, body))

def ul(items):
    return "<ul>" + "".join("<li>%s</li>" % esc(i) for i in items) + "</ul>" if items else ""

def instruction(sd, folder, base):
    pn, rev = sd["assembly"], sd["rev"]
    b = ["<h1>%s %s: assembly instruction</h1>" % (esc(pn), esc(sd["title"])),
         title_block(sd, pn, "Assembly instruction")]
    b.append("<h2>Appendices</h2>" + ul(["%s: %s" % (k, v) for k, v in sd["appendices"].items()]))
    b.append("<div class='cover'>%s</div>" % picture(sd, folder, sd.get("cover")))
    b.append("<p>%s</p>" % esc(sd.get("overview", "")))
    b.append("<h2 class='pb'>Parts</h2><table><tr><th>Callout</th><th>Part</th><th>Qty</th><th>PN</th></tr>%s</table>"
             % "".join("<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>"
                       % (esc(p["callout"]), esc(p["label"]), esc(p["qty"]), esc(p.get("pn", "")))
                       for p in sd.get("parts", [])))
    bys = sd.get("before_you_start", {})
    b.append("<h2>Before you start</h2>")
    for k in ("tools", "consumables", "safety"):
        if bys.get(k):
            b.append("<h3>%s</h3>%s" % (k.capitalize(), ul(bys[k])))
    if not sd.get("steps"):
        b.append("<h2>Steps</h2><p>%s</p>" % esc(sd.get("no_steps", "No in-house steps.")))
    for i, st in enumerate(sd.get("steps", []), 1):
        s = ["<div class='step'><span class='num'>%d</span><span class='stitle'>%s</span>" % (i, esc(st["title"]))]
        if st.get("parts"):
            s.append("<div class='box'><b>Parts:</b> %s</div>" % esc(st["parts"]))
        if st.get("tools"):
            s.append("<div class='box'><b>Tools:</b> %s</div>" % esc(st["tools"]))
        s.append(picture(sd, folder, st.get("picture")))
        s.append(ul(st.get("do", [])))
        if st.get("setting"):
            s.append("<p><b>Setting:</b> %s</p>" % esc(st["setting"]))
        if st.get("check"):
            s.append("<p class='check'>Check: %s</p>" % esc(st["check"]))
        for n in st.get("notes", [])[:2]:
            s.append("<p class='note'>%s</p>" % esc(n))
        s.append("</div>")
        b.append("".join(s))
    if sd.get("final_checks"):
        b.append("<h2>Final checks</h2>" + ul(["[ ] " + c for c in sd["final_checks"]]))
    b.append("<h2>Record</h2><p>Build each unit on the traveller (A04) and keep it in "
             "builds/B00n/. Note any step that could not be followed as written; a correction is "
             "a redline (02_design/build_document/redlines.csv).</p>")
    print_pdf(page(pn + " instruction", "".join(b)), os.path.join(OUT, base + "_assembly_instructions_rev_%s.pdf" % rev))

def a03(sd, folder):
    pn, rev = sd["assembly"], sd["rev"]
    b = ["<h1>%s-A03 Inspection and test</h1>" % esc(pn), title_block(sd, pn + "-A03", "A03 Inspection and test")]
    b.append("<p>On a fail: mark it, write what was seen, stop work on that unit or part, and tell "
             "the quality lead, who raises a nonconformance (SOP-008).</p>")
    if sd.get("incoming_checks"):
        b.append("<h2>1. Incoming inspection (per delivery)</h2><table><tr><th>#</th><th>Check</th>"
                 "<th>Method</th><th>Criterion</th><th>Sample</th></tr>%s</table>" % "".join(
                     "<tr><td>I%d</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>"
                     % (i, esc(c["check"]), esc(c["method"]), esc(c["criterion"]), esc(c.get("sample", "all")))
                     for i, c in enumerate(sd["incoming_checks"], 1)))
    inproc = [(i, st) for i, st in enumerate(sd.get("steps", []), 1) if st.get("check")]
    if inproc:
        b.append("<h2>2. In-process checks (in the instruction)</h2><table><tr><th>Step</th><th>Check</th></tr>%s</table>"
                 % "".join("<tr><td>%d %s</td><td>%s</td></tr>" % (i, esc(st["title"]), esc(st["check"])) for i, st in inproc))
    if sd.get("final_checks"):
        b.append("<h2>3. Final checks</h2>" + ul(sd["final_checks"]))
    tests = sd.get("tests", [])
    if tests:
        b.append("<h2>4. Tests</h2><table><tr><th>ID</th><th>Brief</th><th>Verifies</th></tr>%s</table>"
                 % "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % (esc(t["id"]), esc(t["brief"]), esc(", ".join(t.get("verifies", []))))
                           for t in tests))
        for t in tests:
            b.append("<h3 class='pb'>%s %s</h3>" % (esc(t["id"]), esc(t["brief"])))
            if t.get("equipment"):
                b.append("<p><b>Equipment:</b> %s</p>" % esc(t["equipment"]))
            if t.get("setup"):
                b.append("<p><b>Setup:</b> %s</p>" % esc(t["setup"]))
            b.append("<table><tr><th>Step</th><th>Do and measure</th><th>Limit</th><th>Checks</th></tr>%s</table>"
                     % "".join("<tr><td>%s.%d</td><td>%s</td><td>%s</td><td>%s</td></tr>"
                               % (esc(t["id"]), j, esc(s["do"]), esc(s.get("limit", "")), esc(s.get("checks", "")))
                               for j, s in enumerate(t["steps"], 1)))
            for n in t.get("notes", []):
                b.append("<p class='note'>%s</p>" % esc(n))
    print_pdf(page(pn + " A03", "".join(b)), os.path.join(OUT, "%s-A03_test_rev_%s.pdf" % (pn, rev)))

def a04(sd):
    pn, rev = sd["assembly"], sd["rev"]
    rows = []
    for i, st in enumerate(sd.get("steps", []), 1):
        if st.get("check"):
            rows.append(("Step %d" % i, st["title"] + ": " + st["check"]))
    for j, c in enumerate(sd.get("final_checks", []), 1):
        rows.append(("Final %d" % j, c))
    for t in sd.get("tests", []):
        rows.append((t["id"], t["brief"]))
    with io.open(os.path.join(OUT, "%s-A04_traveller_rev_%s.csv" % (pn, rev)), "w", encoding="utf8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["item", "check", "pass_fail", "initials", "date", "comments", "nc"])
        for r in rows:
            w.writerow([r[0], r[1], "", "", "", "", ""])
    head = ("<table class='tb'><tr><td class='k'>Serial number</td><td>%s-______</td></tr>"
            "<tr><td class='k'>Build</td><td>B____ (B001 is the first build of this revision)</td></tr>"
            "<tr><td class='k'>Built from</td><td>git commit ________ &nbsp; CAD version ____________"
            " (copy from the A01 title block and git log)</td></tr>"
            "<tr><td class='k'>Assembler, date</td><td></td></tr></table>" % esc(pn))
    tab = ("<table><tr><th>Item</th><th>Check</th><th>Pass / fail</th><th>Initials</th><th>Date</th>"
           "<th>Comments</th><th>NC</th></tr>%s</table>" % "".join(
               "<tr><td>%s</td><td>%s</td><td class='blank'></td><td class='blank'></td><td class='blank'></td>"
               "<td class='wide'></td><td class='blank'></td></tr>" % (esc(a), esc(c)) for a, c in rows))
    b = ["<h1>%s-A04 Build traveller (one per unit)</h1>" % esc(pn), title_block(sd, pn + "-A04", "A04 Build traveller"), head,
         "<p>On a fail: mark it, write what was seen, stop work on this unit, tell the quality lead (NC, SOP-008).</p>",
         tab, "<h2>Notes and photos</h2><div style='height:45mm;border:0.3mm solid #888'></div>",
         "<h2>Build complete</h2><p>Signature ____________________ &nbsp; Date ____________</p>"]
    print_pdf(page(pn + " A04", "".join(b)), os.path.join(OUT, "%s-A04_traveller_rev_%s.pdf" % (pn, rev)))

def a01(sd, folder):
    pn, rev = sd["assembly"], sd["rev"]
    src = os.path.join(folder, "bom.csv")
    dst = os.path.join(OUT, "%s-A01_bom_rev_%s.csv" % (pn, rev))
    io.open(dst, "w", encoding="utf8", newline="").write(io.open(src, encoding="utf8").read())

def a02(sd):
    pn, rev = sd["assembly"], sd["rev"]
    mf = sd.get("make_files")
    if not mf:
        return
    dst = os.path.join(OUT, "%s-A02_make_files_rev_%s.zip" % (pn, rev))
    lines = ["# %s-A02 Make files, rev %s" % (pn, rev), "",
             "Assembly: %s %s. Status: %s. Date: %s." % (pn, sd["title"], sd["status"], sd["date"]),
             "Design source: %s." % sd["design_source"], ""]
    lines += mf.get("readme", [])
    lines += ["", "## Files", ""]
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for entry in mf["files"]:
            for path in sorted(glob.glob(os.path.join(ROOT, entry["src"]))):
                rel = os.path.relpath(path, ROOT).replace("\\", "/")
                arc = entry.get("dir", "") + os.path.basename(path)
                z.write(path, arc)
                lines.append("- `%s`: %s (from `%s`, %s)" % (arc, entry.get("what", ""), rel, git_commit([rel])))
        z.writestr("README.md", "\n".join(lines) + "\n")

def run(pn):
    folder = glob.glob(os.path.join(ROOT, "02_design", pn + "_*"))[0]
    sd = json.load(io.open(os.path.join(folder, "steps.json"), encoding="utf8"))
    sd["tests"] = [json.load(io.open(os.path.join(ROOT, "02_design", "test_procedures", t + ".json"), encoding="utf8"))
                   if isinstance(t, str) else t for t in sd.get("tests", [])]
    base = pn
    a01(sd, folder)
    a02(sd)
    instruction(sd, folder, base)
    a03(sd, folder)
    if sd.get("steps"):
        a04(sd)
    print("done", pn)

if __name__ == "__main__":
    for pn in sys.argv[1:]:
        run(pn)
