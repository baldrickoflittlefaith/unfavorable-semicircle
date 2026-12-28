"""lock_floor.py WORK HEARTHSTONE DOOM3: ADDED AFTER the result. Floor by moved bytes, the marks again with it, and the low end of both layers."""
import sys; sys.argv = [sys.argv[0], "lock"] + sys.argv[1:]
from run import *
M = measure(X, S, parts); rows = lambda c, v, w: " ".join(f"{a:.2f}:{b:.0f}" for a, b in zip(c, v) if w[0] <= a <= w[1])
Fs = [measure(X, [[(z, p + s * P, P) for z, p, P in S[0]]], parts) for s in (1000, 1700)]
F = {k: [(a[0], np.sqrt((a[1] ** 2 + b[1] ** 2) / 2)) for a, b in zip(Fs[0][k], Fs[1][k])] for k in M}; judge(M, F, "VIDEO, floor by moved bytes")
for k in M:
    for j in (0, 1): c, m, _, _ = M[k][j]; b = np.median(dB(m)[(c > .2) & (c < .6)]); print(names[j], k, "| video", rows(c, dB(m) - b, (.93, 1.1)), "| moved", rows(c, dB(F[k][j][1]) - b, (.93, 1.1))); print("    low end (Hz:dB)", " ".join(f"{a / 2 / S[0][j][2] * R:.0f}:{v:.0f}" for a, v in zip(c, dB(m) - b) if a < .2))
