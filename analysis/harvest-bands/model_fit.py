"""The rows laid on the list of a flat slab. See CHECKS.txt. PYTHON -B analysis/harvest-bands/model_fit.py WORK"""
import sys; sys.path.insert(0, "analysis/harvest-bands")
import numpy as np; from squares import squares; from scipy.stats import theilslopes
S = squares(); rows = [S[(S[:, 0] == r)][:116, 2:4].astype(np.float32) for r in range(70)]
def lay(C, up):
    "best run of the list for each row: start, middle distance. The lower sheet for rows 630 to 674, the upper one after"
    n = len(C) - 116; out = []
    for r, q in enumerate(rows):
        d = np.where(up[:n] == (r > 44), 0, 1e6).astype(np.float32)
        for j in range(2, 115, 6): d += np.minimum(np.sqrt(((C[j:j + n] - q[j]) ** 2).sum(1)), 8)
        c = np.argsort(d)[:200]; e = np.array([np.median(np.sqrt(((C[i:i + len(q)] - q) ** 2).sum(1))) for i in c]); k = e.argmin(); out.append((c[k], e[k]))
    return np.array(out)
def boxorder(C, D):
    k = np.clip(((C - [-10.5, -11., -58.69]) / 138 * 2 ** D).astype(np.int64), 0, 2 ** D - 1); key = np.zeros(len(C), np.int64)
    for b in range(D - 1, -1, -1):
        for a in (2, 0, 1): key = key * 2 + (k[:, a] >> b & 1)
    return np.argsort(key, kind="stable")
def cuts(C, place):
    "pieces of 29 squares: shape, best distance near the row's place"
    out = []
    for r, q in enumerate(rows):
        if r == 45: continue
        for a in range(0, 87, 29):
            w = q[a:a + 29]; lo, hi = max(0, int(place[r]) + a - 400), min(len(C) - 29, int(place[r]) + a + 400); e = np.sort(np.linalg.eigvalsh(np.cov(w.T)))
            out.append((np.sqrt(e[1] / max(e[0], .05)), min(np.median(np.sqrt(((C[i:i + 29] - w) ** 2).sum(1))) for i in range(lo, hi)), r, a))
    return np.array(out)
if __name__ == "__main__":
    k = np.r_[0:45, 46:70]; use = np.array([i for i in range(68) if i != 44]); keep = {}
    for D in (7, 8):
        C = np.load("%s/slab%d.npz" % (sys.argv[1], D))["centre"]
        for nm, X in (("Remesh", C), ("plain box order", C[boxorder(C, D)])):
            o = lay(X[:, :2], X[:, 2] > 10.3)[k]; p = o[:, 0]; s, c, lo, hi = theilslopes(p, k); s1 = theilslopes(p[:45], k[:45])[0]; s2 = theilslopes(p[45:], k[45:])[0]
            print("%d halvings, %s: %d squares; places rise in %d of 67 pairs; middle distance %.2f; %.0f points a row (95%%: %.0f to %.0f; lower sheet %.0f, upper %.0f); distance from the line: middle %.1f, largest %.1f rows" % (D, nm, len(X), (np.diff(p)[use] > 0).sum(), np.median(o[:, 1]), s * 6, lo * 6, hi * 6, s1 * 6, s2 * 6, np.median(np.abs(p - s * k - c)) / s, np.abs(p - s * k - c).max() / s), flush=True)
            if D == 8: full = np.zeros(70); full[k] = p; keep[nm] = cuts(X[:, :2], full); print("   places:", p.astype(int).tolist())
    a, b = keep["Remesh"], keep["plain box order"]; t = np.quantile(a[:, 0], .85); m = (a[:, 0] >= t) & (a[:, 0] > 3)
    print("CUTS: %d pieces of %d run along one direction (over 3 to 1): mean distance Remesh %.2f, plain %.2f; Remesh nearer in %d | the other pieces: %.2f, %.2f" % (m.sum(), len(a), a[m, 1].mean(), b[m, 1].mean(), (a[m, 1] < b[m, 1]).sum(), a[~m, 1].mean(), b[~m, 1].mean()))
