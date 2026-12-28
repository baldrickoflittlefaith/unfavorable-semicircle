"""The flat pictures of the LOCUS page: frames.png, copies-in-time.png, tilt.png, slices.png.
nice python3 -B analysis/locus-page/figures.py FOLDER_WITH_w.npz OUTPUT_FOLDER    (made by check.py). The page now uses draw.py."""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *; from scipy import ndimage as N
O = sys.argv[2] + "/"; Z = np.load(sys.argv[1] + "/w.npz"); S, Q, c, M, C = Z["S"], Z["Q"], Z["c"], Z["M"], Z["C"]; S = S[~np.isnan(S[:, 0])]
# 1. six frames in a row at four times, as colours with their numbers
a = np.fromfile("viewer/composites/series/locus-0.rgb", np.uint8).reshape(-1, 3); fig = plt.figure(figsize=(12, 7)); ax = bare(fig.add_axes([.01, .01, .98, .98])); F = [6 * round(h * 18000) + 1 for h in (.5, 2.5, 4.5, 6.5)]
for r, f in enumerate(F):
    ax.text(0, -r + .72, f"{int(f / 108000)}:{int(f / 1800) % 60:02d}:00, frames {f:,} to {f + 5:,}", va="center", fontsize=22)
    for i in range(6): v = a[f + i]; ax.add_patch(plt.Rectangle((i, -r), .96, .54, color=v / 255)); ax.text(i + .48, -r + .27, "  ".join(map(str, v)), ha="center", va="center", fontsize=19, color=INK if v.mean() < 140 else BG)
    print("frames", f, a[f:f + 6].tolist())
ax.set_xlim(0, 6); ax.set_ylim(-3.05, .92); fig.savefig(O + "frames.png", dpi=100)
# 2. 200 colours, every 30th, at the same places in copy 1 and copy 2, before and after undoing the mirror
s = slice(60000, 66000, 30); A, B = C[0][s], C[1][s]; back = (C[1][s] - M[1][3]) @ np.linalg.inv(M[1][:3]); t = np.arange(200); RGB = ["#ef5b5b", "#4fc07a", "#5b9cf5"]
fig, x = plt.subplots(3, 1, figsize=(12, 12.5), gridspec_kw=dict(hspace=.42, left=.08, right=.985, top=.95, bottom=.07))
for k, (w, n) in enumerate(((A, "Copy 1: LOCUS 0"), (B, "Copy 2: LOCUS 2, the same place"), (back, "Copy 2 with the mirror undone (dots), over copy 1 (lines)"))):
    for j in range(3): x[k].plot(t, (A if k == 2 else w)[:, j], color=RGB[j], lw=2.5, alpha=.8 if k == 2 else 1); k == 2 and x[k].plot(t, w[:, j], ".", color=INK, ms=6)
    x[k].set_title(n, loc="left", fontsize=25, color=INK); x[k].set_xlim(0, 199); x[k].set_ylim(0, 225); x[k].spines[["top", "right"]].set_visible(False); x[k].tick_params(labelsize=19); x[k].set_xticks([0, 50, 100, 150]); x[k].set_xticklabels(["60,000", "61,500", "63,000", "64,500"])
[x[0].text(4 + 27 * j, 205, n, color=RGB[j]) for j, n in enumerate(("red", "green", "blue"))]; x[2].set_xlabel("held color, counted from the start", fontsize=22, color=DIM); fig.savefig(O + "copies-in-time.png", dpi=90)
print("copies-in-time: left over after undoing the mirror, RMS", np.sqrt(np.nanmean((back - A) ** 2)).round(2))
# 3. X-rays: as posted, and along the mirrors
def xray(ax, u, v, title, size=600, sc=3.8):
    u, v = u - (u.min() + u.max()) / 2, v - (v.min() + v.max()) / 2; H = np.histogram2d(-v * sc, u * sc, size, [[-size / 2, size / 2]] * 2)[0]; H = N.gaussian_filter(H, 2.6); ax.imshow((H / np.percentile(H[H > 1e-3], 99.6)).clip(0, 1), cmap="gray"); ax.set_title(title, loc="left", fontsize=25, color=INK); bare(ax)
P = (S - c) @ Q.T; fig, x = plt.subplots(1, 2, figsize=(14, 7.6), gridspec_kw=dict(wspace=.03, left=.01, right=.99, top=.92, bottom=.01)); xray(x[0], S[:, 0], S[:, 1], "As posted: red across, green up"); xray(x[1], P[:, 1], P[:, 0], "Facing along the grid"); fig.savefig(O + "tilt.png", dpi=90)
# 4. slices of the grid
T = np.moveaxis(np.load("analysis/locus-grid/work/cells.npy"), 1, 0); T = [t for t in T if (t >= 10).any()]; print("slices", len(T), "cells with 10 points or more", sum(int((t >= 10).sum()) for t in T))
fig, x = plt.subplots(4, 5, figsize=(13, 11.6), gridspec_kw=dict(wspace=.06, hspace=.2, left=.01, right=.99, top=.955, bottom=.01))
for k, w in enumerate(x.flat):
    bare(w)
    if k < len(T): w.imshow((T[k] / 80).clip(0, 1).T[::-1], cmap="gray", vmin=0, vmax=1, interpolation="nearest"); w.set_title(str(k + 1), fontsize=25, color=INK, pad=4)
fig.savefig(O + "slices.png", dpi=90)
