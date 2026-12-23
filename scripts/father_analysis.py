"""Study 5: father absence at ages 0-14 and self-employment at 25+ (plan: study5_father_absence/).
Default: FAKE random outcome. --real reads the real outcome and runs only once.
Exposure: share of HOME assessments (child aged 0-14) coded 'father absent', at least 2 assessments, per +25 pp."""
import argparse, collections, contextlib, csv, io, math, re, statistics as st
from pathlib import Path
from analysis import base, fila, cargar
from logit import logistica, efectos_fijos
from income_exposure import percentiles, exposure

OUT = Path(__file__).resolve().parent.parent / "results"
KEYS = ("nac", "orden", "educ", "afqt", "madre_propia", "rondas", "inc")

def father_status(adults):
    V = [(r.replace(".", ""), int(a), d) for r, a, d in
         (m.groups() for m in map(fila.match, open(f"{base}.sdf", encoding="latin-1")) if m) if a.isdigit()]
    EVER = [(r, a) for r, a, d in V if re.match(r"HOME PART [CD].*DOES CHILD EVER SEE FATHER", d)]
    TYPE = [(r, a) for r, a, d in V if re.match(r"HOME PART [A-D].*IS FATHER BIOLOGICAL, STEP-, OR FATHER-FIGURE", d)]
    status = {}
    with open(f"{base}.csv", newline="") as f:
        reader = csv.reader(f)
        ix = {c: i for i, c in enumerate(next(reader))}
        for x in reader:
            cid = x[ix["C0000100"]].split(".")[0]
            if cid not in adults: continue
            nac = adults[cid]["nac"]; s = {}
            for ref, yr in EVER:
                v = int(float(x[ix[ref]]))
                if v in (0, 1) and 0 <= yr - nac <= 14:
                    s[yr] = "absent" if v == 0 else s.get(yr, "present")
            for ref, yr in TYPE:
                v = int(float(x[ix[ref]]))
                if v in (1, 2, 3, 4) and 0 <= yr - nac <= 14:
                    s[yr] = "absent" if (v == 4 or s.get(yr) == "absent") else "present"
            if s: status[cid] = s
    return status

def design(rows, keys=KEYS):
    cols = [[1.0] * len(rows), [r["x"] for r in rows], [float(r["sexo"] == 2) for r in rows],
            [float(r["raza"] == 1) for r in rows], [float(r["raza"] == 2) for r in rows]]
    for key in keys:
        ok = [r[key] for r in rows if r[key] >= 0]
        m, s = st.mean(ok), st.pstdev(ok) or 1
        cols.append([(r[key] - m) / s if r[key] >= 0 else 0.0 for r in rows])
        miss = [float(r[key] < 0) for r in rows]
        if sum(miss) >= 20:
            cols.append(miss)
    cols = [c for j, c in enumerate(cols) if j == 0 or len(set(c)) > 1]
    return [list(r) for r in zip(*cols)]

def report(name, rows, y, keys=KEYS, weights=None):
    b, se = logistica(design(rows, keys), [r[y] for r in rows], [r["madre"] for r in rows], weights)
    b, se = b[1], se[1]
    p = math.erfc(abs(b / se) / math.sqrt(2))
    print(f"{name:46s} n={len(rows):5d} cases={sum(r[y] for r in rows):4d} OR={math.exp(b):.2f} "
          f"95%CI={math.exp(b - 1.96 * se):.2f}-{math.exp(b + 1.96 * se):.2f} p={p:.3f}")
    return p

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--real", action="store_true")
    a = ap.parse_args()
    mode = "real" if a.real else "trial"
    OUT.mkdir(exist_ok=True)
    outfile = OUT / f"study5_analysis_{mode}.txt"
    if a.real and outfile.exists():
        raise SystemExit("The real Study 5 analysis was already run; it runs only once.")
    pct = percentiles()
    kids = [k for k in cargar(a.real, completo=True) if k["nac"] > 0]
    by_id = {k["id"]: k for k in kids}
    status = father_status(by_id)  # all children, so the follow-up model has non-followed children
    for k in kids:
        e, n = exposure(pct.get(k["madre"].split(".")[0], {}), k["nac"])
        k["inc"] = e if n >= 5 else -1
        k["yunc"] = int(k["y"] == 1 and k["yinc"] == 0)
        s = status.get(k["id"], {})
        k["nass"] = len(s)
        k["x"] = 4 * sum(v == "absent" for v in s.values()) / len(s) if s else None
    exposed = [k for k in kids if k["nass"] >= 2]
    adults = [k for k in exposed if k["seguido"]]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        print("*** REAL RESULT ***" if a.real else "*** TRIAL: random fake outcome, meaningless ***")
        print(f"children with >=2 father-status assessments and adult data: {len(adults)}; mean share absent {st.mean(k['x'] for k in adults) / 4:.3f}")
        p1 = report("H1 father absence -> any self-employment", adults, "y")
        p2 = report("H2 father absence -> incorporated", adults, "yinc")
        o = sorted([("H1", p1), ("H2", p2)], key=lambda t: t[1])
        holm = {o[0][0]: o[0][1] < .025, o[1][0]: o[1][1] < .05 and o[0][1] < .025}
        print(f"Holm (alpha .05): H1 {'CONFIRMED' if holm['H1'] else 'not confirmed'}; H2 {'CONFIRMED' if holm['H2'] else 'not confirmed'}")
        print("--- sensitivity ---")
        for y, lab in (("y", "any"), ("yinc", "incorporated")):
            report(f"{lab}: without family income covariate", adults, y, keys=KEYS[:-1])
            report(f"{lab}: >= 3 assessments", [k for k in adults if k["nass"] >= 3], y)
            report(f"{lab}: mother never self-employed 0-14", [k for k in adults if k["madre_propia"] == 0], y)
            Xs = design([dict(k, rondas=0) for k in exposed])
            beta, _ = logistica(Xs, [int(k["seguido"]) for k in exposed], [k["madre"] for k in exposed])
            w = [1 + math.exp(-sum(b * v for b, v in zip(beta, x))) for x, k in zip(Xs, exposed) if k["seguido"]]
            report(f"{lab}: IPW for adult follow-up", adults, y, weights=w)
            b, se, n = efectos_fijos([k["x"] for k in adults], [k[y] for k in adults], [k["madre"] for k in adults])
            print(f"{lab + ': between siblings (linear)':46s} n={n:5d} diff={b:+.4f} 95%CI={b - 1.96 * se:+.4f} to {b + 1.96 * se:+.4f}")
    text = buf.getvalue()
    print(text, end="")
    outfile.write_text(text)

if __name__ == "__main__":
    main()
