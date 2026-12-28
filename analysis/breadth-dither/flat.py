"""Flat colours sent through the candidates: which sets of states occur?   nice PYTHON -B analysis/breadth-dither/flat.py > analysis/breadth-dither/flat.txt"""
import sys; sys.path.insert(0, "analysis/breadth-dither"); from stats import *; from dither import *
from collections import Counter
def zones(S, h=7, w=14, need=70):
    c = Counter(); n = 0
    for y in range(0, S.shape[0] - h + 1, h):
        for x in range(0, S.shape[1] - w + 1, w):
            q = S[y:y + h, x:x + w].ravel(); q = q[q >= 0]
            if len(q) >= need: c["".join(k for k, v in zip("RYGCBMn", np.bincount(q, minlength=7)) if v)] += 1; n += 1
    return {k: v / n for k, v in c.most_common()}
if __name__ == "__main__":
    rng = np.random.default_rng(2); L = np.linspace(.04, .96, 12)
    for pn, pal in (("8 corners", K8), ("Windows 16", VGA)):
        for k in KER:
            for sn in (0, 1):
                res = []
                for r in L:
                    for g in L:
                        for b in L:
                            if not r < min(g, b): continue
                            a = np.ones((64, 96, 3)) * (np.array([r, g, b]) + rng.uniform(-.02, .02, 3)); S = states(np.rint(diffuse(a, pal, k, bool(sn)) * 255).astype(int) > 0) if pn[0] == "8" else None
                            if S is None: q = diffuse(a, pal, k, bool(sn)); lo, hi = q.min(2, keepdims=True), q.max(2, keepdims=True); S = states(((q > lo) & (hi > lo)).astype(int))
                            S = S[16:]; f = np.bincount(S.ravel(), minlength=7) / S.size; res.append((f, p1(S), (r, g, b)))
                F = np.array([x[0] for x in res]); no = (F < .001); rgcb = (F[:, [0, 2, 3, 4]] > .1).all(1) & no[:, [1, 5, 6]].all(1); gcbn = (F[:, [2, 3, 4, 6]] > .1).all(1) & no[:, [0, 1, 5]].all(1)
                T = np.array([.436, .286, .213, .197, .207, .098, .281, .193, .197, .188]); d = [np.abs(np.array(x[1]) - T).max() for x in res]; i = int(np.argmin(d))
                print(pn, "|", k, "| there and back" if sn else "| one way", "| colours tried", len(res), "| only RGCB", int(rgcb.sum()), [tuple(np.round(res[j][2], 2).tolist()) for j in np.flatnonzero(rgcb)[:4]], "| only GCBn", int(gcbn.sum()), "| nearest P1", round(d[i], 3), np.round(res[i][1], 2).tolist(), np.round(res[i][2], 2).tolist(), flush=True)
