"""Checks 2, 3 and 5: the joined mesh, its edges, its cage and its connected parts. Writes mesh.npz for the other scripts.
nice python -B analysis/cullet-shape/mesh.py READ.txt WORKDIR"""
import sys; sys.path.insert(0, "analysis/cullet-shape"); from common import *
from collections import Counter, defaultdict
from scipy.spatial import cKDTree; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc
V, Q, ok = load(sys.argv[1]); W = sys.argv[2]; N = len(V); B, votes, uses, vid = blocks(V, Q, ok)
P = np.where(ok[..., None], Q, V)[:, C4].astype(float); med = V[:, C4].astype(float)
# 1. cut the list of faces into cage faces, each a ring of corner grids (rows, columns)
FULL = (4, 4); shapes = [FULL, (4, 2), (2, 4)]
def misfit(f, r, c):
    """largest gap at the inner joins of a grid of r rows of c faces that starts at face f"""
    if f + r * c > N: return 99.
    k = np.arange(f, f + r * c).reshape(r, c); a = np.abs(med[k[:, :-1]][:, :, [3, 2]] - med[k[:, 1:]][:, :, [0, 1]]).max(-1).ravel(); b = np.abs(med[k[:-1]][:, :, [1, 2]] - med[k[1:]][:, :, [0, 3]]).max(-1).ravel(); return max(a.max(), b.max())
def grid(f, r, c):
    g = np.zeros((r + 1, c + 1, 3)); k = np.arange(f, f + r * c).reshape(r, c); g[:-1, :-1] = P[k, 0]; g[1:, :-1] = P[k, 1]; g[1:, 1:] = P[k, 2]; g[:-1, 1:] = P[k, 3]; return g
cut = rings(B); size = np.diff(cut); nx = np.arange(len(B)) + 1; nx[cut[1:] - 1] = cut[:-1]; okb = np.median(np.abs(B[:, 0] - B[nx, :, 0]).max(-1), 1) <= 2
inner = np.array([misfit(16 * i, 4, 4) for i in range(len(B))]) <= 3; poly = []            # (first face, [(rows, columns), ...])
print("blocks of 16 whose inner joins all hold in the video (within 3): %d of %d; the rest: %s" % (inner.sum(), len(B), np.nonzero(~inner)[0].tolist()))
f = 0; cyc = [[(4, 2), (2, 4), FULL, FULL][i:] + [(4, 2), (2, 4), FULL, FULL][:i] for i in range(4)]; whole = {int(16 * a): int(b - a) for a, b in zip(cut[:-1], cut[1:])}
while f < N:
    n = whole.get(f); i = f // 16
    if n and inner[i:i + n].all() and okb[i:i + n].all(): poly.append((f, [FULL] * n)); f += 16 * n; continue
    fits = []
    for c in cyc:
        s = np.r_[0, np.cumsum([a * b for a, b in c])] + f; m = max(misfit(x, *y) for x, y in zip(s, c))
        if m < 90:
            g = [grid(x, *y) for x, y in zip(s, c)]; m = max([m] + [np.median(np.abs(g[k][0] - g[(k + 1) % 4][:, 0]).max(-1)) if len(g[k][0]) == len(g[(k + 1) % 4][:, 0]) else 50 for k in range(4)])
        fits.append(m)
    k = int(np.argmin(fits))
    if fits[k] > 3: print("no rule at face", f, fits); poly.append((f, [FULL])); f += 16; continue
    poly.append((f, cyc[k])); f += 48
print("cage faces:", len(poly), "| by number of corners:", dict(sorted(Counter(len(p[1]) for p in poly).items())), "| with a strip of 2 rows missing:", [i for i, p in enumerate(poly) if min(min(s) for s in p[1]) < 4])
# 2. corners by the rule alone (inside each cage face)
vid_of = np.zeros((N, 4), int); nv = 0; half = []; cagef = np.zeros(N, int); pt = []
par = []
def find(a):
    while par[a] != a: par[a] = par[par[a]]; a = par[a]
    return a
def union(a, b):
    a, b = find(a), find(b)
    if a != b: par[max(a, b)] = min(a, b)
grids = []
for ip, (f, sh) in enumerate(poly):
    ids = []
    for r, c in sh:
        g = np.arange(len(par), len(par) + (r + 1) * (c + 1)).reshape(r + 1, c + 1); par.extend(g.ravel().tolist()); k = np.arange(f, f + r * c).reshape(r, c); cagef[k] = ip
        vid_of[k, 0], vid_of[k, 1], vid_of[k, 2], vid_of[k, 3] = g[:-1, :-1], g[1:, :-1], g[1:, 1:], g[:-1, 1:]; ids.append(g); f += r * c
    for a, b in zip(ids, ids[1:] + ids[:1]):
        for u, v in zip(a[0], b[:, 0]): union(int(u), int(v))
    grids.append(ids)
def value(ids):
    """best value of each joined corner: commonest well-read text value, else the middle of the video's"""
    root = np.array([find(i) for i in range(len(par))]); lab = np.unique(root, return_inverse=True)[1]; fr = np.array([0, 1, 2, 2, 3, 0]); L = lab[ids[:, fr]].ravel(); o = ok.ravel(); q = Q.reshape(-1, 3); v = V.reshape(-1, 3); n = lab.max() + 1
    key = q @ [1 << 16, 1 << 8, 1]; w = np.nonzero(o)[0]; u, c = np.unique(np.c_[L[w], key[w]], axis=0, return_counts=True); s = np.lexsort((c, u[:, 0])); last = np.r_[u[s][1:, 0] != u[s][:-1, 0], True]; X = np.full((n, 3), np.nan); k = u[s][last]; X[k[:, 0]] = np.c_[k[:, 1] >> 16, (k[:, 1] >> 8) & 255, k[:, 1] & 255]; vt = np.zeros(n, int); vt[k[:, 0]] = c[s][last]; use = np.bincount(L[w], minlength=n)
    s = np.argsort(L, kind="stable"); b = np.r_[0, np.nonzero(np.diff(L[s]))[0] + 1, len(L)]; Y = np.array([np.median(v[s[i:j]], 0) for i, j in zip(b[:-1], b[1:])]); X = np.where(np.isnan(X), Y, X); return lab, X, vt, use
lab, X, vt, use = value(vid_of); print("corners after the rule inside cage faces:", len(X))
# 3. outer sides of cage faces: half an edge at a time (middle of the edge to its end)
sides = []; who = []
for ip, ids in enumerate(grids):
    for g in ids: sides += [g[:, -1], g[-1]]; who += [ip, ip]
L4 = [i for i, s in enumerate(sides) if len(s) == 5]; A = np.array([X[lab[sides[i]]] for i in L4]); wh = np.array([who[i] for i in L4])
def mates(A, tol):
    t = cKDTree(A.reshape(len(A), -1)); d = t.query_ball_point(A.reshape(len(A), -1), tol, p=np.inf); return [[j for j in x if j != i] for i, x in enumerate(d)]
for tol in (0, 1, 2): m = [len(x) for x in mates(A, tol)]; print("half edges of cage faces (%d of 5 corners): share with exactly one mate within %d levels %.4f, none %.4f, more %.4f" % (len(A), tol, np.mean([x == 1 for x in m]), np.mean([x == 0 for x in m]), np.mean([x > 1 for x in m])))
rng = np.random.default_rng(3); A2 = A + rng.integers(-10, 11, (wh.max() + 1, 1, 3))[wh]; print("  control, each cage face moved by up to 10 levels: exactly one mate within 1: %.4f" % np.mean([len(x) == 1 for x in mates(A2, 1)]))
# whole edges of cage faces, from corner to corner (9 corners; 7 where a face is cut), and their partners: the same corners in the opposite direction, mean gap up to 1.5 levels
edge = []                                        # (cage face, side, corner ids, is it the cut)
for ip, ids in enumerate(grids):
    m = len(ids)
    for s in range(m): a, b = ids[s], ids[(s + 1) % m]; edge.append((ip, s, np.r_[a[::-1, -1], b[-1, 1:]], a.shape[1] == 3 and b.shape[0] == 3))
mate = np.full(len(edge), -1); gaps = []; ambiguous = 0
for ln in sorted({len(e[2]) for e in edge}):
    I = np.array([i for i, e in enumerate(edge) if len(e[2]) == ln]); Z = np.array([X[lab[edge[i][2]]] for i in I]); R = Z[:, ::-1]; t = cKDTree(R.reshape(len(R), -1)); cand = []
    for i, js in enumerate(t.query_ball_point(Z.reshape(len(Z), -1), 7, p=np.inf)):
        for j in js:
            if edge[I[i]][0] < edge[I[j]][0]: cand.append((np.abs(Z[i] - R[j]).max(-1).mean(), abs(edge[I[i]][0] - edge[I[j]][0]), I[i], I[j]))
    same = cKDTree(Z.reshape(len(Z), -1)).query(Z.reshape(len(Z), -1), 2, p=np.inf)[0][:, 1]; opp = np.array([d[0] for d in t.query(Z.reshape(len(Z), -1), 1, p=np.inf)[0].reshape(-1, 1)])
    print("edges of %d corners: %d; a partner within 1 level the opposite way round %.4f, the same way round %.4f" % (ln, len(I), (opp <= 1).mean(), (same <= 1).mean()))
    opts = {}
    for k, (c, d, i, j) in enumerate(cand):
        if c <= 1.5: opts.setdefault(i, []).append((c, d, j)); opts.setdefault(j, []).append((c, d, i))
    for i in opts: opts[i].sort(); ambiguous += len(opts[i]) > 1 and opts[i][1][0] < opts[i][0][0] + .5
    todo = set(opts)
    while todo:                                  # sides with one possible partner first; if none is left, the closest pair
        pick = None; low = (9,)
        for i in sorted(todo):
            o = [x for x in opts[i] if x[2] in todo and x[0] <= opts[i][0][0] + .75]
            if not o: todo.discard(i); continue
            if len(o) == 1: pick = (i, *o[0]); break
            if (round(o[0][0] * 2), o[0][1]) < low: low = (round(o[0][0] * 2), o[0][1]); best = (i, *o[0])
        else:
            if low == (9,): break
            pick = best
        i, c, d, j = pick; todo -= {i, j}; mate[i], mate[j] = j, i; gaps.append(c)
# the three parts with two 32-cornered faces have one list of faces (30 of four corners, a cap, 98, a cap or so): where corners lie too close to tell partners apart, the largest part shows them
cap = [ip for ip, q in enumerate(poly) if len(q[1]) == 32]; at = {(e[0], e[1]): i for i, e in enumerate(edge)}; a = cap[4]; print("32-cornered faces:", cap); ends = lambda i: X[lab[edge[i][2]]]
for b in (cap[0], cap[2]):
    g = []; mv = []
    for i, e in enumerate(edge):
        if a - 30 <= e[0] < a + 100 and mate[i] > i:
            j = edge[mate[i]]; u, v = at[(e[0] + b - a, e[1])], at[(j[0] + b - a, j[1])]; g.append(np.abs(ends(u) - ends(v)[::-1]).max(-1).mean()); mv.append((u, v))
    was = np.mean([mate[u] == v for u, v in mv]); print("  largest part's partners in the part of face %d: pairs %d, mean gap 50/99/100%% %s; already so by value %.3f" % (b, len(g), np.percentile(g, [50, 99, 100]).round(2), was))
    if max(g) <= 1.5:
        for u, v in mv:
            for x in (u, v):
                if mate[x] >= 0: mate[mate[x]] = -1
            mate[u], mate[v] = v, u
for i, j in enumerate(mate):
    if j > i:
        for u, v in zip(edge[i][2], edge[j][2][::-1]): union(int(u), int(v))
print("cage edges: %d sides, in pairs %d; gap of a pair (mean over its corners) 50/90/99/100%%: %s; pairs with a second choice within half a level: %d; sides alone: %d, of them cuts %d" % (len(edge), (mate >= 0).sum(), np.percentile(gaps, [50, 90, 99, 100]).round(2), ambiguous, (mate < 0).sum(), sum(e[3] for e, m in zip(edge, mate) if m < 0)))
lab, X, vt, use = value(vid_of); F = lab[vid_of]
print("corners after all joins: %d; read from the text %d; all readings the same %.4f; two or more equal readings %.4f" % (len(X), (vt > 0).sum(), (vt == use)[vt > 0].mean(), (vt > 1).mean()))
# 4. edges of small faces
def edges(F): e = np.sort(np.stack([F, np.roll(F, -1, 1)], -1).reshape(-1, 2), 1); return e
def share(E):
    u, inv, c = np.unique(E, axis=0, return_inverse=True, return_counts=True); c = c[inv.ravel()]; return (c == 2).mean(), (c == 1).mean(), (c > 2).mean()
print("edges by the joined corners: with exactly one other face %.4f, alone %.4f, more %.4f" % share(edges(F)))
key = np.array([1 << 16, 1 << 8, 1]); raw = (Q[:, C4] @ key)[ok.all(1)]; print("edges by equal text values only, no rule, well-read faces: one other %.4f, alone %.4f, more %.4f" % share(edges(raw)))
fix = (X[F].astype(int) @ key); print("edges by equal values after repair: one other %.4f, alone %.4f, more %.4f" % share(edges(fix)))
mv = lambda s: ((X[F].astype(int) + s) @ key); print("  control, each face moved by up to 10: %.4f, %.4f, %.4f" % share(edges(mv(rng.integers(-10, 11, (N, 1, 3)))))); print("  control, each cage face moved by up to 10: %.4f, %.4f, %.4f" % share(edges(mv(rng.integers(-10, 11, (len(poly), 3))[cagef][:, None]))))
# 5. parts
n = len(X); E = edges(F); part = cc(coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), (n, n)), directed=False)[1]; fp = part[F[:, 0]]; first = {}
for i, p in enumerate(fp): first.setdefault(p, i)
order = sorted(first, key=first.get); new = np.zeros(len(order), int); new[order] = np.arange(len(order)); fp = new[fp]; pp = np.array([fp[p[0]] for p in poly]); npoly = np.array([len(p[1]) for p in poly])
print("\npart | faces | first face | in one run | cage faces by corners | corners - edges + faces | open edges | middle | size x y z")
for p in range(len(order)):
    s = fp == p; u, c = np.unique(edges(F[s]), axis=0, return_counts=True); vs = np.unique(F[s]); i = np.nonzero(s)[0]; x = X[vs]; print("%3d | %5d | %5d | %s | %s | %d | %d | %s | %s" % (p, s.sum(), i[0], i[-1] - i[0] + 1 == len(i), dict(Counter(npoly[pp == p].tolist())), len(vs) - len(u) + s.sum(), (c == 1).sum(), x.mean(0).round().astype(int).tolist(), np.ptp(x, 0).astype(int).tolist()))
print("last cage face: %d of %d corner grids whole; faces after it: %d" % (sum(s == FULL for s in poly[-1][1]), len(poly[-1][1]), N - poly[-1][0] - sum(a * b for a, b in poly[-1][1])))
ring = np.array([(ip, s, lab[ids[s][-1, -1]] if ids[s].shape == (5, 5) else -1) for ip, ids in enumerate(grids) for s in range(len(ids))])
np.savez(W + "/mesh.npz", X=X, F=F, part=fp, cagef=cagef, polypart=pp, grids=np.array([(ip, s, *g.shape, lab[g[0, 0]], lab[g[-1, -1]], lab[g[0, -1]], lab[g[-1, 0]]) for ip, ids in enumerate(grids) for s, g in enumerate(ids)]), vt=vt, ring=ring, alone=np.array([(e[0], e[1], e[3]) for e, m in zip(edge, mate) if m < 0]), first=np.array([p[0] for p in poly]))

ends = np.full((len(edge), 9, 3), -1000.)
for i, e in enumerate(edge): ends[i, :len(e[2])] = X[lab[e[2]]]
np.savez(W + "/edges.npz", Z=ends, who=np.array([(e[0], e[1], len(e[2]), e[3]) for e in edge]), mate=mate)

import pickle; pickle.dump(dict(grids=[[lab[g] for g in ids] for ids in grids], X=X, F=F, vt=vt, part=fp, polypart=pp, cagef=cagef, cutpairs=[((edge[i][0], edge[i][1]), (edge[j][0], edge[j][1])) for i, j in enumerate(mate) if j > i and len(edge[i][2]) == 7]), open(W + "/cage.pkl", "wb"))
# 6. parts with the same cage
start = {p: int(np.nonzero(pp == p)[0][0]) for p in range(len(order))}; size = {p: int((pp == p).sum()) for p in range(len(order))}; at = {(e[0], e[1]): i for i, e in enumerate(edge)}
def pairs(p): return {(edge[i][0] - start[p], edge[i][1], edge[m][0] - start[p], edge[m][1]) for i, m in enumerate(mate) if m > i and pp[edge[i][0]] == p}
print("\nsame list of partners, face by face (part, part: share):", {(p, q): round(len(pairs(p) & pairs(q)) / len(pairs(p)), 3) for p in start for q in start if p < q and size[p] == size[q] > 14})
L = {p: np.nonzero(pp == p)[0] - start[p] for p in start if size[p] == 14}; print("places of the 14 faces of the small parts in the list:", {p: v.tolist() for p, v in list(L.items())[:3]})
