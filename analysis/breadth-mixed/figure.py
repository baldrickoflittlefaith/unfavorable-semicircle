"""Figure.   nice PYTHON -B analysis/breadth-mixed/figure.py WORK   (after rule.py) -> analysis/breadth-mixed/breadth-hues.png"""
import sys; sys.path.insert(0, "analysis/breadth-mixed"); from holds import *; from list import entry
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import ListedColormap
W = sys.argv[1]; fr, O, Q, b, s, co, e_, f_ = table(W); z = np.load(W + "/rule.npz"); H = z["H"]; BG, INK, DIM = "#0c0c0c", "#e6e6e6", "#8f8f8f"; plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK, "font.size": 10})
A = np.array([[2, -1, -1], [0, 3 ** .5, -3 ** .5]]) / 6 ** .5; en = entry(414, fr); G = np.full(en[-1] + 1, -1); G[en] = H
D = 1376; N = 180; a, c2 = G[:-D], G[D:]; ok = (a >= 0) & (c2 >= 0); eq = ok & (a == c2); cs = lambda v: np.r_[0, np.cumsum(v)]; ne, no = cs(eq)[N:] - cs(eq)[:-N], cs(ok)[N:] - cs(ok)[:-N]; mix = np.array([len(set(a[i:i + N].tolist()) - {-1}) + (np.diff(a[i:i + N]) != 0).sum() / N for i in range(0, len(ne), 10)]); sc = np.where(no[::10] > 85, ne[::10] / np.maximum(no[::10], 1), 0) + .03 * mix * (no[::10] > 85); p = int(sc.argmax()) * 10
print("strips: list places", p, "and", p + D, "of", N, "corners; equal", int(ne[p]), "of", int(no[p]))
fig = plt.figure(figsize=(12, 8.2), facecolor=BG); 
for k, (X, t) in enumerate(((Q, "Calculated corners"), (O, "The same frames, as sent"))):
    ax = fig.add_axes([.03 + .49 * k, .3, .45, .62], facecolor=BG); x = X[::3] @ A.T; ax.scatter(x[:, 0], x[:, 1], s=1.6, c=np.clip(X[::3] / 255 * 1.25, 0, 1), lw=0); ax.set_xlim(-140, 140); ax.set_ylim(-125, 125); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=13, color=INK)
cm = ListedColormap(["#2a2a2a", "#e5484d", "#e8c547", "#46b85c", "#39c0c8", "#4b7bec", "#d264c8", "#dddddd"])
for k, q in enumerate((p, p + D)):
    ax = fig.add_axes([.13, .165 - .075 * k, .84, .055], facecolor=BG); ax.imshow(G[q:q + N][None] + 1, aspect="auto", cmap=cm, vmin=0, vmax=7, interpolation="nearest"); ax.axis("off"); fig.text(.12, .1925 - .075 * k, f"corner {q:,}" if k == 0 else f"{D:,} later", ha="right", va="center", fontsize=10)
fig.text(.13, .245, f"Which hue replaced the corner's own, for {N} corners of the list", fontsize=12)
for i, (n, cc) in enumerate(zip(("red", "yellow", "green", "cyan", "blue", "magenta", "not changed", "not read, or left out"), list(cm.colors[1:]) + [cm.colors[0]])): fig.text(.13 + .105 * i, .045, "■", color=cc, fontsize=12, va="center"); fig.text(.147 + .105 * i, .045, n, fontsize=9, va="center")
fig.savefig("analysis/breadth-mixed/breadth-hues.png", dpi=130, facecolor=BG)
