"""The stronger forger J and check k2 (CHECKS.txt, ADDED LATER 5).  python3 -I lock2.py YUVDIR"""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[2])
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fill import *; from checks import *; from PIL import Image
R = PROJECT + "/"; S = sys.argv[1]
def joint(X, known, start, seed, rounds=6):
    rng = np.random.default_rng(seed); X = start.astype(float).copy(); full = np.ones(known.shape, bool); T = X[known]; kw = dict(max_iter=250, learning_rate=.05, max_leaf_nodes=15, min_samples_leaf=40, l2_regularization=5, early_stopping=False, random_state=0)
    gone = ~known; y, x = np.nonzero(gone); part = (np.arange(gone.sum()) + rng.integers(0, 3)) % 3; rg = lambda v: np.stack([np.sqrt(np.maximum(v.mean(1), 0)) * 3, (v[:, 0] - v[:, 1]) / 8, (v[:, 1] - v[:, 2]) / 8], 1); fold = rng.integers(0, 3, known.sum())
    for r in range(rounds):
        F = features(X, full); b = F[known]; pk = np.zeros_like(T); ms = []
        for f in range(3): m = [HistGradientBoostingRegressor(**kw).fit(b[fold != f], T[fold != f, c]) for c in range(3)]; pk[fold == f] = np.stack([q.predict(b[fold == f]) for q in m], 1); ms.append(m)
        nn = NearestNeighbors(n_neighbors=40).fit(rg(pk))
        for q in range(3):
            F = features(X, full); w = part == q; a = F[y[w], x[w]]; p = np.mean([np.stack([m.predict(a) for m in M], 1) for M in ms], 0); j = nn.kneighbors(rg(p), return_distance=False); X[y[w], x[w]] = T[j[np.arange(len(j)), rng.integers(0, 40, len(j))]]
    return X
def k2(X, phase, U, what="brightness"):
    X = X.astype(float); g = X.mean(2); n = phase.max() + 1; U = np.array(U); out = {}; hue = X[..., 0] - X[..., 1], X[..., 1] - X[..., 2]
    for s in range(n):
        V = (U + s) % n
        if s and set(V) & set(U): continue
        h = np.isin(phase, V); r = g - blur5(g, ~h); v = []
        fields = [r] if what == "brightness" else [np.where(g > 40, q - blur5(q, ~h), np.nan) for q in hue]
        for z in fields:
            for dy, dx in ((1, 1), (2, -1), (1, 0), (2, 1), (1, -1)):
                a, b = z[:-dy, 2:-2], z[dy:, 2 + dx: z.shape[1] - 2 + dx]; q = h[:-dy, 2:-2] & h[dy:, 2 + dx: z.shape[1] - 2 + dx] & np.isfinite(a) & np.isfinite(b)
                if (h[:-dy, 2:-2] & h[dy:, 2 + dx: z.shape[1] - 2 + dx]).sum() > 200: v.append(cor(a[q], b[q]))
        out[s] = np.mean(v)
    c = np.array([v for s, v in out.items() if s]); z = (out[0] - c.mean()) / c.std(ddof=1); return out[0], c.mean(), c.min(), c.max(), z, not (c.min() <= out[0] <= c.max()) and abs(z) > 4
if __name__ == "__main__":
    P = np.asarray(Image.open(R + "sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).astype(float); i = np.floor(np.arange(49342) * 19 / 15 + .35).astype(int)
    known = np.zeros(62500, bool); known[i] = 1; known = known.reshape(250, 250); phase = (np.arange(62500) % 19).reshape(250, 250); U = [3, 8, 12, 17]; L = np.load(S + "/lockfills.npy").astype(float); D = L[4]
    J = [joint(D, known, D, k) for k in range(1, 6)]; np.save(S + "/lockjoint.npy", np.stack(J).astype(np.uint8)); X = {"account": P, "N nearest": L[0], "I blend": L[1], "M model mean": L[2], "G grain copy 1": L[3], "D model draw 1": D, **{f"J joint draw {k + 1}": j for k, j in enumerate(J)}}
    s = [table(j, phase, U)[0] for j in J]; print("J joint draw, 5 seeds: shown, unseen (middle seed), times failed"); [print(f"  {c:32s} {s[0][c][0]:8.3f} {np.median([q[c][1] for q in s]):8.3f}   {sum(not q[c][2] >= .001 for q in s)}") for c in s[0] if c[0] != "k"]
    for w in ("brightness", "colour"):
        print(f"\nk2 links between unseen pixels, {w}: real gaps / other shifts mean, lowest, highest / distance in sd")
        for n, x in X.items(): r = k2(x, phase, U, w); print(f"  {n:16s} {r[0]:.3f} / {r[1]:.3f} {r[2]:.3f} {r[3]:.3f} / {r[4]:+.1f}{'  F' if r[5] else ''}", flush=True)
    print("\nl learned test", flush=True)
    for k in (1, 2, 3): a, c = learned(X[f"J joint draw {k}"], phase, U); print(f"  J joint draw {k} {a:.4f}  controls {min(c):.4f} to {max(c):.4f}{'  F' if a > max(c) and a > .52 else ''}", flush=True)
