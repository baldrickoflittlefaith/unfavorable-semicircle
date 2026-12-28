"""figure.py HELD.npz bestfit1252.txt : draws character-list.png. Run: PYTHON -B figure.py"""
import sys; import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; import read2 as R2
plt.rcParams.update({"figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#ddd", "axes.labelcolor": "#ddd", "xtick.color": "#aaa", "ytick.color": "#aaa", "axes.edgecolor": "#444", "font.size": 15, "font.family": "DejaVu Sans"})
z = np.load(sys.argv[1]); w = np.load(sys.argv[1].replace("-held", "")); b = z["b"]/1.0058; pos = R2.pairs(); pr = R2.predict("cp437", sys.argv[2]); u, y = w["u"], (w["y"]+.8)/1.0058
fig, ax = plt.subplots(2, 1, figsize=(11, 12)); a = ax[0]; k0 = pos[65]; g = (u > k0-1.6) & (u < k0+3*7+.5); a.plot(u[g]-k0, y[g], color="#6fa8dc", lw=2)
for c in range(65, 72):
    x = pos[c]-k0; a.plot(x, pr[c], "o", color="#ffb347", ms=9); a.annotate("%s\n%d" % (chr(pr[c]), pr[c]), (x, pr[c]), (0, 10), textcoords="offset points", ha="center", color="#ffb347", fontsize=17)
    a.plot([x+1, x+2], [13, 10], "o", color="#999", ms=6)
a.annotate("line end: 13, 10", (1.5, 15), (-1.2, 92), color="#bbb", arrowprops=dict(arrowstyle="-", color="#777")); a.set_ylim(-4, 118); a.set_xlim(-1.6, 21.5); a.set_xlabel("values from the letter A (3 a line)"); a.set_ylabel("height of the sound, as a number"); a.set_title("Seven lines of the list: the wave (blue) and the bytes (dots)", fontsize=16, loc="left")
a = ax[1]; c = np.array(sorted(pos)); a.plot(c, [pr[k] for k in c], "o", mfc="none", mec="#ffb347", ms=9, label="predicted from Microsoft's table"); a.plot(c, [b[pos[k]] for k in c], ".", color="#6fa8dc", ms=7, label="read from the sound"); a.set_xlabel("character number in the old MS-DOS set (code page 437)"); a.set_ylabel("byte"); a.set_ylim(-4, 300); a.set_yticks(range(0, 257, 64)); a.set_xticks(range(0, 257, 32)); a.legend(loc="upper left", frameon=False, ncol=2, fontsize=14, handletextpad=.2); a.set_title("All 246 lines that follow the table", fontsize=16, loc="left")
for a in ax: a.spines[["top", "right"]].set_visible(False); a.grid(color="#222")
plt.tight_layout(); plt.savefig("character-list.png", dpi=100)
print(len(c), "lines drawn; largest miss %.1f" % max(abs(b[pos[k]]-pr[k]) for k in c), "; within 1: %d, 2: %d" % (sum(abs(b[pos[k]]-pr[k]) < 1 for k in c), sum(abs(b[pos[k]]-pr[k]) < 2 for k in c)))
for lo, hi in ((1, 31), (40, 126), (127, 159), (160, 254)):
    d = np.array([abs(b[pos[k]]-pr[k]) for k in c if lo <= k <= hi]); print("characters %d to %d, volume 1.0058 taken off: %d lines, within 1: %d, 2: %d, mean miss %.2f" % (lo, hi, len(d), (d < 1).sum(), (d < 2).sum(), d.mean()))
T = [k for k in c if k >= 160]
for nm, q in (("850", R2.predict("cp850", sys.argv[2])), ("852", R2.predict("cp852", sys.argv[2])), ("437 one line later", {k: pr[k-1] for k in T}), ("1252 itself", {k: k for k in T})): print("  wrong table, 160 to 254, %s: within 2: %d of 95" % (nm, sum(abs(b[pos[k]]-q[k]) < 2 for k in T)))
