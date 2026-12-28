"""Steps 6 and 7 of CHECKS.txt."""
import sys, numpy as np
sys.path.insert(0, "analysis/stem-size"); from widths import *
print("6. Share of steps at each place in five, by size of step")
for n in ("stem", "cullet", "port", "run"):
    Q = unrepeat(load(n)); d = np.abs(np.diff(Q, axis=0)).max(1); pl = np.arange(1, len(d) + 1) % 5; print(" ", n.upper())
    for lo, hi in ((1, 1), (2, 2), (3, 3), (4, 5), (6, 8), (9, 15), (16, 40), (41, 255)):
        k = (d >= lo) & (d <= hi); h = np.bincount(pl[k], minlength=5); print(f"    steps of {lo}-{hi}: {k.sum():6d}  " + " ".join(f"{v / max(1, k.sum()):.2f}" for v in h))
    b = [np.bincount(pl[a:a + 10000][d[a:a + 10000] > 5], minlength=5) for a in range(0, len(d), 10000)]; b = [x for x in b if x.sum() >= 15]; print(f"    fullest place, by blocks of 10,000 pixels: {np.bincount([x.argmax() for x in b], minlength=5).tolist()}")
Q = unrepeat(load("stem")).astype(float); S = 245160
print("7. Rounds of STEM")
def hp(y, h):
    c = np.cumsum(np.pad(y, ((h + 1, h), (0, 0)), mode="edge"), 0); return y - (c[2 * h + 1:] - c[:-2 * h - 1]) / (2 * h + 1)
H = hp(Q, 200)
for k in (1, 2, 3):
    for off in (-80, -40, -10, -5, -1, 0, 1, 5, 10, 40, 80):
        s = k * S + off; a, b = H[1000:len(H) - s], H[1000 + s:]; m = min(len(a), S - 1000); a, b = a[:m], b[:m]; odd = np.arange(m) // 1000 % 2 == 1
        M = np.linalg.lstsq(a[odd], b[odd], rcond=None)[0]; e = b[~odd] - a[~odd] @ M; r2 = 1 - (e ** 2).sum() / (b[~odd] ** 2).sum()
        print(f"  round {k + 1} on round 1, moved {off:+d}: held-out share explained {r2:.3f}" + ("   matrix " + np.array2string(M.T, precision=2, separator=",").replace("\n", "") if off == 0 else ""))
