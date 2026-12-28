"""S9: the second cut of Remesh's boxes in the frame of the first.   nice PYTHON -B analysis/blender-steps/level2.py WORK > analysis/blender-steps/level2.txt"""
import sys; sys.path.insert(0, "analysis/blender-steps"); from gain import *
def second(x, R, c, e):
    q = (x - c) @ R; a = np.r_[0, np.cumsum(e)]; best = (-9,)
    for h in np.arange(.5, 3.01, .1):
        g = []
        for b in range(8):
            if e[b] < 40: g.append(0.); continue
            s = np.array([(b >> 2 & 1), (b >> 1 & 1), b & 1]) * 2 - 1; g.append(path(q[a[b]:a[b + 1]] - s * h, SG)[0])
        if np.mean(g) > best[0]: best = (float(np.mean(g)), round(float(h * 4), 1), np.round(g, 2).tolist())
    return best
if __name__ == "__main__":
    Z = np.load(sys.argv[1] + "/parts.npz"); r = np.random.default_rng(5)
    def both(x, st, sd=0): v, e, R, c, _ = fit(x, st, sd); return v, second(x, R, c, e)
    for nm in ("rest", "lump"):
        x = Z[nm].mean((0, 2)); v, s = both(x, 6000); print(f"{nm}: first cut {v:.2f}; second cut {s[0]:.2f}, side of the cube {s[1]} levels, by stretch {s[2]}", flush=True); w = []
        t = np.sqrt(x.var(0).mean() - .34 ** 2); n = len(x)
        for k in range(20):
            y = np.cumsum(r.normal(size=(n, 3)), 0); y = y / y.std(0) * t; y *= np.minimum(1, 2.2 * t / np.linalg.norm(y - y.mean(0), axis=1))[:, None]; v, s = both(y + r.normal(0, .34, y.shape), 1500, k); w.append((round(v, 2), round(s[0], 2)))
        print("   20 smooth walks, OURS (first, second):", w, "| highest second", max(a[1] for a in w), flush=True)
