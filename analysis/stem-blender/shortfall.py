"""How far the first group of a row falls short of its place, by disc: a share of the jump (shape) or a number of levels (video)?   nice PYTHON -B analysis/stem-blender/shortfall.py WORK > analysis/stem-blender/shortfall.txt"""
import sys; sys.path.insert(0, "analysis/stem-blender"); from pooled import *
M = rounds().mean(2); X = []
for k in S:
    v, l = [], []
    for s in (0, 1024):
        for r in range(3):
            a = S[k] + s; x = M[r, a:a + 1024]; q = turn(x, sub)[0](sub)
            for i in range(16, 1024, 16): u = q[i - 1] - q[i]; n = np.linalg.norm(u); v.append((x[i] - q[i]) @ u / n); l.append(n)
    v, l = np.array(v), np.array(l); X.append((v.mean(), v.std() / np.sqrt(len(v)), l.mean())); print(f"disc {k:8s} jump {l.mean():5.1f} levels, short by {v.mean():.2f} +- {X[-1][1]:.2f} levels = {v.mean()/l.mean():.3f} of the jump")
X = np.array(X); y, s, l = X.T; w = s ** -2
for n, b in (("same number of levels", np.ones(7)), ("same share of the jump", l)): c = (w * b * y).sum() / (w * b * b).sum(); print(f"{n}: best {c:.3f}, chi-square {(w * (y - c * b) ** 2).sum():.1f} for 6")
