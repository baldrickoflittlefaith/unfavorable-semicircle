"""The gate of CHECKS.txt from the results of run.py.  PYTHON -B gate.py WORK"""
import sys, numpy as np
R = [np.load(f"{sys.argv[1]}/{n}-result.npz") for n in ("A1", "A2", "A3")]; five = [np.arange(len(z["x"])) < z["n5"] for z in R]
g0 = [int((p & (z["free"] < 1)).sum()) for z, p in zip(R, five)]; print("G0: pieces larger than the usual miss:", g0, "mean %.1f, mark 40:" % np.mean(g0), "met" if np.mean(g0) >= 40 else "not met")
for lo in (5, 20, 50, 100):
    w = [p & (z["size"] >= lo) for z, p in zip(R, five)]; ok = np.concatenate([((z["x"] > .5) == (z["t"] >= .5))[k] for z, k in zip(R, w)]); T = np.concatenate([(z["t"] >= .5)[k] for z, k in zip(R, w)]); print(("G1: " if lo == 20 else "    ") + "%d squares or more: %d of %d right (%.3f); the same answer for all: %.3f" % (lo, ok.sum(), len(ok), ok.mean(), max(T.mean(), 1 - T.mean())), ("| mark 0.80: " + ("met" if ok.mean() >= .8 else "not met")) if lo == 20 else "")
