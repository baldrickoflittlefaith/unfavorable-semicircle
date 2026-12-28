"""MOTH: pieces of 2,000 pixels from the 40 most varied rows, looked for by brightness in the videos that could hold them. A piece counts as found if one of the six orders gives a likeness of 0.9 in all.
OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/moth.py > analysis/composite-check/moth.txt"""
import sys, os; sys.path.insert(0, "analysis/composite-check")
from native import *
from collections import Counter
P, a = pic(D + "MOTH_composite.full.png"); W = P.shape[1]; y = P.mean(-1); ks = [k for k in range(56) if os.path.exists(C + f"series/moth-{k}.rgb")]; L = [np.memmap(C + f"series/moth-{k}.rgb", np.uint8).reshape(-1, 3) for k in ks]; e = np.cumsum([0] + [len(q) for q in L]); print("videos", len(ks), "frames", e[-1], "picture", P.shape)
c = [(float(y[r, x:x + 2000].std()), r, x) for r in range(0, 2744, 7) for x in range(0, W - 2000, 2000)]; seen = Counter(); T = []
for s, r, x in sorted(c, reverse=True):
    if s < 2 or seen[r // 70] >= 1: continue
    seen[r // 70] += 1; T.append((r, x))
print("pieces", len(T)); F = {}; n = Counter()
for r, x in sorted(T):
    k0 = int(np.searchsorted(e, r * W + x, "right") - 1); best = None
    for m in range(max(0, k0 - 1), min(len(L), k0 + 16)):
        V = np.asarray(L[m]).astype(np.float32); q = Finder(bright(V)).scores(bright(P[r, x:x + 2000]))
        if q is None: continue
        i = int(np.argmax(np.abs(q)))
        if best is None or abs(q[i]) > abs(best[0]): best = (float(q[i]), m, i)
        if best[0] > .995: break
    if best is None: continue
    V = np.asarray(L[best[1]][best[2]:best[2] + 2000]).astype(np.float32); v = verdict(P[r, x:x + 2000], V, np.repeat(np.arange(10), 200)); ok = v["table"][v["best"]][0] >= .9; n[(v["best"] if ok else "not found")] += 1
    print(f"  row {r}, pixel {x} ({r * W + x}): video {ks[best[1]]}, frame {best[2]} (in all {e[best[1]] + best[2]}), {best[0]:.3f}; {'FOUND' if ok else 'not found'}; {v['verdict']} strength {v['colour']} best {v['best']} {v['table'][v['best']]} next {v['second']} {v['table'][v['second']]}", flush=True)
print(n)
