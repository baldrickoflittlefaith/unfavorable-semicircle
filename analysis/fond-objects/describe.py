"""Part 1: FOND's body described by measurement. python3 -B describe.py > describe.txt"""
from body import *
G = fond(); X = np.argwhere(G).astype(float); V, F = quads("analysis/fond-closed/fond-closed.obj")
print("inside grid corners", len(X), "| squares", len(F), "| extent", np.ptp(X, 0))
T = np.concatenate([F[:, [0, 1, 2]], F[:, [0, 2, 3]]]); 
S = V.copy(); a = F.ravel(); b = np.roll(F, -1, 1).ravel(); a, b = np.r_[a, b], np.r_[b, a]
for lam in (.5, -.53) * 6: s = np.zeros_like(S); np.add.at(s, a, S[b]); S = S + lam * (s / np.bincount(a, minlength=len(S))[:, None] - S)
c = np.cross(S[T[:, 1]] - S[T[:, 0]], S[T[:, 2]] - S[T[:, 0]]); area = np.linalg.norm(c, axis=1).sum() / 2; vol = abs(np.einsum("ij,ij->i", S[T[:, 0]], np.cross(S[T[:, 1]], S[T[:, 2]])).sum() / 6)
print(f"smoothed surface: area {area:.0f}, volume {vol:.0f} box units, mean thickness 2V/A {2*vol/area:.2f} | share of the bounding box {len(X)/np.prod(np.ptp(X,0)+1):.3f}")
def seen(G, c, X):
    n = 60; ok = np.ones(len(X), bool)
    for t in np.linspace(0, 1, n): p = np.rint(c + t * (X - c)).astype(int); ok &= G[tuple(p.T)]
    return ok
d = ND.distance_transform_edt(G); print("largest ball inside: radius", round(d.max(), 2), "at", np.argwhere(d == d.max())[0]); C = X[d[tuple(X.astype(int).T)] >= 2]; v = [seen(G, c, X).mean() for c in C]; hub = C[int(np.argmax(v))]
print("hub", hub, "sees %.3f of the body" % max(v))
r = np.linalg.norm(X - hub, axis=1); best = None
for R in range(6, 21):
    H = G.copy(); H[tuple(X[r < R].astype(int).T)] = False; l, k = ND.label(H, ND.generate_binary_structure(3, 3)); n = np.bincount(l.ravel())[1:]; m = (n >= 60).sum(); print("  ball radius", R, "parts", m, sorted(n[n >= 60].tolist(), reverse=True))
    if best is None or m > best[0]: best = (m, R, l, n)
m, R, l, n = best; from scipy.spatial import ConvexHull; D = []; print("arms cut at radius", R)
for i in np.argsort(-n)[:m] + 1:
    P = np.argwhere(l == i).astype(float); q = P - P.mean(0); w, E = np.linalg.eigh(q.T @ q / len(P)); nrm = E[:, 0]; dr = P.mean(0) - hub; dr /= np.linalg.norm(dr); D.append((dr, nrm)); h = ConvexHull(P).volume
    dist = q @ nrm; ax = dr - nrm * (dr @ nrm); ax /= np.linalg.norm(ax); sd = np.cross(nrm, ax); y = (P - hub) @ ax
    print(f"arm {len(D)}: corners {len(P)}, direction {dr.round(2)}, reach {np.linalg.norm(P-hub,axis=1).max():.1f}, plane normal {nrm.round(2)}, hub off the plane {abs((hub-P.mean(0))@nrm):.1f}, deviation of the corners from the plane rms {dist.std():.2f}, spreads {np.sqrt(w).round(1)[::-1]}, share of its hull {len(P)/h:.2f}")
    # middle sheet: middle of each column across the plane
    u = np.rint((P - hub) @ ax / 2).astype(int); z = np.rint((P - hub) @ sd / 2).astype(int); k = (u + 99) * 1000 + z + 99; K, inv = np.unique(k, return_inverse=True); cnt = np.bincount(inv); mid = np.bincount(inv, dist) / cnt; th = cnt / 4; q2 = cnt >= 4
    print("      middle sheet, deviation from the plane rms %.2f; thickness (boxes) and width by distance from the hub:" % mid[q2].std(), " ".join(f"{e}:{np.median(th[q2 & (K//1000-99 == e//2)]):.1f}/{np.ptp(((P-hub)@sd)[np.abs(y-e)<=1])+1:.0f}" for e in range(int(y.min()) // 4 * 4 + 4, int(y.max()) + 1, 4) if (q2 & (K // 1000 - 99 == e // 2)).any() and (np.abs(y - e) <= 1).any()))
A = np.degrees(np.arccos(np.clip([[p[0] @ q[0] for q in D] for p in D], -1, 1))); print("angles between arm directions\n", A.round(0)); print("angles between arm planes\n", np.degrees(np.arccos(np.clip(np.abs([[p[1] @ q[1] for q in D] for p in D]), 0, 1))).round(0))
# flat facets grown on the smoothed surface
Q = S[F]; ce = Q.mean(1); nr = np.cross(Q[:, 2] - Q[:, 0], Q[:, 3] - Q[:, 1]); ar = np.linalg.norm(nr, axis=1) / 2; nr /= 2 * ar[:, None] + 1e-9
from scipy.spatial import cKDTree; tr = cKDTree(ce); nb_ = tr.query(ce, 9)[1]; nr = nr[nb_].mean(1); nr /= np.linalg.norm(nr, axis=1, keepdims=True); free = np.ones(len(F), bool); out = []
e2 = np.sort(np.stack([F, np.roll(F, -1, 1)], 2).reshape(-1, 2), 1) @ [100000, 1]; o = np.argsort(e2, kind="stable"); f = o // 4; same = e2[o][1:] == e2[o][:-1]; adj = [[] for _ in F]
for i, j in zip(f[:-1][same], f[1:][same]): adj[i].append(j); adj[j].append(i)
def grow(s):
    n0, p0 = nr[s], ce[s]; reg = [s]
    for _ in range(6):
        inn = {s}; st = [s]
        while st:
            for j in adj[st.pop()]:
                if j not in inn and free[j] and abs((ce[j] - p0) @ n0) < .6 and nr[j] @ n0 > .8: inn.add(j); st.append(j)
        reg = np.array(sorted(inn)); p0 = np.average(ce[reg], axis=0, weights=ar[reg]); z = ce[reg] - p0
        if len(reg) < 8: break
        m = np.linalg.eigh(z.T @ z)[1][:, 0]; n0 = m * np.sign(m @ n0)
        if s not in inn or not abs((ce[s] - p0) @ n0) < .6: break
    return reg, n0, p0
rng = np.random.default_rng(0)
while free.sum() > 200 and len(out) < 40:
    c = [grow(s) for s in rng.choice(np.where(free)[0], 60)]; g = max(c, key=lambda t: ar[t[0]].sum()); 
    if len(g[0]) < 40: break
    free[g[0]] = False; out.append((ar[g[0]].sum(), len(g[0]), g[1], ((ce[g[0]] - g[2]) @ g[1]).std(), (hub - g[2]) @ g[1]))
s = sum(x[0] for x in out); print("flat facets of 40 squares or more:", len(out), "covering %.2f of the area" % (s / ar.sum()))
for i, x in enumerate(out): print(f"   {i+1}: area {x[0]:.0f} ({x[0]/ar.sum():.3f}), squares {x[1]}, normal {x[2].round(2)}, deviation rms {x[3]:.2f}, distance from the hub {x[4]:.1f}")
