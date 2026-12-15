"""Power of the between-sibling test for Study 2 (simulation; no real data).
Siblings share a family part of the predictor (ICC) and of the outcome probability.
Model: y_ij ~ Bernoulli(clip(p_f + beta * (z_ij - mean_f(z)))), z standardized to SD 1.
Test: regress sibling difference in y on sibling difference in z (family fixed effects, 2 per family),
robust SE, one-sided alpha .05 (z > 1.645)."""
import math, random, sys

def sim(pairs, beta, icc=.3, base=.12, reps=2000, seed=1):
    rnd = random.Random(seed); hits = 0
    for _ in range(reps):
        sxy = sxx = 0.0; d = []
        for _ in range(pairs):
            fam = rnd.gauss(0, 1) * math.sqrt(icc)
            zs = [fam + rnd.gauss(0, 1) * math.sqrt(1 - icc) for _ in (0, 1)]
            pf = min(max(base + .05 * rnd.gauss(0, 1), .02), .6)
            m = (zs[0] + zs[1]) / 2
            ys = [1.0 if rnd.random() < min(max(pf + beta * (z - m), 0), 1) else 0.0 for z in zs]
            dz, dy = zs[0] - zs[1], ys[0] - ys[1]
            d.append((dz, dy)); sxy += dz * dy; sxx += dz * dz
        if sxx == 0: continue
        b = sxy / sxx
        v = sum((dy - b * dz) ** 2 * dz * dz for dz, dy in d) / sxx ** 2
        if v > 0 and b / math.sqrt(v) > 1.645: hits += 1
    return hits / reps

if __name__ == "__main__":
    print("pairs  beta=.024  beta=.012  beta=0 (false positives)")
    for n in (300, 400, 600, 800, 1250):
        print(f"{n:5d}  {sim(n,.024):.2f}       {sim(n,.012):.2f}       {sim(n,0.0):.2f}")
