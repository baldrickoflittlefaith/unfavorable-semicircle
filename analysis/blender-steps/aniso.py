"""S12: second and third cut with a side of its own for every axis.   nice PYTHON -B analysis/blender-steps/aniso.py WORK"""
import sys, itertools; sys.path.insert(0, "analysis/blender-steps"); from gain import *
@nb.njit
def tree(q, h, sg, depth):
    """gain of all eight-box orders one below the other: here the sequence inside one box, cut at 0"""
    return 0.
def cutgain(q, e, h):
    a = np.r_[0, np.cumsum(e)]; g = []; ends = []
    for b in range(8):
        s = np.array([b >> 2 & 1, b >> 1 & 1, b & 1]) * 2 - 1; v, f = path(q[a[b]:a[b + 1]] - s * h, SG); g.append(v); ends.append(f)
    return np.array(g), ends
def third(q, e, h, ends):
    a = np.r_[0, np.cumsum(e)]; g = []; w = []
    for b in range(8):
        s = np.array([b >> 2 & 1, b >> 1 & 1, b & 1]) * 2 - 1; c = np.r_[0, np.cumsum(ends[b])]
        for d in range(8):
            if ends[b][d] < 60: continue
            t = np.array([d >> 2 & 1, d >> 1 & 1, d & 1]) * 2 - 1; g.append(path(q[a[b] + c[d]:a[b] + c[d + 1]] - s * h - t * h / 2, SG)[0]); w.append(ends[b][d])
    return float(np.average(g, weights=w)) if g else 0.
H = (.4, .6, .8, 1., 1.2, 1.4, 1.6, 1.9, 2.2, 2.6, 6.)
def run(x, R, c, e, t):
    q = (x - c) @ R; T = {h: cutgain(q, e, np.array(h))[0] for h in itertools.product(H, repeat=3)}; ev = max(T, key=lambda h: T[h][::2].mean()); od = max(T, key=lambda h: T[h][1::2].mean()); al = max(T, key=lambda h: T[h].mean()); print(f"{t}: chosen on even {ev}, there {T[ev][::2].mean():.2f}, on the odd {T[ev][1::2].mean():.2f}; best on the odd {od}; all {al} {T[al].mean():.2f}; third cut {third(q, e, np.array(al), cutgain(q, e, np.array(al))[1]):.2f}", flush=True); return al
if __name__ == "__main__":
    S = sys.argv[1]; Z = np.load(S + "/parts.npz"); r = np.random.default_rng(5); F = np.load(S + "/gain.npz")
    for nm in ("rest", "lump"): x = Z[nm].mean((0, 2)); R, c = F[nm + "R"], F[nm + "c"]; run(x, R, c, path((x - c) @ R, SG)[1], nm)
    x = Z["rest"].mean((0, 2)); t = np.sqrt(x.var(0).mean() - .34 ** 2)
    for k in range(5): y = np.cumsum(r.normal(size=(len(x), 3)), 0); y = y / y.std(0) * t; y *= np.minimum(1, 2.2 * t / np.linalg.norm(y - y.mean(0), axis=1))[:, None]; y += r.normal(0, .34, y.shape); v, e, R, c, _ = fit(y, 1500, k); run(y, R, c, e, f"walk {k}, OURS")
