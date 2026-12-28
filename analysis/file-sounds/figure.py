"""figure.py WORK UNSTRETCHED OUT.png : every soundtrack's best result, and two sounds drawn at their own widths."""
import sys; import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from judge import *
W, U, O = sys.argv[1:]; rows = [l.rstrip("\n").split("\t") for l in open("survey.tsv")][1:]; G = {}; SR = 44100
for r in rows:
    D = np.load(f"{W}/all/{r[0]}.npz"); q = [min(5*x["p"]/5, 1) for t, Q in tests(D, r[1], .3) for x in Q if x["share"] >= .1 and x["hits"] >= 3 and x["hits"] > x["wrong"]]
    G[r[0]] = max(G.get(r[0], (0, ""))[0], -np.log10(min(q)) if q else 0), r[-1].split("/")[-1]
v = np.array([g[0] for g in G.values()]); fig, ax = plt.subplots(1, 3, figsize=(15, 5), facecolor="white", width_ratios=[1.5, 1, 1]); a = ax[0]
form = np.array(["♐FORM" in g[1] for g in G.values()]); b = np.arange(0, 15.1, .5); a.hist([v[~form], v[form]], b, stacked=True, color=["#9aa3ad", "#c2410c"]); a.set_yscale("symlog", linthresh=1); a.set_yticks([0, 1, 10, 100, 500], ["0", "1", "10", "100", "500"]); a.axvline(6, color="#333", lw=1, ls="--"); a.text(6.15, 250, "the mark:\n1 in a million", fontsize=9, va="top")
for g, f in zip(v[form], [g[1] for g in G.values() if "♐FORM" in g[1]]): a.text(g, 1.5, f[1:7], ha="center", fontsize=9, color="#c2410c")
a.set_title("579 soundtracks: how unlikely their whole widths and tones are", loc="left", fontsize=10); a.set_xlabel("strength of the evidence (6 = 1 in a million by luck; 0 = nothing beyond luck)"); a.set_ylabel("soundtracks"); [a.spines[s].set_visible(False) for s in ("top", "right")]
x = np.load(f"{U}/form1.npy", mmap_mode="r")[0]; c = np.load(W+"/crimp.npy")[1]
for a, y, m, h, t in ((ax[1], x[int(807.8*SR):], 768, 500, "FORM 1, restored, from 13:28\nrows of 768 values = 16 records of 48"), (ax[2], c[5*SR:], 2646, 500, "CRIMP, right side, from 0:05\nrows of 2,646 values. A plain pulse of 60 ms")):
    h = min(h, len(y)//m) if m < 2000 else 140; im = np.asarray(y[:h*m]).reshape(h, m); a.imshow(im, cmap="gray", vmin=np.percentile(im, 1), vmax=np.percentile(im, 99), aspect="auto", interpolation="antialiased"); a.set_title(t, loc="left", fontsize=10); a.axis("off")
fig.tight_layout(); fig.savefig(O, dpi=100); print(sorted([(round(float(a), 1), f[:40]) for a, f in G.values()], reverse=True)[:14])
