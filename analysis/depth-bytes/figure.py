"""figure.py: recording-not-file.png.  nice PYTHON -B figure.py"""
from clock2 import *; from ruler import place, bp; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
BG = "#0c0c0c"; FG = "#e6e6e6"; DIM = "#9a9a9a"; BLUE = "#3987e5"; OR = "#e08a3c"
plt.rcParams.update({"font.size": 12, "text.color": FG, "axes.labelcolor": DIM, "xtick.color": DIM, "ytick.color": DIM, "axes.edgecolor": "#444", "axes.titlesize": 12.5, "axes.titlelocation": "left"})
a = load(WAV); d = a[1]-a[0]/G; t = load(T5).mean(0)[int(.1*R):int(21*R)]; E = P/"analysis"
fig = plt.figure(figsize=(13, 9.4), facecolor=BG); g = fig.add_gridspec(2, 2, height_ratios=[1.15, 1], hspace=.36, wspace=.2, left=.065, right=.98, top=.94, bottom=.07); ax = [fig.add_subplot(g[0, 0]), fig.add_subplot(g[0, 1]), fig.add_subplot(g[1, :])]
for x in ax:
    x.set_facecolor(BG)
    for s in ("top", "right"): x.spines[s].set_visible(False)
c = cut(50); w = d[int(134.65*R):int(137.25*R)]; m = int(.8*R); s, z, i = max((lambda pl: (pl[1], z, int(round(pl[0]))))(place(w[z:z+m], c)) for z in range(0, len(w)-m, int(.1*R)))
f = np.arange(8193)*R/16384; q = lambda x, n=12: 10*np.log10(uniform_filter1d(pspec([x]), n)+1e-16); norm = lambda y: y-np.max(y[(f > 200) & (f < 2300)])
for y, col, n in ((q(a[0][60*R:63*R]), OR, "BRINE's hiss, a file"), (q(c[i:i+m]), FG, "The recording in DEPTH"), (q(w[z:z+m]), BLUE, "The same moment in BRINE 0")): ax[0].plot(f, norm(y), color=col, lw=1.7, label=n)
ax[0].axvline(2500, color=DIM, lw=.8, ls=":"); ax[0].set_xlim(200, 4500); ax[0].set_ylim(-100, 6); ax[0].set_xlabel("Pitch, Hz"); ax[0].set_ylabel("Level, dB"); ax[0].legend(frameon=False, loc="lower left", fontsize=11); ax[0].set_title("The recording goes on above 2,500 Hz; BRINE's copy of it does not")
sl = lambda x, S: [x[int(p*R):int(r*R)] for p, r in S]
for ps, col, n, k in ((sl(a[0], OFF), OR, "BRINE's hiss", 2), (sl(d, ON), BLUE, "Recording, BRINE 0", 1), ([t], FG, "Recording, 574016", 0)):
    F, L = lines2(ps); l = L[1]; e = (F > 4900) & (F < 5100); y = l[e]/40; ax[1].plot(F[e], y+k*1.15, color=col, lw=1.2); ax[1].text(4903, k*1.15+.3, n, color=col); print(n, "at 5,000:", l[np.abs(F-5000) < .3].max())
ax[1].set_yticks([]); ax[1].spines["left"].set_visible(False); ax[1].set_xlim(4900, 5100); ax[1].set_xlabel("Values a second"); ax[1].set_title("Only the hiss has a clock of 5,000 values a second")
A = load(E/"depth-order2/56-64-38-60-50-joined.mp3", ch=1)[0]; A = A/np.abs(A).max(); h = 441; k = len(A)//h; T = (np.arange(k)+.5)/100; v = A[:k*h].reshape(k, h); hi, lo = v.max(1), v.min(1); ax[2].fill_between(T, lo, hi, color="#4a4a4a", lw=0)
P4 = [(1.4578, 4.6547, "BRINE 3, 2:11"), (4.6574, 6.1587, "BRINE 0, 0:34"), (6.1844, 7.6810, "BRINE 0, 1:45"), (7.6852, 10.2086, "BRINE 0, 2:15")]
for j, (p, r, n) in enumerate(P4): e = (T >= p) & (T <= r); ax[2].fill_between(T[e], lo[e], hi[e], color=(BLUE, OR)[j % 2], lw=0); ax[2].text((p+r)/2, 1.12, n, ha="center", color=(BLUE, OR)[j % 2])
for x, n in ((4.656, "80 s of hiss"), (6.17, "70 s"), (7.683, "28 s")): ax[2].plot([x, x], [-1.05, 1.02], color=FG, lw=1, ls="--"); ax[2].text(x, -1.28, n, ha="center", color=DIM)
ax[2].set_ylim(-1.4, 1.3); ax[2].set_xlim(0, len(A)/R); ax[2].set_yticks([]); ax[2].spines["left"].set_visible(False); ax[2].set_xlabel("Seconds of the recording"); ax[2].set_title("After each pause the recording goes on where it stopped", pad=14)
fig.savefig(H/"recording-not-file.png", dpi=100, facecolor=BG)
