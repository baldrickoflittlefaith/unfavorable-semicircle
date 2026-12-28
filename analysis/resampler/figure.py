"""figure.py WORK: resampler_edges.png. Measured upper edges beside the calculated ones."""
import sys, os, pickle, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from transfer import *; from locus import V
W = sys.argv[1]; BG, INK, MUT, C1, C2 = "#0c0c0c", "#ffffff", "#a8a79f", "#3987e5", "#d95926"; g = np.arange(0, 1.4, .0005)
plt.rcParams.update({"font.size": 12, "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": MUT, "axes.edgecolor": "#444", "figure.facecolor": BG, "axes.facecolor": BG, "axes.spines.top": False, "axes.spines.right": False})
def got(case, j=0): z = np.load(f"{W}/{case}.npz"); c, m = z[f"video|whole|{j}|c"], dB(z[f"video|whole|{j}|m"]); return c, m - np.median(m[(c > .2) & (c < .6)])
sw = "swresample default (FFmpeg)"; c, m = pickle.load(open(W + "/brine_d.pkl", "rb"))[1][sw]["curve"][0]; m = dB(m); m = m - np.median(m[(c > .2) & (c < .6)])
P = [("LOCUS 12 and 0", *V["both"]), ("BRINE 0, four source files", *got("brine")), ("Season 15, the fire effect", *got("fire")), ("LOCK, Hearthstone.exe", *got("lock")), ("LOCK, DOOM3.exe", *got("lock", 1)), ("Our control: BRINE's text by FFmpeg", c, m)]
L = [("libresample high (Audacity to 2.0.2)", (0, (1, 1.5)), "#8f8e86", "Audacity to 2.0.2 (libresample)"), ("libsamplerate best", (0, (5, 2)), "#8f8e86", "libsamplerate, best"), (sw, "-", "#8f8e86", "FFmpeg (swresample)"), ("libsoxr best (Audacity export; SoX -v)", "-", C2, "libsoxr, best quality (Audacity's export, SoX -v)")]
fig, A = plt.subplots(2, 3, figsize=(15, 9.2), dpi=120, sharex=True, sharey=True, gridspec_kw={"hspace": .3, "wspace": .08})
for a, (t, u, y) in zip(A.flat, P):
    for n, s, col, lab in L: a.plot(g, np.maximum(dB(CURVES[n]), -60), ls=s, color=col, lw=2.4 if col == C2 else 1.5, label=lab)
    k = (u >= .78) & (u <= 1.1) & (y > -42); a.plot(u[k], y[k], "o", ms=6, color=C1, mec=BG, mew=1, label="measured"); a.set_title(t, loc="left", color=INK, fontsize=14); a.set_xlim(.78, 1.1); a.set_ylim(-42, 3); a.grid(color="#242424", lw=.8); a.set_axisbelow(True)
for a in A[1]: a.set_xlabel("pitch, as a share of half the value rate")
for a in A[:, 0]: a.set_ylabel("strength, dB")
h, l = A[0, 0].get_legend_handles_labels(); o = [4, 3, 2, 1, 0]; fig.legend([h[i] for i in o], [l[i] for i in o], loc="upper left", bbox_to_anchor=(.118, .985), ncol=3, frameon=False); fig.subplots_adjust(top=.87)
fig.savefig(os.path.dirname(os.path.abspath(__file__)) + "/resampler_edges.png", bbox_inches="tight", facecolor=BG)
