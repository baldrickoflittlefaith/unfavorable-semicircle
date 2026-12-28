"""choose.py WORK SNWORK : step 0. Every clocked sound of BELT and RATE read at its clock (values of analysis/sn-clock/follow.py); which alternate; which are the same recording. Saves heights to WORK, prints numbers only."""
import sys, os, pickle, numpy as np
from scipy.ndimage import median_filter
W, S = sys.argv[1:3]
def split(v):
    "constant kind, moving kind, both as heights over the slow middle of the constant kind; their spreads"
    m = len(v)//2; k = [v[:2*m:2], v[1:2*m:2]]; r = []
    for p in (0, 1): b = median_filter(k[p], 15, mode="nearest"); r.append((1.4826*np.median(np.abs(k[p]-b)), (k[p]-b).std(), p))
    r.sort(); p = r[0][2]; c = k[p]; b = median_filter(c, 15, mode="nearest"); t = np.arange(m)*2+p; u = np.arange(m)*2+1-p; o = k[1-p]-np.interp(u, t, b); return p, c-b, o, r
if __name__ == "__main__":
    out = []
    for q in ("BE", "RATE"):
        for i, (k, s, a, d, r, v) in enumerate(pickle.load(open(f"{S}/{q}/values.pkl", "rb"))):
            if len(v) < 600: continue
            p, c, o, z = split(v); ro = 1.4826*np.median(np.abs(o-np.median(o))); out.append(dict(set=q, i=i, track=k, side=s, start=a, length=d, rate=r, v=v, p=p, c=c, o=o, ratio=c.std()/o.std(), ratio2=z[0][0]/ro, skew=float(np.mean(((o-np.median(o))/o.std())**3))))
    for q in ("BE", "RATE"):
        L = [x for x in out if x["set"] == q]; r = np.array([x["ratio"] for x in L]); print(q, len(L), "sounds of 600 values or more; spread constant/moving under .2 .35 .5 .7:", [(r < t).sum() for t in (.2, .35, .5, .7)], "| by the middle difference:", [(np.array([x["ratio2"] for x in L]) < t).sum() for t in (.2, .35, .5, .7)])
    pickle.dump(out, open(f"{W}/all.pkl", "wb"))
    for x in sorted(out, key=lambda x: x["ratio"])[:60]:
        o = x["o"]/np.quantile(np.abs(x["o"]), .995); print(x["track"], x["side"], f"{x['start']:.2f} {x['length']:.2f} s rate {x['rate']:.0f} n {len(x['v'])} ratio {x['ratio']:.2f} {x['ratio2']:.2f} quantiles of the moving kind", np.round(np.quantile(o, [.01, .05, .25, .5, .75, .95, .99]), 2))
