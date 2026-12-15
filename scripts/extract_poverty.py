"""Extracts family poverty status by reference year for each NLSY79 mother (main file 1979-2022).
Writes data/poverty.csv (id, year, value). No outcome is read."""
import csv, io, re, zipfile
from pathlib import Path

data = Path(__file__).resolve().parent.parent / "data"
pat = re.compile(r"^([A-Z]\d{5}\.\d{2})\s+\d{4}\s+FAMILY POVERTY STATUS IN (\d{4})\s+\S+\s*$")
cols = [(m.group(1).replace(".", ""), int(m.group(2)))
        for m in map(pat.match, open(data / "nlsy79_all_1979-2022.sdf", encoding="latin-1")) if m]
with zipfile.ZipFile(data / "nlsy79.zip") as z:
    name = next(n for n in z.namelist() if n.endswith(".csv"))
    with z.open(name) as f, open(data / "poverty.csv", "w", newline="") as out:
        reader = csv.reader(io.TextIOWrapper(f, encoding="latin-1", newline=""))
        ix = {c: i for i, c in enumerate(next(reader))}
        w = csv.writer(out); w.writerow(["id", "year", "value"])
        for x in reader:
            for ref, year in cols:
                w.writerow([x[ix["R0000100"]], year, int(float(x[ix[ref]]))])
print(len(cols), "poverty variables:", sorted({y for _, y in cols}))
