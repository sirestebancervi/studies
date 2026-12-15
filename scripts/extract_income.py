"""Extracts total net family income (KEY, truncated) and family size by survey year for each NLSY79 mother.
Reference year of income = survey year - 1. Writes data/income.csv (id, ref_year, income, size). No outcome is read."""
import csv, io, re, zipfile
from pathlib import Path

data = Path(__file__).resolve().parent.parent / "data"
inc_pat = re.compile(r"^([A-Z]\d{5}\.\d{2})\s+(\d{4})\s+TOTAL NET FAMILY INCOME IN PAST CALENDAR YEAR \*KEY\* \(TRUNCATED\)\s+\S+\s*$")
size_pat = re.compile(r"^([A-Z]\d{5}\.\d{2})\s+(\d{4})\s+FAMILY SIZE\s+\S+\s*$")
lines = list(open(data / "nlsy79_all_1979-2022.sdf", encoding="latin-1"))
inc = {int(m.group(2)): m.group(1).replace(".", "") for m in map(inc_pat.match, lines) if m}
size = {int(m.group(2)): m.group(1).replace(".", "") for m in map(size_pat.match, lines) if m}
years = sorted(set(inc) & set(size))
with zipfile.ZipFile(data / "nlsy79.zip") as z:
    name = next(n for n in z.namelist() if n.endswith(".csv"))
    with z.open(name) as f, open(data / "income.csv", "w", newline="") as out:
        reader = csv.reader(io.TextIOWrapper(f, encoding="latin-1", newline=""))
        ix = {c: i for i, c in enumerate(next(reader))}
        w = csv.writer(out); w.writerow(["id", "ref_year", "income", "size"])
        for x in reader:
            for y in years:
                w.writerow([x[ix["R0000100"]], y - 1, int(float(x[ix[inc[y]]])), int(float(x[ix[size[y]]]))])
print("survey years with income and size:", years)
