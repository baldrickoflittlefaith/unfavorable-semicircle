"""Figure: four parts of CULLET and the shapes made in Blender 2.79b, coloured by place in the list. VENV/python -B figure.py WORK/cages.json WORK/models.json CAGE.pkl"""
import sys, json, pickle, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection; from match import target
D = json.load(open(sys.argv[2])); X = np.asarray(pickle.load(open(sys.argv[3], "rb"))["X"], float); BG = "#0c0c0c"; cm = plt.get_cmap("viridis")
C = json.load(open(sys.argv[1])); H = [c for q, c, w in C if q in (1, 2, 3)]
# hollow body: cap and three sets of sides, in the order in which Blender writes them; ours has the same sets at other places of the list
HC = [3, 2, 1, 0, 8, 9, 10, 11, 7, 6, 5, 4, 32, 33, 34, 35, 31, 30, 29, 28, 40, 41, 42, 43, 36, 37, 38, 39]; HB = list(range(8, 16)) + [7, 6, 5, 4, 20, 21, 22, 23, 19, 18, 17, 16, 28, 29, 30, 31, 24, 25, 26, 27]
P = [("Drum", "130 of 130 faces", target(28), D["drum"]["F"], D["drum"]["V"], (-25, -60)), ("Rod (one subdivision undone)", "10 of 10 faces", target(30, 1, 1), D["rod"]["F"], D["rod"]["V"], (28, -55)),
     ("Open box (two undone)", "8 of 8 faces", target(33, 2), D["open"]["F"], D["open"]["V"], (35, -60)), ("End of the hollow body", "28 of its 78 faces", [H[i] for i in HC], [D["hollow"]["F"][i] for i in HB], D["hollow"]["V"], (25, 50))]
fig = plt.figure(figsize=(15, 8.2), facecolor=BG)
def draw(ax, F, V, view, num, zoom=1):
    V = np.asarray(V, float); n = len(F); ax.set_facecolor(BG); ax.set_axis_off(); u = np.unique(np.concatenate([np.asarray(f) for f in F])); A = V[u]; m = (A.max(0) + A.min(0)) / 2; s = (A.max(0) - A.min(0)).max() / 2 * zoom
    ax.add_collection3d(Poly3DCollection([V[f] for f in F], facecolors=[cm(i / max(1, n - 1)) for i in range(n)], edgecolors=BG, linewidths=.7, alpha=.93 if n > 20 else .72))
    if num:
        for i, f in enumerate(F): c = V[f].mean(0); ax.text(*c, str(i + 1), color="white", fontsize=12, ha="center", va="center", fontweight="bold", zorder=99)
    ax.set_xlim(m[0] - s, m[0] + s); ax.set_ylim(m[1] - s, m[1] + s); ax.set_zlim(m[2] - s, m[2] + s); ax.view_init(*view)
def fit(F, G, V):
    """CULLET's corners turned, for the picture only, to stand as ours do (best linear turn without stretching)"""
    m = {}; [m.__setitem__(a, b) for f, g in zip(F, G) for a, b in zip(f, g)]; a = list(m); A = X[a]; B = np.asarray(V, float)[[m[x] for x in a]]; ca, cb = A.mean(0), B.mean(0); U, S, Vt = np.linalg.svd((A - ca).T @ (B - cb)); R = U @ Vt; Y = np.zeros_like(X); Y[a] = (A - ca) @ R; return Y
for k, (nm, sub, T, B, V, view) in enumerate(P):
    from match import name, flip
    if nm != P[3][0] and name(T) != name(B): T = flip(T); assert name(T) == name(B)
    ax = fig.add_axes([.02 + .245 * k, .47, .235, .40], projection="3d"); draw(ax, B, V, view, len(B) < 12); ax2 = fig.add_axes([.02 + .245 * k, .05, .235, .40], projection="3d")
    if nm == P[3][0]:      # corners pair by the list only up to a turn of each round: joined through the rounds' own turn
        from hollow_match import turn, body, flip as fl
        FB = D["hollow"]["F"]; TS = [HC[:8], HC[8:16], HC[16:24]]; BS = [HB[:8], HB[8:16], HB[16:24]]; best = None
        b = body(FB, HB[24:], BS, (0, 1, 2, 3))
        for Q in (H, fl(H)):
            t = body(Q, HC[24:], TS); r = [turn(x, y) for x, y in zip(b, t)]
            if None not in r: best = (Q, r)
        Q, r = best; ordr = [TS[j][(i + r[j]) % 8] for j in range(3) for i in range(8)] + HC[24:]; T2 = [Q[i] for i in ordr]; Y = fit(T2, B, V); T = [Q[i] for i in HC]
    else: Y = fit(T, B, V)
    draw(ax2, T, Y, (62, -62) if k == 1 else view, len(T) < 12, .72 if k == 1 else 1); fig.text(.137 + .245 * k, .93, nm, color="white", fontsize=14, ha="center"); fig.text(.137 + .245 * k, .895, sub, color="#b8b8b8", fontsize=11, ha="center")
fig.text(.012, .67, "Blender 2.79b", color="white", fontsize=13, rotation=90, va="center"); fig.text(.012, .25, "CULLET", color="white", fontsize=13, rotation=90, va="center")
cb = fig.colorbar(plt.cm.ScalarMappable(cmap=cm), cax=fig.add_axes([.35, .035, .3, .014]), orientation="horizontal"); cb.set_ticks([0, 1]); cb.set_ticklabels(["first in the list", "last"]); cb.ax.tick_params(colors="white", labelsize=11, length=0); cb.outline.set_visible(False)
fig.savefig("cullet-parts.png", dpi=110, facecolor=BG)
