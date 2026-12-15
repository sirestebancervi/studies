"""Muestra y estabilidad de la subescala 'headstrong' (BPI). NO cruza con ningún resultado laboral."""
import csv, re, statistics as st, collections
from analysis import base, fila, trabajo

V = [(r.replace(".", ""), a, d) for r, a, d in
     (m.groups() for m in map(fila.match, open(f"{base}.sdf", encoding="latin-1")) if m)]
hs = [(r, a, d) for r, a, d in V if re.search(r"HEADSTRONG", d) and "RAW" in d]
if not hs:
    print("\n".join(d for _, _, d in V if "HEADSTRONG" in d)); raise SystemExit("sin puntaje directo")
print(len(hs), "rondas; ejemplo:", hs[0][2])
with open(f"{base}.csv", newline="") as f:
    lector = csv.reader(f); ix = {c: i for i, c in enumerate(next(lector))}
    empleo = [(ix[r], int(a)) for r, a, d in V if r[0] == "Y" and d.startswith("CLASS OF WORKER")]
    pares, n_med, total = [], [], 0
    for x in lector:
        nac = int(float(x[ix["C0005700"]]))
        serie = [(int(a), int(float(x[ix[r]]))) for r, a, _ in hs]
        serie = sorted((a, v) for a, v in serie if v >= 0)
        if not serie or not any(nac > 0 and a - nac >= 25 and int(float(x[i])) > 0 for i, a in empleo):
            continue
        total += 1; n_med.append(len(serie))
        pares += [(u[1], v[1]) for u, v in zip(serie, serie[1:]) if v[0] - u[0] == 2]
a, b = zip(*pares); ma, mb = st.mean(a), st.mean(b)
r = sum((i - ma) * (j - mb) for i, j in pares) / ((len(pares) - 1) * st.stdev(a) * st.stdev(b))
print(f"con medida y empleo 25+: {total}; mediciones por niño (mediana): {st.median(n_med)}")
print(f"estabilidad entre rondas separadas 2 años: r={r:.2f} ({len(pares)} pares); valores {min(a)}-{max(a)}")
