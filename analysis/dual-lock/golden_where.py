"""Which pixels of GOLDEN hold DUAL's points?  python3 analysis/dual-lock/golden_where.py [OUT.png]"""
import sys, numpy as np
from pics import *
G = img(DOC + "june_22_GOLDEN_version.png").reshape(-1, 3); D = rgb(*[f"{SER}dual-{i}.rgb" for i in range(10)]); n = len(G); D = D[:len(D) // 2 * 2].reshape(-1, 2, 3).mean(1)[:n]
VG = rgb(ONE + "golden.rgb")
for name, X in (("2022 picture", G), ("video", VG)):
    e = np.abs(X - D).max(1); hit = e <= 6; k = np.flatnonzero(hit); print(name, "pixels within 6 of DUAL's point:", len(k), " by panel", [int(hit.reshape(769, 769)[a, b].sum()) for a in (slice(0, 384), slice(384, 769)) for b in (slice(0, 384), slice(384, 769))])
    d = np.diff(k); u, c = np.unique(d, return_counts=True); o = np.argsort(-c)[:12]; print("  commonest gaps between hits", [(int(u[i]), int(c[i])) for i in o], " first", k[:12], "last", k[-5:])
    print("  error of hits: mean per colour", np.abs(X - D)[hit].mean(0).round(2), " signed", (X - D)[hit].mean(0).round(2)); m = np.array([np.bincount(k % q, minlength=q).max() / len(k) * q for q in range(2, 1200)]); o = np.argsort(-m)[:8]; print("  spacing with the most hits on one remainder", [(int(i + 2), round(float(m[i]), 1)) for i in o])
    r = np.random.default_rng(1); c = [int((np.abs(X - np.roll(D, s, 0)).max(1) <= 6).sum()) for s in r.integers(2000, n - 2000, 200)]; print("  same count at 200 random shifts: mean", np.mean(c), "highest", max(c))
    # how much of GOLDEN off the black and grey is DUAL
    sat = np.ptp(X, 1) > 25; print("  coloured pixels", int(sat.sum()), " of the hits coloured", int((sat & hit).sum()))
hit = (np.abs(G - D).max(1) <= 6).reshape(769, 769); O = np.where(hit[..., None], G.reshape(769, 769, 3), 0)
if len(sys.argv) > 1: Image.fromarray(O.clip(0, 255).astype(np.uint8)).save(sys.argv[1])
rows = np.flatnonzero(hit.any(1)); cols = np.flatnonzero(hit.any(0)); print("rows with hits", len(rows), rows[:20], "columns", len(cols), cols[:40]); print("hits per row (first 40)", hit.sum(1)[:40])
# Solid patches of one colour can match by luck at some shifts, so also count (a) different rows with a hit, (b) hits whose colour is in no neighbouring pixel or hit.
def measure(X, s):
    h = (np.abs(X - np.roll(D, s, 0)).max(1) <= 6); r = np.flatnonzero(h); return len(r), len(np.unique(r // 769)), len(np.unique(X[r].round() // 4, axis=0))
r = np.random.default_rng(2); T = np.array([measure(G, int(s)) for s in r.integers(2000, n - 2000, 1000)]); t = measure(G, 0)
for i, nm in enumerate(("hits", "different rows with a hit", "different colours among hits")): print(f"{nm}: same place {t[i]}; 1,000 random shifts mean {T[:, i].mean():.1f}, highest {T[:, i].max()}")
y, x = np.divmod(np.flatnonzero(hit.ravel()), 769); print("hits on odd row and odd column", round(float(((y % 2 == 1) & (x % 2 == 1)).mean()), 3), " odd row", round(float((y % 2).mean()), 3), " odd column", round(float((x % 2).mean()), 3)); Y, X_ = np.divmod(np.flatnonzero(lit := G.max(1) > 40), 769); print("lit pixels on odd row and odd column", round(float(((Y % 2 == 1) & (X_ % 2 == 1)).mean()), 3))
b = np.histogram2d(y, x, bins=[np.linspace(0, 769, 5)] * 2)[0].astype(int); print("hits in a 4 x 4 grid of the picture\n", b)
j = int(T[:, 2].argmax()); s = int(np.random.default_rng(2).integers(2000, n - 2000, 1000)[j]); h = np.flatnonzero(np.abs(G - np.roll(D, s, 0)).max(1) <= 6); print("the shift with most colours:", s, "hits", len(h), "in rows", np.unique(h // 769, return_counts=True), "example GOLDEN / DUAL", G[h[:3]].tolist(), np.roll(D, s, 0)[h[:3]].tolist())
