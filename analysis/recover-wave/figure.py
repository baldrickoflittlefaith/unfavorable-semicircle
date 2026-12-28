"""python -B figure.py OUTFOLDER    -> wave.png: the restored wave with tone 2 on it, and the best agreement in each soundtrack"""
import sys, glob, json, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from pathlib import Path
D = Path(__file__).parent; plt.rcParams.update({"font.size": 20, "figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "text.color": "#ddd", "axes.labelcolor": "#ddd", "xtick.color": "#ddd", "ytick.color": "#ddd", "axes.edgecolor": "#777"}); O, B = "#ffb25a", "#6fb7ff"
def draw(n, K, N=1100): q = np.loadtxt(D / n, skiprows=1)[:K]; t = np.arange(N) / N; return sum(a * np.cos(2 * np.pi * k * t + p) for k, a, p in q[:, :3])
best = []; own = []
for p in glob.glob(sys.argv[1] + "/*.npz"):
    z = np.load(p); t = z["t4096_0"]; t = t[t[:, 2] > 0] if len(t) else t
    if "RECOVER" in str(z["f"]): own = [t[abs(t[:, 4] / r - 1) < .005, 2].max() for r in (400.91, 816.67)]
    elif len(t): best.append(t[:, 2].max())
b = max(v[0] for k, v in json.load(open(sys.argv[1] + "/bounds.json")).items() if k == "4096_0"); f, a = plt.subplots(2, 1, figsize=(10, 9.6)); x = np.arange(1100) / 10
a[0].plot(x, draw("wave.tsv", 45), color=O, lw=3, label="first tone"); a[0].plot(x, draw("wave2.tsv", 18), color=B, lw=2, label="second tone, same length"); a[0].legend(fontsize=16, frameon=False, loc="upper center", bbox_to_anchor=(.5, 1.17), ncol=2); a[0].set_xlabel("one repeat, in samples of the first tone"); a[0].set_yticks([]); a[0].set_xlim(0, 110)
a[1].hist(best, np.arange(.3, 1.01, .01), color="#999"); a[1].set_yscale("symlog", linthresh=5); a[1].set_yticks([0, 5, 20, 50], ["0", "5", "20", "50"]); a[1].axvline(b, color="#ddd", ls="--", lw=1.5); a[1].text(b + .005, 32, "bound", fontsize=16)
for w, c, s in zip(own, (O, B), ("first tone", "second tone")): a[1].plot([w], [1.5], "v", ms=16, color=c); a[1].text(w, 3 if w < .95 else 8, s, color=c, fontsize=16, ha="center" if w < .95 else "right")
a[1].set_xlabel("best agreement W in the short windows"); a[1].set_ylabel("soundtracks"); f.tight_layout(); f.savefig(D / "wave.png", dpi=90); print(len(best), "soundtracks with a tonal window; highest", max(best), "own", own, "bound", b)
