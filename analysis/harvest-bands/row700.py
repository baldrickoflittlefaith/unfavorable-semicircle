"""Does row 700 (the marks) go on with the list? The runs of the flat slab's list near the 71st place. PYTHON -B analysis/harvest-bands/row700.py WORK"""
import sys, numpy as np
sys.path.insert(0, "analysis/harvest-bands"); from squares import pixels
C = np.load(sys.argv[1] + "/slab8.npz")["centre"][:, :2]; L = pixels()[699]; lit = np.flatnonzero(L.max(1) > 30); q = L[lit, :2]; n = lit // 6
d = np.array([np.median(np.sqrt(((C[i + n] - q) ** 2).sum(1))) for i in range(len(C) - 117)]); s = np.arange(len(d)); line = 72253 + 1053      # row 699's place + one step of the line
near = np.abs(s - line) < 1053; print("expected place %d; best run within one row of it: %d, middle distance %.2f; share of all runs of the upper sheet as near or nearer: %.4f" % (line, s[near][d[near].argmin()], d[near].min(), (d[47000:] <= d[near].min()).mean()), "| best of the whole upper sheet: place %d, %.2f" % (47000 + d[47000:].argmin(), d[47000:].min()))
