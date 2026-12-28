"Test 2 for pictures too small for the old marks, and the density measure for all.   PY -B analysis/rerun-pictures/t2_small.py OLDPICS.npz REAL.npz"
import numpy as np, sys
o = np.load(sys.argv[1]); Z = np.load(sys.argv[2]); r = np.random.default_rng(8); SRC = {k: o[k].astype(np.float32) for k in ("BROTHER", "PORT", "BRILL", "RUN", "CFO", "NODE", "GEN", "LOCK")}
D = lambda a, b: np.abs(a - b).mean()
def three(a):
    a = a.astype(np.float32); g = a[1::2, 1::2]; own = [D(g[1:], g[:-1]), D(g[:, 1:], g[:, :-1])]; h, w = a.shape[:2]; k = g[:(h - 1) // 2, :(w - 1) // 2]; nb = [(D(k, a[0:2 * k.shape[0]:2, 1:2 * k.shape[1]:2]) + D(k, a[2::2, 1::2][:k.shape[0], :k.shape[1]])) / 2, (D(k, a[1::2, 0::2][:k.shape[0], :k.shape[1]]) + D(k, a[1::2, 2::2][:k.shape[0], :k.shape[1]])) / 2]
    return np.array([D(a[2:], a[:-2]) / max(D(a[1:], a[:-1]), 1e-6), D(a[:, 2:], a[:, :-2]) / max(D(a[:, 1:], a[:, :-1]), 1e-6), min(own[0] / max(nb[0], 1e-6), own[1] / max(nb[1], 1e-6))])
def crop(h, w):
    while 1:
        a = SRC[r.choice(list(SRC))]; y, x = r.integers(0, a.shape[0] - h + 1), r.integers(0, a.shape[1] - w + 1); c = a[y:y + h, x:x + w]
        if (c.max(2) > 40).mean() > .2 and c.min() >= 0: return c
for k in ("FMI", "REVI"):
    a = Z[k]; h, w = a.shape[:2]; y, x = np.mgrid[:h, :w]; L = np.array([three(crop(h, w)) for _ in range(400)]); bar = L.min(0); M = {"rows": y % 2 == 1, "columns": x % 2 == 1, "grid": (y % 2 == 1) & (x % 2 == 1)}; print(f"{k} {w} x {h}: marks (lowest of 400 unwoven crops) rows {bar[0]:.3f}, columns {bar[1]:.3f}, grid {bar[2]:.3f}; middle of them", np.round(np.median(L, 0), 2).tolist())
    for i, (n, m) in enumerate(M.items()):
        v = np.array([three(np.where(m[..., None], crop(h, w), crop(h, w)))[i] for _ in range(400)]); u = np.array([three(np.where(m[..., None], crop(h, w), a))[i] for _ in range(400)]); print(f"   woven by us, {n}: two crops {(v < bar[i]).mean():.3f} under the mark, a crop woven into {k} {(u < bar[i]).mean():.3f}")
    t = three(a); print("   REAL:", ", ".join(f"{n} {t[i]:.3f}{' UNDER THE MARK' if t[i] < bar[i] else ''}" for i, n in enumerate(M)))
print("density of lit places in squares: lines two apart | neighbours (JALVINSACH and FOND are the known weaves)")
for k in Z.files:
    if k in ("GOLDEN-2022", "HARVEST", "DEPTH"): continue
    for name, a in (("rows", Z[k]), ("columns", Z[k].swapaxes(0, 1))):
        B = 50 if min(a.shape[:2]) >= 200 else max(8, min(a.shape[:2]) // 4 // 4 * 4); g = a.astype(float).max(2); m = np.where(a[..., 0] >= 0, g > np.median(g[a[..., 0] >= 0]), np.nan)
        def dens(s): q = m[s::4]; h = B // 4; return np.array([[np.nanmean(q[i:i + h, j:j + B]) for j in range(0, q.shape[1] - B + 1, B)] for i in range(0, m.shape[0] // 4 - h + 1, h)]).ravel()
        d = [dens(s) for s in range(4)]; c = lambda i, j: np.corrcoef(d[i], d[j])[0, 1]; t = (c(0, 2) + c(1, 3)) / 2; e = (c(0, 1) + c(1, 2) + c(2, 3)) / 3
        print(f"   {k} {name}: {c(0, 2):.2f} {c(1, 3):.2f} | {c(0, 1):.2f} {c(1, 2):.2f} {c(2, 3):.2f} ({len(d[0])} squares of {B}){'  TWO PICTURES by the mark' if e < t / 2 else ''}")
