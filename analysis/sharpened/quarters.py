"""Q: LOYAL's quarters against each other, and the nearest unsharp settings.   nice PY -B analysis/sharpened/quarters.py FOLDERS_WITH_PHOTOGRAPHS > analysis/sharpened/quarters.txt"""
from patterns import *
from collections import Counter
v = real()["LOYAL"][0].reshape(-1, 3); v = np.r_[v[2:], v[:2]].reshape(256, 256, 3); N = ("top left", "top right", "bottom left", "bottom right"); Q = {n: v[y + 1:y + 127, x + 1:x + 127] for n, (y, x) in zip(N, ((0, 0), (0, 128), (128, 0), (128, 128)))}
def best(a, b):
    o = (0,)
    for u in range(8):
        c = np.rot90(b[:, ::-1] if u > 3 else b, u % 4); 
        for dy in range(-8, 9):
            for dx in range(-8, 9):
                p, q = a[max(0, dy):126 + min(0, dy), max(0, dx):126 + min(0, dx)], c[max(0, -dy):126 - max(0, dy), max(0, -dx):126 - max(0, dx)]; r = np.corrcoef(p.ravel(), q.ravel())[0, 1]
                if abs(r) > abs(o[0]): o = (r, u, dy, dx)
    return o
r = np.random.default_rng(2)
for i in range(4):
    for j in range(i + 1, 4):
        a, b = Q[N[i]], Q[N[j]]; g = [best(x, y) for x, y in ((a.mean(2), b.mean(2)), (a[..., 0], b[..., 0]), (a[..., 1], b[..., 1]), (a[..., 2], b[..., 2]))]; n = max(abs(best(a.mean(2), np.roll(b.mean(2), int(r.integers(16, 112)), 0))[0]) for _ in range(200))
        print(N[i], "|", N[j], "| brightness, red, green, blue:", ", ".join("%.3f (direction %d, shift %d %d)" % x for x in g), "| best of 200 moved %.3f" % n, flush=True)
T = [t for t in tests(128) if t[1] == "unsharp"]
for n in N[1:]:
    h = hist(Q[n][2:-2, 2:-2].mean(2) >= 128); d = np.array([np.abs(t[3] - h).sum() / 2 for t in T]); k = np.argsort(d)[:20]; print(n, "| 20 nearest unsharp test pictures, (radius, amount, passes):", Counter(T[i][2] for i in k).most_common(6), "sources", Counter(T[i][0] for i in k).most_common(4), "distance %.2f to %.2f" % (d[k[0]], d[k[-1]]))
