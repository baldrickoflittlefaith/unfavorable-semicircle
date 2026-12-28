"""The figure: score at every distance for two made lists of middle strength, one word said again, and DEPTH.   PYTHON -B draw.py"""
from lists import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
s = depth_shape(); T = [l.split("\t") for l in open(H/"gate.tsv").read().splitlines()[1:]]; rows = []
def middle(k, want=None): t = sorted((float(q[6]), int(q[1])) for q in T if q[0] == k and (want is None or int(q[4]) == want)); return t[len(t)//2][1]
for k, want, name in (("D", 10, "Made list: ten words of one man, again and again"), ("B", 26, "Made list: 26 words, again and again"), ("O", None, "Made list: one word said 141 times")):
    x, n, w, note, rng, on = make(k, middle(k, want), shape=s); r = scores(like_late(x, events_with_errors(x, rng, n)), rng, 500); rows.append((name, r))
x = recording(); t = np.array([float(v.split("\t")[0]) for v in open(H.parent/"depth-order/o_events.tsv").read().splitlines()[1:]]); rows.append(("DEPTH: the 141 events of the recording", scores(like_late(x, np.round(t*100).astype(int)), np.random.default_rng(5), 2000)))
plt.rcParams.update({"font.size": 13, "text.color": "#e8e8e8", "axes.labelcolor": "#e8e8e8", "xtick.color": "#c8c8c8", "ytick.color": "#c8c8c8"}); f, ax = plt.subplots(4, 1, figsize=(10, 10.5), sharex=True, sharey=True, facecolor="#0c0c0c")
for a, (name, r) in zip(ax, rows):
    a.set_facecolor("#0c0c0c"); lim = np.percentile(r["top"], 99); a.bar(r["ds"], r["z"], width=.75, color="#ffb454" if name.startswith("DEPTH") else "#6fa8dc"); a.axhline(lim, color="#e8e8e8", lw=1.2, ls="--"); a.axhline(0, color="#777", lw=.8); a.set_title(name, loc="left", fontsize=13.5, color="#f2f2f2"); [q.set_visible(False) for q in a.spines.values()]; a.set_xticks(range(10, 71, 10)); a.set_xlim(1, 71)
ax[3].text(70.6, np.percentile(rows[3][1]["top"], 99)+.4, "reached by 1% of random orders", ha="right", fontsize=11.5, color="#e8e8e8"); ax[3].set_xlabel("Distance between the two events compared, in events"); f.supylabel("Likeness above random orders, in spreads", fontsize=13, color="#e8e8e8"); f.tight_layout(); f.savefig(H/"distances.png", dpi=110, facecolor="#0c0c0c")
