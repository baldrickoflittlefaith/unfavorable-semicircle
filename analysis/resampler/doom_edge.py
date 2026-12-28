"""doom_edge.py WORK: ADDED AFTER the result (CHECKS.txt). DOOM3.exe in LOCK ends lower than any rule allows. Every rule is squeezed by one more free number s (as if the program had first been lowered to s times its value rate) and fitted again."""
import sys, numpy as np
from transfer import *
Z = np.load(sys.argv[1] + "/lock.npz"); P = 32.697826 / 6; n = int(1.35 / 2 / (32 / 6) * 32000); f = np.arange(n) / 32000
for part in ("100 to 870 s", "870 to 1,640 s", "whole"):
    for j, name in ((1, "DOOM3.exe"), (0, "Hearthstone.exe")):
        c, m, w = (Z[f"video|{part}|{j}|{k}"] for k in "cmw"); fl = float(dB(np.sqrt(np.mean(Z[f"floor|{part}|{j}"][c > .3] ** 2)))); R = []
        for r in RULES:
            base = CURVES[r]; u = np.arange(0, 1.4, .0005); best = (99, 0)
            for s in np.arange(.70, 1.1001, .002): CURVES["squeezed"] = np.interp(u / s, u, base, right=base[-1]); d = fit(c, dB(m), fl, {"q": smear("squeezed", w, f, P if j else 32 / 6, .01)})["q"][0]; best = min(best, (d, s))
            R.append((*best, r))
        print(f"{name}, {part}: -3 dB at u = {falls(c, dB(m), -3.0103):.4f}, -6 at {falls(c, dB(m), -6):.4f}, -20 at {falls(c, dB(m), -20):.4f} | best squeeze:", "; ".join(f"{r.split(' (')[0]} s = {s:.3f} (d {d:.2f})" for d, s, r in sorted(R)[:7]), flush=True)
