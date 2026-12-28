"""scale.py WORK : step 1a, 1b, 1c for our own pieces and for the ⊕ sounds. The far side is the smaller side; the error is the spread of the constant kind."""
import sys, pickle, warnings, numpy as np
from fit import *
W = sys.argv[1]; warnings.simplefilter("ignore"); rng = np.random.default_rng(3)
def heights(o):
    q = [np.quantile(o, .99), -np.quantile(o, .01)]; s = 1 if q[0] >= q[1] else -1; return s*o/max(q), s
def side(h, c): return float(np.mean(h < -3*c))
def order(h, f):
    "share of neighbours on the same side of the gap (1 to 31 steps), against random order"
    b = h > (16/f["S"]+f["of"]); r = np.mean([np.mean(z[1:] == z[:-1]) for z in (rng.permutation(b) for _ in range(20))]); return float(np.mean(b[1:] == b[:-1])), float(r)
def test(o, c):
    h, s = heights(o); e = 1.4826*np.median(np.abs(c))/max(np.quantile(o, .99), -np.quantile(o, .01)); f = fit(h); f.update(far=side(h, e), side=s, e=e, order=order(h, f)); return f
if __name__ == "__main__":
    O = pickle.load(open(f"{W}/ours.pkl", "rb")); tab = {}
    for x in O:
        if x["ratio"] > .35: continue
        f = test(x["o"], x["c"]); f["a"] = f["far"] <= .03; f["b"] = f["out"] < .03+.02; tab.setdefault(x["kind"], []).append(f)
    for k, L in tab.items():
        print(f"{k}: {len(L)} pieces; 1a {sum(f['a'] for f in L)}, share outside text under 5% {sum(f['b'] for f in L)}, both {sum(f['a'] and f['b'] for f in L)}; middle: true scale 128/(99% height), log fit {np.median([f['logl'] for f in L]):.3f}, gain {np.median([f['gain'] for f in L]):.3f}, outside {np.round(np.quantile([f['out'] for f in L], [.1, .5, .9]), 3)}, far {np.median([f['far'] for f in L]):.3f}")
        for f in L[:3]: print("    ", line(f), "order %.2f %.2f" % f["order"])
    pickle.dump(tab, open(f"{W}/tab_ours.pkl", "wb")); print("-- ⊕, one line a strand or lone sound"); S = pickle.load(open(f"{W}/strands.pkl", "rb")); A, G, _ = pickle.load(open(f"{W}/groups.pkl", "rb")); R = []
    for n, s in enumerate(S):
        M = s["M"]; k = np.isfinite(M).sum(0); m = np.nanmedian(M, 0); m[k < min(len(M), 3)] = np.nan; p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); o, c = m[p::2], m[1-p::2]; o = o[np.isfinite(o)]; c = c[np.isfinite(c)]
        if len(o) < 300: continue
        f = test(o, c); x = A[s["mem"][0]]; f.update(n=n, reads=len(M), values=len(o)); R.append(f); print(f"{n:2d} {x['track']}{x['side']} {x['start']:.1f} s, {len(M)} playings, {len(o)} values, far side {f['far']:.3f} |", line(f), "| order %.2f, random %.2f" % f["order"], flush=True)
    pickle.dump(R, open(f"{W}/tab_x.pkl", "wb")); print("1a passed", sum(f["far"] <= .03 for f in R), "1b", sum(f["out"] < .05 for f in R), "of", len(R))
