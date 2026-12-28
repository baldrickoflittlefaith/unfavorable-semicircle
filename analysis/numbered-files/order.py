"""TEST C. PY order.py FEATURES K N [NAME SHORTEST] > order-K.tsv: for every block length from 1 to 600 s, counted from the start of the sound: do the block ends fit the beginnings that the undone text order gives them? And the same after we put each soundtrack into text order (60, 150 and 400 files)."""
import sys, os, glob, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import *
@njit(fastmath=True, cache=True)
def ranks(C, ok, b, ends, starts, w):
    """C: running sums of the bands; b: first frame of every block; ends, starts: block numbers of the joins; rivals: the ten blocks on each side of the right one, so that a sound that only changes slowly gains nothing. Sum of -ln(rank share), joins used"""
    s = 0.; m = 0; d = C.shape[1]
    for i in range(len(ends)):
        e = b[ends[i] + 1]; a = b[starts[i]]
        if a + w >= len(C) or e < w or ok[e] - ok[e - w] < w or ok[a + w] - ok[a] < w: continue
        v = (C[e] - C[e - w]) / w; t = 0.
        for k in range(d): t += abs((C[a + w, k] - C[a, k]) / w - v[k])
        n = r = 1
        for o in range(max(0, starts[i] - 10), min(len(b) - 1, starts[i] + 11)):
            x = b[o]
            if o == starts[i] or o == ends[i] or x + w >= len(C) or ok[x + w] - ok[x] < w: continue
            u = 0.
            for k in range(d): u += abs((C[x + w, k] - C[x, k]) / w - v[k])
            n += 1; r += u <= t
        if n >= 5: s -= np.log(r / n); m += 1
    return s, m
def prepare(B):
    good = ~np.isnan(B).any(1); X = B.copy(); X[~good] = 0; X = (X - X[good].mean(0)) / (X[good].std(0) + 1e-3) * good[:, None]
    return np.concatenate([np.zeros((1, X.shape[1])), np.cumsum(X.astype(float), 0)]), np.concatenate([[0], np.cumsum(good)])
def joins(n, first, g):
    o = textorder(n, first); at = np.empty(n, int); at[o] = np.arange(n); k = np.arange(n - 1); new = k[at[k + 1] != at[k] + 1]      # file k -> file k + 1, which the sound does not play in succession
    p = np.arange(n - 1); old = p[o[p + 1] != o[p] + 1]                                                                              # places after which the sound does not go on with the next file
    if len(new) > 200: new = np.sort(g.choice(new, 200, False)); old = np.sort(g.choice(old, min(200, len(old)), False))
    return at[new], at[new + 1], old, old + 1
def test(C, ok, start, L, n, first, g, w=4, T=0):
    size = np.full(n, L); size[np.flatnonzero(textorder(n, first) == n - 1)[0]] = T - (n - 1) * L if T else L      # the last file is shorter, and stands in the middle of the sound
    b = np.round(start + np.concatenate([[0], np.cumsum(size)])).astype(np.int64); e, s, pe, ps = joins(n, first, g)
    return ranks(C, ok, b, e, s, w) + ranks(C, ok, b, pe, ps, w)
def scan(B, lo=1, hi=600):
    g = np.random.default_rng(3); good = np.flatnonzero(~np.isnan(B).any(1)); B = B[good[0]:good[-1] + 1]; C, ok = prepare(B); T = len(B) / 4; out = []; l = lo
    while l <= min(hi, T / 10.01):
        n = int(np.ceil(T / l - 1e-9))
        for first in (0, 1):
            if n > 10:
                u, m, p, mp = test(C, ok, 0, l * 4, n, first, g, T=T * 4)
                if m >= 3: out.append((gamma_tail(u, m), l, first, n, u / m, m, p / max(mp, 1)))
        l *= 1 + .5 / T
    return out
def plant(B, L, first):
    good = np.flatnonzero(~np.isnan(B).any(1)); B = B[good[0]:good[-1] + 1]; n = int(np.ceil(len(B) / (L * 4))); b = np.minimum(np.round(np.arange(n + 1) * L * 4).astype(int), len(B)); return np.concatenate([B[b[k]:b[k + 1]] for k in textorder(n, first)])
if __name__ == "__main__":
    F = sorted(glob.glob(sys.argv[1] + "/*.npz"), key=os.path.getsize)[int(sys.argv[2])::int(sys.argv[3])]
    if len(sys.argv) > 4: F = [f for f in glob.glob(sys.argv[1] + "/*.npz") if sys.argv[4] in f]
    for f in F:
        z = np.load(f); n = os.path.basename(f)[:-4]
        for c in range(2):
            if "B%d" % c not in z.files or (~np.isnan(z["B%d" % c]).any(1)).sum() < 80: continue
            B = z["B%d" % c]; o = scan(B, float(sys.argv[5]) if len(sys.argv) > 5 else 1)
            if not o: print(f"{n}\t{'LR'[c]}\tno length with 11 blocks", flush=True); continue
            t = max(o); q = np.sort([x[0] for x in o]); pl = []
            for k in (60, 150, 400):
                L = round((~np.isnan(B).any(1)).sum() / 4 / k, 3)
                for first in (0, 1):
                    if L < 1: continue
                    x = [y for y in scan(plant(B, L, first), L * .97, L * 1.03) if y[2] == first]
                    if x: x = max(x); pl.append(f"{k} files/{first}: {x[0]:.1f} at {x[1]:.2f} of {L}{'+' if x[0] > 9 and x[4] > x[6] and abs(x[1] / L - 1) < .01 else '-'}")
            print(f"{n}\t{'LR'[c]}\t{len(o)}\t{t[0]:.1f}\t{q[int(.99 * len(q))]:.1f}\t{t[1]:.3f}\t{t[2]}\t{t[3]}\t{t[4]:.2f}\t{t[5]}\t{t[6]:.2f}\t{'PASS' if t[0] > 9 and t[4] > t[6] else ''}\t{'; '.join(pl)}", flush=True)
