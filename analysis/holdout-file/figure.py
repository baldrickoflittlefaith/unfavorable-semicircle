"""figure.py SOUND.f32 LETTERS.npz KEY.npy KINDS.npz BYTES.npz OUT.png : the drawing."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.signal import spectrogram
x = np.memmap(sys.argv[1], "<f4", "r"); d = np.load(sys.argv[2]); key = np.load(sys.argv[3], allow_pickle=True).item(); lab = np.load(sys.argv[4])["lab"]; B = np.load(sys.argv[5])["b"]; L = 1.000139; BG, FG, OR, BL = "#0c0c0c", "#d8d8d8", "#f0a040", "#6fb4e8"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": FG, "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": "#555555", "font.size": 15})
fig, ax = plt.subplots(3, 1, figsize=(13, 14), gridspec_kw={"height_ratios": [3.2, 2.2, 3]}); n = 23
y = np.array(x[:int(n*L*44100)]); f, t, S = spectrogram(y, 44100, nperseg=1024, noverlap=768); m = f < 6000; ax[0].pcolormesh(t, f[m]/1000, 10*np.log10(S[m]+1e-12), vmin=-75, vmax=-30, cmap="inferno", rasterized=True); ax[0].set_ylabel("pitch, thousands of hertz"); ax[0].set_xlabel("seconds from the start of HOLDOUT"); ax[0].set_xlim(0, n*L); ax[0].set_title("One second of noise for each letter: the first 23 seconds", loc="left", pad=48)
for i in range(n): ax[0].axvline(i*L, color="#ffffff", lw=.6, alpha=.5); c = key[lab[i]]; ax[0].text((i+.5)*L, 6.08, c if c != " " else "\u2423", ha="center", va="bottom", fontsize=23, color=OR if c != " " else "#777777", fontweight="bold")
g = [k for k in key if key[k] == "e"][0]; pad = int(d["pad"]); q = np.flatnonzero(lab == g); a = d["avg"][g][pad+4000:pad+4420]; tt = np.arange(420)/44.1
for i, j in enumerate(q[[3, 200, 500]]): s = int(round(d["pos"][j]))+4000; ax[1].plot(tt, x[s:s+420], color=["#4a6a80", "#5a5a7a", "#4a7a6a"][i], lw=1.3, label="three single seconds" if i == 0 else None)
ax[1].plot(tt, a, color=OR, lw=2.2, label="average of all %d" % d["n"][g]); ax[1].set_title("The letter e returns %d times with the same wave" % len(q), loc="left"); ax[1].set_xlabel("thousandths of a second"); ax[1].set_ylabel("height"); ax[1].legend(loc="upper right", facecolor=BG, edgecolor="#555555", ncol=2); ax[1].set_ylim(-1.3, 1.75); ax[1].set_xlim(0, tt[-1])
g = [k for k in key if key[k] == "s"][0]; b = B[g][:4996].reshape(-1, 4); r = np.arange(len(b))/1250.
for c, col, nm in ((2, OR, "third byte: low half of a number"), (3, BL, "fourth byte: high half, near 0 for +, near 255 for -")): ax[2].plot(r, b[:, c], ".", ms=4, color=col, label=nm)
ax[2].set_title("Inside the letter s: the third and fourth of every four points", loc="left"); ax[2].set_xlabel("seconds"); ax[2].set_ylabel("height read as a byte, 0 to 255"); ax[2].set_ylim(-8, 330); ax[2].set_yticks([0, 64, 128, 192, 255]); ax[2].legend(loc="upper right", facecolor=BG, edgecolor="#555555", markerscale=3, ncol=2, fontsize=13); ax[2].set_xlim(0, .5)
fig.subplots_adjust(left=.08, right=.985, top=.92, bottom=.05, hspace=.36); plt.savefig(sys.argv[6], dpi=90)
