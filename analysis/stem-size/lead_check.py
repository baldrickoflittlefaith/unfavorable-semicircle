"""The lead's own check of STEM's turning shape, with nothing fitted. A shape that is only turned keeps the distances between its points.
nice python3 -B analysis/stem-size/lead_check.py > analysis/stem-size/lead_check.txt"""
import numpy as np
P = np.fromfile("viewer/composites/one-offs/stem.rgb", np.uint8).reshape(-1, 3).astype(float); print("frames", len(P))
def hold(P, n):
    d = np.abs(np.diff(P, axis=0)).max(1); m = len(d) // n * n; return [round(float(v), 3) for v in np.bincount(np.flatnonzero(d[:m] > 15) % n, minlength=n) / max((d[:m] > 15).sum(), 1)]
print("steps over 15 levels, by place in six:", hold(P, 6)); C = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(float); print("the same for CULLET:", hold(C, 6))
k = (int(np.argmax(hold(P, 6))) + 1) % 6; n = (len(P) - k) // 6; Q = np.median(P[k:k + 6 * n].reshape(n, 6, 3), 1); print("colours", n)
R = 49032; g = np.random.default_rng(0); full = min(n - 3 * R, R) - 700; i, j = g.integers(700, full, (2, 200000)); D = lambda s: np.linalg.norm(Q[i + s] - Q[j + s], axis=1); a = D(0); print("typical distance between two points %.1f levels" % np.median(a))
for r in (1, 2, 3):
    f = lambda s: np.corrcoef(a, D(s))[0, 1]; b = D(r * R); sc = (a @ b) / (a @ a); print("round 1 against round %d: distances agree %.3f, scale %.3f, typical miss %.2f levels | moved by 100 colours %.3f, by 500 %.3f | colours themselves agree %s" % (r + 1, f(r * R), sc, np.median(np.abs(b - sc * a)), f(r * R + 100), f(r * R + 500), [round(float(np.corrcoef(Q[700:full, c], Q[700 + r * R:full + r * R, c])[0, 1]), 2) for c in range(3)]))
S = [s for s in range(20000, n - full - 1, 211) if min(abs(s - r * R) for r in (1, 2, 3)) > 1000]; v = [np.corrcoef(a, D(s))[0, 1] for s in S]; print("%d other places: best %.3f, middle %.3f" % (len(v), max(v), np.median(v)))
# mirror check: a turn keeps handedness. Sign of the volume of four random points
t = g.integers(700, full, (4, 100000)); V = lambda s: np.linalg.det(np.stack([Q[t[1] + s] - Q[t[0] + s], Q[t[2] + s] - Q[t[0] + s], Q[t[3] + s] - Q[t[0] + s]], 1)); u = V(0); big = np.abs(u) > np.quantile(np.abs(u), .5); print("same handedness:", [round(float((np.sign(u[big]) == np.sign(V(r * R)[big])).mean()), 3) for r in (1, 2, 3)])
