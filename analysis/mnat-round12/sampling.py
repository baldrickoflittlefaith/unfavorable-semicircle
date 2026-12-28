"""How UPRIGHT was made smaller from DELOCK. python -B sampling.py RAR WORK ; marks: CHECKS.txt, test 1b."""
import sys; from lib import *; from upright import packed, ix, first, FS, d, W
z = np.load(W + ("/upright2.npz" if len(sys.argv) > 3 else "/upright.npz")); d = z["e"] if len(sys.argv) > 3 else d; p = z["WebM_p"]; n = 13; ph = (np.arange(n) - n // 2) / n; g = np.arange(56) + .5 - 28; K = 3


def small(way, dy, dx, a=d, m=56):
    "a at UPRIGHT's size, slid by dy, dx UPRIGHT pixels, m x m"
    q = np.arange(m) + .5 - m / 2; y, x = (q + dy) / p[0] + p[3], (q + dx) / p[1] + p[4]
    if way == "one pixel": return a[np.floor(y).astype(int) % 100][:, np.floor(x).astype(int) % 100]
    if way == "two neighbours": Y, X = np.meshgrid(y - .5, x - .5, indexing="ij"); return map_coordinates(a, [Y, X], order=1, mode="grid-wrap")
    def w(c, s):
        M = np.zeros((m, 100)); lo, hi = c - .5 / s, c + .5 / s
        for i in range(m):
            for k in range(int(np.floor(lo[i])), int(np.ceil(hi[i]))): M[i, k % 100] += (min(k + 1, hi[i]) - max(k, lo[i])) * s
        return M
    return w(y, p[0]) @ a @ w(x, p[1]).T
WAYS = ("average of the area", "two neighbours", "one pixel"); T = {w: {(i, j): small(w, ph[i], ph[j]) for i in range(n) for j in range(n)} for w in WAYS}
cols = lambda t: np.stack([t[3 + i:53 + i, 3 + j:53 + j].ravel() for i in range(-3, 4) for j in range(-3, 4)], 1); X = {w: {k: cols(t) for k, t in T[w].items()} for w in WAYS}
gr = GROUP.ravel() % 4; PRE = {w: {} for w in WAYS}
for w in WAYS:
    for k, x in X[w].items():
        L = []
        for h in range(4):
            t = gr != h; m = x[t].mean(0); Z = x[t] - m; L.append((np.linalg.solve(Z.T @ Z + 30 * t.sum() * np.eye(49), Z.T), m))
        PRE[w][k] = L


def frame(f, w, whole):
    "best place and explained share. whole = slides in whole pixels to try; the filter is fitted without the pixels it predicts"
    best = (-9,)
    for sy, sx in whole:
        F = np.roll(f, (sy, sx), (0, 1)); v = np.zeros((50, 50), bool); v[max(0, sy):50 + min(0, sy), max(0, sx):50 + min(0, sx)] = 1; v = v.ravel(); y = F.ravel()
        for k in PRE[w]:
            o = np.zeros(2500)
            for h, (M, m) in enumerate(PRE[w][k]): t = gr != h; b = y[t].mean(); o[~t] = (X[w][k][~t] - m) @ (M @ (y[t] - b)) + b
            e = 1 - ((y - o)[v] ** 2).sum() / ((y[v] - y[v].mean()) ** 2).sum()
            if e > best[0]: best = (e, sy + ph[k[0]], sx + ph[k[1]], o.reshape(50, 50), F, v.reshape(50, 50))
    return best


def r39(f): return (co(f[39:], f[:-39]) + co(f[:, 39:], f[:, :-39])) / 2


def run(V, s, name, st=1):
    "V frames, s slides found in test 1"
    out = {w: [] for w in WAYS}
    for f, q in zip(V[::st], s[::st]):
        a, b = np.round(q).astype(int); wh = [(a + i, b + j) for i in (-1, 0, 1) for j in (-1, 0, 1) if max(abs(a + i), abs(b + j)) <= 4]
        for w in WAYS: out[w].append(frame(f.astype(float), w, wh))
    fi = first[::st] if len(V) == len(ix) else np.arange(len(V[::st])) < len(V[::st]) // 2; r = np.array([r39(f.astype(float)) for f in V[::st]])
    print(name, "| itself 39 away, middle: %.3f" % np.median(r)); print("\n".join(f"   {w}: explained, middle {np.median(e):.3f} (first half {np.median(e[fi]):.3f}, second {np.median(e[~fi]):.3f}); best way in {(e >= np.array([[x[0] for x in out[v]] for v in WAYS]).max(0)).sum()} of {len(e)} frames" for w in WAYS for e in [np.array([x[0] for x in out[w]])]), flush=True); return out


if __name__ == "__main__":
    import pickle; O = {}
    for c, f in FS.items(): O[c] = run(frames(f)[ix], z["WebM_s"], c, 3 if c == "WebM" else 6)
    pickle.dump(O, open(W + "/sampling.pkl", "wb")); full = np.zeros((362, 2)); full[ix] = z["WebM_s"]; full[ix[:-1] + 1] = z["WebM_s"][:-1]
    from scipy.ndimage import correlate
    if len(sys.argv) > 3: sys.exit()   # with the still ("still" as last word): the plants were run with the average
    H = z["h"].reshape(7, 7)
    for w in WAYS:
        V = np.array([np.clip(correlate(small(w, -a, -b), H)[3:53, 3:53] + z["c"], 0, 255) for a, b in full]); V[132:165] = 130; run(packed(V, 36535, "p")[ix], z["WebM_s"], "plant, " + w, 6)
