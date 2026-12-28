"""The marks of CHECKS.txt. Run: python3 score.py WORK NAME ...      NAME: a list of lists.py; uses all runs of it that exist"""
from closed import *
W = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
def agreed(runs):
    """what nine of ten starts give the same edge and side"""
    v = np.stack([np.where(r["own"] >= 0, r["own"].astype(np.int64) * 2 + r["wd"], -1) for r in runs]); v.sort(0); need = int(np.ceil(.9 * len(runs))); out = np.full(v.shape[1], -1)
    for j in range(len(runs) - need + 1): e = (v[j] == v[j + need - 1]) & (v[j] >= 0); out[e] = v[j][e]
    return np.where(out >= 0, out // 2, -1), np.where(out >= 0, out % 2, 0)
def fits(g, own, wd, u, blank):
    """distance of the corners of the placed squares from the middles of their boxes, median of the four"""
    w = np.where((own >= 0) & ~blank)[0]; B = g.E[own[w], 1:][:, None] + OFF[g.E[own[w], 0], wd[w]] + .5; return w, np.median(np.linalg.norm(u[w] - B, axis=2), 1)
def surface(g, r): i = np.unpackbits(r["inside"])[:g.M].astype(bool); return np.where(i[g.LO] != i[g.HI])[0]
def one(name, key, variant, G):
    runs = [np.load(p) for p in sorted((W / "runs").glob(f"{name}-{key}-{variant}-[0-9]*.npz"))]
    if not runs: return None
    u, blank, D = load(W, name, key, variant); g = G.setdefault(D, Grid(D) if D not in G else None); T = len(u); own, wd = agreed(runs); n = [len(surface(g, r)) for r in runs]; w, d = fits(g, own, wd, u, blank); pl = (own >= 0)
    print(f"{name} {key} {variant}: {T} squares, starts {len(runs)}; placed by nine of ten {pl.mean():.4f}, in single starts {min((r['own'] >= 0).mean() for r in runs):.4f} to {max((r['own'] >= 0).mean() for r in runs):.4f}; placed squares that fit in color {(d < 1).mean():.4f}, over 1.5 boxes {(d > 1.5).mean():.4f}; squares of the closed surface {min(n)} to {max(n)}, surplus {np.median(n) / T - 1:+.4f}", flush=True)
    return dict(u=u, blank=blank, g=g, own=own, wd=wd, runs=runs)
if __name__ == "__main__":
    G = {}
    for name in sys.argv[2:]:
        a = one(name, "P", "all", G)
        z = np.load(W / f"{name}.npz")
        if a and "truth" in z:
            g = a["g"]; t = z["truth"]; tb = np.unique(g.boxes(t, z["wind"].astype(int))); w = a["own"] >= 0; fb = np.unique(g.boxes(a["own"][w], a["wd"][w])); print(f"   G1 boxes of the true surface {len(tb)}: found {np.isin(tb, fb).mean():.4f}; boxes found that are right {np.isin(fb, tb).mean():.4f}; squares on their true edge {(a['own'] == t).mean():.4f} of all, {(a['own'][w] == t[w]).mean():.4f} of the placed")
        if a:
            for s in (0, 1, 5, 50):
                q = np.where(a["own"] >= 0)[0]; q = q[q + s < len(a["own"])]; B = a["g"].E[a["own"][q], 1:][:, None] + OFF[a["g"].E[a["own"][q], 0], a["wd"][q]] + .5; print(f"   list moved by {s}: share that fits in color {(np.nanmedian(np.linalg.norm(a['u'][q + s] - B, axis=2), 1) < 1).mean():.4f}")
        h = one(name, "P", "hidden", G)
        if h:
            T = len(h["u"]); m = h["u"].mean(1); single, run = hide(T); kept = np.where(~h["blank"])[0]; ok = np.isfinite(m[:, 0])
            for lab, q in (("single squares", single), ("runs of 100", run)):
                q = np.where(q & ok)[0]; e = np.full(len(q), 99.); p = h["own"][q] >= 0; e[p] = np.linalg.norm(h["g"].middle(h["own"][q[p]]) - m[q[p]], axis=1); j = np.searchsorted(kept, q); lo, hi = kept[np.maximum(j - 1, 0)], kept[np.minimum(j, len(kept) - 1)]; near = np.where(q - lo <= hi - q, lo, hi); s1 = np.linalg.norm(m[near] - m[q], axis=1) <= 1; s2 = np.linalg.norm((m[lo] + m[hi]) / 2 - m[q], axis=1) <= 1; best = max(s1.mean(), s2.mean())
                same = "" if not a else f"; on the edge of the full calculation {(h['own'][q] == a['own'][q])[a['own'][q] >= 0].mean():.4f}"
                print(f"   M1 {lab}, {len(q)}: predicted {p.mean():.4f}, within one box {(e <= 1).mean():.4f}; simple guesses {s1.mean():.4f} and {s2.mean():.4f}; misses against the better guess {(e > 1).mean() / max(1 - best, 1e-9):.2f}{same}")
        A, B = one(name, "A", "all", G), one(name, "B", "all", G)
        if A and B:
            r = []
            for x, y in zip(A["runs"], B["runs"]): p, q = surface(A["g"], x), surface(B["g"], y); r.append((np.isin(p, q).mean(), np.isin(q, p).mean()))
            both = (A["own"] >= 0) & (B["own"] >= 0); print(f"   M3 halves: squares of one surface that are in the other {np.mean(r, 0).round(4).tolist()}; same number on the same edge {(A['own'][both] == B['own'][both]).mean():.4f} of {both.sum()} placed in both")
        for v in ("shuffled", "shuffled64"): one(name, "P", v, G)
