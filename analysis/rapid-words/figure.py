"""PY -B analysis/rapid-words/figure.py WORK : strokes.png"""
import sys, json, re, numpy as np; sys.path.insert(0, "analysis/rapid-words"); from strokes import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W = sys.argv[1]; BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#338ced", "#e76624"; plt.rcParams.update({"font.family": "Noto Sans", "font.size": 20, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": BG})
J = json.load(open(W + "/strokes.json")); t = np.array(J["t"]); x = rapid(W); c = curve(low(x), J["shape"]); E = eval(re.search(r"^starts: (.*)$", open("analysis/rapid-words/events.txt").read(), re.M)[1]); Ln = eval(re.search(r"^lengths: (.*)$", open("analysis/rapid-words/events.txt").read(), re.M)[1])
fig, ax = plt.subplots(4, 1, figsize=(10, 11), height_ratios=[1, 1, 1, 1.3], layout="constrained")
for i in range(3):
    a = ax[i]; a.plot(np.arange(len(c)) / R + 1, c, color=DIM, lw=1.2); a.vlines(t + 1, 6.6, 7.6, color=ORANGE, lw=4); a.hlines([8.6] * len(E), np.array(E) + 1, np.array(E) + 1 + Ln, color=BLUE, lw=9); a.axhline(J["bound"], color=INK, lw=.8, ls=":"); a.set_xlim(1 + 16 * i, 17 + 16 * i); a.set_ylim(0, 9.4); a.set_yticks([]); a.xaxis.set_major_formatter(lambda v, _: f"{v:.0f} s"); a.tick_params(length=0)
ax[0].set_title("Orange: strokes. Blue: events above them. Gray: the falling tone", loc="left", fontsize=20)
y = sosfiltfilt(butter(4, (80, 400), "band", fs=SR, output="sos"), x); m, tt = mean_stroke(x, t); a = ax[3]; n = len(m); u = np.arange(n) / SR - .3
for v in tt:
    i = int(v * SR)
    if i + n < len(y): a.plot(u, y[i:i + n], color=DIM, lw=.6, alpha=.35)
a.plot(u, sosfiltfilt(butter(4, 400, "low", fs=SR, output="sos"), np.pad(m, SR))[SR:-SR], color=ORANGE, lw=3); a.set_yticks([]); a.set_xlim(-.3, .3); a.xaxis.set_major_formatter(lambda v, _: f"{v:+.1f} s" if abs(v) > .01 else "0"); a.tick_params(length=0); a.set_title("All strokes laid over one another, 80 to 400 Hz, and their average", loc="left", fontsize=20)
fig.savefig("analysis/rapid-words/strokes.png", dpi=100)
