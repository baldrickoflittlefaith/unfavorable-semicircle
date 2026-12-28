"""The row length and the clock as causes of the lines that coherent.py found. Marks in CHECKS.txt."""
import resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import numpy as np
from lists import lists
from coherent import base, step
T = {"one-offs/jalvinsach": (1000, 4, 1.), "one-offs/loyal": (256, 4, 1.), "one-offs/gen": (240, 4, 1.), "one-offs/brill-49999-long": (1000, 4, 38 / 30)}
for n, x, W, r in lists():
    if n in T:
        W, m, r = T[n]
        for m in ((4, 6) if W == 240 else (4,)):
            for s, k in (("light", 1), ("rgb", 1), ("hue", 1), ("direction", 1)):
                e, share = step(base(x)[s], k); t = np.arange(len(e)); P = np.array([abs(np.exp(-2j * np.pi * ((r * h / W * t) % 1)) @ e) ** 2 for h in range(1, W // 2)]); j = W // m - 1
                line = f"{n} 1/{m}, steps in {s}: power is above {np.mean(P[j] > np.delete(P, j)):.3f} of the {W // 2 - 2} other whole numbers of cycles a row, {P[j] / np.median(P):.1f} times their middle, highest other {np.delete(P, j).max() / np.median(P):.1f}"
                if r == 1:
                    q = e[:len(e) // W * W].reshape(-1, W); z = q @ np.exp(-2j * np.pi * np.arange(W) / m); line += f"; one phase in all rows {abs((z / np.abs(z).clip(1e-9)).mean()):.2f} (chance {1 / len(q) ** .5:.2f})"
                print(line)
    if n in ("one-offs/delock", "one-offs/crimp"):
        d = np.abs(np.diff(x.astype(int), axis=0)).max(1); i = np.flatnonzero(d > 0); print(f"{n}: {len(i)} changes in {len(x)} frames, places in three {np.bincount(i % 3, minlength=3).tolist()}, in six {np.bincount(i % 6, minlength=6).tolist()}; gaps {np.diff(i)[:30].tolist()}")
print("\nJALVINSACH and LOYAL, 1/4, with the columns that are bright in all rows left out (mean over 1.5 times the middle column): power over the mean of its neighbours")
for n, x, W, r in lists():
    if n in ("one-offs/jalvinsach", "one-offs/loyal"):
        p = x.reshape(-1, W, 3).astype(float); c = p.mean((0, 2)); lit = np.flatnonzero(c > 1.5 * np.median(c)); d = np.linalg.norm(np.diff(p, axis=1), axis=2); q = np.full(d.shape, np.nan); q[:] = d
        for cut in (False, True):
            z = np.log(q + 1); keep = np.ones(W - 1, bool)
            if cut: keep[lit[lit < W - 1]] = False; keep[lit[lit > 0] - 1] = False
            z = np.where(keep, z - z[:, keep].mean(), 0); m = z - (z[:, keep].mean(0).mean()); P = np.abs(np.fft.fft(np.where(keep, z, 0), axis=1)) ** 2
            f = P.mean(0); k = W // 4; b = np.r_[f[k - 12:k - 2], f[k + 3:k + 13]].mean() if False else None
            t = np.arange(W - 1); g = lambda y: (np.abs(z @ np.exp(-2j * np.pi * y * t)) ** 2).mean(); near = [g(.25 + i / W) for i in list(range(-12, -1)) + list(range(2, 13))]
            print(f"{n}, {'bright columns out' if cut else 'all columns'} ({(~keep).sum()} of {W} left out): {g(.25) / np.mean(near):.2f}, highest neighbour {np.max(near) / np.mean(near):.2f}; brightest columns {np.sort(lit)[:14].tolist()}")
