"""Coding-only coverage check for Study 3: how many children have observed family-poverty years at ages 0-14.
Uses the FAKE outcome mode of analysis.cargar (no real outcome is read or printed)."""
import collections, csv, statistics as st
from pathlib import Path
from analysis import cargar, base

pov = collections.defaultdict(dict)
for r in csv.DictReader(open(base.parent / "poverty.csv")):
    v = int(r["value"])
    if v in (0, 1):
        pov[r["id"]][int(r["year"])] = v

kids = [k for k in cargar(False, completo=True) if k["seguido"] and k["nac"] > 0]
rows = []
for k in kids:
    p = pov.get(k["madre"].split(".")[0], {})
    win = [v for y, v in p.items() if k["nac"] <= y <= k["nac"] + 14]
    rows.append((k["nac"], len(win), sum(win) / len(win) if win else None))
print("children with adult employment data at 25+:", len(rows))
c = collections.Counter(min(n, 10) for _, n, _ in rows)
print("observed poverty years in ages 0-14 (10 = 10 or more):", sorted(c.items()))
for m in (1, 3, 5):
    sel = [s for _, n, s in rows if n >= m]
    print(f">= {m} observed years: n={len(sel)}, share ever in poverty={sum(1 for s in sel if s>0)/max(len(sel),1):.2f}, "
          f"mean share of years in poverty={st.mean(sel):.2f}, share always in poverty={sum(1 for s in sel if s==1)/max(len(sel),1):.2f}")
by = collections.Counter(5 * (b // 5) for b, n, _ in rows if n >= 5)
print("birth-year bands among children with >= 5 observed years:", sorted(by.items()))
