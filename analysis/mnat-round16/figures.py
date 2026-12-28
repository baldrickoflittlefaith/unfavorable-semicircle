"""Draws texts.png and rate-parts.png.   usage: PY -B figures.py WORK   (WORK as for texts.py)"""
import os, sys; os.environ["OMP_NUM_THREADS"] = "1"; import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; plt.rcParams.update({"figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#eeeeee", "axes.labelcolor": "#cccccc", "axes.titlecolor": "#eeeeee", "xtick.color": "#cccccc", "ytick.color": "#cccccc", "axes.edgecolor": "#555555", "font.size": 17, "axes.spines.top": False, "axes.spines.right": False})
W = sys.argv[1]; src = open("texts.py").read(); G = dict(__file__=os.path.abspath("texts.py")); exec(src[:src.index("print(len(runs)")], G); read, F, N, RATE = G["read"], G["F"], G["N"], G["RATE"]; C = 15963296; o = np.arange(-40, 41)
def row(T, C, s, ph):
    M = []
    for t in T:
        x = read(t, N, ph)[::s] * s; p = int(round(C + s * RATE * t)) - (0 if s > 0 else N); M.append([(lambda d: d @ x / np.sqrt((x @ x) * (d @ d)))(np.diff(F[p + e:p + e + N + 1])) for e in o])
    return np.mean(M, 0)
f, a = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
for ax, (lab, T, c, s, ph) in zip(a, (("Script, played forward from 7:01.0 to 7:20.5", np.arange(421.1, 440, .4), C, 1, 0), ("The same script, played backward from 12:06.5 to 12:26.0", np.arange(726.6, 745.5, .4), 21798320, -1, .75))):
    v = row(T, c, s, ph); print(lab, "| likeness by shift, middle and highest elsewhere:", o[v.argmax()], round(v.max(), 3), round(np.delete(v, range(36, 45)).max(), 3)); ax.bar(o, v, color=np.where(abs(o) <= 1, "#d95f02", "#7a8794"), width=.8); ax.set_title(lab, fontsize=18, loc="left"); ax.set_ylabel("Likeness")
a[1].set_xlabel("Shift of the text against the calculated place, in characters"); plt.tight_layout(); plt.savefig("texts.png", dpi=100); plt.close()
src = open("rate16.py").read(); G = dict(__file__=os.path.abspath("rate16.py")); exec(src[:src.index("lev =")], G); A, SR = G["A"], G["SR"]; from scipy import signal; x = signal.sosfiltfilt(signal.butter(4, 150, "high", fs=SR, output="sos"), A[:, 0])
f, a = plt.subplots(3, 1, figsize=(10, 8), sharex=True, sharey=True)
for ax, (lab, lag, c) in zip(a, (("Itself 17.605 seconds later", 17.60485, "#1b9e77"), ("Itself 4.011 seconds later", 4.01069, "#d95f02"), ("Itself 3.241 seconds later", 3.2408, "#7570b3"))):
    k = int(round(lag * SR)); w = 4 * SR; T = np.arange(0, 546 - 4 - lag, 2); v = [x[int(t * SR):int(t * SR) + w] @ x[int(t * SR) + k:int(t * SR) + k + w] / np.sqrt((x[int(t * SR):int(t * SR) + w] ** 2).sum() * (x[int(t * SR) + k:int(t * SR) + k + w] ** 2).sum() + 1e-9) for t in T]; ax.fill_between(T, v, color=c, step="mid"); ax.set_title(lab, fontsize=18, loc="left"); ax.set_ylabel("Likeness"); ax.set_ylim(0, 1)
a[2].set_xticks([0, 60, 120, 180, 240, 300, 360, 420, 480, 540], [f"{t // 60}:00" for t in range(0, 541, 60)]); a[2].set_xlabel("Time in RATE"); plt.tight_layout(); plt.savefig("rate-parts.png", dpi=100)
