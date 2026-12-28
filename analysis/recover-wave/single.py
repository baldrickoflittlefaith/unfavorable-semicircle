"""The highest single windows outside RECOVER, see CHECKS.txt.   python -B single.py OUTFOLDER > single.txt"""
import sys, glob, numpy as np
from search import *; from judge import wave, like, short
T = template(); rng = np.random.default_rng(6); L = []
for p in glob.glob(sys.argv[1] + "/*.npz"):
    z = np.load(p); f = str(z["f"])
    if "RECOVER" in f: continue
    for N in SIZES:
        for d in (0, 1):
            t = z["t%d_%d" % (N, d)]
            if len(t): r = t[np.argmax(t[:, 2])]; L.append((r[2], f, N, d, r))
for w, f, N, d, r in sorted(L, key=lambda a: -a[0])[:15]:
    q, v = wave(f, int(r[1]), r[0], N, r[4]); a = like(T, v, bool(d))[0]; R = np.array([like(T, abs(v) * np.exp(2j * np.pi * rng.random(18)))[0] for _ in range(1000)]); print("%-30s %6d %s %9.2f s rate %8.2f W %.3f S %.3f overtones %d | likeness %.3f, random phases as high %.1f%%, share of overtones 1-3 %.2f" % (short(f)[:30], N, "backwards" if d else "forwards ", r[0], q, w, r[5], r[7], a, 100 * (R >= a).mean(), (abs(v[:3]) ** 2).sum() / (abs(v) ** 2).sum()))
