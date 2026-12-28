"""overlap.py HULL.npy : the lone peaks from 12.14 to 15.9 s against the two clocks. Run: python3 overlap.py HULL.npy"""
import sys, io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): from clock import *
def show(a, b):
    m = (T[:, 0] >= a) & (T[:, 0] < b); f = (k[m]+.215+.03+.5) % 1-.5-.215-.03; f = np.where(f < -.73, f+1, f); h, _ = np.histogram(f, np.arange(-.73, .29, .06)); d = np.minimum(abs(f+.03), abs(f+.43)); print("%.2f to %.2f s, %d peaks; from -0.73 to 0.29 in steps of 0.06:" % (a, b, m.sum()), h.tolist(), "| within 0.12 of either clock: %.0f%%" % (100*(d < .12).mean())); return T[m], f
show(8, 12.13); show(15.95, 20.3); q, f = show(12.15, 15.88)
print("chance for peaks anywhere: 48%")
for n, c in (("clock of the first piece", -.03), ("clock of the second piece", -.43)): s = abs(f-c) < .12; print(n+": %d peaks, heights" % s.sum(), np.histogram(q[s, 2], np.arange(40, 260, 20))[0].tolist(), "median %.0f" % np.median(q[s, 2]))
