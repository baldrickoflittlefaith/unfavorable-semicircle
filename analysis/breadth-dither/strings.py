"""F4.   nice PYTHON -B analysis/breadth-dither/strings.py > analysis/breadth-dither/strings.txt"""
import sys; sys.path.insert(0, "analysis/breadth-dither"); from stats import *; from collections import defaultdict
rng = np.random.default_rng(7)
def lines(H):
    out = []
    for i in range(128):
        a = []
        for j in range(1, 1023):
            if H[i, j] < 0: out.append(a); a = []
            elif not a or a[-1][0] != H[i, j]: a.append((int(H[i, j]), i // 16 * 8 + j // 128, i, j))
        out.append(a)
    return [a for a in out if len(a) > 5]
L = lines(H0); T = np.zeros((64, 7, 7, 7)); G = np.zeros((7, 7, 7)); [np.add.at(T, (a[i][1], a[i - 2][0], a[i - 1][0], a[i][0]), 1) for a in L for i in range(2, len(a))]; G = T.sum(0) + 1e-6; G /= G.sum(2, keepdims=True); Q = T + G; Q = Q.cumsum(3) / Q.sum(3, keepdims=True)
def draw():
    o = []
    for a in L:
        b = a[:2]
        for i in range(2, len(a)): b.append((int(min(6, np.searchsorted(Q[a[i][1], b[-2][0], b[-1][0]], rng.random()))),) + a[i][1:])
        o.append(b)
    return o
def pairs(L, k):
    D = defaultdict(list); n = 0; ex = []; tot = 0
    for a in L:
        for i in range(len(a) - k + 1):
            t = tuple(c[0] for c in a[i:i + k]); tot += 1
            if all(np.mean([t[j] == t[j - p] for j in range(p, k)]) < .8 for p in (2, 3, 4)): D[t].append(a[i][2:])
    for t, p in D.items():
        for i, x in enumerate(p):
            for y in p[i + 1:]:
                if abs(x[0] - y[0]) > 8 or abs(x[1] - y[1]) > 40: n += 1; ex.append(("forwards", t, x, y))
            if t < t[::-1]:
                for y in D.get(t[::-1], []): n += 1; ex.append(("backwards", t, x, y))
    return n, tot, ex
R = [draw() for _ in range(20)]
for k in (8, 10, 12, 16):
    n, tot, ex = pairs(L, k); w = [pairs(r, k)[0] for r in R]; print(f"k = {k}: {tot} strings, equal pairs {n}, drawn {np.mean(w):.1f} (from {min(w)} to {max(w)}), ratio {n / max(np.mean(w), 1e-9):.2f}")
    if k >= 12: [print("   ", d, "".join("RYGCBMn"[c] for c in t), x, y) for d, t, x, y in ex[:12]]
