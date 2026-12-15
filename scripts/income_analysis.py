"""Study 4: family income position at ages 0-14 and self-employment at 25+ (plan: study4_family_income/).
Default: FAKE random outcome. --real reads the real outcome and runs only once.
Exposure: mean within-year percentile of equivalized family income, per +25 percentile points.
Unincorporated = ever self-employed and never incorporated."""
import argparse, contextlib, io, math, statistics as st
from pathlib import Path
from analysis import cargar
from logit import logistica, efectos_fijos
from income_exposure import percentiles, exposure

OUT = Path(__file__).resolve().parent.parent / "results"
ALL_KEYS = ("nac", "orden", "educ", "afqt", "madre_propia", "rondas")

def design(rows, keys=ALL_KEYS):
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

def report(name, rows, y, keys=ALL_KEYS, weights=None):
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
    outfile = OUT / f"study4_analysis_{mode}.txt"
    if a.real and outfile.exists():
        raise SystemExit("The real Study 4 analysis was already run; it runs only once.")
    pct = percentiles()
    kids = [k for k in cargar(a.real, completo=True) if k["nac"] > 0]
    for k in kids:
        e, n = exposure(pct.get(k["madre"].split(".")[0], {}), k["nac"])
        k["e"], k["nobs"] = e, n
        k["yunc"] = int(k["y"] == 1 and k["yinc"] == 0)
    exposed = [dict(k, x=k["e"] / 25) for k in kids if k["nobs"] >= 5]
    adults = [k for k in exposed if k["seguido"]]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        print("*** REAL RESULT ***" if a.real else "*** TRIAL: random fake outcome, meaningless ***")
        print(f"children with >=5 observed income years and adult data: {len(adults)}; mean percentile {st.mean(k['e'] for k in adults):.1f}")
        p1 = report("H1 income position -> incorporated (confirmatory)", adults, "yinc")
        print(f"H1 two-sided alpha .05: {'CONFIRMED' if p1 < .05 else 'not confirmed'}")
        report("Secondary: income position -> unincorporated", adults, "yunc")
        print("--- sensitivity ---")
        for y, lab in (("yinc", "incorporated"), ("yunc", "unincorporated")):
            report(f"{lab}: without mother's education and AFQT", adults, y, keys=("nac", "orden", "madre_propia", "rondas"))
            report(f"{lab}: >= 8 observed years", [k for k in adults if k["nobs"] >= 8], y)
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
