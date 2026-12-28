"""Check 5: where the video stops. nice python -B analysis/cullet-shape/end.py WORKDIR   (after smooth.py)"""
import sys; sys.path.insert(0, "analysis/cullet-shape"); from smooth import *; from collections import Counter, defaultdict
M = pickle.load(open(W + "/cage.pkl", "rb")); D = pickle.load(open(W + "/smooth.pkl", "rb")); C, faces, pp, X = D["C"], D["faces"], M["polypart"], M["X"]; v = np.fromfile("viewer/composites/one-offs/cullet.rgb", "u1").reshape(-1, 3).astype(int)
print("frames %d = 722 x 722: %s; whole faces %d x 6 = %d; left over %d: %s" % (len(v), len(v) == 722 ** 2, len(v) // 6, len(v) // 6 * 6, len(v) % 6, v[len(v) // 6 * 6:].tolist()))
last = pp.max(); ec = defaultdict(list); [ec[tuple(sorted(e))].append(e) for i in np.nonzero(pp == last)[0] for e in zip(faces[i], faces[i][1:] + faces[i][:1])]; go = {e[0][1]: e[0][0] for e in ec.values() if len(e) == 1}; loops = []
while go:
    a = next(iter(go)); l = [a]
    while go[l[-1]] != a: l.append(go[l[-1]])
    loops.append(l); [go.pop(x) for x in l]
end = v[len(v) // 6 * 6:][:3]; n = len(C); own = D["own"]; lo, hi = X.min(0), X.max(0); rng = np.random.default_rng(1); Z = lo + rng.random((200000, 3)) * (hi - lo)
for l in loops:                               # close the opening with one coarse face, as the mesh would, and read off the first three corners it would send
    S, G = subdivide(faces + [l], n, 3); lk = link(M, G, n); A = S[lk]; Cx = solve(A, X, C); best = min((np.sqrt(((S[[g[0, 0], g[1, 0], g[1, 1]]] @ Cx - end) ** 2).sum(1).mean()), s) for s, g in enumerate(G[-1])); mid = S[G[-1][0][0, 0]] @ Cx; d = np.linalg.norm(mid - end[0])
    print("opening of %2d sides, middle %s: first corner sent is %.1f levels away (a random place in the object's box is as near in %.4f of tries); three corners, best of %d starts: rms %.1f" % (len(l), mid.round(1).tolist(), d, (np.linalg.norm(Z - mid, axis=1) <= d).mean(), len(l), best[0]))
print("a corner's own distance from the smooth surface in the last part, for scale: rms %.1f" % np.sqrt((D["r"][own == last] ** 2).sum(1).mean()))
print("same, for a rim of another part: first corner sent to the nearest corner of any part %.1f" % np.linalg.norm(X - end[0], axis=1).min())
