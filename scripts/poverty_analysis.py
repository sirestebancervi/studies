"""Study 3: family poverty at ages 0-14 and self-employment at 25+ (plan: study3_childhood_poverty/).
Default: FAKE random outcome. --real reads the real outcome and runs only once (refuses if the output exists).
Unincorporated self-employment = ever self-employed and never incorporated (person-level operationalization;
the plan did not spell out the handling of people with both types)."""
import argparse, collections, csv, math, statistics as st
from pathlib import Path
from analysis import base, cargar
from logit import logistica, efectos_fijos

OUT = Path(__file__).resolve().parent.parent / "results"

def load_poverty():
    pov = collections.defaultdict(dict)
    for r in csv.DictReader(open(base.parent / "poverty.csv")):
        v = int(r["value"])
        if v in (0, 1):
            pov[r["id"]][int(r["year"])] = v
    return pov

def share(p, lo, hi):
    w = [v for y, v in p.items() if lo <= y <= hi]
    return (sum(w) / len(w), len(w)) if w else (None, 0)

def design(rows, pred):
    cols = [[1.0] * len(rows), [r[pred] for r in rows], [float(r["sexo"] == 2) for r in rows],
            [float(r["raza"] == 1) for r in rows], [float(r["raza"] == 2) for r in rows]]
    for key in ("nac", "orden", "educ", "afqt", "madre_propia", "rondas"):
        ok = [r[key] for r in rows if r[key] >= 0]
        m, s = st.mean(ok), st.pstdev(ok) or 1
        cols.append([(r[key] - m) / s if r[key] >= 0 else 0.0 for r in rows])
        miss = [float(r[key] < 0) for r in rows]
        if sum(miss) >= 20:
            cols.append(miss)
    cols = [c for j, c in enumerate(cols) if j == 0 or len(set(c)) > 1]
    return [list(r) for r in zip(*cols)]

def fit(rows, pred, y, weights=None):
    X = design(rows, pred)
    b, se = logistica(X, [r[y] for r in rows], [r["madre"] for r in rows], weights)
    return b[1], se[1]

def report(name, rows, pred="x", y="y", weights=None):
    b, se = fit(rows, pred, y, weights)
    p = math.erfc(abs(b / se) / math.sqrt(2))
    print(f"{name:46s} n={len(rows):5d} cases={sum(r[y] for r in rows):4d} OR={math.exp(b):.2f} "
          f"95%CI={math.exp(b - 1.96 * se):.2f}-{math.exp(b + 1.96 * se):.2f} p={p:.3f}")
    return p

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--real", action="store_true")
    a = ap.parse_args()
    mode = "real" if a.real else "trial"
    OUT.mkdir(exist_ok=True)
    outfile = OUT / f"study3_analysis_{mode}.txt"
    if a.real and outfile.exists():
        raise SystemExit("The real Study 3 analysis was already run; it runs only once.")
    pov = load_poverty()
    kids = [k for k in cargar(a.real, completo=True) if k["nac"] > 0]
    for k in kids:
        p = pov.get(k["madre"].split(".")[0], {})
        k["sh"], k["nobs"] = share(p, k["nac"], k["nac"] + 14)
        k["sh_e"], k["n_e"] = share(p, k["nac"], k["nac"] + 5)
        k["sh_l"], k["n_l"] = share(p, k["nac"] + 6, k["nac"] + 14)
        k["yunc"] = int(k["y"] == 1 and k["yinc"] == 0)
    exposed = [k for k in kids if k["nobs"] >= 5]
    for k in exposed:
        k["x"] = k["sh"] * 4          # per +25 percentage points
    adults = [k for k in exposed if k["seguido"]]
    lines = []
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        print("*** REAL RESULT ***" if a.real else "*** TRIAL: random fake outcome, meaningless ***")
        print(f"children with >=5 observed poverty years and adult data: {len(adults)}; mean share in poverty {st.mean(k['sh'] for k in adults):.2f}")
        p1 = report("H1 poverty -> incorporated self-employment", adults, y="yinc")
        p2 = report("H2 poverty -> unincorporated self-employment", adults, y="yunc")
        order = sorted([("H1", p1), ("H2", p2)], key=lambda t: t[1])
        holm = {order[0][0]: order[0][1] < .025, order[1][0]: order[1][1] < .05 and order[0][1] < .025}
        print(f"Holm (alpha .05): H1 {'CONFIRMED' if holm['H1'] else 'not confirmed'}; H2 {'CONFIRMED' if holm['H2'] else 'not confirmed'}")
        print("--- sensitivity ---")
        for y, lab in (("yinc", "incorporated"), ("yunc", "unincorporated")):
            report(f"{lab}: >= 8 observed years", [k for k in adults if k["nobs"] >= 8], y=y)
            report(f"{lab}: mother never self-employed 0-14", [k for k in adults if k["madre_propia"] == 0], y=y)
            allk = exposed
            X = design([dict(k, rondas=0) for k in allk], "x")  # rounds are defined only for followed people
            beta, _ = logistica(X, [int(k["seguido"]) for k in allk], [k["madre"] for k in allk])
            w = [1 + math.exp(-sum(b * v for b, v in zip(beta, x))) for x, k in zip(X, allk) if k["seguido"]]
            report(f"{lab}: IPW for adult follow-up", adults, y=y, weights=w)
            b, se, n = efectos_fijos([k["x"] for k in adults], [k[y] for k in adults], [k["madre"] for k in adults])
            print(f"{lab + ': between siblings (linear)':46s} n={n:5d} diff={b:+.4f} 95%CI={b - 1.96 * se:+.4f} to {b + 1.96 * se:+.4f}")
        print("--- exploratory windows (>= 2 observed years in the window) ---")
        for key, nk, lab in (("sh_e", "n_e", "ages 0-5"), ("sh_l", "n_l", "ages 6-14")):
            sub = [dict(k, x=k[key] * 4) for k in adults if k[nk] >= 2]
            for y, yl in (("yinc", "incorporated"), ("yunc", "unincorporated")):
                report(f"{yl}: exposure at {lab}", sub, y=y)
    text = buf.getvalue()
    print(text, end="")
    outfile.write_text(text)

if __name__ == "__main__":
    main()
