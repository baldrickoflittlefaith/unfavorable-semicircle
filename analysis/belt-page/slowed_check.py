"""slowed_check.py FOLDER SCRATCH : (1) the lengths in analysis/loops/lengths.txt, measured by another program before the idea existed, times 0.92;
(2) BELT 2 and 9, where slowed.py leaves 0.92 undecided: returns after more than 2 s only (a buzz inside one sample returns sooner)."""
import re, os, sys, numpy as np
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tempo.py")).read().split("\nfor n in (5")[0]; exec(src)
D = []
for l in open("analysis/loops/lengths.txt"):
    m = re.match(r"(\S.*?)\t([LR])\t.*?= ([\d.]+) \+- ([\d.]+) samples\t.*?likeness ([\d.]+)", l)
    if m and float(m[5]) >= .8: D.append((m[1], float(m[3]), float(m[4])))
for want, lab in ((True, "BELT"), (False, "all others")):
    q = [d for d in D if ("BELT" in d[0]) == want]; v = np.array([d[1] for d in q]); F = np.arange(.3, 1.3, 1e-8 if want else 1e-7) if len(v) else []
    r = lambda f: abs(np.exp(2j * np.pi * np.outer(f, v)).mean(1)); print(lab, "lengths", len(v), "| R at 0.92 %.3f, at 1 %.3f" % tuple(r(np.array([.92, 1.]))))
    if want:
        for d in q: print("   %-14s %14.4f x 0.92 = %14.4f  miss %+.4f, error of the length %.4f" % (d[0], d[1], d[1] * .92, d[1] * .92 - round(d[1] * .92), d[2]))
for n in (2, 9):
    x = np.asarray(load(n)[:, 0], "f8"); g = distances(sosfiltfilt(butter(4, 300, "high", fs=SR, output="sos"), x)); v = [(np.median([k[0] for k in q if k[1] >= .95]), max(k[1] for k in q)) for q in g if max(k[1] for k in q) >= .95 and q[0][0] > 2 * SR]
    v = np.array([a for a, _ in v]); y = v * .92; print("BELT", n, "returns after more than 2 s:", len(v), "| R at 0.92 %.3f, at 1 %.3f, 0.91 %.3f" % tuple(abs(np.exp(2j * np.pi * np.outer([.92, 1., .91], v)).mean(1))), "| misses", np.round(y - y.round(), 3)[:40])
