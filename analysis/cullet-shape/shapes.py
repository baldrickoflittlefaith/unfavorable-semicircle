"""Check 3: what each part's coarse mesh is. nice python -B analysis/cullet-shape/shapes.py WORKDIR   (after smooth.py)"""
import sys; sys.path.insert(0, "analysis/cullet-shape"); from smooth import *; from collections import Counter, defaultdict; from scipy.optimize import least_squares; from scipy.spatial.transform import Rotation as Ro
M = pickle.load(open(W + "/cage.pkl", "rb")); D = pickle.load(open(W + "/smooth.pkl", "rb")); C, faces, pp = D["C"], D["faces"], M["polypart"]
def loc(p, th): return (p - th[:3]) @ Ro.from_rotvec(th[3:6]).as_matrix()
def box(p, th): q = np.abs(loc(p, th)) - np.abs(th[6:9]); return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0)
def ball(p, th): q = loc(p, th); s = np.abs(th[6:9]) + 1e-3; k = np.linalg.norm(q / s, axis=1) + 1e-9; return np.linalg.norm(q, axis=1) * (1 - 1 / k)
def cone(p, th, taper=True):
    q = loc(p, th); s = np.abs(th[6:9]) + 1e-3; w = 1 + (th[9] if taper else 0) * q[:, 2] / s[2]; k = np.hypot(q[:, 0] / s[0], q[:, 1] / s[1]) + 1e-9; rad = np.hypot(q[:, 0], q[:, 1]) * (1 - np.maximum(w, .02) / k); a = np.abs(q[:, 2]) - s[2]; return np.hypot(np.maximum(rad, 0), np.maximum(a, 0)) + np.minimum(np.maximum(rad, a), 0)
def cyl(p, th): return cone(p, th, False)
def torus(p, th): q = loc(p, th); t = np.abs(th[6]) * .5 * (1 + np.tanh(th[7])); return np.hypot(np.hypot(q[:, 0], q[:, 1] * np.exp(np.tanh(th[8]))) - np.abs(th[6]), q[:, 2]) - t      # tube thinner than the ring; up to 2.7 times longer than wide
def fit(f, p, k):
    m = p.mean(0); U = np.linalg.svd(p - m, full_matrices=False)[2]; best = 1e9
    for perm in ((0, 1, 2), (1, 2, 0), (0, 2, 1)):
        R = U[list(perm)].T.copy(); R[:, 2] *= np.sign(np.linalg.det(R)); h = np.ptp((p - m) @ R, 0) / 2; x = np.r_[m, Ro.from_matrix(R).as_rotvec(), h, 0][:k]
        if f is torus: x = np.r_[x[:6], h[:2].mean() * .7, 0., 0.]
        s = least_squares(lambda t: f(p, t), x, max_nfev=300); best = min(best, np.sqrt(2 * s.cost / max(1, len(p) - k)))
    return best
print("coarse meshes. corners by number of edges; open rims; root mean square distance (levels) of the coarse corners to the best box, cylinder, cone, ball (each may be stretched), ring; size = spread of the corners\npart | faces corners | edges at a corner | rims (sides) | long, middle, short side | box | cylinder | cone | ball | ring | verdict")
for p in range(pp.max() + 1):
    fs = [faces[i] for i in np.nonzero(pp == p)[0]]; v = sorted({x for f in fs for x in f}); P = C[v]; ec = Counter(tuple(sorted(e)) for f in fs for e in zip(f, f[1:] + f[:1])); val = Counter(x for e in ec for x in e); rim = defaultdict(list); [(rim[a].append(b), rim[b].append(a)) for (a, b), c in ec.items() if c == 1]; loops = []; seen = set()
    for a in rim:
        if a in seen: continue
        st = [a]; n = 0
        while st:
            x = st.pop()
            if x in seen: continue
            seen.add(x); n += 1; st += rim[x]
        loops.append(n)
    ext = np.sort(np.ptp((P - P.mean(0)) @ np.linalg.svd(P - P.mean(0), full_matrices=False)[2].T, 0))[::-1]
    if len(fs) < 6: print("%2d | %d %d | loose" % (p, len(fs), len(v)), ext.round(1).tolist()); continue
    inner = Counter(val[x] for x in v if x not in rim); r = {k: fit(f, P, n) for k, f, n in (("box", box, 9), ("cylinder", cyl, 9), ("cone", cone, 10), ("ball", ball, 9), ("ring", torus, 9))} if len(v) > 12 else {}
    o = sorted(r, key=r.get); name = "" if not r else (o[0] if r[o[0]] < .5 * r[o[1]] else "none by the mark")
    print("%2d | %3d %3d | %s | %s | %s | %s | %s" % (p, len(fs), len(v), dict(sorted(inner.items())), loops, ext.round(1).tolist(), " ".join("%.2f" % r[k] for k in r), name))
    if len(v) == 8 or len(fs) == 14:       # a box of 1 x 1 x n cuts: rings of four, one after the other
        q = P - P.mean(0)
        if len(v) == 8:
            f0 = fs[0]; opp = {a: b for a, b in ec if (a in f0) != (b in f0)}; opp.update({b: a for a, b in list(opp.items())}); a, b, c, d = [C[x] for x in f0]; e = [C[opp[x]] for x in f0]; T = np.array([a, b, c, d, *e]); H = np.array([[1, i, j, k] for k in (0, 1) for i, j in ((0, 0), (1, 0), (1, 1), (0, 1))], float); s = np.linalg.lstsq(H, T, rcond=None)[0]; print("     sheared box through 8 corners: misses by %.2f levels rms; sides %s" % (np.sqrt(((T - H @ s) ** 2).sum(1).mean()), np.linalg.norm(s[1:], axis=1).round(1).tolist()))

print("\nstraight walks along the coarse mesh from a corner of three edges to the next such corner or rim (number of steps: how often)")
def mesh(p):
    fs = [faces[i] for i in np.nonzero(pp == p)[0]]; nb = defaultdict(set); fa = defaultdict(set)
    for i, f in enumerate(fs):
        for a, b in zip(f, f[1:] + f[:1]): nb[a].add(b); nb[b].add(a); fa[a].add(i); fa[b].add(i)
    return fs, nb, fa
def walks(p):
    fs, nb, fa = mesh(p); ec = Counter(tuple(sorted(e)) for f in fs for e in zip(f, f[1:] + f[:1])); rim = {x for e, c in ec.items() if c == 1 for x in e}; out = Counter()
    for a in nb:
        if len(nb[a]) != 3 or a in rim: continue
        for b in nb[a]:
            x, y, n = a, b, 1
            while len(nb[y]) == 4 and y not in rim: ex = fa[x] & fa[y]; z = [w for w in nb[y] if w != x and not (fa[y] & fa[w] & ex)]; x, y, n = y, z[0], n + 1
            out[(n, "rim" if y in rim else "corner")] += 1
    return dict(sorted(out.items()))
for ps in ([4, 5, 28], [29], [6], [30, 31, 32], [33, 34], [1], [35]): print("  parts", ps, walks(ps[0]))
print("all 20 parts 6 to 25 give the same walks:", len({str(walks(p)) for p in range(6, 26)}) == 1)
# copies: one coarse mesh stretched, turned and sheared onto the other, corner by corner
def lst(p): out = []; [out.append(x) for i in np.nonzero(pp == p)[0] for x in faces[i] if x not in out]; return np.array(out)
def onto(A, B): H = np.c_[A, np.ones(len(A))]; s = np.linalg.lstsq(H, B, rcond=None)[0]; return np.sqrt(((B - H @ s) ** 2).sum(1).mean()), np.linalg.svd(s[:3])[1], np.linalg.det(s[:3])
rng = np.random.default_rng(5); print("\none part's coarse mesh stretched onto another's, same place in the list: miss, against the size of the target (rms from its middle); the same with corners in random order")
for a, b in ((4, 5), (4, 28), (5, 28), (30, 31), (30, 32), (31, 32), (33, 34)):
    A, B = C[lst(a)], C[lst(b)]; m, sv, dt = onto(A, B); print("  %d on %d: %.2f of %.2f | random %.2f | stretch %s%s" % (a, b, m, np.sqrt(((B - B.mean(0)) ** 2).sum(1).mean()), onto(A[rng.permutation(len(A))], B)[0], sv.round(2).tolist(), " mirrored" if dt < 0 else ""))
# the 32-sided parts: five rings of 32 corners. How far is each ring from an even ellipse, and how much of that can the noise alone give?
def ringsof(p):
    fs, nb, fa = mesh(p); caps = [f for f in fs if len(f) == 32]; r = [caps[0]]; used = set(r[0])
    for _ in range(4): r.append([next(x for x in nb[v] if x not in used and x not in r[-1]) for v in r[-1]]); used |= set(r[-1])
    return np.array(r)
t = np.arange(32) * 2 * np.pi / 32; H = np.c_[np.ones(32), np.cos(t), np.sin(t)]
def off(Cx, R): return np.array([np.sqrt(((Cx[r] - H @ np.linalg.lstsq(H, Cx[r], rcond=None)[0]) ** 2).sum(1).mean()) for r in R])
A, P, X, own, nn, al = D["A"], D["P"], M["X"], D["own"], D["normals"], D["al"]; from scipy.spatial import cKDTree
def field(P, rng, reach=.9):          # noise that is alike within about a level, as measured in noise.txt
    lo = P.min(0) - 3; q = rng.normal(size=(np.ceil(np.ptp(P, 0) / .6).astype(int) + 12)); from scipy.ndimage import gaussian_filter, map_coordinates; g = gaussian_filter(q, reach / .6); g /= g.std(); return map_coordinates(g, ((P - lo) / .6).T, order=1)
print("\nparts of 32 sides: distance of the ring corners from an even ellipse (rms, levels), ring by ring; mean half-widths; and the same for a made part: the five even ellipses, plus noise alike within a level, of the measured strength")
e = np.unique(np.sort(np.stack([M["F"], np.roll(M["F"], -1, 1)], -1).reshape(-1, 2), 1), axis=0)
for p in (4, 5, 28):
    R = ringsof(p); C1 = C.copy()
    for r in R: C1[r] = H @ np.linalg.lstsq(H, C[r], rcond=None)[0]
    P1 = A @ C1; n1 = normals(P1, M["F"]); s = own == p; f = np.zeros(len(P)); f[s] = field(P1[s], rng) * al[s].std() * 1.25; X1 = (P1 + f[:, None] * n1).round(); C2 = solve(A, X1, C1); w = lambda Q: [np.linalg.svd(np.linalg.lstsq(H, Q[r], rcond=None)[0][1:])[1].round(1).tolist() for r in R]; a1 = ((X1 - A @ C2) * n1).sum(1); es = e[s[e[:, 0]]]
    print("  %d: sent %s | made %s (its leftover spread %.2f, sent %.2f; neighbours %.2f, sent %.2f)\n      half-widths %s; ring middles %s" % (p, off(C, R).round(2).tolist(), off(C2, R).round(2).tolist(), a1[s].std(), al[s].std(), np.corrcoef(a1[es[:, 0]], a1[es[:, 1]])[0, 1], np.corrcoef(al[es[:, 0]], al[es[:, 1]])[0, 1], w(C), [C[r].mean(0).round(1).tolist() for r in R]))
