"""python -B delock.py > delock.txt : change 3 of CHECKS.txt. Needs cut/DELOCK.npy from steps_cut.py. Writes SCRATCH/delock-states.npz."""
from lib import *
from scipy.ndimage import binary_dilation as bd
f = load("one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4"); c = np.load(S / "cut/DELOCK.npy")
for tag, x in (("copy in use", f), ("reupload", c)):
    d = np.abs(np.diff(x.astype(np.int16), axis=0)).mean((1, 2, 3)); n = np.arange(1, len(d) + 1); print(tag, *[f"| steps >= {t}: {(d >= t).sum()}, remainders of 3 {np.bincount(n[d >= t] % 3, minlength=3)}, of these on every 30th frame {((d >= t) & (n % 30 == 0)).sum()}" for t in (1, 4, 6, 10)])
    if tag == "copy in use": e = n[(d >= 6) & (n % 3 == 2)]
b = np.r_[0, e, len(f)]; print("states", len(e) + 1, "; they last (tenths of a second)", [int(round(v / 3)) for v in np.diff(b)])
A, C = (np.array([x[i:j].mean(0) for i, j in zip(b[:-1], b[1:])]) for x in (f, c)); ever = (A.min(3) > 110).any(0); free = ~bd(ever, np.ones((9, 9))); print("pixels 4 or more from a line:", free.sum()); np.savez(S / "delock-states.npz", A=A, C=C, b=b, free=free)
def like(x, y): x = x - x.mean(); y = y - y.mean(); return float((x * y).sum() / np.sqrt((x * x).sum() * (y * y).sum()))
N = len(A); g = A.mean(3); g0 = g - g.mean(0); gc = C.mean(3) - C.mean(3).mean(0)
def best(x, y, R=12):
    o = []
    for dy in range(-R, R + 1):
        for dx in range(-R, R + 1):
            m = free & np.roll(free, (dy, dx), (0, 1)); m[:max(dy, 0)] = 0; m[100 + min(dy, 0):] = 0; m[:, :max(dx, 0)] = 0; m[:, 100 + min(dx, 0):] = 0
            o.append((like(np.roll(x, (dy, dx), (0, 1))[m], y[m]), dy, dx))
    z = [v for v in o if v[1:] != (0, 0)]; return max(o), max(z), o[len(o) // 2][0]
ctl = [max(best(g0[i], g0[i + 10])[0][0] for i in [j]) for j in range(0, N - 10)]; lim = np.quantile(ctl, .95); B = [best(g0[i], g0[i + 1]) for i in range(N - 1)]
print(f"b) limit from states 10 apart {lim:.3f}; pairs whose best shift is not 0 and above it: {sum(v[0][1:] != (0, 0) and v[0][0] > lim for v in B)} of {N - 1}; best at shift 0: {sum(v[0][1:] == (0, 0) for v in B)}; likeness at shift 0, median {np.median([v[2] for v in B]):.3f}")
print("   shifts found:", [(i, v[0][1], v[0][2], round(v[0][0], 2)) for i, v in enumerate(B) if v[0][1:] != (0, 0) and v[0][0] > lim][:30])
Y = lambda X: X[:, free]; parts = {"brightness": Y(A).mean(2), "red minus green": Y(A)[..., 0] - Y(A)[..., 1], "blue minus green": Y(A)[..., 2] - Y(A)[..., 1]}
for k, v in parts.items(): m = v.mean(0); print(f"c) {k}: variance over the pixels of the average of all {m.var():.0f}, of the rest of a state {(v - m).var(1).mean():.0f}; likeness of single states to the average, median {np.median([like(q, m) for q in v]):.2f}")
R = free & free[::-1, ::-1]; rng = np.random.default_rng(1); ch = [like(g0[i][R], g0[j][::-1, ::-1][R]) for i, j in rng.integers(0, N, (1000, 2))]; print(f"d) limit, turned by 180 degrees: {max(ch):.3f}")
print("   ", [(i, j, round(like(g0[i][free], g0[j][free]), 2), round(like(gc[i][free], gc[j][free]), 2)) for i in range(N) for j in range(i + 3, N) if min(like(g0[i][free], g0[j][free]), like(gc[i][free], gc[j][free])) > max(ch)])
