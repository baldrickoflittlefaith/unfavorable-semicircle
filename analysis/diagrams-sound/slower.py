"""Draws CLEAN's left side as one sound played slower and slower (slower.png). Run from the project folder: nice python3 -B analysis/diagrams-sound/slower.py
The stretches are those of CLEAN 0 in analysis/speed-matches/clean.txt. Each is drawn at its own height, as wide as the others."""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *
F = "archive-org/unfavorablesemicircle_201912/youtube2/♐CLEAN 0-RqJooF8SNL8.webm"; T = ((.67, 1.35, "0.7 s, at 0:01"), (2.65, 5.31, "2.7 s, at 0:03"), (10.57, 21.15, "11 s, at 0:11"), (42.23, 84.47, "42 s, at 0:42"), (725.38, 1055.20, "330 s, at 12:05"))
Q = [sound(F, a, b - a)[0] for a, b, _ in T]; print("lengths against the one before:", [round((b[1] - b[0]) / (a[1] - a[0]), 2) for a, b in zip(T, T[1:])])
for q, (a, b, t) in zip(Q, T): e = np.array([v.max() for v in np.array_split(q, 2000)]); f = np.abs(np.fft.rfft((e - e.mean()) * np.hanning(2000), 1 << 16)); k = f[1000:2000].argmax() + 1000; print("  ", t, "| the pattern comes %.1f times" % (k * 2000 / 65536))
fig = plt.figure(figsize=(10, 12.8)); fig.text(.02, .97, "The first 90 seconds, to scale", va="center"); x = sound(F, 0, 90)[0]; ax = bare(fig.add_axes([.02, .865, .96, .08])); wave(ax, x, 0, 90, INK, 960); ax.set_xlim(0, 90); m = np.abs(x).max(); ax.set_ylim(-m, m)
fig.text(.02, .832, "Each stretch drawn to the same width", va="center")
for k, (q, (a, b, t)) in enumerate(zip(Q, T)):
    y = .675 - k * .163; ax = bare(fig.add_axes([.02, y, .96, .095])); wave(ax, q, 0, 1, BLUE, 960); m = np.abs(q).max(); ax.set_xlim(0, 1); ax.set_ylim(-m, m); fig.text(.02, y + .112, t, va="center")
fig.savefig(O + "slower.png", dpi=100)
