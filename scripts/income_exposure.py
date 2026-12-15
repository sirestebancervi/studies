"""Study 4 exposure: mean within-year percentile of equivalized family income (income / sqrt(family size)) over observed
years with the child aged 0-14. Reference years restricted to those of the poverty variable (<= 2003)."""
import collections, csv, math
from analysis import base

def percentiles():
    by_year = collections.defaultdict(list)
    for r in csv.DictReader(open(base.parent / "income.csv")):
        y, inc, size = int(r["ref_year"]), int(r["income"]), int(r["size"])
        if y <= 2003 and inc >= 0 and size >= 1:
            by_year[y].append((inc / math.sqrt(size), r["id"]))
    pct = collections.defaultdict(dict)
    for y, lst in by_year.items():
        lst.sort()
        n = len(lst); i = 0
        while i < n:                       # mid-rank for ties
            j = i
            while j + 1 < n and lst[j + 1][0] == lst[i][0]:
                j += 1
            rank = 100 * ((i + j) / 2 + .5) / n
            for k in range(i, j + 1):
                pct[lst[k][1]][y] = rank
            i = j + 1
    return pct

def exposure(p, birth):
    w = [v for y, v in p.items() if birth <= y <= birth + 14]
    return (sum(w) / len(w), len(w)) if w else (None, 0)
