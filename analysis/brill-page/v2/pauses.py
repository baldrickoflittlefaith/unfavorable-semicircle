"""Pause before and after each BRILL character against the length of its recording, with the lengths measured down to 0.001 of full height (analysis/mnat-round13/seven_youtube.txt),
which keep the quiet end of the A. Selection as in analysis/mnat-repo/first/seven_letters.py: consecutive numbers, pauses of 1 to 59 seconds, without the longest tenth. Draws pauses.png.
nice PYTHON -B analysis/brill-page/v2/pauses.py > analysis/brill-page/v2/pauses.txt"""
import csv, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
L = {w[0]: float(w[1:]) for w in open("analysis/mnat-round13/seven_youtube.txt").readline().split("|")[0].split(":", 1)[1].split()}
v = sorted((int(r["number"]), int(r["time_utc_epoch"]), r["char"]) for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "brill")
n = np.array([x[0] for x in v]); d = np.diff([x[1] for x in v]); c = np.array([x[2] for x in v]); ok = (np.diff(n) == 1) & (d > 0) & (d < 60); K = sorted(L); l = np.array([L[k] for k in K])
def mean(z): return np.array([np.sort(d[ok & (z == k)])[:int(.9 * (ok & (z == k)).sum())].mean() for k in K])
b, a = mean(c[1:]), mean(c[:-1]); s, i = np.polyfit(l, b, 1); print(len(K), "characters,", ok.sum(), "pauses; before: likeness %.3f, slope %.2f s for 1 s; after: %.3f" % (np.corrcoef(l, b)[0, 1], s, np.corrcoef(l, a)[0, 1]))
print(" ".join(f"{k}:{x:.3f}s,{y:.2f}" for x, y, k in sorted(zip(l, b, K))))
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#f3f3f1", "axes.labelcolor": "#f3f3f1", "xtick.color": "#f3f3f1", "ytick.color": "#f3f3f1", "axes.edgecolor": "#77777a", "axes.spines.top": False, "axes.spines.right": False})
f, x = plt.subplots(figsize=(10, 7), layout="constrained"); q = np.array([1.45, 2.24]); x.plot(q, s * q + i, "--", color="#a5a5a2", lw=2); x.plot(l, b, "o", ms=11, color="#338ced")
for k in "8VFXAY7G": x.annotate(k, (L[k], b[K.index(k)]), xytext=(-28 if k in "V7" else 11, -9), textcoords="offset points")
x.set(xlabel="Length of the recording, seconds", ylabel="Mean pause, seconds"); f.savefig("analysis/brill-page/v2/pauses.png", dpi=100)
