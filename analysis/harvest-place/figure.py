"""python figure.py : result.png (scores) and best-fit.png (the best fit at the reservoir beside the panel). Needs fits-*.tsv, check.txt and the water files."""
import re, sys, glob; sys.argv = ["x", "18", "250", "0", "1", "/dev/null"]
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, search as s
from lib import *
plt.rcParams.update({"font.size": 15, "font.family": "DejaVu Sans"}); K = {l.split("\t")[0]: l.split("\t") for l in open(HERE + "/cells.tsv").read().split("\n")[1:] if l}
def rows(L): return [l.rstrip().split("\t") for f in sorted(glob.glob(HERE + "/fits-%s-*.tsv" % L)) for l in open(f)]
runs = [(L, t) for L, t in (("18", "18 to 250 m of ground\nper pixel"), ("9", "9 to 18 m of ground\nper pixel")) if rows(L)]; g = np.random.default_rng(0)
fig, ax = plt.subplots(figsize=(13, 3.4 + 2.4 * len(runs)), facecolor="#fcfcfb"); ax.set_facecolor("#fcfcfb"); col = dict(control="#8a8983", wider="#2a78d6", claim="#eb6834"); name = dict(control="other areas at similar latitudes (110, and 41 in the finer run)", wider="21 areas around the reservoir", claim="the 2 areas of La Grande 4")
for i, (L, t) in enumerate(runs):
    S = {}
    for r in rows(L): S[r[0]] = max(S.get(r[0], -1), float(r[5]))
    for j, k in enumerate(("control", "wider", "claim")):
        v = [S[c] for c in S if K[c][1] == k]; ax.scatter(v, i * 4 + j + g.uniform(-.22, .22, len(v)), s=120 if k == "claim" else 55, color=col[k], ec="#fcfcfb", label=name[k] if i == 0 else None, zorder=3)
    c = np.array([S[x] for x in S if K[x][1] == "control"]); m = c.mean() + 6 * c.std(ddof=1); ax.plot([m, m], [i * 4 - .5, i * 4 + 2.5], color="#0b0b0b", ls="--", lw=1.5, label="mark for a confirmed place" if i == 0 else None)
v = [float(l.split("S ")[1]) for l in open(HERE + "/check.txt")]; y = len(runs) * 4; ax.scatter(v, [y] * len(v), s=90, marker="D", color="#1baf7a", zorder=3, label="6 real satellite pictures in place of the panel")
ax.set_yticks([i * 4 + 1 for i in range(len(runs))] + [y], [t for _, t in runs] + ["Check of the program"]); ax.invert_yaxis(); ax.set_xlim(0, .75); ax.set_xlabel("Likeness on the half of the picture that was not used for fitting (1 = identical)"); ax.grid(axis="x", color="#dddcd6"); ax.set_axisbelow(True)
for q in ax.spines: ax.spines[q].set_visible(False)
ax.legend(loc="upper center", bbox_to_anchor=(.4, -.13), ncol=2, frameon=False, fontsize=12); fig.tight_layout(); fig.savefig(HERE + "/result.png", dpi=100)
# the best fit at the reservoir
def best(L): return max((r for r in rows(L) if K[r[0]][1] == "claim"), key=lambda r: float(r[5]))
r = max((best(L) for L, _ in runs), key=lambda r: float(r[5])); tag, q, h = r[:3]; sc, a, m, dx, dy = float(r[6]), float(r[7]), int(r[8]), float(r[9]) + float(r[11]) * float(r[6]), float(r[10]) + float(r[12]) * float(r[6])
la, lo = float(K[tag][2]), float(K[tag][3]); k = 1 / np.cos(np.radians(la)); res = min(30, sc); w = water(*merc(la, lo), (50e3 + 360 * sc) * k, res * k, "fig"); os.remove(WORK + "/cells/fig.bin"); mid = (len(w) - 1) / 2
y, x = [v.ravel() for v in np.mgrid[0:s.H, 0:s.W]]; ex, ey = s.place(x - s.cx0, y - s.cy0, a, m); W = N.map_coordinates(w.astype(np.float32), [mid + (dy + ey * sc) / res, mid + (dx + ex * sc) / res], order=1).reshape(s.H, s.W)
P = picture()[330:626, 0:631]; fig, ax = plt.subplots(3, 1, figsize=(11, 17), facecolor="#fcfcfb"); lat, lon = unmerc(merc(la, lo)[0] + dx * k, merc(la, lo)[1] - dy * k)
ax[0].imshow(P); ax[0].set_title("HARVEST, rows 331 to 626, columns 1 to 631"); ax[1].imshow(W, cmap="Blues", vmin=0, vmax=1.3)
ax[1].set_title("Water (blue) at the best place found at La Grande 4:\ncenter %.3f N, %.3f W, %.1f m per pixel, turned %.0f degrees%s" % (lat, -lon, sc, a, ", mirrored" if m else ""))
ax[2].imshow(N.gaussian_filter(P.astype(float), (3, 3, 0)).astype(np.uint8)); ax[2].contour(N.gaussian_filter(W, 2), [.5], colors="#38e1ff", linewidths=1.6); ax[2].axvline(315, color="#eb6834", lw=2)
ax[2].set_title("The panel, smoothed, with those shorelines in light blue.\nFitted on the %s half (orange line: middle). Likeness of the other half %.3f" % (h, float(r[5])))
for b in ax: b.set_xticks([]); b.set_yticks([])
fig.tight_layout(); fig.savefig(HERE + "/best-fit.png", dpi=90)
