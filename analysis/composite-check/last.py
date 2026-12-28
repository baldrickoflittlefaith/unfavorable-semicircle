"""Four pictures not covered elsewhere: pieces of their rows are looked for by brightness in the colours of the videos (repeats of every sixth frame taken out where the picture says so).
A piece counts as found if one of the six orders gives a likeness of 0.9.      OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/last.py WORK > analysis/composite-check/last.txt"""
import sys; sys.path.insert(0, "analysis/composite-check")
from native import *
from collections import Counter
z = np.load(sys.argv[1] + "/fmi.npz"); fm = [z[str(i)].astype(np.float32) for i in range(16)]
def sixth(x): x = x[:len(x) // 6 * 6]; d = [np.abs(x[k::6][1:] - x[(k - 1) % 6::6][(0 if k else 0):][: len(x[k::6]) - 1]).mean() if k else 9e9 for k in range(6)]; k = int(np.argmin(d)); return x[np.arange(len(x)) % 6 != k]
S = pic(D + "Strand_599.full.png")[0].reshape(-1, 3)
J = [("analysis/twitter-pages/fmi-order.png", np.concatenate([sixth(q) for q in fm]), 78), ("analysis/twitter-pages/strand-599-repeats-out.png", S, 100), ("analysis/original-series/merge/season-7-three-widths.png", rgb("clips/original-series.rgb"), 40), (D + "POINT composite.png", pic(D + "POINT_composite.full.png")[0].reshape(-1, 3), 150)]
for f, V, L in J:
    P, ok = pic(f); print("\n==", f, P.shape, "colours", len(V)); F = Finder(bright(V)); n = Counter(); w = []
    for s in (1, 2, 3, 4, 5, 6, 8, 10):
        Q = P[s // 2::s, s // 2::s]; m = Counter()
        for r in range(1, len(Q), max(1, len(Q) // 60)):
            for a in range(0, Q.shape[1] - L // 2, L // 2):
                y = Q[r, a:a + L // 2]
                if bright(y).std() < 4: continue
                q = F.scores(bright(y)); i = int(np.argmax(q))
                if q[i] < .97: continue
                v = verdict(y, V[i:i + len(y)], np.arange(len(y))); m[v["best"] if v["table"][v["best"]][1] >= .8 else "found, colour open"] += 1
        w.append((sum(m.values()), s, dict(m)))
    print("   enlargement and pieces found", sorted(w, key=lambda q: -q[0])[:3], flush=True)
