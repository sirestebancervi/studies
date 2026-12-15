"""Búsqueda exploratoria de predictores en la niñez, con mitad de descubrimiento y mitad de confirmación.
Por defecto usa un resultado INVENTADO. Reglas: ver preregistration_automated_search.md."""
import argparse, array, csv, hashlib, json, math, pickle, random, re, statistics as st, sys
from multiprocessing import Pool
from pathlib import Path
from analysis import base, cargar, matriz
from logit import logistica

RAIZ = base.parent.parent
CACHE = base.parent / "search_matrix.pkl"
SEMILLA = "tesis-emprendimiento-2026"
FAMILIAS = r"^(TEMPERAMENT|HOW MY CHILD|MOTOR & SOCIAL|BEHAVIOR PROBLEMS|HOME|INT OBSERVATION OF HOME|WHAT I AM LIKE|CHILD SELF|SCHOOL|CHILD HEALTH|HEALTH|CHILD BACKGROUND)"
PRUEBAS = r"^(PPVT|PIAT|DIGIT SPAN|VERBAL MEMORY|MEMORY FOR|BODY PARTS)"  # solo puntajes
EXCLUIR = (r"BUSINESS|SELF.?EMPLOY|MACHINE CHECK|LOOP|DATE|MONTH|YEAR|\bWHO\b|\bWHY\b|WHAT TYPE|KIND OF|TYPE OF|RELATIONSHIP|"
           r"INTERVIEW|TERMINAT|COMPLETION|\bID\b|CODE|PERCENTILE|SAME SEX|TESTING COND|LANGUAGE|CHECK ITEM|SECTION")
MIN_N, MAX_MODA, TOP = 3000, .95, 10

def construir():
    fila = re.compile(r"^(C\d{5}\.\d{2})\s+(\d{4})\s+(.*?)\s+\S+\s*$")
    preguntas = {}
    for linea in open(f"{base}.sdf", encoding="latin-1"):
        m = fila.match(linea)
        if not m or int(m[2]) < 1986:
            continue
        d = m[3]
        entra = re.match(FAMILIAS, d) or (re.match(PRUEBAS, d) and "SCORE" in d)
        if entra and not re.search(EXCLUIR, d):
            preguntas.setdefault(d, []).append((m[1].replace(".", ""), int(m[2])))

    def filas():
        with open(f"{base}.csv", newline="") as f:
            lector = csv.reader(f)
            ix = {c: i for i, c in enumerate(next(lector))}
            cols = {d: [(ix[r], a) for r, a in v if r in ix] for d, v in preguntas.items()}
            for x in lector:
                nac = int(float(x[ix["C0005700"]]))
                yield x[ix["C0000100"]].split(".")[0], nac, x, cols

    def valores(d, nac, x, cols):
        for i, a in cols[d]:
            if x[i][0] != "-" and nac > 0 and 0 <= a - nac <= 14:
                v = float(x[i])
                if d.startswith("TEMPERAMENT") and not 1 <= v <= 5:  # 6 = no aplica
                    continue
                yield a - nac, v

    print(f"{len(preguntas)} preguntas candidatas; primera pasada", flush=True)
    acum = {}
    for _, nac, x, cols in filas():
        for d in cols:
            for edad, v in valores(d, nac, x, cols):
                s = acum.setdefault((d, edad), [0, 0.0, 0.0])
                s[0] += 1; s[1] += v; s[2] += v * v
    ref = {k: (t / n, math.sqrt(max(q / n - (t / n) ** 2, 0))) for k, (n, t, q) in acum.items()}
    adultos = {f["id"] for f in cargar(False, completo=True) if f["seguido"]}
    print("segunda pasada", flush=True)
    ids, datos = [], {d: array.array("d") for d in preguntas}
    for ident, nac, x, cols in filas():
        if ident not in adultos:
            continue
        ids.append(ident)
        for d in cols:
            z = [(v - ref[d, e][0]) / ref[d, e][1] for e, v in valores(d, nac, x, cols) if ref[d, e][1] > 0]
            datos[d].append(sum(z) / len(z) if z else math.nan)
    buenos = {}
    for d, col in datos.items():
        v = [round(u, 6) for u in col if u == u]
        if len(v) >= MIN_N and st.multimode(v) and v.count(st.multimode(v)[0]) / len(v) < MAX_MODA:
            buenos[d] = col
    pickle.dump((ids, buenos), open(CACHE, "wb"))
    print(f"{len(buenos)} predictores cumplen las reglas, {len(ids)} personas")

def mitad(madre):
    return int(hashlib.sha256(f"{SEMILLA}:{madre}".encode()).hexdigest(), 16) % 2  # 0 descubre, 1 confirma

def preparar(real, parte, sembrar):
    ids, datos = pickle.load(open(CACHE, "rb"))
    personas = {f["id"]: f for f in cargar(real, completo=True)}
    if not real:
        for i, ident in enumerate(ids):
            azar = random.Random(f"ruido{ident}")
            z = datos[sembrar][i] if sembrar else 0.0
            z = z if z == z else 0.0
            personas[ident]["y"] = int(azar.random() < 1 / (1 + math.exp(2.2 - .5 * z)))
    idx = [i for i, ident in enumerate(ids) if mitad(personas[ident]["madre"]) == parte]
    return ids, datos, personas, idx

G = {}

def iniciar(estado):
    G.update(estado)

def probar(nombre):
    col, personas = G["datos"][nombre], G["personas"]
    filas, v = [], []
    for i in G["idx"]:
        if col[i] == col[i]:
            filas.append(personas[G["ids"][i]]); v.append(col[i])
    m, s = st.mean(v), st.pstdev(v)
    if s == 0:
        return None
    filas = [dict(f, p=(u - m) / s) for f, u in zip(filas, v)]
    try:
        b, se = logistica(matriz(filas, "p"), [f["y"] for f in filas], [f["madre"] for f in filas])
    except (ValueError, OverflowError):
        return None
    return dict(nombre=nombre, n=len(filas), OR=math.exp(b[1]), b=b[1], p=math.erfc(abs(b[1] / se[1]) / math.sqrt(2)))

def correlacion(a, b):
    par = [(u, w) for u, w in zip(a, b) if u == u and w == w]
    if len(par) < 100:
        return 0.0
    mu, mw = st.mean(u for u, _ in par), st.mean(w for _, w in par)
    num = sum((u - mu) * (w - mw) for u, w in par)
    den = math.sqrt(sum((u - mu) ** 2 for u, _ in par) * sum((w - mw) ** 2 for _, w in par))
    return num / den if den else 0.0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paso", choices=["construir", "explorar", "confirmar"])
    ap.add_argument("--real", action="store_true", help="resultado real (solo después del registro)")
    ap.add_argument("--sembrar", help="control positivo: el resultado inventado depende de este predictor")
    a = ap.parse_args()
    if a.paso == "construir":
        return construir()
    if a.real and a.sembrar:
        sys.exit("--sembrar solo vale en ensayo")
    modo = "real" if a.real else ("planted" if a.sembrar else "trial")
    salida = RAIZ / "results"; salida.mkdir(exist_ok=True)
    cand, conf = salida / f"candidates_{modo}.json", salida / f"confirmation_{modo}.json"
    if a.real and (cand if a.paso == "explorar" else conf).exists():
        sys.exit("Este paso ya se ejecutó con el resultado real; se corre una sola vez.")
    ids, datos, personas, idx = preparar(a.real, 0 if a.paso == "explorar" else 1, a.sembrar)
    G.update(ids=ids, datos=datos, personas=personas, idx=idx)
    elegidos = json.load(open(cand)) if a.paso == "confirmar" else None
    nombres = [e["nombre"] for e in elegidos] if elegidos else sorted(datos)
    with Pool(initializer=iniciar, initargs=(dict(G),)) as pool:
        res = [r for r in pool.map(probar, nombres, chunksize=4) if r]
    res.sort(key=lambda r: r["p"])
    k = len(res)
    if a.paso == "explorar":
        q = 1.0
        for i in range(k, 0, -1):  # Benjamini-Hochberg
            q = min(q, res[i - 1]["p"] * k / i); res[i - 1]["q"] = q
        with open(salida / f"all_{modo}.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["nombre", "n", "OR", "b", "p", "q"]); w.writeheader(); w.writerows(res)
        top = []
        for r in res:
            if all(abs(correlacion(datos[r["nombre"]], datos[t["nombre"]])) < .7 for t in top):
                top.append(r)
            if len(top) == TOP:
                break
        json.dump(top, open(cand, "w"), indent=1, ensure_ascii=False)
        print(f"[{modo}] {k} probados ({len(nombres) - k} sin ajuste); p<0,05: {sum(r['p'] < .05 for r in res)}; q<0,10: {sum(r['q'] < .10 for r in res)}")
        for r in top:
            print(f"  OR={r['OR']:.2f} p={r['p']:.4f} q={r['q']:.2f} n={r['n']}  {r['nombre'][:95]}")
    else:
        antes = {e["nombre"]: e for e in elegidos}
        sigue = True
        for i, r in enumerate(res):  # Holm sobre los candidatos, exigiendo el mismo signo
            sigue = sigue and r["p"] < .05 / (len(elegidos) - i)
            r["replica"] = bool(sigue and r["b"] * antes[r["nombre"]]["b"] > 0)
        json.dump(res, open(conf, "w"), indent=1, ensure_ascii=False)
        print(f"[{modo}] replican {sum(r['replica'] for r in res)} de {len(elegidos)}")
        for r in res:
            print(f"  {'SÍ' if r['replica'] else 'no'} OR={r['OR']:.2f} (antes {antes[r['nombre']]['OR']:.2f}) p={r['p']:.4f}  {r['nombre'][:90]}")

if __name__ == "__main__":
    main()
