"""Second check, written apart from cube.py and joins.py. Every end of every long outer edge of BREADTH is turned back by all steps about Y and then all steps about X, N steps to a circle, and each result casts one vote for a direction.
If the edges come from a few corners turned in that way, the votes pile up on those corners. Then the piles are laid on Blender's cube, subdivided three times.   python3 lead_votes.py EDGES-0.npy EDGES-1.npy model.json"""
import sys, json, base64, itertools, numpy as np
from scipy.spatial import cKDTree
E = np.concatenate([np.load(f).reshape(-1, 2, 3) for f in sys.argv[1:3]]); E = E[np.isfinite(E).all((1, 2))]
P = E.reshape(-1, 3); r = np.linalg.norm(P, axis=1); far = (r > 40); D = P[far] / r[far, None]; print(len(E), "edges,", far.sum(), "ends on the two outer spheres")
def rot(ax, t): i, j = [(1, 2), (2, 0), (0, 1)][ax]; M = np.eye(3); M[i, i] = M[j, j] = np.cos(t); M[i, j] = -np.sin(t); M[j, i] = np.sin(t); return M
def votes(N, first=1, second=0, R=np.radians(.6)):
    Q = np.concatenate([D @ (rot(second, -2 * np.pi * b / N) @ rot(first, -2 * np.pi * a / N)).T for a in range(N) for b in range(N)]); t = cKDTree(Q); n = np.array([len(x) for x in t.query_ball_point(D[::1], R)]) if False else t.query_ball_point(Q[::max(1, len(Q) // 60000)], R, return_length=True)
    return Q, n, t
for N, a, b, name in ((16, 1, 0, "16 steps, back about Y then X"), (16, 0, 1, "16 steps, back about X then Y"), (15, 1, 0, "15 steps"), (17, 1, 0, "17 steps"), (18, 1, 0, "18 steps"), (16, 1, 2, "16 steps, back about Y then Z")):
    Q, n, t = votes(N, a, b); exp = len(Q) * (1 - np.cos(np.radians(.6))) / 2; print("%-32s highest pile %5d votes, expected without structure %.0f" % (name, n.max(), exp))
Q, n, t = votes(16); S = Q[::max(1, len(Q) // 60000)]; o = np.argsort(-n); piles = []
exp = len(Q) * (1 - np.cos(np.radians(.6))) / 2
for i in o:
    if n[i] < 4 * exp or len(piles) >= 400: break
    if all(S[i] @ p < np.cos(np.radians(2.5)) for p, _ in piles): m = Q[t.query_ball_point(S[i], np.radians(.6))].mean(0); piles.append((m / np.linalg.norm(m), int(n[i])))
print(len(piles), "piles over 4 times the expected height:", [k for _, k in piles][:40]); A = np.array([p for p, _ in piles])
# Blender's cube, corners from the model file
part = json.load(open(sys.argv[3]))["parts"][0]; L = np.frombuffer(base64.b64decode(part["lines"]), "<u2").reshape(-1, 3) / 65535 - .5; L = L / np.linalg.norm(L, axis=1)[:, None]; C = L[np.unique(np.round(L * 500).astype(int), axis=0, return_index=True)[1]]
def near(X, C): return np.degrees(np.arccos(np.clip((X @ C.T).max(1), -1, 1)))
def show(name, X): m = near(X, C); print("%-34s to the nearest of the cube's %d corners: middle %.2f, largest %.2f degrees" % (name, len(C), np.median(m), m.max()))
show("the piles", A[:40]); rng = np.random.default_rng(0); X = rng.normal(size=(5000, 3)); show("random directions, OURS", X / np.linalg.norm(X, axis=1)[:, None])
for d in (3, 7, 11.25): show("the piles, turned %.4g degrees more" % d, A[:40] @ rot(0, np.radians(d)).T)
