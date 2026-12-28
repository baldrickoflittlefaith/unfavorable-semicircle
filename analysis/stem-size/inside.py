"""Step 12 of CHECKS.txt."""
import sys, numpy as np
sys.path.insert(0, "analysis/stem-size"); from widths import *
for n, W in (("cullet", 960), ("port", 332), ("stem", 245160)):
    Q = unrepeat(load(n)).astype(float); out = []
    for off in (-10, -5, 0, 5, 10):
        s = W + off; m = (len(Q) - s) // 5 * 5; a, b = Q[:m].reshape(-1, 5, 3), Q[s:s + m].reshape(-1, 5, 3); a, b = a - a.mean(1, keepdims=True), b - b.mean(1, keepdims=True); out.append((a * b).sum() / np.sqrt((a ** 2).sum() * (b ** 2).sum()))
    g = Q[:len(Q) // 5 * 5].reshape(-1, 5, 3); print(f"{n.upper()}: detail inside a group (spread {np.sqrt(((g - g.mean(1, keepdims=True)) ** 2).mean()):.2f} levels) against the group {W} pixels later " + ", ".join(f"{o:+d}: {v:.3f}" for o, v in zip((-10, -5, 0, 5, 10), out)))
