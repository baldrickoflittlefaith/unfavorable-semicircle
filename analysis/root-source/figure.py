"""figure.py FOLDER: where each sound's lines fall between the Vorbis copy's rounding steps. FOLDER holds what vorbis_step.py wrote with LINES set. -> steps.png, steps.txt"""
import sys, os, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1]; o = open(H+"/steps.txt", "w")
S = [("K6", "Test sound made\nfrom an original"), ("K3", "Test sound made\nfrom the YouTube copy"), ("R", "ROOT")]
fig, ax = plt.subplots(1, 3, figsize=(9, 3.2), sharey=True)
for n in ("K6", "K2", "K3", "R"):
    q = np.load(f"{D}/{n}.npy").ravel(); d = q-np.round(q); print(n, len(q), "lines; within a quarter step of a whole number: %.3f (even spread 0.5)" % (abs(d) < .25).mean(), file=o)
    for a, (m, t) in zip(ax, S):
        if m == n: h, e = np.histogram(d, 25, (-.5, .5)); a.bar((e[1:]+e[:-1])/2, h/len(q)*25, .034, color="#1baf7a" if n == "R" else "#8a8a86"); a.set_title(t, fontsize=11); a.axhline(1, color="#444", lw=.8, ls="--")
for a in ax: a.set_xticks([-.48, 0, .48], ["half a step\nbelow", "on a step", "half a step\nabove"], fontsize=9); [a.spines[s].set_visible(False) for s in ("top", "right")]
ax[0].set_ylabel("Share of values\n(dashed: even spread)"); fig.tight_layout(); fig.savefig(H+"/steps.png", dpi=150)
