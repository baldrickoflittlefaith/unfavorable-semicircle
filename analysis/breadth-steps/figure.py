"""breadth-steps.png.   PYTHON -B analysis/breadth-steps/figure.py BP BS"""
import sys; sys.path[:0] = ["analysis/breadth-steps"]; from chain import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
s = np.load(BS + "/sides.npz"); a = np.load(BS + "/start.npz")["ok"]; z = np.load(BS + "/old_cube.npz"); v, E = z["2.74v"], z["2.74e"]; BG = "#0c0c0c"; plt.rcParams.update({"text.color": "#dddddd", "axes.edgecolor": "#444444", "xtick.color": "#999999", "ytick.color": "#999999", "axes.labelcolor": "#bbbbbb", "font.size": 11})
fig, ax = plt.subplots(1, 3, figsize=(18, 6.6), facecolor=BG); [x.set_facecolor(BG) for x in ax]
M = rot(0, -1.05) @ rot(2, .45); p = v @ M.T; front = p[:, 2] > -.05; deg = np.zeros(len(v), int)
for i, j in E:
    k = a[i] and a[j]; deg[i] += k; deg[j] += k
    if front[i] and front[j]: ax[0].plot(p[[i, j], 0], p[[i, j], 1], color="#8fc7e8" if k else "#3a3a3a", lw=2 if k else .8)
iso = a & (deg == 0); f = front; ax[0].plot(*p[f & ~a][:, :2].T, ".", color="#555555", ms=3); ax[0].plot(*p[f & a & ~iso][:, :2].T, "o", color="#8fc7e8", ms=5); ax[0].plot(*p[f & iso][:, :2].T, "o", color="#f0a23c", ms=8); ax[0].set_aspect("equal"); ax[0].axis("off"); ax[0].set_title("1  The cube after the first random deletion")
sys.modules["chain"].PIVOT = bool(s["piv"]); C, cp, w = chain(float(s["c"]), shr=float(s["f"]), box=s["box"]); m = common(F, C, len(C) - len(F), 300); L = ALL[w]; st = np.load(BS + "/state.npz"); q1 = F.reshape(-1, 3); miss = st["miss"]; P = st["pos3"] * 10.3
for x, lim, t in ((ax[1], 21, "2  Seen along blue, inner part"), (ax[2], 92, "3  The same, all")):
    x.plot(q1[:, 0], q1[:, 1], ".", color="#8fc7e8", ms=1.6 if lim < 50 else 1.4, alpha=.7); x.plot(P[miss, 0], P[miss, 1], ".", color="#f0a23c", ms=3)
    for b in s["box"][:3]: x.add_patch(plt.Rectangle((b[0], b[2]), b[1] - b[0], b[3] - b[2], fill=False, ec="#ffffff", lw=1.2))
    x.set_xlim(-lim, lim); x.set_ylim(-lim, lim); x.set_aspect("equal"); x.set_title(t); x.set_xlabel("red, levels from the middle"); x.set_ylabel("green")
plt.tight_layout(); plt.savefig("analysis/breadth-steps/breadth-steps.png", dpi=110, facecolor=BG)
