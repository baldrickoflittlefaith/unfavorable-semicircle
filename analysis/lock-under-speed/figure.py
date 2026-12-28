"""figure.py : pulses.png. The right side beneath the voice: one pulse that comes back after one of two gaps, against LOCK's own blocks."""
from common import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 17, "text.color": "#eee", "axes.labelcolor": "#eee", "xtick.color": "#eee", "ytick.color": "#eee", "axes.edgecolor": "#555"}); BG = "#0c0c0c"; ORG, BLU = "#ff9d3b", "#5aa9ff"
X = dec(LOCK, 2, 0, 62); y = bp(X[:, 1], 15, 330); T = np.load(W+"pulsetimes.npy"); y = y/np.abs(y[PAUSES[1][0]:PAUSES[1][1]]).max()
fig, ax = plt.subplots(3, 1, figsize=(9, 11.5), facecolor=BG, gridspec_kw=dict(height_ratios=[1, 1, 1.1], hspace=.75))
a = ax[0]; p, q = PAUSES[1]; t = np.arange(p, q)/SR; a.plot(t, y[p:q], color=ORG, lw=1.8); k = [u for u in T if p < u < q]
for u, v in zip(k, k[1:]): a.annotate("", (v/SR, 1.25), (u/SR, 1.25), arrowprops=dict(arrowstyle="<->", color="#eee", lw=1.5)); a.text((u+v)/2/SR, 1.38, f"{(v-u)/SR:.4f} s", ha="center", fontsize=17)
a.set_title("Beneath the voice: two different gaps", loc="left", fontsize=20, pad=26); a.set_ylim(-1.15, 1.3)
a = ax[1]; from_ = int(14.0*SR); o = y[from_:from_+q-p]; z = np.convolve(o**2, np.ones(4800)/4800, "same"); a.plot(np.arange(from_, from_+q-p)/SR, o/np.abs(o).max(), color=BLU, lw=1.8); g = int(OWN); i0 = int(np.abs(o[:g]).argmax()); m = [from_+i0+j*OWN for j in range(5) if i0+j*OWN < q-p]
for u, v in zip(m, m[1:]): a.annotate("", (v/SR, 1.25), (u/SR, 1.25), arrowprops=dict(arrowstyle="<->", color="#eee", lw=1.5)); a.text((u+v)/2/SR, 1.38, f"{OWN/SR:.4f} s", ha="center", fontsize=17)
a.set_title("LOCK's own right side: always the same gap", loc="left", fontsize=20, pad=26); a.set_ylim(-1.15, 1.3); a.set_xlabel("seconds into LOCK")
a = ax[2]
for u in T: i = int(round(u)); a.plot(np.arange(-5200, 5200)/SR*1000, y[i-5200:i+5200], color=ORG, lw=1.6, alpha=.45)
a.set_title("The 13 whole pulses, laid on one another", loc="left", fontsize=20); a.set_xlabel("milliseconds from the middle of the pulse")
for a in ax: a.set_facecolor(BG); a.set_yticks([]); [a.spines[s].set_visible(False) for s in ("top", "right", "left")]
fig.savefig("analysis/lock-under-speed/pulses.png", dpi=100, facecolor=BG, bbox_inches="tight")
