"""figure.py OUT.png : three signs. Phase of the line through the whole sound; DUAL's edge at 2,500 Hz; LONE, a tone and no edge."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from track import follow; from values import load
B, F, G = "#0c0c0c", "#d8d8d8", "#8a8a8a"; C = ["#5aa9e6", "#f2a65a", "#8fd694", "#d59bf6"]; plt.rcParams.update({"font.size": 10, "text.color": F, "axes.labelcolor": F, "xtick.color": G, "ytick.color": G, "axes.edgecolor": "#444"})
fig, ax = plt.subplots(1, 3, figsize=(15, 5), facecolor=B)
for a in ax: a.set_facecolor(B); [a.spines[s].set_visible(False) for s in ("top", "right")]
for k, (n, l, s, c, R) in enumerate((("DUAL 0", "DUAL, 5,000.000", "L", "d2", 5000.), ("LOYAL", "LOYAL, 7,285.675", "one", "w4", 7285.675), ("BERING", "BERING, 5,512.000", "L", "w4", 5512.), ("PER-", "PER, 9,669.334", "one", "w4", 9669.3339))):
    o, T = follow(n, s, c, R); o = o[o[:, 1] > 6]; p = o[:, 2]; m = np.angle(np.exp(2j*np.pi*p).mean())/2/np.pi; d = (p-m+.5) % 1-.5; ax[0].plot((o[:, 0]+T/2)/(o[-1, 0]+T), d+3-k, ".", ms=4, color=C[k]); ax[0].text(0, 3.32-k, l, color=C[k]); ax[0].axhline(3-k, color="#333", lw=.6, zorder=0)
ax[0].set(yticks=[], ylim=(-.6, 3.7), xlim=(-.02, 1.02), xlabel="Share of the sound's length", title="Place in the step at which the values change:\nthe same from beginning to end"); ax[0].spines["left"].set_visible(False)
def spec(x, sr, N=8192): w = np.hanning(N); S = np.mean([np.abs(np.fft.rfft(x[i:i+N]*w))**2 for i in range(0, len(x)-N+1, N//2)], 0); return np.fft.rfftfreq(N, 1/sr), 10*np.log10(S/S.max()+1e-20)
x, sr = load("DUAL 0", "L", 2, 60); f, S = spec(x, sr); ax[1].plot(f, S, color=C[0], lw=1); x, sr = load("DUAL 0", "L", .05, 1.1); f, S = spec(x, sr); ax[1].plot(f, S, color=G, lw=1); ax[1].axvline(2500, color="#555", lw=.8, ls=":"); ax[1].set(xlim=(0, 5000), ylim=(-170, 5), xlabel="Pitch (Hz)", ylabel="Strength (dB)", title="DUAL: the machine noise ends at 2,500 Hz,\nhalf of 5,000. The handshake does not"); ax[1].text(3000, -150, "machine noise", color=C[0]); ax[1].text(3000, -62, "handshake", color=F)
x, sr = load("LONE", "one", 17, 50); f, S = spec(x, sr); ax[2].plot(f, S, color=C[1], lw=1); ax[2].axvline(1294, color="#555", lw=.8, ls=":"); ax[2].set(xlim=(0, 4000), ylim=(-45, 5), xlabel="Pitch (Hz)", title="LONE: a tone of 1,294.000 Hz, and no edge there.\nIts \"rate\" of 2,588 is twice this tone"); ax[2].text(1380, -4, "tone", color=F)
fig.tight_layout(w_pad=3); fig.savefig(sys.argv[1], dpi=110, facecolor=B)
