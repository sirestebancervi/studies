"""Cuenta la muestra disponible en NLSY79 Child/YA (datos públicos) para tres predictores."""
import csv, re, sys, collections
from pathlib import Path

datos = Path(__file__).resolve().parent.parent / "datos"
base = datos / "nlscya_all_1979-2020"

fila = re.compile(r"^([A-Z]\d{5}\.\d{2})\s+(\d{4}|XRND)\s+(.*?)\s+\S+\s*$")
variables = [m.groups() for m in map(fila.match, open(f"{base}.sdf", encoding="latin-1")) if m]

def buscar(patron):
    return [(r.replace(".", ""), a, d) for r, a, d in variables if re.search(patron, d)]

grupos = {
    "extranos": buscar(r"TEMPERAMENT \(.*STRANGERS"),
    "caminar": buscar(r"MOTOR & SOCIAL.*WALKED 2 STEPS WITH NO HELP"),
    "actividad": buscar(r"TEMPERAMENT \(0-11.*(SQUIRM|KICK|WAVE|MOVE)"),
    "clase": [v for v in buscar(r"^CLASS OF WORKER") if v[0].startswith("Y")],
    "incorp": [v for v in buscar(r"^BUSINESS INCORPORATED") if v[0].startswith("Y")],
}
for nombre, g in grupos.items():
    print(f"variables {nombre}: {len(g)}  ej: {g[0][2][:90] if g else None}")
    if not g:
        sys.exit(f"sin variables para {nombre}")

with open(f"{base}.csv", newline="") as f:
    lector = csv.reader(f)
    cab = next(lector)
    idx = {c: i for i, c in enumerate(cab)}
    cols = {n: [(idx[r], a) for r, a, _ in g] for n, g in grupos.items()}
    madre, nac = idx["C0000200"], idx["C0005700"]
    n = collections.Counter()
    # 6 = "no aplica" en temperamento; caminar es 0/1
    validos = {"extranos": range(1, 6), "caminar": range(0, 2), "actividad": range(1, 6)}
    familias = collections.defaultdict(lambda: collections.defaultdict(list))
    for x in lector:
        n["total"] += 1
        anio = int(float(x[nac]))
        def val(i):
            return int(float(x[i]))
        adultos = [val(i) for i, a in cols["clase"] if anio > 0 and int(a) - anio >= 25 and val(i) > 0]
        if not adultos:
            continue
        n["adultos"] += 1
        propio = 4 in adultos
        inc = propio and any(val(i) == 1 for i, a in cols["incorp"] if int(a) - anio >= 25)
        n["propio"] += propio
        n["inc"] += inc
        for p in ("extranos", "caminar", "actividad"):
            if any(val(i) in validos[p] for i, _ in cols[p]):
                n[p] += 1
                n[p + "_propio"] += propio
                n[p + "_inc"] += inc
                familias[p][x[madre]].append(propio)

print(f"\nniños en la base: {n['total']}")
print(f"con empleo informado a los 25+: {n['adultos']}  (cuenta propia alguna vez: {n['propio']}, con empresa constituida: {n['inc']})")
for p in ("extranos", "caminar", "actividad"):
    hermanos = [v for v in familias[p].values() if len(v) > 1]
    discord = [v for v in hermanos if any(v) and not all(v)]
    print(f"{p}: N={n[p]} cuenta_propia={n[p+'_propio']} constituida={n[p+'_inc']} "
          f"familias_con_2+={len(hermanos)} familias_discordantes={len(discord)}")
