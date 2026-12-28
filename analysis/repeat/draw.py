"""The pictures of the page "Repeating the work", drawn from what the programs in tools/repeat/ wrote.   python draw.py FOLDER_OF_RUN_ALL   (needs numpy, matplotlib)"""
import contextlib, io, sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
W = Path(sys.argv[1]); HERE = Path(__file__).resolve().parent; TOOLS = HERE.parent.parent / "tools/repeat"; BG = "#0c0c0c"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": "#ddd", "axes.edgecolor": "#555", "axes.labelcolor": "#ddd",
                     "xtick.color": "#bbb", "ytick.color": "#bbb", "font.size": 13, "axes.spines.top": False, "axes.spines.right": False})


def program(name):                       # the functions of a program, without running it
    g = {"__name__": name}; exec((TOOLS / name).read_text().rsplit("\nmain()", 1)[0], g); return g


def save(fig, name): fig.savefig(HERE / name, dpi=110, bbox_inches="tight", pad_inches=0.12); plt.close(fig)


# 1. Composites
fig = plt.figure(figsize=(8, 6.2)); grid = fig.add_gridspec(2, 2, height_ratios=(4.2, 1), hspace=0.15, wspace=0.05)
for place, name, title in ((grid[0, 0], "LOCK", "LOCK: rows of 197.4 frames"), (grid[0, 1], "PORT", "PORT: 332 x 332"), (grid[1, :], "BRILL 49999", "BRILL 49999: 50 rows of 789.5 frames")):
    a = fig.add_subplot(place); a.imshow(plt.imread(W / f"composite/\u2650{name}.png"), aspect="auto", interpolation="nearest"); a.axis("off"); a.set_title(title, fontsize=13)
save(fig, "composites.png")

# 2. The nine icons
fig, axes = plt.subplots(3, 3, figsize=(8, 8.4), gridspec_kw={"hspace": 0.12, "wspace": 0.03})
for a, n in zip(axes.flat, (256, 192, 128, 96, 64, 48, 32, 24, 16)): a.imshow(plt.imread(W / f"lock-icon/lock-icon-{n}.png"), interpolation="nearest"); a.axis("off"); a.set_title(f"{n} pixels", fontsize=12)
save(fig, "icons.png")

# 3. A clip on the reading
v = program("voice.py"); reading = v["sound"](str(next((W / "voice-season-25").glob("*100453-*")))); x = v["sound"](str(next((W / "voice-season-25").glob("*581423-*"))))
parts = v["loud"](x, 0.15); a, b = parts[0][0], parts[-1][1]; like = v["best_place"](x[a:b], reading); t = np.arange(len(like)) / v["RATE"]; k = int(like.argmax()); r = v["RATE"]
fig, (p, q) = plt.subplots(2, 1, figsize=(8, 5), gridspec_kw={"hspace": 0.55}); m = len(like) // 700; p.plot(t[::m][:700], [like[i * m:(i + 1) * m].max() for i in range(len(t[::m][:700]))], color="#6cf", lw=1)
p.set(ylim=(0, 1.05), xlabel="place in the reading, seconds", ylabel="likeness"); p.annotate("M", (k / r, 1), (k / r + 1.5, 0.93), color="#fc6"); p.set_title("The clip 581423 slid along the full reading", fontsize=13)
s = slice(int(0.1 * r), int(0.14 * r)); u = np.arange(s.start, s.stop) / r * 1000; one = x[a:b][s] / x[a:b].std(); two = reading[k:k + b - a][s] / reading[k:k + b - a].std()
q.plot(u, two, color="#fc6", lw=4, alpha=0.7, label="the reading at that place"); q.plot(u, one, color="#6cf", lw=1.5, label="the clip"); q.legend(frameon=False, fontsize=11, loc="upper right", ncol=2)
q.set(ylim=(-3.6, 5), yticks=[], xlabel="milliseconds from the start of the clip's loud part"); save(fig, "voice.png")

# 4. The noise and the file
line = (HERE / "runs/fire.txt").read_text().splitlines(); f, n = ([float(z) for z in l.split()[3:]] for l in line if l.startswith("   in the "))
fig, a = plt.subplots(figsize=(8, 3.4)); i = np.arange(16); a.bar(i - 0.2, f, 0.4, color="#fc6", label="in the file"); a.bar(i + 0.2, n, 0.4, color="#6cf", label="read from the noise")
a.legend(frameon=False, fontsize=11, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.2)); a.set(xticks=i, xticklabels=range(81, 97), xlabel="place in the file, bytes", ylabel="value, 0 to 255"); save(fig, "fire.png")

# 5. STEM's averaged round, and one disc in its order
c = np.array([l.split()[1:] for l in open(W / "shape/STEM-one-round.obj") if l.startswith("v ")], float).reshape(-1, 4, 3).mean(1)
sq = program("stem_discs.py"); model = sq["square"]()[sq["blender_order"]()]; d = c[23544:23544 + 1024]
fig, axes = plt.subplots(1, 3, figsize=(10, 3.9), gridspec_kw={"width_ratios": (1.25, 1, 1)}); view = np.linalg.svd(c - c.mean(0), full_matrices=False)[2]; y = (c - np.median(c, 0)) @ view.T
order = np.argsort(y[:, 2]); axes[0].scatter(y[order, 0], y[order, 1], s=0.6, c=order, cmap="viridis", lw=0); axes[0].set_title("STEM: one round", fontsize=12)
z = d - d.mean(0); w = np.linalg.svd(z, full_matrices=False)[2]; z2 = z @ w.T[:, :2]; u_, _, vt = np.linalg.svd(z2.T @ model); z2 = z2 @ (u_ @ vt)          # turned to lie as the model does
for ax, pts, title in ((axes[1], model, "The square, calculated"), (axes[2], z2, "Faces 23544 to 24567")): ax.plot(*pts.T, color="#555", lw=0.6); ax.scatter(*pts.T, s=7, c=np.arange(1024), cmap="plasma", lw=0); ax.set_title(title, fontsize=12)
for ax in axes: ax.set_aspect("equal"); ax.axis("off")
save(fig, "stem.png")
