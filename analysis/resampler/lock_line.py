"""lock_line.py WORK HEARTHSTONE DOOM3: delay of each window of 4 s for both layers of LOCK's left channel, and the straight line through it (CHECKS.txt, change 1)"""
import sys; sys.argv = [sys.argv[0], "lock"] + sys.argv[1:]
from run import *
k = np.arange(n) * df; res = [[], []]
wins = [(a, T4) for a in range(3 * R, 1636 * R, T4 * 2)]
for w in wins:
    A, B, C = gather(X[0], S[0], [w], 0, df, n, e); h, g = solve(A, B)
    for j in (0, 1): u = k * 2 * S[0][j][2]; m = (u > .2) & (u < .6); t = np.arange(-30, 30, .05); q = np.abs(np.exp(2j * np.pi * np.outer(t, k[m])) @ (h[m, j] * g[m, j])) / (np.abs(h[m, j]) * g[m, j]).sum(); i = q.argmax(); res[j].append((w[0] + T4 / 2, t[i], q[i]))
for j in (0, 1):
    r = np.array(res[j]); ok = r[:, 2] > .5; c = np.polyfit(r[ok, 0], r[ok, 1], 1); s = np.abs(r[ok, 1] - np.polyval(c, r[ok, 0]))
    for _ in range(5): g = s < max(.1, 3 * np.median(s)); c = np.polyfit(r[ok][g, 0], r[ok][g, 1], 1); s = np.abs(r[ok, 1] - np.polyval(c, r[ok, 0]))
    P = S[0][j][2]; print(f"{names[j]}: {ok.sum()} of {len(r)} windows clear, {g.sum()} on the line (usual miss {np.median(s):.3f} samples); line {c[1]:+.4f} {c[0]:+.3e} a sample; so {P * (1 + c[0]) * 6:.6f} samples of 48,000 a byte, first value at {S[0][j][1] * (1 + c[0]) + c[1]:.3f} (of 8,000 a second); value rate {8000 / (P * (1 + c[0])):.4f}")
    print("   ", *(f"{a / R:.0f}s:{b:+.2f}({q:.2f})" for a, b, q in r[::8]))
np.save(W + "/lock_delays.npy", np.array(res))
