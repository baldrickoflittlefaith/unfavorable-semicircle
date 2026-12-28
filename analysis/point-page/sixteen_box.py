"""The 16 small faces of POINT without a place, second part: the box to which they belong. Marks: CHECKS.txt, second set.   nice PYTHON -B analysis/point-page/sixteen_box.py > analysis/point-page/sixteen_box.txt
Groups and larger faces are numbered from 0. sixteen_left.py up to its first fit is run to lay the groups on the larger faces."""
import sys, itertools, contextlib, io, numpy as np
c0 = open("analysis/point-page/sixteen_left.py").read().split('loo = []')[0]
with contextlib.redirect_stdout(io.StringIO()): exec(c0)
start = {}; key = {}
for g, i in pair.items(): e = [np.linalg.norm(S2[order(f2[i], t)] - G[g], axis=2).mean() for t in range(4)]; start[i] = int(np.argmin(e)); key.setdefault((int(F[i, 0]), int(F[i, 4])), []).append(start[i])
com = {k: int(np.bincount(v).argmax()) for k, v in key.items()}; ag = np.mean([start[i] == com[(int(F[i, 0]), int(F[i, 4]))] for i in start]); print("T0. START. by axis and sign", dict(sorted(com.items())), "; groups that agree %.2f%% of %d ; disagree: larger faces" % (100 * ag, len(start)), [i for i in start if start[i] != com[(int(F[i, 0]), int(F[i, 4]))]], "; HELD", ag >= .99)
# the pieces of six faces
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as ccc
g_ = coo_matrix((np.ones(4 * len(f)), (np.repeat(np.arange(len(f)), 4), f.ravel())), (len(f), len(V))); lab = ccc(g_ @ g_.T, directed=False)[1]; size = np.bincount(lab); lay = {i: g for g, i in pair.items()}; lay[280], lay[281] = 280, 281
boxes = [np.flatnonzero(lab == k) for k in np.flatnonzero(size == 6)]
def laid(b, groups):
    """mean corner distance, levels, of six groups laid on the six faces b, with the eight corners free"""
    a = A[np.concatenate([order(f2[i], com[(int(F[i, 0]), int(F[i, 4]))]).ravel() for i in b])].toarray(); u = np.unique(f[b]); a = a[:, u]; y = np.concatenate([G[g].reshape(-1, 3) for g in groups]); s = np.linalg.lstsq(a, y, rcond=None)[0]; return float(np.linalg.norm(y - a @ s, axis=1).mean() * box), s
rows_ = []
for b in boxes:
    ok_ = all(i in lay and full[lay[i]] for i in b); me = 280 in b
    if not ok_: print("piece of larger faces", b.tolist(), ": a group is not whole or was not sent; not used"); continue
    gr = [lay[i] for i in b]; own = laid(b, gr)[0]; ex = {}
    for ax in range(3): j = [k for k in range(6) if F[b[k], 0] == ax]; h = list(gr); h[j[0]], h[j[1]] = h[j[1]], h[j[0]]; ex[ax] = laid(b, h)[0]
    al = sorted((laid(b, p)[0], p) for p in itertools.permutations(gr)); rows_.append((me, own, ex, al)); print(("THE BOX " if me else "control ") + "larger faces", b.tolist(), "groups", gr, "one full grid corner", (F[b, 1:4].max(0)).tolist(), "\n   T1/T2. order of the list %.2f levels ; the two faces of an axis exchanged: %s" % (own, {k: round(v, 2) for k, v in ex.items()}), "\n   T3. best of 720 orders %.2f, second %.2f, middle %.2f ; best is the order of the list: %s" % (al[0][0], al[1][0], al[360][0], list(al[0][1]) == gr))
m = [r for r in rows_ if r[0]][0]; ctl = [r for r in rows_ if not r[0]]; lim = 1.1 * max(r[1] for r in ctl); print("T1. limit %.2f ; list order %.2f ; exchanged %.2f, %.2f times ; HELD %s" % (lim, m[1], m[2][0], m[2][0] / m[1], m[1] < lim and m[2][0] >= 1.5 * m[1])); print("T2. HELD", all(r[1] < min(r[2].values()) for r in ctl), "for", len(ctl), "control boxes"); print("T3. HELD", all(r[3][0][0] >= r[1] - 1e-9 for r in rows_))
b = [q for q in boxes if 280 in q][0]; s = laid(b, [lay[i] for i in b])[1]; u = np.unique(f[b]); q = np.array([un.cells(F[b])[np.argwhere(f[b] == v)[0][0], np.argwhere(f[b] == v)[0][1]] for v in u]); print("   the box's eight corners: grid box, place (red, green, blue), place in boxes from the middle of its own box"); [print("     ", q[k].tolist(), level(s[k]).round(1).tolist(), (s[k] - q[k] - .5).round(2).tolist()) for k in range(8)]
lo, hi = s[q[:, 0] == q[:, 0].min(), 0].mean(), s[q[:, 0] == q[:, 0].max(), 0].mean(); print("   first axis: the four corners of the lower side stand at %.2f on average, those of the upper at %.2f ; in the reverse order: %s" % (lo, hi, lo > hi)); print("   the box measures", np.ptp(level(s), 0).round(1).tolist(), "levels in red, green, blue; middle", level(s).mean(0).round(1).tolist())
def equal(b, groups):
    """share of the points on two or three of the six faces at which all sendings have the same three numbers"""
    at_ = np.concatenate([order(f2[i], com[(int(F[i, 0]), int(F[i, 4]))]).ravel() for i in b]); v = np.concatenate([Lv[g].reshape(-1, 3) for g in groups]); fc = np.repeat(np.arange(6), 64); good = []
    for p in np.unique(at_):
        k = at_ == p
        if len(set(fc[k].tolist())) > 1: good.append(np.ptp(v[k], axis=0).max() == 0)
    return float(np.mean(good)), len(good)
res = []
for q_ in boxes:
    if not all(i in lay and full[lay[i]] for i in q_): continue
    gr = [lay[i] for i in q_]; tw = list(gr)
    for ax in range(3): j = [k for k in range(6) if F[q_[k], 0] == ax]; tw[j[0]], tw[j[1]] = tw[j[1]], tw[j[0]]
    own, n_ = equal(q_, gr); al = sorted((equal(q_, p)[0] for p in itertools.permutations(gr) if list(p) not in (gr, tw)), reverse=True); h = list(gr); j = [k for k in range(6) if F[q_[k], 0] == 0]; h[j[0]], h[j[1]] = h[j[1]], h[j[0]]; res.append(own >= .9 and al[0] <= .7)
    print("U1. %s larger faces %s: points with equal colours, of %d: order of the list %.1f%%, all three axes exchanged %.1f%%, first axis exchanged %.1f%%, best of the 718 others %.1f%%, middle %.1f%% ; HELD %s" % ("THE BOX" if 280 in q_ else "control", q_.tolist(), n_, 100 * own, 100 * equal(q_, tw)[0], 100 * equal(q_, h)[0], 100 * al[0], 100 * al[len(al) // 2], res[-1]))
def pattern(b, groups, all_):
    """which of the 384 places (in one fixed order of the groups) are one point, as a tuple"""
    v = {g: order(f2[i], com[(int(F[i, 0]), int(F[i, 4]))]).ravel() for i, g in zip(b, groups)}; x = np.concatenate([v[g] for g in all_]); return tuple(np.unique(x, return_index=True)[1][np.unique(x, return_inverse=True)[1]].tolist())
for q_ in boxes:
    if not all(i in lay and full[lay[i]] for i in q_): continue
    gr = [lay[i] for i in q_]; me_ = pattern(q_, gr, gr); same, other = [], []
    for p in itertools.permutations(gr): (same if pattern(q_, p, gr) == me_ else other).append((equal(q_, p)[0], p))
    other.sort(reverse=True); print("U2. %s larger faces %s: orders that say the same as the list %d ; best of the other %d: %.1f%%, laid on them in the order %s ; HELD %s" % ("THE BOX" if 280 in q_ else "control", q_.tolist(), len(same), len(other), 100 * other[0][0], list(other[0][1]), other[0][0] <= .7), flush=True)
# T4
at2 = {**{g: i for g, i in pair.items()}, 280: 280, 281: 281}; gs = np.array(sorted(at2)); rows = np.concatenate([order(f2[at2[g]], com[(int(F[at2[g], 0]), int(F[at2[g], 4]))]).ravel() if g in (53, 125, 280, 281, 282, 283) else I[at2[g]].ravel() for g in gs]); y = np.concatenate([G[g].reshape(-1, 3) for g in gs]); B = A[rows]; Ni = np.linalg.inv((B.T @ B).toarray() + 4e-4 * np.eye(len(V))); V3 = Ni @ (B.T @ y + 4e-4 * V); left_ = y - B @ V3; loo = []
for k in range(len(gs)): a = B[64 * k:64 * k + 64].toarray(); loo.append(np.linalg.norm(np.linalg.solve(np.eye(64) - a @ Ni @ a.T, left_[64 * k:64 * k + 64]), axis=1).mean() * box)
loo = np.array(loo); j = int(np.flatnonzero(gs == 281)[0]); oth = np.delete(loo, j); q99 = np.percentile(oth, 99); print("T4. S1 again: group 281 %.2f levels ; group 280 %.2f ; the %d others 5, 50, 95, 99%%, most %s ; HELD %s" % (loo[j], loo[gs == 280][0], len(oth), np.r_[np.percentile(oth, [5, 50, 95, 99]), oth.max()].round(2).tolist(), loo[j] < q99)); print("   all whole groups: left over, boxes, in each direction", left_.std(0).round(3).tolist(), "; levels", (left_.std(0) * box).round(2).tolist())
def cost(i, g): d = F[i, 0]; mid = G[g].mean((0, 1)); v = mid - F[i, 1:4] - .5 * (np.arange(3) == d); bad = w[g, d] * F[i, 4] < -.1; return round(float(min((v @ v) / .72 + 6 * bad, 30.)), 1)
print("WHY LEFT OVER. cost of 280 on 280 and 281 on 281:", cost(280, 280), "+", cost(281, 281), "; of 280 on 281 with 281 and face 280 left:", cost(281, 280), "+ 12")
