"""W1-W4: width, slant, seam.   nice PYTHON -B analysis/breadth-hidden/width.py WORK > analysis/breadth-hidden/width.txt   (after hues.py)"""
import sys, numpy as np
z = np.load(sys.argv[1] + "/hues.npz"); en, h, p = z["en"], z["h"], z["p"]; N = 293088; G = np.full(N, -1); k = (en >= 0) & (en < N) & (p > .95) & (h < 6); G[en[k]] = h[k]; i0 = np.arange(N)
def eq(d, sel=None):
    a, b = G[:N - d], G[d:]; ok = (a >= 0) & (b >= 0)
    if sel is not None: ok &= sel[:N - d]
    return (a[ok] == b[ok]).mean(), int(ok.sum())
w = np.arange(100, 4001); ev = np.array([eq(d, (i0 // d) % 2 == 0)[0] for d in w]); od = np.array([eq(d, (i0 // d) % 2 == 1)[0] for d in w])
for nm, v in (("even rows", ev), ("odd rows", od)): o = np.argsort(-v)[:10]; print(f"W1 {nm}: best widths", [(int(w[x]), round(float(v[x]), 3)) for x in o], f"middle {np.median(v):.3f}, spread {v.std():.4f}; 1,376 is {v[1276] / np.median(v):.2f} times the middle")
mid = np.median(np.r_[ev, od]); al = lambda d: eq(d)[0]; g0 = al(1376) - mid; print("W2 gain of 1,376:", round(g0, 3), "; share of that gain at parts:", {d: round((al(d) - mid) / g0, 3) for d in (344, 459, 688)}, "; next pixels along a row, lags 1 to 12:", [round(al(d), 3) for d in range(1, 13)], "; lag 96:", round(al(96), 3))
print("W3 rows n apart, best sideways shift:", [(n, *max((round(al(n * 1376 + s), 3), s) for s in range(-40, 41))[::-1]) for n in range(1, 17)])
for r in range(8): sel = i0 // (N // 8) == r; print("   eighth", r, "best shifts between next rows:", sorted(((round(eq(1376 + s, sel)[0], 3), s) for s in range(-12, 13)), reverse=True)[:3], "best width near:", sorted(((round(eq(d, sel)[0], 3), d) for d in range(1300, 1451)), reverse=True)[0])
M = G.reshape(213, 1376)
def seam(rows):
    e = np.zeros(1376); n = np.zeros(1376)
    for a, b in ((-1, 0), (-2, 1), (-2, 0), (-1, 1)):
        x = M.ravel()[(np.arange(N) + a) % N].reshape(213, 1376)[rows]; y = M.ravel()[(np.arange(N) + b) % N].reshape(213, 1376)[rows]; ok = (x >= 0) & (y >= 0); e += (ok & (x == y)).sum(0); n += ok.sum(0)
    c = np.ones(3); e, n = (np.convolve(np.r_[v[-1:], v, v[:1]], c, "valid") for v in (e, n)); return e / n
for nm, rows in (("all", slice(None)), ("even", slice(0, None, 2)), ("odd", slice(1, None, 2))): s = seam(rows); o = np.argsort(s)[:8]; print(f"W4 {nm} rows: middle {np.median(s):.3f}, spread {s.std():.4f}; lowest columns", [(int(c), round(float(s[c]), 3), round(float((s[c] - np.median(s)) / s.std()), 1)) for c in o], "; column 0:", round(float((s[0] - np.median(s)) / s.std()), 1))
v = np.array([eq(1376, i0 // 1376 == r)[0] for r in range(212)]); print("agreement with the next row, by row:", (v * 100).round().astype(int).tolist()); print("   even rows", v[::2].mean().round(3), "odd rows", v[1::2].mean().round(3))
