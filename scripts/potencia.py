"""Potencia por simulación: usa el predictor y las familias reales, con resultado simulado."""
import math, random
from analisis import cargar, estandarizar
from logit import logistica

todos = cargar(False)
estandarizar(todos)
f = [r for r in todos if r["seguido"] and r["t"] is not None]
x, fam = [r["t"] for r in f], [r["madre"] for r in f]
X = [[1.0, v] for v in x]
SIMS = 200
print(f"terquedad, n={len(f)}")
for fiabilidad in (0.6,):
    for orv in (1.0, 1.15, 1.20):
        azar = random.Random(7)
        sig = equiv = 0
        for _ in range(SIMS):
            u = {m: azar.gauss(0, 1.0) for m in set(fam)}
            y = []
            for xi, m in zip(x, fam):
                rasgo = math.sqrt(fiabilidad) * xi + math.sqrt(1 - fiabilidad) * azar.gauss(0, 1)
                z = -2.55 + math.log(orv) * rasgo + u[m]
                y.append(int(azar.random() < 1 / (1 + math.exp(-z))))
            b, se = logistica(X, y, fam)
            b, se = b[1], se[1]
            sig += abs(b / se) > 1.96
            equiv += math.exp(b - 1.645 * se) > .83 and math.exp(b + 1.645 * se) < 1.20
        print(f"fiabilidad={fiabilidad} OR verdadera={orv}: detecta={100 * sig / SIMS:.0f}% declara_equivalencia={100 * equiv / SIMS:.0f}%", flush=True)
