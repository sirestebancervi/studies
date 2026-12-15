"""Coding-only coverage check for Study 4 (FAKE outcome mode; no real outcome is read)."""
import collections, statistics as st
from analysis import cargar, base
from income_exposure import percentiles, exposure
from poverty_analysis import load_poverty, share

pct, pov = percentiles(), load_poverty()
rows = []
for k in cargar(False, completo=True):
    if not (k["seguido"] and k["nac"] > 0): continue
    mid = k["madre"].split(".")[0]
    e, n = exposure(pct.get(mid, {}), k["nac"])
    s, ns = share(pov.get(mid, {}), k["nac"], k["nac"] + 14)
    rows.append((e, n, s, ns))
ok = [r for r in rows if r[1] >= 5]
print("children with adult data:", len(rows), "| with >=5 observed income years at ages 0-14:", len(ok))
print("observed years distribution (10 = 10+):", sorted(collections.Counter(min(r[1], 10) for r in rows).items()))
e = [r[0] for r in ok]
print(f"exposure (mean percentile): mean {st.mean(e):.1f}, SD {st.pstdev(e):.1f}, min {min(e):.1f}, max {max(e):.1f}")
both = [(r[0], r[2]) for r in ok if r[2] is not None and r[3] >= 5]
mx, my = st.mean(a for a, _ in both), st.mean(b for _, b in both)
c = sum((a - mx) * (b - my) for a, b in both) / math.sqrt(sum((a - mx) ** 2 for a, _ in both) * sum((b - my) ** 2 for _, b in both)) if False else None
import math
c = sum((a - mx) * (b - my) for a, b in both) / math.sqrt(sum((a - mx) ** 2 for a, _ in both) * sum((b - my) ** 2 for _, b in both))
print(f"correlation with Study 3 poverty share (sanity check): r = {c:.2f} (n = {len(both)})")
