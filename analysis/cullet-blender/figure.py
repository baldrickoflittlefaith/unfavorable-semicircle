"""Figure: which box each of the 280 faces belongs to, in list order. python -B figure.py WORK/cages.json WORK/extrude.json WORK/replayed.json"""
import sys, json; from hash import groups; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
C = json.load(open(sys.argv[1])); A = groups([c for p, c, w in C if 6 <= p <= 25]); B = groups(json.load(open(sys.argv[3])))
col = {"0": "#8a8a8a", "0-1": "#2a78d6", "1-2": "#e0701a", "2-3": "#1f9d63", "3": "#444444"}; nm = {"0": "squares", "0-1": "lower sides", "1-2": "middle sides", "2-3": "upper sides", "3": "lids"}
f, ax = plt.subplots(2, 1, figsize=(11, 6.6), sharex=True, sharey=True)
for a, G, t in ((ax[0], A, "CULLET, as sent"), (ax[1], B, "Blender 4.2.23: twenty squares extruded three times")):
    for k in col: x = [i for i, g in enumerate(G) if str(g[0]) == k]; a.scatter(x, [G[i][1] + 1 for i in x], s=9, color=col[k], label=nm[k])
    a.set_title(t, loc="left", fontsize=11); a.set_ylabel("box"); a.set_yticks([1, 5, 10, 15, 20]); [a.spines[s].set_visible(False) for s in ("top", "right")]; a.grid(alpha=.2)
ax[1].set_xlabel("place in the list of 280 coarse faces"); ax[0].legend(ncol=5, fontsize=9, frameon=False, loc="lower right", bbox_to_anchor=(1, 1)); f.tight_layout(); f.savefig("extrude-order.png", dpi=130)
