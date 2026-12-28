"""model.json (not registered) and the figure.   nice PYTHON -B analysis/breadth-model/draw.py WORK"""
import sys, numpy as np; W = sys.argv[1]; sys.path[:0] = ["tools", "analysis/breadth-model"]; from cube import *; from model import lines, points, save
O = "analysis/breadth-model/"; F, r = load(); v, e = shape("cube3"); V = v @ POS[20].T; R = np.load(W + "/slots.npy"); base = [117, 136, 178, 173, 20, 23, 59, 61, 54, 51, 86, 257, 252, 346, 362, 332, 382]; far = np.zeros(386, bool); far[base] = 1; RAD = np.array([49.4, 86.95])
def place(c, k, j, s): return RY[j % 16] @ RX[k % 16] @ V[base[c]] * RAD[s]
net = {a: np.array([[place(c, k, j, p), place(c, k + a, j + 1 - a, q)] for _, x, c, k, j, p, q, _, _ in R if x == a]) for a in (1, 0)}; mid = lambda X: np.clip(X.reshape(-1, 3) + 127.5, 0, 255)
near = ((r > 7) & (r < 30)).all(1); tail = (r <= 7).any(1); keep = near & (np.arange(len(F)) % 2 == 0)
save(O + "model.json", "BREADTH before its last turn", [lines("The cube, subdivided three times", mid(V[e] * 18.2), "#e76624"), points("Its 17 far corners", mid(V[far] * 86.95), "#ffffff", size=5.), lines("Far edges, turned about X", mid(net[1]), "#338ced"), lines("Far edges, turned about Y", mid(net[0]), "#e0b13c"), lines("Inner edges as measured, every second", mid(F[keep]), "#8d8d92", hidden=True), lines("Smallest ball, as measured", mid(F[tail]), "#2fbf8a", hidden=True)], box=False)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.collections import LineCollection
BG = "#0c0c0c"; plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": "#e6e6e6", "axes.labelcolor": "#b8b8b8", "xtick.color": "#8d8d92", "ytick.color": "#8d8d92", "axes.edgecolor": "#444", "font.size": 13})
fig, ax = plt.subplots(1, 3, figsize=(19, 6.6), gridspec_kw={"width_ratios": [1, 1, 1.25]}); view = rot(0, -.45) @ rot(1, .6)
q = V @ view.T; ax[0].add_collection(LineCollection([q[a][:, [0, 1]] for a in e[np.argsort(q[e].mean(1)[:, 2])]], colors=["#e76624" if z > 0 else "#5a2c14" for z in np.sort(q[e].mean(1)[:, 2])], linewidths=1.1)); w = far; ax[0].scatter(q[w, 0], q[w, 1], c=["#ffffff" if z > 0 else "#777" for z in q[w, 2]], s=42, zorder=3); ax[0].set_title("Blender's cube, subdivided three times\nwhite: the 17 corners that were far out", fontsize=13)
for a, col in ((0, "#e0b13c"), (1, "#338ced")): m = F[R[R[:, 1] == a, 0]] / 86.95; ax[1].add_collection(LineCollection([s[:, [0, 1]] for s in m @ view.T], colors=col, linewidths=.7, alpha=.85))
ax[1].set_title("The 1,361 outer edges, measured\nblue: turned about X, yellow: about Y", fontsize=13)
for a in ax[:2]: a.set_xlim(-1.08, 1.08); a.set_ylim(-1.08, 1.08); a.set_aspect("equal"); a.axis("off")
H = np.zeros((60, 386))
for k in range(1, 16):
    X0, X1 = V @ RX[k].T, V @ RX[k + 1].T
    for i in range(END[k], OUT0[k]):
        if not ((r[i] > 7) & (r[i] < 30)).all(): continue
        ra, rb = np.linalg.norm(F[i], axis=1); a, b = np.einsum("jba,b->ja", RY, F[i, 0]) / ra, np.einsum("jba,b->ja", RY, F[i, 1]) / rb; f = lambda P, Q: np.exp(-(ra * ra * (2 - 2 * a @ P.T) + rb * rb * (2 - 2 * b @ Q.T)) / (2 * .45 ** 2)).sum(0); w = f(X0, X1) + f(X1, X0); H[int((i - END[k]) / (OUT0[k] - END[k]) * 60)] += w / (w.sum() + 1e-3)
ax[2].imshow(H.T, aspect="auto", origin="lower", cmap="inferno", extent=(0, 100, 0, 386), vmax=np.percentile(H, 99.5)); ax[2].set_xlabel("place in the list, % of one turning step"); ax[2].set_ylabel("corner number in Blender's list"); ax[2].set_title("Which corner each inner edge comes from\n15 steps added up, no order assumed", fontsize=13)
plt.tight_layout(); plt.savefig(O + "breadth-cube.png", dpi=80)
