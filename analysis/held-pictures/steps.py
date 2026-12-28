"""python -B steps.py OUT.tsv [VIDEO ...]: mark 1 of CHECKS.txt. Every pair (copy in use, other copy), and with three copies every pair. Without names: all of selection.tsv marked detail."""
from lib import *
import sys, itertools
NAMED = "LIMIT|WINGSET|UPRIGHT|LOVE|HULL|BRING|STEM|DIAGONAL|FOLD|RAPID|LONE|RETIO|SQEN|RESQEN|CRIMP|DELOCK|REDLOC|RATE|LANYARD|CREM|DDR DONE".split("|")
W = 5
def rebuffer(f, skip, n):
    buf = []; have = 0
    for b in stream(f):
        if skip: k = min(skip, len(b)); b = b[k:]; skip -= k
        while len(b):
            t = b[:n - have]; buf.append(t); have += len(t); b = b[len(t):]
            if have == n: yield np.concatenate(buf); buf = []; have = 0
    if have: yield np.concatenate(buf)
def head(f, n):
    o = []; k = 0
    for b in stream(f):
        o.append(b[:n - k]); k += len(o[-1])
        if k >= n: break
    return np.concatenate(o).astype(np.int16)
m = lambda x: np.abs(x).reshape(len(x), -1).mean(1) if len(x) else np.zeros(0)
def pair(a, b, block=1500):
    ha, hb = head(a, 1500), head(b, 1500); best = None
    for s in range(-5, 6):                                    # s > 0: A is later by s frames
        x, y = ha[max(s, 0):], hb[max(-s, 0):]; k = min(len(x), len(y)); d = m(x[:k] - y[:k]).mean()
        if best is None or d < best[0] - 1e-9: best = (d, s)
    s = best[1]; ga, gb = rebuffer(a, max(s, 0), block), rebuffer(b, max(-s, 0), block); pa = pb = None; R = []
    while True:
        x, y = next(ga, None), next(gb, None)
        if x is None or y is None: break
        k = min(len(x), len(y)); x, y = x[:k].astype(np.int16), y[:k].astype(np.int16)
        X, Y = (x, y) if pa is None else (np.concatenate([pa, x]), np.concatenate([pb, y])); o = 0 if pa is None else len(pa)
        sa = np.r_[0, m(np.diff(X, axis=0))][o:]; sb = np.r_[0, m(np.diff(Y, axis=0))][o:]; diff = m(x - y); lit = np.maximum(x.reshape(k, -1).max(1), y.reshape(k, -1).max(1)) > 24
        g = lambda z: (np.diff(z.mean(-1), axis=1) ** 2).mean((1, 2)) / 2 + (np.diff(z.mean(-1), axis=2) ** 2).mean((1, 2)) / 2
        na, nb = np.full(k, np.inf), np.full(k, np.inf)         # nearest frame of the other copy, 5 before to 5 after (after: within the block)
        for t in np.flatnonzero((np.minimum(sa, sb) < 1) & (np.maximum(sa, sb) >= 1)):
            lo, hi = max(0, o + t - W), o + t + W + 1
            nb[t] = m(X[lo:hi] - y[t]).min(); na[t] = m(Y[lo:hi] - x[t]).min()
        R.append(np.array([sa, sb, diff, lit, g(x), g(y), na, nb])); pa, pb = X[-W:], Y[-W:]
        if len(x) < block: break
    r = np.concatenate(R, 1); sa, sb, diff, lit, da, db, na, nb = r; on = np.flatnonzero(lit); q = np.zeros(len(sa), bool)
    if len(on): q[on[0]:on[-1] + 1] = True
    n = q.sum(); f = lambda z: 100 * (z & q).sum() / n; out = [s, len(sa), n, best[0]]
    for still, go in ((1, 4), (.25, 1)): out += [f((sb >= go) & (sa < still) & (nb > sb / 2)), f((sa >= go) & (sb < still) & (na > sa / 2))]
    both = q & (sa >= 4) & (sb >= 4); out += [f(sa >= 4), f(sb >= 4), f(sa == 0), f(sb == 0), diff[q].mean() / 2, diff[both].mean() if both.any() else np.nan, da[q].mean(), db[q].mean()]
    return out, r
if __name__ == "__main__":
    sel = [l.split("\t") for l in open(H / "selection.tsv", encoding="utf-8").read().splitlines()]; todo = sys.argv[2:] or list(dict.fromkeys(NAMED + [l[0] for l in sel if l[4] == "detail" and l[0] != "RECOVER"]))
    o = open(sys.argv[1], "a", encoding="utf-8"); G = groups()
    print("video\tA\tB\tshift\tframes\tlit\tdiff_first_1500\tB_new_%\tA_new_%\tB_new_small_%\tA_new_small_%\tA_steps>=4_%\tB_steps>=4_%\tA_same_%\tB_same_%\tdiff_to_average\tdiff_when_both_change\tdetail_A\tdetail_B", file=o)
    for v in todo:
        F = [r["file"] for r in G[v] if os.path.exists(real(r["file"]))]; dims = {f: size(f) for f in F}
        for a, b in itertools.combinations(F, 2):
            if dims[a] != dims[b]: print(v, a, b, "different sizes", dims[a], dims[b], sep="\t", file=o, flush=True); continue
            out, r = pair(a, b); print(v, a, b, *[z if isinstance(z, (int, np.integer)) else f"{z:.2f}" for z in out], sep="\t", file=o, flush=True)
            if len(r[0]) < 60000: (S / "steps").mkdir(exist_ok=True); np.save(S / "steps" / f"{v}-{F.index(a)}{F.index(b)}.npy", r.astype(np.float32))
