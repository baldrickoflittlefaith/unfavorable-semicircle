"""C6 on the outer spheres: every outer edge on the slots of the 17 corners (turns Z, Y; slots in Blender's order), then: is the edge there wherever both its corners are?   PYTHON -B analysis/breadth-steps/corners.py BP BS > analysis/breadth-steps/corners.txt   Leaves BS/outer.npz"""
import numpy as np, sys; BP, BS = sys.argv[1:3]; sys.argv = ["", BP, BS]; sys.path[:0] = ["analysis/breadth-steps", "analysis/breadth-model"]; import path as P; from cube import load
F, r = P.F, P.r; O = [117, 136, 178, 173, 20, 23, 59, 61, 54, 51, 86, 257, 252, 346, 362, 332, 382]; Q = P.places(v=P.v0[O]); q = np.arange; outer = (r > 30).all(1); S = {}
j, k, c = [x.ravel() for x in np.meshgrid(q(16), q(16), q(17), indexing="ij")]; S["Y"] = (j * 1000 + k * 17 + c, (j, k, c), ((j + 1) % 16, k, c))
k, c, j = [x.ravel() for x in np.meshgrid(q(16), q(17), q(1, 16), indexing="ij")]; S["Z"] = (20000 + (k * 17 + c) * 15 + j - 1, (j, k, c), (j, (k + 1) % 16, c))
S["own"] = S["own0"] = (np.zeros(0, int), (np.zeros(0, int),) * 3, (np.zeros(0, int),) * 3); W = np.flatnonzero(outer)
# far out the angle error is small, the miss in levels is larger: 4 levels allowed
P.CUT = 6.; P.SIG = 1.5; I, s, m = P.cands(Q, S, W); p = P.path(I, s, m, 30000); print("outer edges", len(W), "; on one rising path", len(p), "; middle miss %.2f levels" % np.sqrt(np.median(m[p])))
ey = np.zeros((16, 16, 17), bool); ez = np.zeros((16, 16, 17), bool); rad = {}
def put(v, i, w):
    rad.setdefault(v, []).append(r[i, w])
for t in p:
    i, x = I[t], s[t]; nm = "Y" if x < 20000 else "Z"; n = np.flatnonzero(S[nm][0] == x)[0]; a, b = [tuple(int(z[n]) for z in S[nm][h]) for h in (1, 2)]; (ey if nm == "Y" else ez)[a] = True
    f = ((Q[a] * r[i, 0] - F[i, 0]) ** 2).sum() + ((Q[b] * r[i, 1] - F[i, 1]) ** 2).sum() > ((Q[a] * r[i, 1] - F[i, 1]) ** 2).sum() + ((Q[b] * r[i, 0] - F[i, 0]) ** 2).sum(); put(a, i, int(f)); put(b, i, 1 - int(f))
J0 = int(np.flatnonzero(ey.sum((1, 2)) > 20).min()) + 1; print("edges about Y by step", ey.sum((1, 2)).tolist(), "; clean from step", J0); print("edges of the first turn by step about Y", ez.sum((1, 2)).tolist())
two = [v for v in rad if len(rad[v]) > 1]; sp = {v: np.array(x) > 68 for v, x in rad.items()}; print("corners seen in 2 or more edges", len(two), "; with one sphere only", sum(len(set(sp[v])) == 1 for v in two))
def seen(v, skip):
    j, k, c = v; e = [("Z", (j, k, c)), ("Z", (j, (k - 1) % 16, c)), ("Y", (j, k, c)), ("Y", ((j - 1) % 16, k, c))]; return any((ez if t == "Z" else ey)[u] for t, u in e if (t, u) != skip)
both = there = one = onet = non = nont = 0
for t, E in (("Z", ez), ("Y", ey)):
    for j in range(J0, 16):
        for k in range(16):
            for c in range(17):
                a, b = (j, k, c), ((j, (k + 1) % 16, c) if t == "Z" else ((j + 1) % 16, k, c))
                if t == "Y" and j == 15: continue
                n = seen(a, (t, a)) + seen(b, (t, a)); e = E[a]
                if n == 2: both += 1; there += e
                elif n == 1: one += 1; onet += e
                else: non += 1; nont += e
print(f"C6 both corners known from other edges: {both}, edge there {there} = {there / both:.3f}; one known: {one}, {onet / one:.3f}; none known: {non}, {nont / non:.3f}; all edges {ez[J0:].mean():.3f} (first turn), {ey[J0:15].mean():.3f} (about Y)")
np.savez(BS + "/outer.npz", ey=ey, ez=ez, v=np.array([v + (int(np.mean(x) > 68), len(x)) for v, x in rad.items()]))
