"""Figure: the colours of MOTH and CULLET as points, and one group of each up close. nice python -B analysis/cullet-moth/figure.py READ.txt"""
from search import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
C = steps("CULLET"); M = np.concatenate([moth(k)[::400] for k in MOTHS]); M = M[M.max(1) > 8]
fig = plt.figure(figsize=(12, 8.6), dpi=110); g = fig.add_gridspec(2, 3, wspace=.35, hspace=.32)
for r, (n, X) in enumerate((("MOTH", M), ("CULLET", C))):
    c = X.mean(0); w, V = np.linalg.eigh(np.cov(X.T)); Y = (X - c) @ V[:, ::-1]; print(n, "spread", np.sqrt(w[::-1]).round(1))
    for j, (a, b, t) in enumerate(((0, 1, "seen from its flattest side"), (0, 2, "seen edge-on"))):
        ax = fig.add_subplot(g[r, j]); ax.scatter(Y[:, a], Y[:, b], s=.6, c=np.clip(X / 255 * 1.1, 0, 1), linewidths=0); ax.set_aspect("equal"); ax.set_xlim(-160, 160); ax.set_ylim(-140, 140); ax.set_title(f"{n}'s colors as points, {t}", fontsize=9); ax.tick_params(labelsize=8); ax.set_xlabel("brightness levels", fontsize=8)
L = open(sys.argv[1], "rb").read().decode().split("\r\n"); Q = np.array([[int(v) for v in s.split(",")] if s.count(",") == 2 and all(s.split(",")) else [-1] * 3 for s in L]); R = load([ONE + "/cullet.rgb"])[:len(Q)]
ok = (np.abs(Q - R).max(1) <= 4)[: len(Q) // 6 * 6].reshape(-1, 6).all(1); G = Q[: len(Q) // 6 * 6].reshape(-1, 6, 3); i = np.flatnonzero(ok)[:40]; i = i[:6]
P0 = load([SERIES + "/moth-0.rgb"])[:36].reshape(-1, 6, 3)
for r, (n, Z) in enumerate((("MOTH 0's first six groups", P0), ("CULLET's first six well-read groups", G[i]))):
    ax = fig.add_subplot(g[r, 2])
    for q, z in enumerate(Z):
        z = z[[0, 1, 2, 4, 5]].astype(float); z = z - z.mean(0); o = np.array([q % 2 * 9, -(q // 2) * 9]); ax.plot(z[:, 0] + o[0], z[:, 2] + o[1], "-", c="#777", lw=1); ax.scatter(z[:, 0] + o[0], z[:, 2] + o[1], c="#333", s=14, zorder=3); ax.scatter(z[0, 0] + o[0], z[0, 2] + o[1], s=60, facecolors="none", edgecolors="#c22", zorder=4)
    ax.set_aspect("equal"); ax.set_xlim(-6, 15); ax.set_ylim(-24, 6); ax.set_title(n + ", up close", fontsize=9); ax.set_xlabel("red (levels); up is blue; red ring = first", fontsize=8); ax.tick_params(labelsize=8)
fig.savefig(OUT.replace("/ramps", "/cullet-moth") + "/moth-and-cullet-colours.png", bbox_inches="tight")
