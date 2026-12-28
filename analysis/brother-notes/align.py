"""Test 5 and 3a: windows of one score laid over another with the same samples.   python -B align.py A.tsv B.tsv [window s] [lowest and highest time factor]
For each window of A: the best time factor and start in B; the share of its notes that are there; the same for exchanged labels (20 orders) and backwards."""
import sys, csv, numpy as np
rg = np.random.default_rng(2); STEP = .02
def load(f):
    o = []
    for r in csv.DictReader(open(f), delimiter="\t"):
        x = (float(r["seconds"]), int(r["sample"][1:]) * 100 + int(r["semitone"]) + 50)
        if not any(abs(x[0] - y[0]) < .05 and x[1] == y[1] for y in o[-12:]): o.append(x)
    return np.array([x[0] for x in o]), np.array([x[1] for x in o])
def best(t, l, T, Lb, F, second=False):          # t from the window's start
    I, J = np.nonzero(l[:, None] == Lb[None]); o = []
    if not len(I): return (0, 1, 0, 0, 0)
    lo = -60 - T.max(); n = int((2 * T.max() + 400) / STEP)
    for f in F:
        b = ((T[J] - f * t[I] - lo) / STEP).astype(int); ok = (b >= 0) & (b < n); key = np.unique(b[ok] * 4096 + I[ok]); h = np.bincount(key // 4096, minlength=n); h = h + np.r_[h[1:], 0] + np.r_[0, 0, h[:-2]] * 0; h3 = h + 0; k = int(h3.argmax()); o.append((h3[k], f, k))
    v, f, k = max(o); st = lo + (k + 1) * STEP; r = [int(v), float(f), float(st)]
    if second:
        b = ((T[J] - f * t[I] - lo) / STEP).astype(int); key = np.unique(b * 4096 + I); h = np.bincount(key // 4096, minlength=n); h = h + np.r_[h[1:], 0]; h[max(0, k - 50):k + 51] = 0; r += [int(h.max()), lo + (int(h.argmax()) + 1) * STEP]
    return r
if __name__ == "__main__":
    ta, la = load(sys.argv[1]); tb, lb = load(sys.argv[2]); w = float(sys.argv[3]) if len(sys.argv) > 3 else 15.; F = np.arange(float(sys.argv[4]) if len(sys.argv) > 4 else 1., (float(sys.argv[5]) if len(sys.argv) > 5 else 1.4) + 1e-9, .0005 * 15 / w * 2); print("notes", len(ta), len(tb), "factors", len(F))
    for a in np.arange(0, ta.max() - w / 2, w):
        g = (ta >= a) & (ta < a + w); t = ta[g] - a; l = la[g]
        if len(t) < 8: continue
        v = best(t, l, tb, lb, F, True); m = [best(t, rg.permutation(l), tb, lb, F)[0] for _ in range(20)]; bk = best(t.max() - t, l, tb, lb, F)[0]; print("%5.0f s: %3d notes, best %3d (%.2f) at factor %.4f from %.2f s; next place %d at %.2f; labels exchanged middle %d highest %d; backwards %d" % (a, len(t), v[0], v[0] / len(t), v[1], v[2], v[3], v[4], np.median(m), max(m), bk), flush=True)
