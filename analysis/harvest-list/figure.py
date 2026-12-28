"""flat-or-not.png. PYTHON -B analysis/harvest-list/figure.py WORK"""
import sys; sys.path.insert(0, "analysis/harvest-list")
import numpy as np, core as C, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from squares import pixels
def dev(p):
    Q = C.squares(p)[0]; g = C.cube(Q[:45])[0]; B = C.boxes(Q, g); s = (0, 29, 58, 86); v = np.array([[C.place(C.FULL, b[k:k + 29], 36.)[0] - k for k in s] for b in B]); return v - v[:, :1]
z = np.load(C.W + "/planted0.npz"); X = [("A made flat sheet, sent through the same kind of video", dev(z["x0"].astype(np.float32))), ("HARVEST, rows 630 to 699", dev(pixels()[629:699].astype(np.float32)))]
plt.rcParams.update({"font.size": 12, "text.color": "#e8e8e8", "axes.labelcolor": "#cfcfcf", "xtick.color": "#b5b5b5", "ytick.color": "#b5b5b5", "font.family": "DejaVu Sans"}); f, ax = plt.subplots(1, 2, figsize=(11, 5), sharey=True, facecolor="#0c0c0c")
for a, (t, v) in zip(ax, X):
    a.set_facecolor("#0c0c0c"); a.set_title(t, loc="left", fontsize=12, color="#f0f0f0"); a.axhline(0, color="#55555a", lw=1); n = 0
    for r in range(70):
        if r == 45 or np.abs(v[r]).max() > 60: continue
        n += 1; a.plot((0, 29, 58, 86), v[r] + ((r * 7) % 11 - 5) * .12, color="#6da7ec" if r < 45 else "#ff9a4d", lw=1.2, alpha=.75)
    print(t, "rows drawn:", n, "of 69"); a.set_xlabel("squares since the start of the row"); a.set_xticks((0, 29, 58, 86)); a.set_ylim(-62, 62)
    for s in a.spines.values(): s.set_color("#3a3a3e")
ax[0].set_ylabel("place on a flat sheet, less the squares sent"); ax[1].plot([], [], color="#6da7ec", label="rows 630 to 674"); ax[1].plot([], [], color="#ff9a4d", label="rows 676 to 699"); ax[1].legend(facecolor="#0c0c0c", edgecolor="#3a3a3e", loc="upper left", fontsize=11)
f.tight_layout(); f.savefig("analysis/harvest-list/flat-or-not.png", dpi=110, facecolor="#0c0c0c")
