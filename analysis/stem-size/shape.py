"""Step 10 of CHECKS.txt and the figure.  ... shape.py FOLDER_WITH_points.npy   (made by solid.py)"""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
G = np.load(sys.argv[1] + "/points.npy"); S = dict(A=(11230, 13260), B=(13440, 15540), C=(15600, 16880), D=(17060, 19110), E=(19200, 21380), F=(23600, 25680)); col = dict(A="#2a78d6", B="#eb6834", C="#1baf7a", D="#4a3aa7", E="#e34948", F="#b8860b"); F, N = {}, {}
rest = np.ones(len(G), bool)
for k, (a, b) in S.items():
    q = G[a:b]; c = np.median(q, 0)
    for _ in range(5):                                    # plane through the middle, stray points left out
        u, s, vt = np.linalg.svd(q[np.abs((q - c) @ (vt[2] if _ else np.eye(3)[0] * 0)) < 1.5] - c, full_matrices=False); keep = np.abs((q - c) @ vt[2]) < 1.5; c = q[keep].mean(0)
    p = (q - c) @ vt[:2].T; x, y = p[keep].T; z = np.linalg.lstsq(np.c_[x, y, np.ones(len(x))], x ** 2 + y ** 2, rcond=None)[0]; mid = z[:2] / 2; r = np.hypot(*(p[keep] - mid).T); F[k] = p - mid; N[k] = vt[2]; rest[a:b] = False
    print(f"sheet {k}: values {a}-{b}, middle at {(c + mid @ vt[:2]).round(1)}, thickness {np.std(((q - c) @ vt[2])[keep]):.2f} levels (standard deviation), distance from middle: least {np.percentile(r, 1):.1f}, half {np.median(r):.1f}, most {np.percentile(r, 99):.1f}; {keep.mean():.0%} of values lie on it")
print("angles between sheets, degrees:", ", ".join(f"{i}-{j} {np.degrees(np.arccos(min(1, abs(N[i] @ N[j])))):.0f}" for i in S for j in S if i < j))
g = G - G.mean(0); vt = np.linalg.svd(g, full_matrices=False)[2]; g = g @ vt.T; f = plt.figure(figsize=(15, 9.6), facecolor="white"); f.subplots_adjust(left=.02, right=.98, top=.93, bottom=.02, wspace=.05, hspace=.14); gs = f.add_gridspec(5, 6)
for i, (x, y, t) in enumerate(((0, 1, "The whole shape, from one side"), (0, 2, "From a second side"), (1, 2, "From a third side"))):
    ax = f.add_subplot(gs[:3, 2 * i:2 * i + 2]); ax.scatter(g[rest, x], g[rest, y], s=1, lw=0, c="#777777")
    for k, (a, b) in S.items(): ax.scatter(g[a:b, x], g[a:b, y], s=3, lw=0, c=col[k])
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=15)
for i, k in enumerate(S):
    ax = f.add_subplot(gs[3:, i]); ax.scatter(*F[k].T, s=3, lw=0, c=col[k]); ax.set_xlim(-17, 17); ax.set_ylim(-17, 17); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(f"Sheet {k}, face on", fontsize=13, color=col[k])
f.savefig("analysis/stem-size/stem-shape.png", dpi=90)
