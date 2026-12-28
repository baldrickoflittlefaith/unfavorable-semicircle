"""brothers.png: where the samples of RATE stand in the soundtracks of BROTHER and BELT.   python -B figures.py   (needs elsewhere.tsv)"""
import csv, collections, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from pathlib import Path; D = Path(__file__).resolve().parent
R = list(csv.DictReader(open(D / "elsewhere.tsv"), delimiter="\t")); b = collections.defaultdict(float)
for r in R:
    if r["kind"] == "other" or r["direction"] == "backwards": b[r["sample"]] = max(b[r["sample"]], float(r["likeness"]))
T = collections.defaultdict(float)
for r in R:
    k = (r["kind"], r["soundtrack"].split("-")[0].replace(".mp4", "").replace("⊕ ", "⊕").strip() if r["kind"] == "channel" else "other channels"); T[k] = max(T[k], float(r["likeness"]) / b[r["sample"]]) if r["direction"] == "forwards" else T[k]
plt.rcParams.update({"font.size": 12, "figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#e6e6e6", "axes.labelcolor": "#e6e6e6", "xtick.color": "#b8b8b8", "ytick.color": "#b8b8b8", "axes.edgecolor": "#555"})
k = sorted(T, key=lambda q: T[q]); fig, ax = plt.subplots(figsize=(10, 7.5)); ax.barh([q[1] for q in k], [T[q] for q in k], color=["#4aa3ff" if T[q] > 1.25 else "#777777" for q in k], height=.7); ax.axvline(1.25, color="#ff9d3c", lw=1); ax.set_xlabel("Best likeness of six samples of ⊕RATE, divided by the highest value\nof the comparisons that should fail. The line is the mark"); [ax.spines[w].set_visible(False) for w in ("top", "right")]; plt.tight_layout(); plt.savefig(D / "brothers.png", dpi=90)
