"""within.py ID CHANNEL START END STEP SIZE : every STEP seconds a stretch of SIZE seconds from START to END is laid on START to END of the same channel. Prints how many return, how long the common parts are, and the distances."""
import sys, numpy as np, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from recur import *
ID, ch, a, b, step, sz = sys.argv[1], int(sys.argv[2]), *map(float, sys.argv[3:7]); q = [l.rstrip("\n").split("\t") for l in open(P/"analysis/side-difference/list.tsv") if l.startswith(ID)][0]
x = load(q[-1], min(2, int(q[2])))[:, ch]; y = whiten(x)[int(a*R):int(b*R)]; T = int(sz*R); pos = [int(p*R) for p in np.arange(0, (len(y)-T)/R, step)]; h, bw = [], []
for i in range(0, len(pos), 64): u, v = search(y, pos[i:i+64], T); h += u; bw += list(v)
n = np.array([len(w) for w, _ in h]); print(q[-1].split("/")[-1], "channel", ch, "%g to %g s: %d stretches of %g s; with a return %.2f, with 3 or more %.2f, most %d; backwards most %d" % (a, b, len(pos), sz, (n > 0).mean(), (n > 2).mean(), n.max(), max(bw)))
rng = np.random.default_rng(1); E = []
for p, (w, v) in zip(pos, h):
    for r, k in zip(w[:20], v[:20]):
        if r > p: l, m = extent(y, p, r, T); E.append((p/R-l, l+m, (r-p)/R, k))
seen = []
for e in sorted(E):
    if not any(abs(e[2]-s[2]) < .002 and s[0]-.3 <= e[0] <= s[0]+s[1] for s in seen): seen.append(e)
if seen:
    L = np.array([s[1] for s in seen]); print(len(seen), "different returns; common part: 10/50/90 %% %s s" % np.round(np.percentile(L, [10, 50, 90]), 2))
    for s in seen[:60]: print("   from %.2f for %.2f s, again %.4f s later (%.2f)" % (a+s[0], s[1], s[2], s[3]))
