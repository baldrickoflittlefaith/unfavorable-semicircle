"""clipped_figure.py KNOWN.npz REST.tsv OUT.png : the two results of test B. Left: known places found again when hidden; right: how much of the sound is cut off."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
z = np.load(sys.argv[1]); s = z["s"]; near = z["near"]; fin = near[range(len(s)), z["E2"].argmax(1)]; raw = z["raw"]; c = np.array([float(l.split("\t")[6]) for l in open(sys.argv[2])]); E = [0, .2, .4, .6, .8, 1.01]; L = ["0 to 20", "20 to 40", "40 to 60", "60 to 80", "80 to 100"]
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False}); f, (a, b) = plt.subplots(1, 2, figsize=(10, 3.8), dpi=130, constrained_layout=True); x = np.arange(5); k = [(s >= p) & (s < q) for p, q in zip(E[:-1], E[1:])]
for d, v, col, n in ((-.2, raw, "#8a8f98", "plain comparison"), (.2, fin, "#2a6fbb", "limit counted only as a bound")):
    h = [100*v[i].mean() for i in k]; a.bar(x+d, h, .37, color=col, label=n); [a.text(i+d, y+1, "%.0f" % y, ha="center", fontsize=8.5) for i, y in enumerate(h)]
a.set(xticks=x, xticklabels=L, ylim=(0, 118), ylabel="places found again, %", xlabel="part of the half second that is cut off, %", title="Known stretches with their place hidden"); a.legend(frameon=False, loc="upper left", ncols=2, fontsize=8.5)
for d, v, col, n in ((-.2, s, "#8a8f98", "file known"), (.2, c, "#c4632b", "file unknown")):
    h = [100*((v >= p) & (v < q)).mean() for p, q in zip(E[:-1], E[1:])]; b.bar(x+d, h, .37, color=col, label=n); [b.text(i+d, y+.7, "%.0f" % y, ha="center", fontsize=8.5) for i, y in enumerate(h)]
b.set(xticks=x, xticklabels=L, ylim=(0, 58), ylabel="share of the half seconds, %", xlabel="part of the half second that is cut off, %", title="The unknown stretches are cut off less"); b.legend(frameon=False, loc="upper right", fontsize=8.5); f.savefig(sys.argv[3])
