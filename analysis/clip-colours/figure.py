"""python -B figure.py WORK      writes clip-colours.png: the background colours of one clip frame by frame, and the range over the clip for every held clip"""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as p
from judge import load
W = sys.argv[1]; S, N, F, L, b, A = load(",".join([W + f"/all0{i}.npz" for i in range(6)] + [W + "/depth.npz"])); BG, FG, DIM = "#0c0c0c", "#d8d8d8", "#999999"
r = np.array([np.ptp(A[i:i + n, :3], axis=0).max() for i, n in zip(b, L)])
def rgb(a): y, u, v = 1.16438 * (a[:, 0] - 16), a[:, 1] - 128, a[:, 2] - 128; return np.stack([y + 1.59603 * v, y - .39176 * u - .81297 * v, y + 2.01723 * u], -1).clip(0, 255) / 255
p.rcParams.update({"font.size": 12, "text.color": FG, "axes.labelcolor": FG, "xtick.color": DIM, "ytick.color": FG}); fig, (x, y) = p.subplots(1, 2, figsize=(16, 7.4), facecolor=BG, gridspec_kw=dict(width_ratios=[1, 1.15], wspace=.32))
G = [("Original series", [f"S{i:02d}" for i in range(1, 26)]), ("BRILL", ["BRILL", "BRILL500"]), ("EL", ["EL"]), ("RIA", ["RIA"]), ("LEE", ["LEE"]), ("CAB", ["CAB"]), ("MUL", ["MUL"]), ("April 10", ["APRIL10"]), ("NIL", ["NIL"]), ("DEPTH", ["DEPTH-long"]), ("POINT", ["POINT"]), ("FMI", ["FMI"])]
g = np.random.default_rng(0)
for j, (name, s) in enumerate(G):
    k = np.flatnonzero(np.isin(S, s)); lit = [i for i in k if A[b[i]:b[i] + L[i], 0].mean() > 60] or list(k); i = lit[len(lit) // 2]          # the clip in the middle of the list, among those that are not dark
    if name == "DEPTH": i = max(k, key=lambda i: len(np.unique(np.rint(A[b[i]:b[i] + L[i], :3][5::15][:4]), axis=0)) * 1000 + np.median(A[b[i]:b[i] + L[i], 0]))   # chosen: four different colours
    c = rgb(A[b[i]:b[i] + min(L[i], 132), :3]); x.imshow(c[None], extent=(0, len(c) / 30, j + .36, j - .36), aspect="auto", interpolation="nearest"); print(name, "clip shown", F[i], "clips", len(k))
    q = np.maximum(r[k], .003); q = q if len(q) < 4000 else np.concatenate([g.choice(q, 3900, False), np.sort(q)[-100:]])
    y.scatter(q, j + g.uniform(-.3, .3, len(q)), s=3, lw=0, alpha=.5, color="#e8963c" if name in ("DEPTH", "POINT", "FMI") else "#5a9be0"); y.text(1.02, j, f"{len(k):,}", transform=y.get_yaxis_transform(), va="center", color=DIM)
for a in (x, y):
    a.set_facecolor(BG); a.set_ylim(len(G) - .5, -.5); a.set_yticks(range(len(G)), [t[0] for t in G]); a.tick_params(length=0); [v.set_visible(False) for v in a.spines.values()]
x.set_xlim(0, 4.4); x.set_xlabel("seconds"); x.set_title("One clip of each series, frame by frame", loc="left", color=FG, pad=12); y.set_xscale("log"); y.set_xlim(.0025, 300); y.set_xticks([.01, .1, 1, 10, 100], ["0.01", "0.1", "1", "10", "100"]); y.minorticks_off(); y.axvline(1, color=DIM, lw=1); y.set_xlabel("range of the background color within a clip, in levels of 255"); y.set_title("Every clip held", loc="left", color=FG, pad=12); y.text(1.02, 1.03, "clips", transform=y.transAxes, color=DIM)
fig.savefig("analysis/clip-colours/clip-colours.png", dpi=90, facecolor=BG, bbox_inches="tight")
