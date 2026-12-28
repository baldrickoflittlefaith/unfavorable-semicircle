"""figure.py DIR_OF_NPY OUT.png: the function table in BRINE 0, the test of its low bytes, and the join of BRINE 3 (629096) with BRINE 0 (260265). Values read by bytes5k.py."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
BG = "#0c0c0c"; FG = "#e6e6e6"; DIM = "#9a9a9a"; G = "#6f6f6f"; C = "#3987e5"
plt.rcParams.update({"font.size": 11, "text.color": FG, "axes.labelcolor": DIM, "xtick.color": DIM, "ytick.color": DIM, "axes.edgecolor": "#444", "axes.titlesize": 12})
def rows(i):
    y = np.load(f"{sys.argv[1]}/{i}_0.npy").astype(float); y = (y-np.median(y))/y.std(); return y[1:1+(len(y)-1)//12*12].reshape(-1, 12)   # begin 0-3, end 4-7, unwind 8-11
b = rows("a528366e")[:8700]; a = rows("0a33a69b")[:74950]
fig, ax = plt.subplots(1, 3, figsize=(15, 6.2), facecolor=BG, gridspec_kw=dict(width_ratios=[1, 1, 1.3]))
for x in ax:
    x.set_facecolor(BG)
    for s in ("top", "right"): x.spines[s].set_visible(False)
ax[0].imshow(b[::40], aspect="auto", cmap="gray", interpolation="nearest", vmin=-1.6, vmax=1.8); ax[0].set_xticks(range(12)); ax[0].set_xticklabels(["low", "mid", "high", "top"]*3, rotation=90); t = [0, 5, 10, 15, 20]; ax[0].set_yticks([k*5000/12/40 for k in t]); ax[0].set_yticklabels([f"{k} s" for k in t])
for x, n in ((1.5, "begin"), (5.5, "end"), (9.5, "unwind")): ax[0].text(x, -3, n, ha="center", color=DIM)
for x in (3.5, 7.5): ax[0].axvline(x, color=BG, lw=4)
ax[0].set_title("BRINE 0, every 40th row of 12 values", pad=24)
d = np.arange(0, 21); c = [np.corrcoef(b[:len(b)-k, 4], b[k:, 0])[0, 1] for k in d]; ax[1].bar(d, c, width=.7, color=[C if k == 1 else G for k in d]); ax[1].text(1.7, c[1]-.02, "next row: %.2f" % c[1]); ax[1].set_ylim(-.12, 1); ax[1].set_xticks([0, 5, 10, 15, 20]); ax[1].set_xlabel("Rows further on"); ax[1].set_ylabel("Likeness"); ax[1].set_title("One row's end against a later row's begin (low bytes)")
m = lambda r: np.median(r[:len(r)//300*300].reshape(-1, 300, 12), 1)
A = m(a[-24000:])[:, 9]; B = m(b)[:, 9]; ta = (np.arange(len(A))-len(A)+.5)*300*12/5000; tb = (np.arange(len(B))+.5)*300*12/5000
ax[2].plot(ta, A, "o-", color=C, lw=1.5, ms=5); ax[2].plot(tb, B, "o-", color=C, lw=1.5, ms=5); ax[2].axvline(0, color=DIM, lw=1, ls="--"); ax[2].set_ylim(-.6, 2.9); ax[2].text(-1, 2.65, "end of BRINE 3", ha="right"); ax[2].text(1, 2.65, "start of BRINE 0"); ax[2].set_xlabel("Seconds from the join"); ax[2].set_ylabel("Middle byte of the unwind address (in spreads)"); ax[2].set_title("The count runs on from one video to the other")
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=100, facecolor=BG)
