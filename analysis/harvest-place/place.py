"""python place.py : place.png, the panel beside the water map and a satellite picture of the refined place. Uses best.txt."""
import refine as r, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from s2 import *; s = r.s
plt.rcParams.update({"font.size": 15, "font.family": "DejaVu Sans"}); p = np.loadtxt(HERE + "/best.txt"); lat, lon = unmerc(r.X + p[4] * r.k, r.Y - p[5] * r.k)
H, W = 301, 700; yy, xx = [v.ravel() for v in np.mgrid[0:H, 0:W]]; e, n = r.ground(p, xx.astype(float), yy - 4.)     # rows 327 to 627, all columns; the fit counts from row 331
w = N.map_coordinates(r.w.astype(np.float32), [r.mid + n / r.res, r.mid + e / r.res], order=1).reshape(H, W)
im, _ = view(lat, lon, 9000, 13); mp = 2 * np.pi * R / 256 / 2 ** 13; mid = (len(im) - 1) / 2; P = [mid + (n - p[5]) * r.k / mp, mid + (e - p[4]) * r.k / mp]
sat = np.stack([N.map_coordinates(im[..., c].astype(float), P, order=1).reshape(H, W) for c in range(3)], 2); Image.fromarray(sat.astype(np.uint8)).save(HERE + "/satellite-cut.png")
sat = np.clip((sat / np.quantile(sat, .99)) ** .7 * 255, 0, 255).astype(np.uint8); pan = picture()[326:627]
fig, ax = plt.subplots(4, 1, figsize=(12, 23), facecolor="#fcfcfb")
ax[0].imshow(pan); ax[0].set_title("HARVEST, rows 327 to 627"); ax[1].imshow(sat); ax[1].set_title("Satellite picture of the place found, north up (%.3f N, %.3f W)" % (lat, -lon)); ax[2].imshow(w, cmap="Blues", vmin=0, vmax=1.3); ax[2].set_title("Water at the same place (blue), 1984 to 2021")
ax[3].imshow(np.clip(N.gaussian_filter(pan.astype(float), (1.2, 1.2, 0)) * 1.1, 0, 255).astype(np.uint8)); ax[3].contour(N.gaussian_filter(w, 1), [.5], colors="#ff3b1f", linewidths=1.3); ax[3].set_title("HARVEST with the shorelines of that water in red")
for b in ax: b.set_xticks([]); b.set_yticks([])
ax[1].plot([20, 20 + 2000 / p[0]], [285, 285], color="w", lw=5); ax[1].text(20, 275, "2 km", color="w", weight="bold")
fig.text(.01, .004, "Satellite: Sentinel-2 cloudless 2020 by EOX (contains modified Copernicus Sentinel data). Water: JRC Global Surface Water.", fontsize=11); fig.tight_layout(rect=(0, .01, 1, 1)); fig.savefig(HERE + "/place.png", dpi=75)
