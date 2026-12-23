"""Check a JLCPCB placement file against the board: does each part land on its pads, the right way round?

    "C:\\Program Files\\KiCad\\10.0\\bin\\python.exe" check_jlcpcb_placement.py        (all boards, rev-A outputs)

For every placed part it takes JLCPCB's own footprint (jlcpcb_footprints.txt), puts it at the
position and rotation in the exported placement file, and compares its pads with the board's pads.
Polarized parts are compared pad number to pad number; resistors, ceramic capacitors, inductors
and fuses by shape only. A part fails when no pad set lands within TOL, or lands only at another
rotation; the rotation that would fit is printed, and the correction to put in export_fab.py.

Run it after every export and before every order. It does not replace JLCPCB's placement
preview: it trusts JLCPCB's footprint and pin names, and a 3D model can still differ.
A part whose LCSC number is not in jlcpcb_footprints.txt is reported as NO DATA: add its line.
"""
import csv, glob, math, os, sys
import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "rev-A")
TOL = 0.5  # mm, worst pad-centre distance accepted (footprints differ a little in pad pitch)

# Where JLCPCB numbers a pad differently from the KiCad footprint: JLCPCB pad -> KiCad pad,
# matched by pin function (JLCPCB's symbol pin names, read with the footprints).
RENUMBER = {
    "C510014": {"1": "2", "2": "1"},     # RUC002N05: JLCPCB 1=S 2=G 3=D; KiCad SOT-23 1=G 2=S 3=D
    "C42458855": {"2": "3", "3": "2"},   # green LED: JLCPCB 1=A, 2=centre pad, 3=far end; KiCad 1=A 2=K 3=thermal
    "C48586653": {"1": "2", "2": "1"},   # blue LED: JLCPCB 1=K 2=A; KiCad 1=A 2=K
}
IGNORE = {"C14289": {"2"},               # SOT-89: the tab pad is drawn as one pad in KiCad, centre differs
          "C461075": {"5"}}              # PowerDI3333-8: KiCad numbers the whole drain pad 5; JLCPCB 5 to 9
TOL_PART = {"C14289": 1.0}
BY_SHAPE_PREFIX = ("R", "L", "F")        # not polarized; C too unless it is an electrolytic

def load_jlc():
    d = {}
    for line in open(os.path.join(HERE, "jlcpcb_footprints.txt"), encoding="utf8"):
        if line.startswith("#") or not line.strip():
            continue
        lc, title, pads = line.rstrip("\n").split("|")
        d[lc] = (title, [(n, float(x), -float(y)) for n, x, y in (p.split(",") for p in pads.split(";"))])
    return d

def rot(x, y, deg):
    a = math.radians(deg)
    c, s = round(math.cos(a)), round(math.sin(a))
    return x * c - y * s, x * s + y * c

def check(folder, pcb, jlc):
    bom = glob.glob(os.path.join(folder, "*bom_jlcpcb*.csv"))[0]
    cpl = glob.glob(os.path.join(folder, "*cpl_jlcpcb*.csv"))[0]
    lcsc = {}
    for r in csv.DictReader(open(bom, encoding="utf8")):
        for ref in r["Designator"].split(","):
            lcsc[ref.strip()] = r["LCSC Part #"].strip()
    board = pcbnew.LoadBoard(pcb)
    bad = 0
    for row in sorted(csv.DictReader(open(cpl, encoding="utf8")), key=lambda r: r["Designator"]):
        ref = row["Designator"]; lc = lcsc.get(ref); f = board.FindFootprintByReference(ref)
        if lc is None:
            continue  # in the placement file but not in the BOM: JLCPCB does not place it
        if lc not in jlc or f is None:
            print("  NO DATA %-5s %s" % (ref, lc)); bad += 1; continue
        bottom = row["Layer"].lower().startswith("b")
        px, py, given = float(row["Mid X"]), float(row["Mid Y"]), float(row["Rotation"]) % 360
        layer = pcbnew.B_Cu if bottom else pcbnew.F_Cu
        K = []
        for p in f.Pads():
            if p.IsOnLayer(layer):
                x, y = p.GetPosition().x / 1e6 - px, -p.GetPosition().y / 1e6 - py
                K.append((p.GetNumber(), -x if bottom else x, y))  # a bottom part is seen from the bottom
        title, J = jlc[lc]
        ren = RENUMBER.get(lc, {}); ign = IGNORE.get(lc, set()); tol = TOL_PART.get(lc, TOL)
        J = [(ren.get(n, n), x, y) for n, x, y in J if n not in ign]
        K = [k for k in K if k[0] not in ign]
        electrolytic = title.startswith("CAP-SMD_BD")
        shape = ref.rstrip("0123456789") in BY_SHAPE_PREFIX or (ref[0] == "C" and not electrolytic)
        once = lambda S: {n for n in {n for n, _, _ in S} if n and sum(1 for m, _, _ in S if m == n) == 1}
        common = once(J) & once(K)
        if not shape and len(common) < 2:
            shape = True
        fits = []
        for th in (0, 90, 180, 270):
            JR = [(n,) + rot(x, y, th) for n, x, y in J]
            if shape:
                d = [min(math.hypot(kx - x, ky - y) for _, kx, ky in K) for _, x, y in JR]
            else:
                kd = {n: (x, y) for n, x, y in K if n in common}
                d = [math.hypot(kd[n][0] - x, kd[n][1] - y) for n, x, y in JR if n in common]
            fits.append((max(d), th))
        ok = [th for e, th in fits if e <= tol]
        if given in ok:
            continue
        bad += 1
        if ok:
            # correction as export_fab.py applies it: top = KiCad + corr; bottom = 180 - KiCad + corr
            print("  WRONG   %-5s %-10s %-6s file %3d, fits at %s (change the correction by %+d)  %s"
                  % (ref, lc, "bottom" if bottom else "top", given, "/".join(str(t) for t in ok), (ok[0] - given) % 360, title))
        else:
            e, th = min(fits)
            print("  NO FIT  %-5s %-10s %-6s file %3d, best %d with %.2f mm  %s" % (ref, lc, "bottom" if bottom else "top", given, th, e, title))
    return bad

if __name__ == "__main__":
    sys.path.insert(0, HERE)
    jlc = load_jlc()
    boards = {"controller": "controller/photoreactor_quad", "hub": "hub/photoreactor_hub",
              "led_module_green": "led_module/photoreactor_led_module", "led_module_blue": "led_module/photoreactor_led_module",
              "led_module_uv": "led_module_uv/photoreactor_led_module_uv"}
    total = 0
    for folder in sorted(glob.glob(os.path.join(OUT, "PHR-A-*"))):
        name = os.path.basename(folder).split("_revA_")[1]
        print(os.path.basename(folder))
        n = check(folder, os.path.join(HERE, "..", "designs", boards[name] + ".kicad_pcb"), jlc)
        print("  %s" % ("all placed parts land on their pads" if n == 0 else "%d part(s) to fix" % n))
        total += n
    sys.exit(1 if total else 0)
