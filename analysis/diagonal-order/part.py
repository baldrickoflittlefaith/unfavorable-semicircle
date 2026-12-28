"""Check 6: halving order with the cube's middle free.   part.py"""
import numpy as np, numba as nb; from data import *
@nb.njit
def wrong(P, a, b, p, mir, depth):
    w, x, y, z = p[:4] / np.sqrt((p[:4] ** 2).sum()); R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    if mir: R[0] = -R[0]
    n = len(P); g = 1 << depth; s = p[7]; code = np.empty(n, np.int64); v = np.empty(3, np.int64); out = 0
    for i in range(n):
        k = 0
        for c in range(3): u = int(np.floor((R[c, 0] * P[i, 0] + R[c, 1] * P[i, 1] + R[c, 2] * P[i, 2] - p[4 + c] + s / 2) / s * g)); out += u < 0 or u >= g; v[c] = min(max(u, 0), g - 1)
        for t in range(depth - 1, -1, -1): k = k * 8 + ((v[0] >> t & 1) * 4 + (v[1] >> t & 1) * 2 + (v[2] >> t & 1))
        code[i] = k
    t = 0.
    for i in range(len(a)): t += 1. if code[a[i]] > code[b[i]] else (.5 if code[a[i]] == code[b[i]] else 0.)
    return t / len(a) + 2. * out / n
@nb.njit
def climb(P, a, b, p, mir, E, steps, seed, depth):
    np.random.seed(seed); best = wrong(P, a, b, p, mir, depth); w = .15
    for _ in range(steps):
        q = p.copy()
        for c in range(4): q[c] += np.random.normal(0, w)
        for c in range(4, 7): q[c] += np.random.normal(0, w * E * .5)
        q[7] = min(max(q[7] * np.exp(np.random.normal(0, w * .5)), E), 4 * E); v = wrong(P, a, b, q, mir, depth)
        if v < best: best = v; p = q; p[:4] /= np.sqrt((p[:4] ** 2).sum()); w = min(w * 1.5, .3)
        else: w = max(w * .98, .003)
    return best, p
@nb.njit
def many(P, a, b, S, mir, depth):
    o = np.empty(len(S))
    for t in range(len(S)): o[t] = wrong(P, a, b, S[t], mir[t], depth)
    return o
def search(P, starts, top, steps, seed=1, depth=6):
    r = np.random.default_rng(seed); P = P - (P.max(0) + P.min(0)) / 2; E = 2 * np.percentile(L(P), 98); n = len(P); sub = np.sort(r.choice(n, min(1500, n), replace=False)); Q = np.ascontiguousarray(P[sub]); i, j = np.sort(r.integers(0, len(Q), (2, 4000)), 0); k = i < j
    S = np.c_[r.normal(size=(starts, 4)), r.uniform(-1, 1, (starts, 3)) * E, E * np.exp(r.uniform(0, np.log(4), starts))]; mir = r.random(starts) < .5; s = many(Q, i[k], j[k], S, mir, depth); o = np.argsort(s)[:top]
    B = min(((*climb(Q, i[k], j[k], S[t], mir[t], E, steps, int(t), depth), bool(mir[t])) for t in o), key=lambda x: x[0]); a, b = np.sort(r.integers(0, n, (2, 60000)), 0); k = a < b; return wrong(np.ascontiguousarray(P), a[k], b[k], B[1], B[2], depth), B[1][7] / E
if __name__ == "__main__":
    r = np.random.default_rng(8); X = {f"OURS {k}, first 6,000": load("v-" + k)[:6000] for k in ("remesh2", "remesh", "remesh2-b", "remesh-b")}; D = load("diagonal"); X["DIAGONAL"] = D
    for m in (1024, 256): X.update({f"DIAGONAL, runs of {m} shuffled, {t}": runs(D, m, r) for t in range(3)})
    for v in (0, 3): X[f"SLIM {v}"] = load(f"slim-{v}")
    for k, T in X.items(): w, s = search(T.mean(1), 200000, 60, 1500); print(f"{k:36s} W {w:.3f} | side {s:.2f} times the extent", flush=True)
    print("in five stretches of 2,940, each with its own cube")
    for k in ["diagonal", "v-remesh2", "v-remesh", "v-remesh2-b", "v-remesh-b", "v-decimate", "v-ico", "v-metaball", "v-cubes", "v-strips", "v-tipsify", "v-walk"]: T = load(k); w = [search(T[a:a + 2940].mean(1), 60000, 30, 1000)[0] for a in range(0, 14700, 2940) if a + 2500 < len(T)]; print(f"   {k:12s} middle {np.median(w):.3f} | {np.round(w, 3).tolist()}", flush=True)
