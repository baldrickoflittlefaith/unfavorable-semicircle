"""python jalvinsach.py : check 4d. Do JALVINSACH's lit frames avoid H's white marks?"""
import sys, numpy as np; sys.path.insert(0, "analysis/harvest-marks")
from common import *
c = np.fromfile("viewer/composites/one-offs/jalvinsach.rgb", np.uint8).reshape(-1, 3).astype(int); x = (c.mean(1) > 12).astype(float); N = 1 << 18; X = np.fft.rfft(x, N)
def corr(h): return np.fft.irfft(X * np.conj(np.fft.rfft(h, N)), N)[:len(x) - 699].round()
n = corr(np.ones(700))
def unit(h, a=0, b=700):
    m = np.zeros(700); m[a:b] = 1; k = corr(m); w = corr(m * h); p = h[a:b].mean(); return np.where((k >= 20) & (k <= .8 * (b - a)), (w - k * p) / np.sqrt(np.maximum(k, 1) * p * (1 - p)), 0), w, k
u, w, k = unit(H.astype(float)); o = u.argsort()[:12]; print("H, lowest units (place, units, lit on white, lit):", [(int(i), round(float(u[i]), 1), int(w[i]), int(k[i])) for i in o]); print("H, highest:", round(float(u.max()), 1), "at", int(u.argmax()))
v = unit(H[::-1].astype(float))[0]; print("H backwards: lowest %.1f, highest %.1f" % (v.min(), v.max()))
r = np.random.default_rng(10); S = np.array([[(q := unit(shufB(H, r).astype(float))[0]).min(), q.max()] for _ in range(200)]); print("200 shuffles B: lowest: middle %.1f, extreme %.1f | highest: middle %.1f, extreme %.1f" % (np.median(S[:, 0]), S[:, 0].min(), np.median(S[:, 1]), S[:, 1].max()))
a = unit(H.astype(float), 0, 350)[0]; b = unit(H.astype(float), 350, 700)[0]; i = a.argsort()[:12]; j = b.argsort()[:12]; print("chosen on marks 1 to 350:", [(int(q), round(float(a[q]), 1), "other half", round(float(b[q]), 1)) for q in i]); print("chosen on marks 351 to 700:", [(int(q), round(float(b[q]), 1), "other half", round(float(a[q]), 1)) for q in j])
