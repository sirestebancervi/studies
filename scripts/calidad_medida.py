"""Calidad de la medida de miedo (0-23 meses). NO cruza con ningún resultado laboral."""
import csv, re, statistics as st, collections
from pathlib import Path

base = Path(__file__).resolve().parent.parent / "datos" / "nlscya_all_1979-2020"
fila = re.compile(r"^([A-Z]\d{5}\.\d{2})\s+(\d{4}|XRND)\s+(.*?)\s+\S+\s*$")
variables = [m.groups() for m in map(fila.match, open(f"{base}.sdf", encoding="latin-1")) if m]
temp = [(r.replace(".", ""), a, d) for r, a, d in variables if re.search(r"^TEMPERAMENT \((0-11|12-23) MONTHS\)", d)]

def item(d):
    if "STRANGERS" in d: return "extranos"
    if re.search(r"DOG|CAT", d): return "animales"
    if re.search(r"DOCTOR|DENTIST", d): return "medico"
    if re.search(r"LEAVE|ALONE.*UPSET|UPSET.*ALONE|LEFT ALONE", d) and "PLAY" not in d: return "separacion"

print("Descripciones por ítem (una de cada):")
vistos = set()
for r, a, d in temp:
    k = (item(d), d.split(")")[0][-12:])
    if k not in vistos:
        vistos.add(k); print(f"  {k[0]}: {d}")

def corr(p):
    x, y = zip(*p); mx, my = st.mean(x), st.mean(y)
    return sum((a-mx)*(b-my) for a, b in p) / ((len(p)-1) * st.stdev(x) * st.stdev(y))

with open(f"{base}.csv", newline="") as f:
    lector = csv.reader(f); idx = {c: i for i, c in enumerate(next(lector))}
    filas = []
    empleo = [(idx[r.replace(".", "")], int(a)) for r, a, d in variables if r.startswith("Y") and d.startswith("CLASS OF WORKER")]
    for x in lector:
        anio = int(float(x[idx["C0005700"]]))
        bandas = collections.defaultdict(dict)
        for r, a, d in temp:
            k = item(d)
            if not k: continue
            v = int(float(x[idx[r]]))
            if 1 <= v <= 5:
                bandas["0-11" if "(0-11" in d else "12-23"][k] = v
        if not any("extranos" in b for b in bandas.values()): continue
        adulto = any(anio > 0 and a - anio >= 25 and int(float(x[i])) > 0 for i, a in empleo)
        filas.append(dict(b=bandas, sexo=int(float(x[idx["C0005400"]])), anio=anio, adulto=adulto, madre=x[idx["C0000200"]]))

for banda in ("0-11", "12-23"):
    s = [f["b"][banda] for f in filas if "extranos" in f["b"].get(banda, {})]
    c = collections.Counter(d["extranos"] for d in s)
    print(f"\n== {banda} meses, n={len(s)}; extraños %:", {k: round(100*c[k]/len(s), 1) for k in range(1, 6)})
    items = ["extranos", "animales", "medico", "separacion"]
    comp = [d for d in s if all(i in d for i in items)]
    if len(comp) > 30:
        var_tot = st.variance([sum(d[i] for i in items) for d in comp])
        alfa = 4/3 * (1 - sum(st.variance([d[i] for d in comp]) for i in items) / var_tot)
        print(f"  alfa 4 ítems={alfa:.2f} (n={len(comp)})")
        for i in items[1:]:
            print(f"  r(extraños,{i})={corr([(d['extranos'], d[i]) for d in comp]):.2f}")

ambos = [(f["b"]["0-11"]["extranos"], f["b"]["12-23"]["extranos"]) for f in filas
         if all("extranos" in f["b"].get(b, {}) for b in ("0-11", "12-23"))]
print(f"\nniños medidos en las dos bandas: {len(ambos)}" + (f", r={corr(ambos):.2f}" if len(ambos) > 30 else ""))
con = [f for f in filas if f["adulto"]]; sin = [f for f in filas if not f["adulto"]]
media = lambda l: st.mean(st.mean(b["extranos"] for b in f["b"].values() if "extranos" in b) for f in l)
print(f"\ncon medida de bebé: {len(filas)}; con empleo 25+: {len(con)}; sin: {len(sin)}")
print(f"media de miedo a extraños: con seguimiento {media(con):.2f}, sin {media(sin):.2f}")
print("sexo (1=varón) % mujeres con seguimiento:", round(100*sum(f["sexo"]==2 for f in con)/len(con), 1))
q = sorted(f["anio"] for f in con); print("año de nacimiento p10/p50/p90:", q[len(q)//10], q[len(q)//2], q[9*len(q)//10])
fam = collections.Counter(f["madre"] for f in con); print("familias:", len(fam), "con 2+ hijos:", sum(v > 1 for v in fam.values()))
