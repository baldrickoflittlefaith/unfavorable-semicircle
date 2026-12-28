"""figure.py RETIO STRAIGHT.npz COPIES_RECORD.npz COPIES_OTHER.npz OUT.png : the picture for the page."""
import sys, numpy as np; from snd import *; import search; from copies import lines
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
BG = "#0c0c0c"; plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans", "text.color": "#e6e6e6", "axes.labelcolor": "#c8c8c8", "xtick.color": "#c8c8c8", "ytick.color": "#c8c8c8", "axes.edgecolor": "#555555", "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG})
a = read(sys.argv[1]); z = np.load(sys.argv[2]); c, o = np.load(sys.argv[3]), np.load(sys.argv[4]); f, ax = plt.subplots(3, 1, figsize=(7, 9.2), gridspec_kw=dict(height_ratios=(1.35, 1, 1))); f.subplots_adjust(left=.11, right=.975, top=.965, bottom=.06, hspace=.42)
N = 8192; s = np.arange(int(88*SR), int(202.5*SR)-N, int(SR*.09)); S = 20*np.log10(np.abs(np.stack([np.fft.rfft(a[i:i+N]*np.hanning(N)) for i in s])).T+1e-2); fr = np.arange(len(S))*SR/N; k = (fr >= 100) & (fr <= 850); S = S[k]; S = S-np.median(S, 1, keepdims=True)*.6
ax[0].imshow(S, origin="lower", aspect="auto", extent=((s[0]+N/2)/SR, (s[-1]+N/2)/SR, 100, 850), cmap="magma", vmin=np.percentile(S, 45), vmax=np.percentile(S, 99.8), interpolation="bilinear")
t, p = z["t"], z["p"]; b = min(p.min(), 0)
for r, n in ((34.75, "falling line"), (47.12, "")):
    q = 100*2**(((r+b)-p)/12); m = (q < 780) & (q > 120); ax[0].plot(t[m], q[m]*1.09, color="#7fd4ff", lw=1.1, ls=(0, (4, 4)))
ax[0].set(title="RETIO: lines that fall, from 96 seconds to the end", xlabel="seconds", ylabel="pitch, hertz", ylim=(100, 850)); ax[0].text(89.5, 122, "dashes: the measured course, drawn a little above the lines", color="#7fd4ff", fontsize=10, bbox=dict(facecolor=BG, edgecolor="none", pad=2, alpha=.85))
T, O, R = c["t"], c["o"], c["r"]; 
for sh, col, n in ((3.875, "#ffb454", "copy at 0.80 of the pitch"), (0., "#9be28a", "the record at its own pitch")):
    i = int(round((sh+24)*8)); x, y = [], []
    for g in range(0, len(T)-1, 2): v = O[i-1:i+2, g:g+2].sum((0, 1)); v = np.convolve(v, np.ones(3)/3, "same")[90:145]; x.append(T[g:g+2].mean()); y.append((v.argmax()+90-100)*10)
    ax[1].plot(x, y, "o", ms=5.5, color=col, label=n)
ax[1].plot([0, 202], [0, 202*1.8], color="#ffb454", lw=1, ls=(0, (4, 4))); ax[1].axhline(0, color="#9be28a", lw=.8, ls=(0, (4, 4))); ax[1].set(title="The lowered copy falls behind", xlabel="seconds", ylabel="behind the record, ms", xlim=(0, 204), ylim=(-110, 460)); ax[1].legend(frameon=False, loc="upper left", fontsize=10)
for q, col, n in ((c, "#ffb454", "with the record of 1922"), (o, "#8a8a8a", "with another band's record")): L = lines(q["t"], q["o"], q["r"]); ax[2].plot(2**(-L[:, 0]/12), L[:, 1], color=col, lw=1.3, label=n)
ax[2].set_xscale("log"); ax[2].set_xticks([.2, .4, .5, .8, 1, 2, 4], ["0.2", "0.4", "0.5", "0.8", "1", "2", "4"]); ax[2].minorticks_off(); ax[2].set(title="After the record has been taken away", xlabel="pitch of the copy, record = 1", ylabel="likeness, in spreads", xlim=(.18, 4), ylim=(0, 23)); ax[2].legend(frameon=False, loc="upper right", fontsize=10)
for x in ax: x.spines[["top", "right"]].set_visible(False); x.title.set_fontsize(12)
f.savefig(sys.argv[5], dpi=150)
