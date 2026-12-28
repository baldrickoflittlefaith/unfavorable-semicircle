"""bands.png: the dark bands read as positions, and real ground read at the same positions."""
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, dem, lib
from matplotlib.colors import LinearSegmentedColormap as L
q, row = lib.candidates()["A_dark_bands"]; B = q[:, 2].astype(float); w = dem.window(dem.LAT, dem.LON, 90, 128, "lg4-90")
h = w[127 - q[:, 1], q[:, 0]]; h = np.round((h - h.mean()) / h.std() * B.std() + B.mean() + np.random.default_rng(4).normal(0, 1.5, len(h)))
cm = L.from_list("b", ["#cde2fb", "#6da7ec", "#2a78d6", "#184f95", "#0d366b"])
f, ax = plt.subplots(1, 2, figsize=(11, 5.9), facecolor="#fcfcfb", sharey=True)
for a, z, t in ((ax[0], B, "HARVEST, rows 630 to 699"), (ax[1], h, "For comparison, made by this project:\nreal ground at La Grande 4, same positions")):
    c = np.zeros((128, 128)); n = c.copy(); np.add.at(c, (q[:, 1], q[:, 0]), z); np.add.at(n, (q[:, 1], q[:, 0]), 1)
    m = a.imshow(np.where(n > 0, c / np.maximum(n, 1), np.nan), origin="lower", cmap=cm, vmin=6, vmax=13, interpolation="nearest"); a.set_facecolor("#fcfcfb")
    a.set_title(t, loc="left", fontsize=11, color="#0b0b0b"); a.set_xlabel("red (0 to 255)", color="#52514e"); a.tick_params(colors="#898781")
    for s in a.spines.values(): s.set_color("#c3c2b7")
ax[0].set_ylabel("green (0 to 255)", color="#52514e"); b = f.colorbar(m, ax=ax, shrink=.8, pad=.02); b.set_label("mean blue, taken as height", color="#52514e"); b.outline.set_visible(False)
f.savefig("bands.png", dpi=110, bbox_inches="tight", facecolor="#fcfcfb")
