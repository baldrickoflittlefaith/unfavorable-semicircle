"""Draws how taking one side of BRINE 0 from the other removes the hiss (two-sides.png). Run from the project folder: nice python3 -B analysis/diagrams-sound/two_sides.py
The WAV is the one in analysis/side-difference/exact.py, which measured 1.6817 for how much louder the hiss is on the left."""
import sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *
G, T0, D, R = 1.6817, 134.0, 4.0, 44100; L, Q = sound("sources/web-finds/tomasf.se/20250820222836_BRINE0.wav", T0, D); d = Q - L / G
r = lambda y: np.sqrt((y ** 2).mean()); q, on = slice(0, int(.5 * R)), slice(int(.7 * R), int(3.2 * R)); print("hiss alone, first half second: left/right %.4f; what is left %.5f of full scale; the recording %.4f, so %.0f dB louder" % ((L[q] @ Q[q]) / (Q[q] @ Q[q]), r(d[q]), r(d[on]), 20 * np.log10(r(d[on]) / r(d[q]))))
fig = plt.figure(figsize=(10, 11.6)); H = .145
for k, (y, t, c) in enumerate(((L, "Left side", INK), (Q, "Right side", INK), (d, "Right, minus the left divided by 1.68", ORANGE))):
    b = .795 - k * .205; fig.text(.02, b + H + .018, t, va="center"); ax = bare(fig.add_axes([.02, b, .96, H])); wave(ax, y, 0, D, c, 960); ax.set_xlim(0, D); ax.set_ylim(-1, 1)
ax = fig.add_axes([.02, .375, .96, .001]); ax.set_xlim(0, D); ax.set_yticks([]); ax.set_xticks([0, 1, 2, 3, 4]); ax.set_xticklabels(["2:14", "2:15", "2:16", "2:17", "2:18"]); [s.set_visible(False) for n, s in ax.spines.items() if n != "bottom"]
ax.get_xticklabels()[0].set_ha("left"); ax.get_xticklabels()[-1].set_ha("right")
n = int(.012 * R)
for k, (at, t) in enumerate(((.25, "Hiss alone"), (1.2, "With the recording"))):
    ax = bare(fig.add_axes([.02 + k * .49, .075, .47, .165])); i = int(at * R); ax.plot(Q[i:i + n], color=BLUE, lw=7); ax.plot(L[i:i + n] / G, color=INK, lw=2); ax.set_xlim(0, n); ax.set_ylim(-1, 1); fig.text(.02 + k * .49, .262, t, va="center")
fig.text(.02, .305, "Close up, 0.012 seconds each", va="center", color=DIM); fig.text(.02, .035, "White: left divided by 1.68. Blue: right", va="center"); fig.savefig(O + "two-sides.png", dpi=100)
