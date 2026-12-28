"""Halves, joins, fades.   PY joins.py WORK > joins.txt"""
from common import *; import map as mp; from scipy.signal import butter, sosfiltfilt
rg = np.random.default_rng(7); ms = mp.ms; RR = [tuple(map(float, l.split()[1:])) for l in open(H + "/check_map.txt") if l.startswith("RUN")]; RR = [(int(a), int(b), u, v, int(d)) for a, b, u, v, d in RR]
M = {}                                                   # block -> (source place, turned)
for a, b, u, v, d in RR:
    for k in range(a, b + 1): M[k] = (round(u + (k - a) * (1 - 2 * d), 4), d)
# 1. halves: the way through the even blocks only (two places a step)
V, E = mp.evidence(1); par = ms % 2; 
def half(V):
    best = None                                          # even and odd places are separate chains with two places a step
    n = V.shape[2]; S = V[:, :, 0].copy(); U = 0.; back = []
    for i in range(1, n):
        b, at = S.max(), int(S.argmax()); src, arg = (b, at) if b >= U else (U, -1); T = np.full_like(S, -1e9); T[:, 0, 2:] = S[:, 0, :-2]; T[:, 1, :-2] = S[:, 1, 2:]; j = src - mp.JUMP; st = T >= j; back.append((st, arg)); U = max(U, b); S = np.where(st, T, j) + V[:, :, i]
    cur = int(S.argmax()) if S.max() > U else -1; o = [cur]
    for i in range(n - 1, 0, -1):
        st, arg = back[i - 1]
        if cur < 0: cur = arg
        else: c_, d, m = np.unravel_index(cur, S.shape); cur = int(np.ravel_multi_index((c_, d, m - 2 if d == 0 else m + 2), S.shape)) if st[c_, d, m] else arg
        o.append(cur)
    return [None if q < 0 else tuple(int(v) for v in np.unravel_index(q, S.shape)) for q in o[::-1]]
w = half(V[:, :, 0::2]); n = own = 0; agree = 0; rank = []; z = []; zc = []
for i in range(len(w) - 1):
    a, b = w[i], w[i + 1]
    if a is None or b is None or a[:2] != b[:2] or b[2] - a[2] != (2 if a[1] == 0 else -2): continue
    k = 2 * i + 1; m = (a[2] + b[2]) // 2
    if k >= NB: continue
    s = E[a[0], a[1], k, m]; al = E[:, :, k]; n += 1; r = int((al > s).sum()); rank.append(r); q = M.get(k); agree += q is not None and abs(q[0] - ms[m] - .9104 * a[0]) < .01 and q[1] == a[1]; z.append(s); zc.append(E[a[0], a[1], k, (m + 1000 + np.arange(100)) % len(ms)].max())
rank = np.array(rank); print(f"HALVES: odd blocks foretold by the even ones: {n}; the foretold place is the block's best of {al.size} in {np.mean(rank == 0):.1%}, among the best 40 (0.1%) in {np.mean(rank < 40):.1%}, 5% expected by chance to be among the best 2,007: {np.mean(rank < 2007):.1%}; the full map agrees in {agree / n:.1%}")
# 2. joins
def ip(u):
    i = np.floor(u).astype(int); f = u - i; i = np.clip(i, 0, len(x) - 2); return x[i] * (1 - f) + x[i + 1] * f
x = np.array(A[:, 1], float); at = lambda k, e: ip((P0 + k * B + e) * R)          # e = seconds from the start of block k
def src(k, e): return at(k, e if M[k][1] == 0 else B - e)                                                                # e = seconds in the source block
where = {}
for k, (m, d) in M.items(): where.setdefault(m, []).append(k)
runof = {k: i for i, r in enumerate(RR) for k in range(r[0], r[1] + 1)}
d3 = np.abs(np.convolve(x, [1, -3, 3, -1], "same")); jump = []; cont = []
for k in range(1, NB):
    if k in M and k - 1 in M: (jump if runof[k] != runof[k - 1] else cont).append(k)
def brk(k): i = int(round((P0 + k * B) * R)); v = [d3[i + o - 22:i + o + 23].max() for o in np.r_[0, np.arange(-20, 0) * 211, np.arange(1, 21) * 211] if 0 < i + o < len(d3) - 30]; return v[0] > max(v[1:])
bj = [brk(k) for k in jump]; bc = [brk(k) for k in cont]; print(f"JOINS: the wave breaks (above 40 places beside it) at {sum(bj)} of {len(bj)} joins where the map jumps ({np.mean(bj):.1%}), at {sum(bc)} of {len(bc)} where it runs on ({np.mean(bc):.1%}); chance 2.4%"); SJ = {int(l.split()[0]) for l in list(open(H + "/smap.tsv"))[1:]} | {int(l.split()[1]) + 1 for l in list(open(H + "/smap.tsv"))[1:]}; q = [(k in SJ, v) for k, v in zip(cont, bc)]; print(f"   of these, at joins where only S jumps: {sum(v for a, v in q if a)} of {sum(a for a, v in q)}; elsewhere {sum(v for a, v in q if not a)} of {sum(not a for a, v in q)} = {np.mean([v for a, v in q if not a]):.1%}"); print("   breaks where the map runs on, places:", [k for k, v in zip(cont, bc) if v][:80])
e = .5 / R; en = []; 
P = [(a, b) for m in where for a in where[m] for b in where.get(round(m + 1, 4), []) if runof[a] != runof[b]]; g = np.array([abs(src(a, B - e) - src(b, e)) for a, b in P]); ka = np.array([p[0] for p in P]); kb = np.array([p[1] for p in P]); va = np.array([src(a, B - e) for a in ka]); vb = np.array([src(b, e) for b in kb]); nul = np.array([np.median(np.abs(va - vb[rg.permutation(len(vb))])) for _ in range(1000)])
print(f"RESTORED JOINS: a block and its follower in the source, taken from different runs: {len(P)} joins; middle height of the step {np.median(g):.4f}; 1,000 random pairings: middle {np.median(nul):.4f}, lowest {nul.min():.4f}")
# 3. fade: at a join from block a to block b, x = (1 - g) a' + g b', a' and b' being the same sounds unbroken in another copy
bins = np.arange(-.02, .0201, .001); N_ = [[] for _ in bins[:-1]]; used = 0
for k in jump:
    ma, da = M[k - 1]; mb, db = M[k]; na = round(ma + 1 - 2 * da, 4); pb = round(mb - 1 + 2 * db, 4)
    ca = [(p, q) for p in where.get(ma, []) for q in where.get(na, []) if p != k - 1 and abs(p - q) == 1 and runof[p] == runof[q]]; cb = [(p, q) for p in where.get(pb, []) for q in where.get(mb, []) if q != k and abs(p - q) == 1 and runof[p] == runof[q]]
    t = np.arange(-.02, .02, 1 / R); X = at(k, t); far = np.abs(t) > .005; ts = np.arange(-.3, .3, 1 / R); Xs = at(k, ts)
    def copy(c, dd, t): return np.where(t < 0, src(c[0], np.clip(B + t if dd == 0 else -t, 0, B)), src(c[1], np.clip(t if dd == 0 else B - t, 0, B)))
    def like(c, dd, side_): h = ts < -.005 if side_ < 0 else ts > .005; u = copy(c, dd, ts)[h]; v = Xs[h]; return np.corrcoef(u, v)[0, 1]
    ca = sorted(((like(q, da, -1), q) for q in ca), reverse=True); cb = sorted(((like(q, db, 1), q) for q in cb), reverse=True)
    if not ca or not cb or ca[0][0] < .8 or cb[0][0] < .8: continue
    aa, bb = copy(ca[0][1], da, t), copy(cb[0][1], db, t); used += 1; aa = aa + (X - aa)[t < -.005].mean(); bb = bb + (X - bb)[t > .005].mean()
    for i in range(len(bins) - 1): s = (t >= bins[i]) & (t < bins[i + 1]); N_[i].append(((X[s] - aa[s]) @ (bb[s] - aa[s]), (bb[s] - aa[s]) @ (bb[s] - aa[s])))
G = [sum(p for p, q in v) / (sum(q for p, q in v) + 1e-12) for v in N_]; print(f"FADE at {used} joins where both sounds are known unbroken from other copies (likeness 0.8); share of the new sound by milliseconds from -20 to 20:", " ".join(f"{v:.2f}" for v in G))
lv = [];
for k in jump: i = int(round((P0 + k * B) * R)); f = lambda a, b: np.std(np.diff(x[a:b])); lv.append(20 * np.log10(f(i - 110, i + 111) / np.sqrt((f(i - 4410, i - 220) ** 2 + f(i + 220, i + 4410) ** 2) / 2)))
print(f"level of the 5 ms round a join against the 0.1 s on both sides: middle {np.median(lv):+.1f} dB, a quarter under {np.percentile(lv, 25):+.1f}")
