"""Análisis prerregistrado. Por defecto usa un resultado INVENTADO al azar.
El empleo por cuenta propia real solo se lee con --real (usar después de registrar el plan)."""
import argparse, collections, csv, math, random, re, statistics as st
from pathlib import Path
from logit import logistica, efectos_fijos

base = Path(__file__).resolve().parent.parent / "data" / "nlscya_all_1979-2020"
fila = re.compile(r"^([A-Z]\d{5}\.\d{2})\s+(\d{4}|XRND)\s+(.*?)\s+\S+\s*$")
ITEMS = {"extranos": r"STRANGERS", "animales": r"DOGS/CATS", "medico": r"DOCTOR", "separacion": r"MOM LEAVES"}

def trabajo(d):
    m = re.search(r"JOB ?#? ?(\d+)", d)
    return int(m.group(1)) if m else "ultimo"

def cargar(real, completo=False):
    V = [(r.replace(".", ""), a, d) for r, a, d in
         (m.groups() for m in map(fila.match, open(f"{base}.sdf", encoding="latin-1")) if m)]
    with open(f"{base}.csv", newline="") as f:
        lector = csv.reader(f)
        ix = {c: i for i, c in enumerate(next(lector))}
        temp = [(ix[r], int(a), "0-11" if "(0-11" in d else "12-23", k) for r, a, d in V
                for k, p in ITEMS.items() if re.match(r"TEMPERAMENT \((0-11|12-23) MONTHS\).*" + p, d)]
        clase = [(ix[r], int(a), trabajo(d)) for r, a, d in V if r[0] == "Y" and d.startswith("CLASS OF WORKER")]
        inc = [(ix[r], int(a), trabajo(d)) for r, a, d in V if r[0] == "Y" and d.startswith("BUSINESS INCORPORATED")]
        educ = [ix[r] for r, a, d in V if d.startswith("HIGHEST GRADE COMPLETED BY MOTHER")]
        terq = [ix[r] for r, a, d in V if d.endswith("HEADSTRONG STANDARD SCORE - ALL CHILDREN")]
        with open(base.parent / "mother.csv", newline="") as g:
            madres = {m["id"]: m for m in csv.DictReader(g)}
        filas = []
        for x in lector:
            n = lambda col: int(float(x[col]))
            c = lambda ref: n(ix[ref])
            nac = c("C0005700")
            medidas = {(a, b, k): n(i) for i, a, b, k in temp if 1 <= n(i) <= 5}
            hs = [n(i) for i in terq if n(i) >= 0]
            if not completo and not hs and not any(k == "extranos" for _, _, k in medidas):
                continue
            adultos = [(a, j, n(i)) for i, a, j in clase if nac > 0 and a - nac >= 25 and n(i) > 0]
            f_ = dict(id=x[ix["C0000100"]].split(".")[0], medidas=medidas, t=st.mean(hs) if hs else None, madre=x[ix["C0000200"]], nac=nac, sexo=c("C0005400"), raza=c("C0005300"),
                      orden=c("C0005800"), semanas=c("C0328000"), peso=c("C0328600"),
                      educ=max([n(i) for i in educ if 0 <= n(i) <= 20], default=-1),
                      seguido=bool(adultos), rondas=len({a for a, _, _ in adultos}))
            if real:
                propios = {(a, j) for a, j, v in adultos if v == 4}
                f_["y"] = int(bool(propios))
                f_["y2"] = int(len({a for a, _ in propios}) >= 2)
                f_["yinc"] = int(any(n(i) == 1 and (a, j) in propios for i, a, j in inc))
            m = madres.get(f_["madre"].split(".")[0])
            anios = lambda k: {int(v) for v in m[k].split()} if m else set()
            ninez = set(range(nac, nac + 15))
            f_["madre_propia"] = int(bool(anios("anios_propia") & ninez)) if anios("anios_con_dato") & ninez else -1
            f_["afqt"] = int(m["afqt"]) if m and int(m["afqt"]) >= 0 else -1
            filas.append(f_)
    if not real:
        azar = random.Random(1)
        for f_ in filas:
            f_["y"] = int(azar.random() < .10); f_["y2"] = int(f_["y"] and azar.random() < .5)
            f_["yinc"] = int(f_["y"] and azar.random() < .3)
    return filas

def estandarizar(filas):
    ref = collections.defaultdict(list)
    for f in filas:
        for clave, v in f["medidas"].items():
            ref[clave].append(v)
    par = {k: (st.mean(v), st.pstdev(v) or 1) for k, v in ref.items()}
    for f in filas:
        z = lambda items: [(v - par[k][0]) / par[k][1] for k, v in f["medidas"].items() if k[2] in items]
        f["x"] = st.mean(z({"extranos"})) if z({"extranos"}) else None
        f["x4"] = st.mean(z(set(ITEMS))) if f["x"] is not None else None
    for clave in ("t", "x", "x4"):
        v = [f[clave] for f in filas if f[clave] is not None]
        m, s = st.mean(v), st.pstdev(v)
        for f in filas:
            if f[clave] is not None:
                f[clave] = (f[clave] - m) / s

def matriz(filas, pred):
    cols = [[1.0] * len(filas), [f[pred] for f in filas],
            [float(f["sexo"] == 2) for f in filas],
            [float(f["raza"] == 1) for f in filas], [float(f["raza"] == 2) for f in filas]]
    for clave in ("nac", "orden", "semanas", "peso", "educ", "afqt", "madre_propia", "rondas"):
        validos = [f[clave] for f in filas if f[clave] >= 0]
        m, s = st.mean(validos), st.pstdev(validos) or 1
        cols.append([(f[clave] - m) / s if f[clave] >= 0 else 0.0 for f in filas])
        falta = [float(f[clave] < 0) for f in filas]
        if sum(falta) >= 20:
            cols.append(falta)
    cols = [c for j, c in enumerate(cols) if j == 0 or len(set(c)) > 1]  # p. ej. sexo dentro de un solo sexo
    return [list(r) for r in zip(*cols)]

def informar(nombre, filas, pred="t", y="y", pesos=None, interaccion=False):
    X = matriz(filas, pred)
    if interaccion:  # columna 1 = predictor, columna 2 = mujer
        X = [r + [r[1] * r[2]] for r in X]
    b, se = logistica(X, [f[y] for f in filas], [f["madre"] for f in filas], pesos)
    j = len(b) - 1 if interaccion else 1
    b, se = b[j], se[j]
    ic = lambda z: f"{math.exp(b - z * se):.2f}-{math.exp(b + z * se):.2f}"
    equiv = math.exp(b - 1.645 * se) > .83 and math.exp(b + 1.645 * se) < 1.20
    print(f"{nombre:34s} n={len(filas)} casos={sum(f[y] for f in filas):4d} OR={math.exp(b):.2f} "
          f"IC95={ic(1.96)} IC90={ic(1.645)} p={math.erfc(abs(b / se) / math.sqrt(2)):.3f} equivalencia={'sí' if equiv else 'no'}")

def pesos_seguimiento(todos, pred):
    base_sel = matriz([dict(r, rondas=0) for r in todos], pred)
    cols = [j for j in range(len(base_sel[0])) if j == 0 or len({r[j] for r in base_sel}) > 1]
    Xs = [[r[j] for j in cols] for r in base_sel]
    beta, _ = logistica(Xs, [int(r["seguido"]) for r in todos], [r["madre"] for r in todos])
    return [1 + math.exp(-sum(b * v for b, v in zip(beta, x))) for x, r in zip(Xs, todos) if r["seguido"]]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--real", action="store_true", help="leer el resultado real (solo después del registro)")
    a = ap.parse_args()
    print("*** RESULTADO REAL ***" if a.real else "*** ENSAYO: resultado inventado al azar, no significa nada ***")
    todos = cargar(a.real)
    estandarizar(todos)
    con_t = [r for r in todos if r["t"] is not None]
    t = [r for r in con_t if r["seguido"]]
    x = [r for r in todos if r["x"] is not None and r["seguido"]]
    informar("H1 terquedad -> cuenta propia", t)
    informar("H2 terquedad x mujer", t, interaccion=True)
    informar("H3 terquedad -> constituida", t, y="yinc")
    informar("Sens. varones", [r for r in t if r["sexo"] == 1])
    informar("Sens. mujeres", [r for r in t if r["sexo"] == 2])
    informar("Sens. 2+ rondas", t, y="y2")
    informar("Sens. ponderado por seguimiento", t, pesos=pesos_seguimiento(con_t, "t"))
    b, se, n = efectos_fijos([r["t"] for r in t], [r["y"] for r in t], [r["madre"] for r in t])
    print(f"{'Sens. entre hermanos (lineal)':34s} n={n} diferencia={b:+.4f} IC95={b - 1.96 * se:+.4f} a {b + 1.96 * se:+.4f}")
    informar("Secundaria: miedo a extraños", x, pred="x")
    informar("Secundaria: miedo 4 ítems", x, pred="x4")

if __name__ == "__main__":
    main()
