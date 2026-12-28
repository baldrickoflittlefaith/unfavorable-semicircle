"""figure.py DIR OUT.png : the sound, the undone source, and the bytes read from it."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as p
D = sys.argv[1]; BG, FG, A, B = "#0c0c0c", "#d8d8d8", "#e0a030", "#5aa9e6"; p.rcParams.update({"font.size": 12, "text.color": FG, "axes.labelcolor": FG, "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": "#555555"})
g = "00828"; q = np.load(D+"/f_%s.npz" % g); v = q["v"]; st = float(q["p"]); y = (np.load(D+"/src_%s.npz" % g)["y"]-1.25)/.966; R = 171.485
from sentence import T, score; t = np.array([ord(c) for c in T[0]]); best = None
for par in (0, 1):
    W = np.lib.stride_tricks.sliding_window_view(np.nan_to_num(v[par::2], nan=300.), len(t)); e = np.sqrt(((W-t)**2).mean(1)); i = int(e.argmin()); best = min(best or (99,), (e[i], 2*i+par))
k = best[1]+10; n = 46; fig, ax = p.subplots(2, 1, figsize=(14, 9), facecolor=BG, gridspec_kw={"height_ratios": [1.25, 1]})
a = ax[0]; a.set_facecolor(BG); x = np.arange(k*10-5, (k+n)*10)/10; s = (x+st)/R*4410; a.plot(x-k, np.interp(s, np.arange(len(y)), y), color="#8a8a8a", lw=1.4, label="Sound without the repeats"); j = np.arange(k, k+n); L = v[j]; on = (j-best[1]) % 2 == 0
a.plot((j-k)[on], L[on], "o", color=A, ms=7, label="Letters"); a.plot((j-k)[~on], L[~on], "o", color=B, ms=5, label="Zeros between them")
for i in j[on]: a.text(i-k, v[i]+6, T[0][(i-best[1])//2] if T[0][(i-best[1])//2] != " " else "space", ha="center", fontsize=13 if T[0][(i-best[1])//2] != " " else 9, color=A)
a.set_ylim(-8, 150); a.set_xlim(-1, n); a.set_xlabel("Value (171.485 a second)"); a.set_ylabel("Byte"); a.set_title('Part of "%s" in the sound, two bytes to a letter' % T[0], loc="left", color=FG); a.legend(loc="upper right", facecolor=BG, edgecolor="#555555", labelcolor=FG, ncol=3, fontsize=10)
from records import heads; h = np.array([q for q, _ in heads(v)]); a = ax[1]; a.set_facecolor(BG); c = np.arange(16); I = np.array([v[q:q+16] for q in h]); a.imshow(I, cmap="gray", vmin=0, vmax=130, aspect="auto")
for i in range(len(h)):
    for m in c: a.text(m, i, "%d" % round(I[i, m]), ha="center", va="center", fontsize=8.5, color="#0c0c0c" if I[i, m] > 55 else A if m in (0, 1) else "#a0a0a0", weight="bold" if m == 8 else "normal")
a.set_xticks([.5, 5, 9]); a.set_xticklabels(["mark 42 42", "length", "number"]); a.set_yticks([0, len(h)-1]); a.set_yticklabels(["record 1", "record %d" % len(h)]); a.set_title("Heads of %d records in a row, each %d values after the last, as read" % (len(h), np.median(np.diff(h))), loc="left", color=FG)
for z in ax: [z.spines[s].set_visible(False) for s in ("top", "right")]
p.tight_layout(); p.savefig(sys.argv[2], dpi=90, facecolor=BG); print("letters %d, first value %d, rms %.2f" % (len(t), best[1], best[0]))
