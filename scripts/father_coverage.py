"""Coding-only coverage check for a father-absence exposure (no outcome is read; adult-data flag only).
Per survey year, a child has 'father absent' if HOME says the child never sees a father(-figure) or has no father,
step-father or father-figure; 'father present' if HOME says the child sees one."""
import collections, csv, re, statistics as st
from analysis import base, fila, cargar

V = [(r.replace(".", ""), int(a), d) for r, a, d in
     (m.groups() for m in map(fila.match, open(f"{base}.sdf", encoding="latin-1")) if m) if a.isdigit()]
EVER = [(r, a) for r, a, d in V if re.match(r"HOME PART [CD].*DOES CHILD EVER SEE FATHER", d)]
TYPE = [(r, a) for r, a, d in V if re.match(r"HOME PART [A-D].*IS FATHER BIOLOGICAL, STEP-, OR FATHER-FIGURE", d)]
DAILY = [(r, a) for r, a, d in V if re.match(r"HOME PART [AB].*DOES CHILD SEE FATHER \(-FIGURE\) DAILY", d)]
print("variables:", len(EVER), "ever-see;", len(TYPE), "type;", len(DAILY), "daily")

adults = {k["id"]: k for k in cargar(False, completo=True) if k["seguido"] and k["nac"] > 0}
status = {}   # id -> {year: 'absent'|'present'}
daily = collections.defaultdict(dict)
with open(f"{base}.csv", newline="") as f:
    reader = csv.reader(f)
    ix = {c: i for i, c in enumerate(next(reader))}
    for x in reader:
        cid = x[ix["C0000100"]].split(".")[0]
        if cid not in adults: continue
        nac = adults[cid]["nac"]
        s = {}
        for ref, yr in EVER:
            v = int(float(x[ix[ref]]))
            if v in (0, 1) and 0 <= yr - nac <= 14:
                s[yr] = "absent" if v == 0 else s.get(yr, "present")
        for ref, yr in TYPE:
            v = int(float(x[ix[ref]]))
            if v in (1, 2, 3, 4) and 0 <= yr - nac <= 14:
                s[yr] = "absent" if (v == 4 or s.get(yr) == "absent") else "present"
        for ref, yr in DAILY:
            v = int(float(x[ix[ref]]))
            if v in (0, 1) and 0 <= yr - nac <= 14:
                daily[cid][yr] = v
        if s: status[cid] = s
print("children with adult data:", len(adults))
print("with >=1 father-status assessment at ages 0-14:", len(status))
n = collections.Counter(min(len(s), 6) for s in status.values())
print("assessments per child (6 = 6+):", sorted(n.items()))
share = [sum(v == "absent" for v in s.values()) / len(s) for s in status.values()]
print(f"share of children ever absent: {sum(1 for u in share if u > 0)/len(share):.2f}; absent in >=50% of assessments: {sum(1 for u in share if u >= .5)/len(share):.2f}; always absent: {sum(1 for u in share if u == 1)/len(share):.2f}")
two = [u for u, s in zip(share, status.values()) if len(s) >= 2]
print("children with >=2 assessments:", len(two), f"| ever absent {sum(1 for u in two if u>0)/len(two):.2f}, >=50% {sum(1 for u in two if u>=.5)/len(two):.2f}")
print("children with 'sees father daily' info (ages 0-5):", len(daily), f"| share not seeing daily in any: {sum(1 for d in daily.values() if 0 in d.values())/max(len(daily),1):.2f}")
