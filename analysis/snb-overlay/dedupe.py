"""dedupe.py : drop references that another holds at 0.75 or more at a speed of 0.67 to 1.5 (start and end piece, same speed within 1%). Files first, then the longest."""
import collections
from ov import *
P = pickle.load(open(f"{W}/pool.pkl", "rb")); P.sort(key=lambda p: (p["src"] == "known32", -p["file"], -(p["clock"] > 0), -len(p["x"]))); n = len(P)
# the pool as one soundtrack for each reference: read at 5,512.5 a second, no equaliser of the mix
from scipy.signal import resample_poly
class Pool(Tracks):
    def __init__(s):
        s.fs = 2756.25; s.top = 1200; s.blocks = {}; R = Refs([p["x"] for p in P]); s.R = R; s.y = []; s.start = []; t = 0; cat = []
        for q in range(0, n, 256):
            Y = R.wave(torch.arange(q, min(n, q+256), device=D), 1., 1200)
            for i in range(len(Y)): m = int(R.n[q+i]); z = Y[i, :m*UP:UP*16]; cat.append(torch.nn.functional.pad(z, (0, 600))); s.start.append(t); t += len(cat[-1])
        y = torch.cat(cat); s.y = [y/y.std()]
T = Pool(); start = np.array(T.start)/T.fs; best = {}
R = T.R; keep_n = R.n.clone(); h, _ = scan(T, R, .667, 1.5, cut=.75, hop=10., want=(150, .4), lens=(.15,), k=.8); print(len(h), "hits")
j = np.searchsorted(start, h[:, 5]+.01, "right")-1; L = {}
for r, o in zip(h, j): L.setdefault((int(r[0]), int(o)), []).append((r[2], r[1] > 0))
drop = {}; kept = []; by = {}
for (a, o), v in L.items(): by.setdefault(a, []).append((o, v))
for a in range(n):
    for o, v in sorted(by.get(a, []), key=lambda t: t[0]):
        if o >= a or o in drop: continue
        S0 = [x for x, e in v if not e]; S1 = [x for x, e in v if e]
        if any(abs(x/y-1) < .01 for x in S0 for y in S1): drop[a] = o; break
    if a not in drop: kept.append(a)
root = {a: a for a in kept}; mem = {a: [a] for a in kept}
for a, o in drop.items(): mem[o].append(a)
K = [dict(P[a], file=max(P[i]["file"] for i in mem[a]), copies=len(mem[a])) for a in kept]
K += [dict(P[a], copies=1) for a in range(n) if P[a]["src"] == "known32" and a not in kept]
pickle.dump(K, open(f"{W}/refs.pkl", "wb"))
print(n, "in the pool,", len(K), "kept,", "%.0f s;" % sum(len(p["x"])/SR for p in K), collections.Counter((p["k"][:2], p["src"], p["file"]) for p in K))
