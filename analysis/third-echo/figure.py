"""figure.py : the whitened likeness of each sound with itself at every delay; writes curves.png. Usage, project folder: python -B analysis/third-echo/figure.py"""
import sys, os; sys.path.insert(0, "analysis/third-echo"); from echo3 import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#e8e8e8", "axes.labelcolor": "#c8c8c8", "xtick.color": "#a8a8a8", "ytick.color": "#a8a8a8", "axes.edgecolor": "#444444", "font.size": 13})
P = [("RUN", 10.2, None, "RUN, 0:10 to 0:24"), ("GEN", 1080., None, "GEN, 18:00 to 18:14"), ("COEF", 121.5, None, "COEF, 2:02 to 2:15"), ("DIFF", 13.5, None, "DIFF, 0:14 to 0:27"), ("GEN", 1080., .2, "GEN with an inverted echo of a fifth added by this project, 376.4 thousandths of a second later")]
fig, ax = plt.subplots(5, 1, figsize=(13, 11), sharex=True, sharey=True, gridspec_kw=dict(hspace=.38))
for a, (n, s, r, t) in zip(ax, P):
    x = snd(F[n], s - (r is not None), 13.5 + (r is not None)).mean(0)
    if r: k = 6022; y = x.copy(); y[k:] -= r * x[:-k]; x = y[-int(13.5 * R):]
    k, v, c = low(x); a.plot(np.arange(80, 16000) / 16, c[80:16000], lw=.6, color="#56b4e9"); a.axhline(-8, color="#e69f00", lw=1, ls="--"); a.set_ylim(-32, 32); a.set_title(t, loc="left", fontsize=13); a.grid(color="#222222"); print(t, "lowest %.1f at %.2f ms" % (v, k / 16))
    if v < -15: a.annotate("%.1f ms" % (k / 16), (k / 16, v), (k / 16 + 12, v + 3), color="#e69f00")
ax[2].set_ylabel("likeness with itself, in multiples of the usual scatter"); ax[4].set_xlabel("delay in thousandths of a second"); plt.savefig("analysis/third-echo/curves.png", dpi=85, bbox_inches="tight")
