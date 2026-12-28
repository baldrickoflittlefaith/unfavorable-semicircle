"CULLET's period of four columns: a weave or the order of the faces?   PY -B analysis/rerun-pictures/t2_cullet.py REAL.npz"
import numpy as np, sys
a = np.load(sys.argv[1])["CULLET"].astype(np.float32); h, w = a.shape[:2]; x = np.arange(4, w - 4)
f = lambda d: (np.abs(a[:, x] - a[:, x + d]).mean((0, 2)) + np.abs(a[:, x] - a[:, x - d]).mean((0, 2))) / 2
n4, n1 = f(4), f(1); m = lambda k, i: k[i].mean()
print("as in weave.py, difference 4 columns on / next column, by column mod 4:", [round(float(m(n4, x % 4 == i) / m(n1, x % 4 == i)), 3) for i in range(4)])
print("difference to the next columns by column mod 20 (face 0-3 across, frame 0-4 down): next column | four columns on")
for p in range(5): print("   frame", p, [round(float(m(n1, x % 20 == (5 * k + p) % 20)), 1) for k in range(4)], "|", [round(float(m(n4, x % 20 == (5 * k + p) % 20)), 1) for k in range(4)])
F = a.reshape(h, w // 5, 5, 3); k = np.arange(4, w // 5 - 4); T = np.zeros((5, 4))
for p in range(5):
    g = lambda d: (np.abs(F[:, k, p] - F[:, k + d, p]).mean((0, 2)) + np.abs(F[:, k, p] - F[:, k - d, p]).mean((0, 2))) / 2
    A, B = g(4), g(1); T[p] = [A[k % 4 == i].mean() / B[k % 4 == i].mean() for i in range(4)]; print(f"   same frame of the face, frame {p}: four faces on / next face, by face number mod 4", T[p].round(3).tolist(), "; lowest at face", int(T[p].argmin()), "= column class", (5 * int(T[p].argmin()) + p) % 4, "; a weave needs face", [i for i in range(4) if (5 * i + p) % 4 == 3][0])
t = np.array([[m(n4, x % 20 == (5 * i + p) % 20) / m(n1, x % 20 == (5 * i + p) % 20) if m(n1, x % 20 == (5 * i + p) % 20) > 0 else np.nan for i in range(4)] for p in range(5)]); c = np.array([[(5 * i + p) % 4 for i in range(4)] for p in range(5)]); v = np.log(np.maximum(t, 1e-3)); tot = np.nanvar(v)
ex = lambda lab: 1 - sum((np.nansum((v[lab == q] - np.nanmean(v[lab == q])) ** 2)) for q in np.unique(lab)) / (np.isfinite(v).sum() * tot)
print("spread of the 20 ratios explained by: column class %.2f, face class %.2f, frame of the face %.2f" % (ex(c), ex(np.tile(np.arange(4), (5, 1))), ex(np.tile(np.arange(5)[:, None], (1, 4)))))
