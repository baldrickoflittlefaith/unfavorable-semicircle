"""extend.py GROUPS.pkl STRANDS.pkl POINTS.tsv PUB.pkl : step 8. Do the two places whose numbers agree go on outside the bytes that found them? Numbers only."""
import sys, pickle, warnings, numpy as np
from overlay import lay, sounds
from pieces import sg, cut
warnings.simplefilter("ignore"); L = sounds(*sys.argv[1:3]); P = np.array([float(l.split("\t")[1]) for l in open(sys.argv[3]) if l[0].isdigit()]); D = pickle.load(open(sys.argv[4], "rb")); U = [sg(np.frombuffer(d[1], "u1").astype(int)) for d in D]
def r(x, y):
    m = min(len(x), len(y)); x, y = x[:m], y[:m]; g = np.isfinite(x) & np.isfinite(y); return (float(np.corrcoef(x[g], y[g])[0, 1]) if g.sum() >= 30 else np.nan, int(g.sum()))
def show(nm, k, par, p0, s0, used, new):
    "point p0 lies on byte s0 of sound k; used and new are ranges of points"
    o = L[k][1]; at = lambda a, b, o, s0: (P[a:b:2], cut(np.zeros(len(P[a:b:2])), o, s0+(a-p0)//2)); u = r(*at(*used, o, s0)); w = r(*at(*new, o, s0)); z = [r(*at(a, min(a+80, new[1]), o, s0))[0] for a in range(new[0], new[1]-60, 80)]
    q = P[used[0]:used[1]:2]; F = []
    for v in U:
        d, N, c = lay(q, v, int(.9*np.isfinite(q).sum())); j = int(np.argmax(c))
        if c[j] >= .85: F.append((r(*at(*new, v, int(d[j])+(p0-used[0])//2))[0], float(c[j])))
    F = np.array(F).reshape(-1, 2); g = np.isfinite(F[:, 0]); other = P[new[0]+1:new[1]:2]; print("%s on %s: used bytes %.2f (%d) | new bytes %.2f (%d), in parts of 40: %s | public indexes that fit the used bytes: %d (best %.2f); on the new bytes they reach: middle %.2f, best %.2f; as good as this sound: %d of %d | zeros between the new bytes in HOLDOUT: spread %.0f (used part %.0f)" % (nm, k, *u, *w, " ".join("%.2f" % v for v in z), len(F), F[:, 1].max() if len(F) else np.nan, np.nanmedian(F[:, 0]) if g.any() else np.nan, np.nanmax(F[:, 0]) if g.any() else np.nan, (F[g, 0] >= w[0]).sum(), g.sum(), np.nanstd(other), np.nanstd(P[used[0]+1:used[1]:2])))
for k, d in (("S3", -121), ("A19", -121), ("A21", -122), ("A9", -143)): p = 8842-2*d; show("E4", k, 0, p, 0, (p, 9480), (9480, min(10830, 9480+2*600)))
for k in ("A151", "S57"): show("O1", k, 1, 185, 521, (185, 185+1320), (1, 185))
show("O1", "A116", 1, 185, 1106, (185, 185+1000), (1, 185))
