"""Figure, and the chance level beyond lag 12 (nearness of the next few triangles left out).   WORK=... figure.py > far.txt"""
import numpy as np; from data import *; from lags import sweep, peaks
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
BG, INK, DIM = "#0c0c0c", "#e6e6e6", "#8a8a8a"; plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": DIM, "ytick.color": DIM, "font.size": 12})
r = np.random.default_rng(3); C = lambda n: load(n).mean(1) - load(n).mean((0, 1)); K = 13700; far = lambda o: max(peaks(o[:, c], w)[13:].max() for w in (1, 12) for c in (0, 1))
S = {}
for n, t in (("v-mirror", "Test body, half of it mirrored"), ("v-screw", "Test body, an outline turned in 32 steps"), ("diagonal", "DIAGONAL")):
    P = C(n); o = [sweep(P, min(K, len(P) - 1000), 3., h, 0, len(P)) for h in (0, 1)]; S[n] = (t, o[0]); print(n, "highest peak beyond lag 12, both halvings:", [round(far(x), 3) for x in o], "| highest share within 3 levels beyond lag 200:", [round(x[201:].max(), 3) for x in o], flush=True)
T = load("diagonal"); b = [far(sweep(runs(T, m, r).mean(1) - T.mean((0, 1)), K, 3., h, 0, len(T))) for m in (64, 16) for _ in range(20) for h in (0, 1)]; print("DIAGONAL's runs of 64 and 16 shuffled, 40 lists, both halvings: highest peak beyond lag 12: %.3f, middle %.3f" % (max(b), np.median(b)))
fig, ax = plt.subplots(3, 1, figsize=(12, 7.2), sharex=True, sharey=True)
for a, (n, (t, o)) in zip(ax, S.items()):
    y = 100 * o.max(1); y[0] = np.nan; k = np.arange(len(y)); a.vlines(k, 0, y, color="#3987e5", lw=.8); a.set_title(t, loc="left", fontsize=13, color=INK); a.set_ylim(0, 100); a.set_yticks([0, 50, 100]); a.grid(axis="y", color="#2a2a2a", lw=.7); a.set_axisbelow(True); [s.set_visible(False) for s in a.spines.values()]
    if n != "diagonal": j = 201 + int(np.nanargmax(y[201:])); a.annotate(f"{j:,} later: {y[j]:.0f}%", (j, y[j]), xytext=(9, -4), textcoords="offset points", color=INK)
    else: a.annotate("nothing but the next few triangles", (60, 45), xytext=(16, 0), textcoords="offset points", color=INK)
ax[2].set_xlabel("triangles later in the list"); fig.supylabel("triangles matched to within 3 levels, %", fontsize=12); fig.tight_layout(); fig.savefig("analysis/diagonal-order/diagonal-order.png", dpi=110)
