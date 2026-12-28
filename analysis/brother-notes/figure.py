"""votes.png from cut180b.txt.   python -B figure.py"""
import re, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from pathlib import Path
D = Path(__file__).resolve().parent; L = [l for l in open(D / "cut180b.txt") if re.match(r" *\d+ \|", l)]; O = [0, 48, 2, 5, 4, 15, 45, 32, 16, 13, 1]; H = [0, 1, 2, 4, 5, 13, 15, 16, 32, 45, 48]
T = {(int(l.split("|")[0]), h): (np.nan if x == "-" else float(x)) for l in L for h, x in zip(H, l.split("|")[1].split())}; M = np.array([[T[a, b] for b in O] for a in O])
plt.rcParams.update({"font.size": 13, "figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#e6e6e6", "axes.labelcolor": "#e6e6e6", "xtick.color": "#b8b8b8", "ytick.color": "#b8b8b8", "axes.edgecolor": "#555"})
fig, ax = plt.subplots(figsize=(8, 7.4)); from matplotlib.colors import LinearSegmentedColormap as C; ax.imshow(M, cmap=C.from_list("b", ["#141414", "#4aa3ff"]), vmin=0, vmax=15)
for i in range(11):
    for j in range(11): ax.text(j, i, "" if i == j else "%d" % M[i, j], ha="center", va="center", color="#0c0c0c" if i != j and M[i, j] > 9 else "#e6e6e6")
ax.set_xticks(range(11), O); ax.set_yticks(range(11), O); ax.set_xlabel("⊕BROTHER soundtrack that begins"); ax.set_ylabel("⊕BROTHER soundtrack that ends"); ax.set_title("Tests passed of 15: does one follow the other\nat exactly 180 seconds?", loc="left", fontsize=13); plt.tight_layout(); plt.savefig(D / "votes.png", dpi=90)
