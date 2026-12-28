"""slim.py VDIR: SLIM 0/1, right side, 285 values a second: heights by place in the group of 4 (sign turned at every second value or not), size of the steps, repeats, sentences."""
import sys, numpy as np, scipy.fft as sf; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from sentence import find; from phrases import T
V = sys.argv[1]
for nm in ("SLIM0", "SLIM1"):
    x = np.load(f"{V}/{nm}.npy").astype("f8")*128; print("\n"+nm, len(x), "values, extreme", x.min().round(1), x.max().round(1), "mean", x.mean().round(2))
    for turned in (0, 1):
        y = x*np.where(np.arange(len(x)) % 2, -1, 1) if turned else x; print(" sign turned" if turned else " as it is")
        for g in range(4):
            h, e = np.histogram(y[g::4], np.arange(-141, 142, 2)); t = np.argsort(h)[::-1][:7]; print("  place", g, "mean %.1f spread %.1f" % (y[g::4].mean(), y[g::4].std()), "common heights:", [(int(e[k]+1), round(h[k]/h.sum(), 3)) for k in t])
        print("  sentences:", {k: (round(float(find(y, t).max()), 3), "backwards", round(float(find(y[::-1], t).max()), 3)) for k, t in T.items()})
    n = len(x); F = sf.rfft(x-x.mean(), 2*n); a = sf.irfft(np.abs(F)**2)[:n]; a = a/a[0]; q = np.argsort(np.abs(a[3:20000]))[::-1][:12]+3; print(" repeats up to 20,000:", [(int(k), round(float(a[k]), 3)) for k in q]); P = np.abs(sf.rfft(x-x.mean()))**2; c = np.array_split(P, 20); print(" power by twentieth of the band:", [round(float(np.log10(v.mean())), 1) for v in c])
