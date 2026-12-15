"""Extrae del archivo principal NLSY79 el AFQT y los años de cuenta propia de cada madre."""
import csv, io, re, zipfile
from pathlib import Path

datos = Path(__file__).resolve().parent.parent / "datos"
pat = re.compile(r"^([A-Z]\d{5}\.\d{2})\s+XRND\s+CLASS OF WORKER FOR JOB \d+ (\d{4})")
with zipfile.ZipFile(datos / "nlsy79.zip") as z:
    nombre = next(n for n in z.namelist() if n.endswith(".csv"))
    cols = [(m.group(1).replace(".", ""), int(m.group(2)))
            for m in map(pat.match, open(datos / "nlsy79_all_1979-2022.sdf", encoding="latin-1")) if m]
    with z.open(nombre) as f, open(datos / "madre.csv", "w", newline="") as out:
        lector = csv.reader(io.TextIOWrapper(f, encoding="latin-1", newline=""))
        ix = {c: i for i, c in enumerate(next(lector))}
        usar = [(ix[r], a) for r, a in cols]
        w = csv.writer(out); w.writerow(["id", "afqt", "anios_propia", "anios_con_dato"])
        n = propias = 0
        for x in lector:
            propia, dato = set(), set()
            for i, a in usar:
                v = int(float(x[i]))
                if v > 0:
                    dato.add(a)
                    if v == (3 if a <= 1993 else 4):
                        propia.add(a)
            w.writerow([x[ix["R0000100"]], int(float(x[ix["R0618301"]])),
                        " ".join(map(str, sorted(propia))), " ".join(map(str, sorted(dato)))])
            n += 1; propias += bool(propia)
print(f"{len(cols)} variables de clase de trabajador; {n} madres/encuestados; {propias} alguna vez por cuenta propia")
