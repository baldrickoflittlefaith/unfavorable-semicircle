"""CULLET's 86,880 group centres as points (red, green, blue = x, y, z), from its flattest side and from the back. nice python -B analysis/cullet-moth/cullet_shape.py READ.txt"""
from search import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
C = steps("CULLET"); c = C.mean(0); w, V = np.linalg.eigh(np.cov(C.T)); V = V[:, ::-1]; V[:, 2] *= np.sign(np.linalg.det(V)); Y = (C - c) @ V; print("directions (r,g,b):", V.T.round(2).tolist())
fig, ax = plt.subplots(1, 2, figsize=(15, 7), dpi=100)
for a, s, t in zip(ax, (1, -1), ("front", "back")):
    o = np.argsort(s * Y[:, 2]); a.scatter(s * Y[o, 0], Y[o, 1], s=2, c=Y[o, 2] * s, cmap="viridis", linewidths=0); a.set_aspect("equal"); a.set_title("CULLET's colors as points in space, %s (lighter = nearer)" % t, fontsize=11); a.set_xlabel("brightness levels")
fig.savefig(OUT.replace("/ramps", "/cullet-moth") + "/cullet-shape.png", bbox_inches="tight")
L = open(sys.argv[1], "rb").read().decode().split("\r\n"); Q = np.array([[int(v) for v in s.split(",")] if s.count(",") == 2 and all(s.split(",")) else [-1] * 3 for s in L]); R = load([ONE + "/cullet.rgb"])[:len(Q)]; n = len(Q) // 6
ok = (np.abs(Q - R).max(1) <= 4)[: n * 6].reshape(-1, 6).all(1); G = Q[: n * 6].reshape(-1, 6, 3)[ok][:, [0, 1, 2, 4, 5]]; mv = np.ptp(G, 1).max(1) > 0
print("groups well read %d; fifth place exactly the first: %.4f of all, %.4f of the %d that move" % (ok.sum(), (G[:, 4] == G[:, 0]).all(1).mean(), (G[mv, 4] == G[mv, 0]).all(1).mean(), mv.sum())); print("for scale, third place exactly the first, of those that move: %.4f; fourth: %.4f; second: %.4f; next group's first: %.4f" % (*[(G[mv, k] == G[mv, 0]).all(1).mean() for k in (2, 3, 1)], (Q[6:n * 6:6] == Q[:n * 6 - 6:6]).all(1)[ok[1:] & ok[:-1]].mean()))
