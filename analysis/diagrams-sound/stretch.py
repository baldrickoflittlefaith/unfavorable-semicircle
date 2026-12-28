"""Draws how NEO's sound was stretched (stretch.png), from five real pieces of it. Run from the project folder: nice python3 -B analysis/diagrams-sound/stretch.py
A new piece starts every 5,160 samples, the first at sample 1,052 (analysis/stretching/undo.txt), and overlaps the one before by 352. pair() measures how much further on in the original each one starts."""
import sys; sys.path[:0] = ["analysis/diagrams-sound", "analysis/stretching"]
from look import *; from undo import pair; from scipy.signal import butter, sosfiltfilt
S, P, OV, K, N, R = 5160, 1052, 352, 932, 5, 44100
A = K * S + P; pad = 4000
x = sound("archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐NEO.mp4", 0, (A + N * S + pad) / R + 1)[0]
y = sosfiltfilt(butter(3, [150, 9000], "band", fs=R, output="sos"), x[A - pad:A + N * S + pad]); cut = lambda k: y[pad + k * S + OV:pad + (k + 1) * S]
m = [pair(cut(k), cut(k + 1), -1150, 4128)[:2] for k in range(N - 1)]; pos = np.r_[0, np.cumsum([d for d, _ in m])]
print("each piece starts later than the one before by", [int(d) for d, _ in m], "samples; match", [round(float(q), 3) for _, q in m], "| start of the first in the video: %.2f s" % (A / R))
ms = lambda n: n / R * 1000; span = pos[-1] + S; burst = (3420, 4600)      # the burst, in samples after the first piece starts
fig = plt.figure(figsize=(10, 12.4)); fig.text(.02, .976, "Five pieces of NEO's sound, each drawn", va="center"); fig.text(.02, .944, "where it starts in the original", va="center")
def draw(ax, a, n, at):
    """n samples of the video from a, drawn from place `at`; the burst in orange"""
    t = np.arange(n) + at; w = x[a:a + n]; ax.plot(t, w, color=INK, lw=1.3); return t, w
for k in range(N):
    ax = bare(fig.add_axes([.13, .795 - k * .118, .85, .1])); t, w = draw(ax, A + k * S, S, pos[k]); g = (t >= burst[0]) & (t < burst[1]); ax.plot(t[g], w[g], color=ORANGE, lw=2); ax.set_xlim(0, span); ax.set_ylim(-1.25, 1.25)
    fig.text(.02, .845 - k * .118, str(k + 1), fontsize=30, va="center"); ax.axvline(pos[k], color=BLUE, lw=5)
ax = fig.add_axes([.13, .3, .85, .001]); ax.set_xlim(0, ms(span)); ax.set_yticks([]); ax.set_xticks([0, 50, 100]); ax.set_xticklabels(["0", "0.05", "0.1 s"]); [s.set_visible(False) for n, s in ax.spines.items() if n != "bottom"]
fig.text(.02, .215, "The video plays them one after another", va="center"); ax = bare(fig.add_axes([.02, .085, .96, .11]))
for k in range(N):
    t, w = draw(ax, A + k * S, S, k * S); o = t - k * S + pos[k]; g = (o >= burst[0]) & (o < burst[1]); ax.plot(t[g], w[g], color=ORANGE, lw=2); ax.axvline(k * S, color=BLUE, lw=5); ax.text((k + .5) * S, -1.75, str(k + 1), ha="center", va="center", fontsize=28)
ax.set_xlim(-40, N * S); ax.set_ylim(-1.25, 1.25); fig.text(.02, .018, "%.2f seconds. In the original, %.2f" % (N * S / R, span / R), va="center", color=DIM)
fig.savefig(O + "stretch.png", dpi=100)
