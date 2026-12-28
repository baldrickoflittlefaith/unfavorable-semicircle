"""The 16 small faces of POINT without a place. Marks: CHECKS.txt.   nice PYTHON -B analysis/point-page/sixteen_left.py > analysis/point-page/sixteen_left.txt      from the project folder
Groups (16 small faces, 96 colours) and larger faces are numbered from 0 here, as in the saved results; the page counts from 1. The first part of surface.py is run to lay the groups on the larger faces."""
import contextlib, io, sys, warnings, numpy as np; warnings.simplefilter("ignore")
code = open("analysis/point-page/surface.py").read().split("big, small = level(V), level(use)")[0]; sys.argv = ["surface.py"]; OLD = True      # as the matching left them, before the correction
with contextlib.redirect_stdout(io.StringIO()): exec(code)
import rule; box = float(L) / 32; T5 = rule.rule("remesh", 5); rank = np.array([T5[tuple(q[:4])] for q in F])
whole = np.flatnonzero(full); left = np.setdiff1d(whole, at[at >= 0]); print("0. WHICH. sent groups", len(G), "whole", len(whole), "; whole groups without a larger face", left.tolist(), "; larger faces without a group", np.flatnonzero(at < 0).tolist())
g0, i0 = int(left[0]), int(np.flatnonzero(at < 0)[0]); print("   what the matching gave round it, larger face -> group:", {i: int(at[i]) for i in range(i0 - 4, i0 + 5)})
C = X[:2667 * 96].reshape(-1, 16, 6, 3); P = C[g0]; Lv = C[:, :, [0, 1, 2, 4]]
print("   its colours: places", g0 * 96, "to", g0 * 96 + 95, "; clips", g0 * 96 // 44, "to", (g0 * 96 + 95) // 44, "; larger face", g0 + 1, "of the list; small faces", g0 * 16 + 1, "to", g0 * 16 + 16)
print("   red, green, blue: smallest", P.min((0, 1)).astype(int).tolist(), "largest", P.max((0, 1)).astype(int).tolist(), "mean", P.mean((0, 1)).round(1).tolist(), "; different colours", len(np.unique(P.reshape(-1, 3), axis=0)))
side = lambda A: np.median(np.linalg.norm(np.roll(A, -1, -2) - A, axis=-1)); area = lambda A: (np.linalg.norm(np.cross(A[..., 2, :] - A[..., 0, :], A[..., 3, :] - A[..., 1, :]), axis=-1) / 2).sum(-1)
ar = area(Lv[whole]); print("   side of a small face, median: %.1f levels, all groups %.1f ; area of the 16 together %.0f square levels, all groups 5, 50, 95%%: %s" % (side(Lv[g0]), side(Lv[whole]), area(Lv[g0]), np.percentile(ar, [5, 50, 95]).round(0).tolist()))
print("   corner 1 to 4 of its 16 small faces:"); [print("     ", k + 1, Lv[g0, k].astype(int).tolist()) for k in range(16)]

pair = {int(at[i]): i for i in range(2667) if at[i] >= 0 and full[at[i]]}; gs = np.array(sorted(pair)); A = (A2 @ A1).tocsr()
rows = np.concatenate([I[pair[g]].ravel() for g in gs]); y = np.concatenate([G[g].reshape(-1, 3) for g in gs]); B = A[rows]; N = (B.T @ B).toarray() + 4e-4 * np.eye(len(V)); Ni = np.linalg.inv(N); V2 = Ni @ (B.T @ y + 4e-4 * V); print("S1. PLACE. larger corners fitted again without the group, against the saved ones, levels: largest %.3f" % (np.abs(V2 - V).max() * box))
S2 = A @ V2; dist = lambda i, g, off=0, src=None: min(float(np.linalg.norm(S2[order(f2[i], t)] - ((G[g] if src is None else src) + off), axis=2).mean()) for t in range(4)) * box
loo = []
for g in gs:
    a = A[I[pair[g]].ravel()].toarray(); e = G[g].reshape(-1, 3) - a @ V2; H = a @ Ni @ a.T; loo.append(np.linalg.norm(np.linalg.solve(np.eye(64) - H, e), axis=1).mean() * box)
loo = np.array(loo); d0 = dist(i0, g0); q99 = np.percentile(loo, 99)
print("   mean corner distance, levels: this group %.2f ; the %d others, each left out in turn: 5, 50, 95, 99%%, most %s ; share of the others that are worse %.1f%% ; HELD %s" % (d0, len(loo), np.r_[np.percentile(loo, [5, 50, 95, 99]), loo.max()].round(2).tolist(), 100 * (loo > d0).mean(), d0 < q99))
print("   laid on the larger faces beside it in the list instead:", {i: round(dist(i, g0), 1) for i in range(i0 - 3, i0 + 4)}, "; nearest of all larger faces", int(np.argmin([dist(i, g0) for i in range(2672)])))
mv = np.eye(3) @ R / box * 5; no1 = [dist(i0, g0, m) for m in mv]; no2 = dist(i0, 1000); print("   no-controls: moved 5 levels along red, green, blue", np.round(no1, 1).tolist(), "; group 1000 in its place %.1f" % no2, "; all fail:", min(no1 + [no2]) >= q99)

lay = dict((i, g) for g, i in pair.items()); lay[i0] = g0; corners = [set(q.tolist()) for q in f]; byc = {}
for i, q in enumerate(f):
    for v in q: byc.setdefault(int(v), set()).add(i)
near = lambda i: set().union(*(byc[int(v)] for v in f[i])) - {i}
cnt = np.bincount(np.concatenate([np.unique(I[i]) for i in range(2672)]), minlength=len(S))
def rim(i, g, src=None):   # colours of the outline corners of a group, one colour for each corner
    t = int(np.argmin([np.linalg.norm(S2[order(f2[i], t)] - G[g], axis=2).mean() for t in range(4)])); q = order(f2[i], t).ravel(); c = (Lv[g] if src is None else src).reshape(-1, 3); u, k = np.unique(q, return_index=True); return c[k[cnt[u] > 1]]
def shared(i, g, j=None, src=None):
    s = set(); [s.update(map(tuple, Lv[lay[n]].reshape(-1, 3).tolist())) for n in near(i if j is None else j) if n in lay]; r = rim(i, g, src); return sum(tuple(c) in s for c in r.tolist()), len(r)
own = shared(i0, g0); al = np.array([shared(i, g)[0] for i, g in lay.items() if i != i0]); lone = np.random.default_rng(0); ks = [i for i in lay if i != i0]; un_ = np.array([shared(i, lay[i], j)[0] for i, j in zip(lone.choice(ks, 1000), lone.choice(ks, 1000)) if j not in near(i) and i != j])
print("S2. SHARED CORNERS. outline corners with exactly a colour of the neighbours: this group %d of %d ; the others, share with 16, 12 to 15, under 12: %s ; an unrelated face's neighbours (%d pairs): most %d, mean %.2f ; HELD %s" % (*own, [round(float(x), 4) for x in ((al >= 16).mean(), ((al >= 12) & (al < 16)).mean(), (al < 12).mean())], len(un_), un_.max(), un_.mean(), own[0] >= 12))
print("   its neighbours, larger faces", sorted(near(i0)), "; without a whole group", [n for n in sorted(near(i0)) if n not in lay]); mvd = [shared(i0, g0, None, Lv[g0] + 5 * np.eye(3)[k])[0] for k in range(3)]; print("   no-controls: moved by 5 levels", mvd, "; group 1000 in its place", shared(i0, 1000)[0])

print("S3. ORDER. places in Remesh's list of the faces round it:", {i: int(rank[i]) for i in range(i0 - 2, i0 + 3)}, "; rising throughout the whole list:", bool((np.diff(rank) > 0).all()), "; group before lies on", pair.get(g0 - 1), ", group after on", pair.get(g0 + 1), "; HELD", pair.get(g0 - 1, -1) < i0 < pair.get(g0 + 1, 9999))
K = Lv.reshape(-1, 64, 3)[whole]
# grid place (0 to 4, 0 to 4) of each of the 64 corners, from the shared corners alone
from collections import deque
sq = [list(map(int, r)) for r in I[i0]]; pos = {sq[0][0]: (0, 0), sq[0][1]: (1, 0), sq[0][2]: (1, 1), sq[0][3]: (0, 1)}; todo = deque(range(1, 16))
while todo:
    k = todo.popleft(); r = sq[k]; m = [j for j in range(4) if r[j] in pos and r[(j + 1) % 4] in pos]
    if not m: todo.append(k); continue
    j = m[0]; a, b = np.array(pos[r[j]]), np.array(pos[r[(j + 1) % 4]]); e = b - a; h = np.array([-e[1], e[0]]); pos[r[(j + 2) % 4]] = tuple(int(v) for v in b + h); pos[r[(j + 3) % 4]] = tuple(int(v) for v in a + h)
xy = np.array([pos[v] for v in I[i0].ravel()]); xy -= xy.min(0); assert xy.max() == 4; first = {tuple(p): k for k, p in reversed(list(enumerate(xy.tolist())))}; ways = []
for flip in (0, 1):
    for t in range(4):
        z = xy - 2; z = z[:, ::-1] if flip else z
        for _ in range(t): z = np.c_[-z[:, 1], z[:, 0]]
        ways.append([first[tuple(p)] for p in (z + 2).tolist()])
def nearest(c, skip): d = np.stack([np.linalg.norm(K[:, w] - c, axis=2).mean(1) for w in ways], 1).min(1); d[whole == skip] = 1e9; return whole[d.argmin()], float(d.min())
r0 = nearest(Lv[g0].reshape(-1, 3), g0); oth = np.array([nearest(Lv[g].reshape(-1, 3), g)[1] for g in gs]); print("S4. REPEAT. nearest other group %d at %.1f levels ; the others: least %.1f, 1, 5, 50%% %s ; under 1 level: %d ; REPEAT %s ; no-control, a copy of group 1000 is named as group %d at %.1f" % (*r0, oth.min(), np.percentile(oth, [1, 5, 50]).round(1).tolist(), (oth < 1).sum(), r0[1] < 1, *nearest(Lv[1000].reshape(-1, 3), -1)))
clip = np.arange(g0 * 96, g0 * 96 + 96) // 44; miss_ = np.flatnonzero(np.isnan(X[::44, 0])); six = lambda c: (np.abs(c[:, 2] - c[:, 3]).max(1) <= 1) & (np.abs(c[:, 0] - c[:, 5]).max(1) <= 1)
print("S5. LOSS. its clips", sorted(set(clip.tolist())), "; nearest missing numbers", sorted(miss_.tolist(), key=lambda m: abs(m - clip.mean()))[:3], "; six-groups with 3rd = 4th and 1st = 6th:", int(six(P).sum()), "of 16; colours without a value", int(np.isnan(P).any(2).sum()))
nor = w; mid = np.nanmean(G, (1, 2))
def cost(i, g): d = F[i, 0]; v = mid[g] - F[i, 1:4] - .5 * (np.arange(3) == d); bad = nor[g, d] * F[i, 4] < -.1; return min((v @ v) / .72 + 6 * bad, 30.), np.linalg.norm(v), bool(bad)
c0 = cost(i0, g0); ca = np.array([cost(i, g)[0] for g, i in pair.items()]); print("S6. WHY LEFT OVER. cost of laying it %.1f (distance from the middle of its edge %.2f boxes, looks the wrong way: %s) ; cost of leaving both 12 ; others over 12: %d ; others: 50, 95, 99%%, most %s ; others looking the wrong way %d" % (*c0, (ca > 12).sum(), np.r_[np.percentile(ca, [50, 95, 99]), ca.max()].round(1).tolist(), sum(cost(i, g)[2] for g, i in pair.items())))
print("   calculated larger face: corners", level(V2[f[i0]]).round(1).tolist(), "; middle of the 16", level(mid[g0]).round(1).tolist())
