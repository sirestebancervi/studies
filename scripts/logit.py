"""Regresión logística y lineal con errores agrupados, en Python puro."""
import math

def invertir(m):
    n = len(m)
    a = [list(f) + [float(i == j) for j in range(n)] for i, f in enumerate(m)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(a[r][c]))
        if abs(a[p][c]) < 1e-10:
            raise ValueError("matriz singular (covariable constante o redundante)")
        a[c], a[p] = a[p], a[c]
        d = a[c][c]
        a[c] = [v / d for v in a[c]]
        for r in range(n):
            if r != c and a[r][c]:
                f = a[r][c]
                a[r] = [u - f * v for u, v in zip(a[r], a[c])]
    return [f[n:] for f in a]

def _sandwich(inv, X, resid, grupos):
    k = len(X[0])
    sumas = {}
    for x, e, g in zip(X, resid, grupos):
        s = sumas.setdefault(g, [0.0] * k)
        for j in range(k):
            s[j] += x[j] * e
    carne = [[sum(s[i] * s[j] for s in sumas.values()) for j in range(k)] for i in range(k)]
    G = len(sumas)
    aj = G / (G - 1)
    ic = [[sum(inv[i][a] * carne[a][b] for a in range(k)) for b in range(k)] for i in range(k)]
    return [math.sqrt(aj * sum(ic[i][b] * inv[b][i] for b in range(k))) for i in range(k)]

def logistica(X, y, grupos, pesos=None, iteraciones=30):
    k = len(X[0])
    w = pesos or [1.0] * len(y)
    beta = [0.0] * k
    for _ in range(iteraciones):
        grad = [0.0] * k
        hess = [[0.0] * k for _ in range(k)]
        for x, yi, wi in zip(X, y, w):
            z = sum(b * v for b, v in zip(beta, x))
            p = 1 / (1 + math.exp(-max(-30, min(30, z))))
            r, q = wi * (yi - p), wi * p * (1 - p)
            for i in range(k):
                grad[i] += r * x[i]
                qx = q * x[i]
                for j in range(i, k):
                    hess[i][j] += qx * x[j]
        for i in range(k):
            for j in range(i):
                hess[i][j] = hess[j][i]
        inv = invertir(hess)
        paso = [sum(inv[i][j] * grad[j] for j in range(k)) for i in range(k)]
        beta = [b + s for b, s in zip(beta, paso)]
        if max(map(abs, paso)) < 1e-7:
            break
    else:
        raise ValueError("la regresión no convergió")
    resid = [wi * (yi - 1 / (1 + math.exp(-sum(b * v for b, v in zip(beta, x))))) for x, yi, wi in zip(X, y, w)]
    return beta, _sandwich(inv, X, resid, grupos)

def efectos_fijos(x, y, grupos):
    """Modelo lineal de probabilidad dentro de la familia, un predictor."""
    fam = {}
    for i, g in enumerate(grupos):
        fam.setdefault(g, []).append(i)
    X, Y, G = [], [], []
    for g, ids in fam.items():
        if len(ids) < 2:
            continue
        mx, my = sum(x[i] for i in ids) / len(ids), sum(y[i] for i in ids) / len(ids)
        for i in ids:
            X.append([x[i] - mx]); Y.append(y[i] - my); G.append(g)
    sxx = sum(v[0] ** 2 for v in X)
    b = sum(v[0] * t for v, t in zip(X, Y)) / sxx
    se = _sandwich([[1 / sxx]], X, [t - b * v[0] for v, t in zip(X, Y)], G)[0]
    return b, se, len(X)
