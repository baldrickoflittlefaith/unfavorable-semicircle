"""Draws how DEPTH cuts up its recording (depth-cuts.png). Run from the project folder: nice python3 -B analysis/diagrams-sound/depth_cuts.py
The uncut recording is the one under BRINE 8's hiss, taken out by clean_brine.py. Under it are the first DEPTH clips that play sounds 54, 39 and 34 (analysis/depth/sounds.tsv), from the joined video.
Their places are found by laying each clip over the recording. The cut length, 99,328 samples at 44,100 a second, and the step, 101,529, are those of analysis/depth-elsewhere/join.py; the clips' ends are checked here."""
import sys, glob, csv; sys.path[:0] = ["analysis/diagrams-sound", "analysis/depth-elsewhere"]
from look import *; from clean_brine import st, ist, rest, R; from scipy.signal import butter, sosfiltfilt, fftconvolve
LONG, KEEP, STEP, T0, T1 = "one-offs/twitter/depth-joined/DEPTH concat full length-k77jUxAMAo0.mp4", 99328 / 44100, 101529 / 44100, 99.0, 106.2; rows = lambda f: list(csv.DictReader(open("analysis/depth/" + f), delimiter="\t"))
x = sound(glob.glob("brine/BRINE 8-*")[0], 0, 185, R); y = ist(rest(st(x[0]), st(x[1]))[0], x.shape[1]); band = lambda v: sosfiltfilt(butter(3, [100, 1700], "band", fs=R, output="sos"), v); Y = band(y)
first = {int(r["sound"]): r["first_in_DEPTH"] for r in rows("sounds.tsv")}; at = {r["depth_number"]: float(r["start_seconds"]) for r in rows("clips.tsv") if r["file"] == "long"}
cor = lambda a, b: (a @ b) / np.sqrt((a @ a) * (b @ b)); C = []
for k, s in enumerate((54, 39, 34)):
    q = band(sound(LONG, at[first[s]] - .5, 3.6, R)[0]); g = 99.238 + k * STEP; i = lambda t: int(round(t * R)); v = q[i(.9):i(2.3)]; w = Y[i(98):i(107)]; n = np.sqrt(np.maximum(fftconvolve(w ** 2, np.ones(len(v)), "valid"), 1e-9) * (v @ v)); c = fftconvolve(w, v[::-1], "valid") / n; j = int(c.argmax()); z = 98 + j / R - .9     # z: where the piece of video would start in the recording
    m = lambda a, b: cor(q[i(a - z):i(b - z)], Y[i(a):i(b)]); print("DEPTH", first[s], "sound", s, "match %.3f | cut from %.3f to %.3f | match in its first 0.05 s %.2f, last 0.05 s %.2f, in the 0.05 s before %.2f, after %.2f" % (c[j], g, g + KEEP, m(g, g + .05), m(g + KEEP - .05, g + KEEP), m(g - .05, g), m(g + KEEP, g + KEEP + .05)))
    u = q[i(g - z):i(g + KEEP - z)]; r = Y[i(g):i(min(g + KEEP, 105.49))]; C.append((first[s], g, u * (u[:len(r)] @ r) / (u[:len(r)] @ u[:len(r)])))
i = lambda t: int(round(t * R)); A = 1.05 * np.abs(Y[i(T0):i(105.45)]).max(); fig = plt.figure(figsize=(10, 11.4))
def strip(b, h, a, z): ax = bare(fig.add_axes([.02, b, .96, h])); ax.set_xlim(a, z); ax.set_ylim(-A, A); return ax
def lost(ax):
    for k in (0, 1): ax.axvspan(C[k][1] + KEEP, C[k + 1][1], color=ORANGE, lw=0)
fig.text(.02, .97, "The recording, 6.5 seconds of it", va="center"); ax = strip(.79, .155, T0, T1); lost(ax); wave(ax, Y[i(T0):i(105.49)], T0, 105.49, INK, 900)
fig.text(.02, .745, "Three DEPTH videos, each 2.25 seconds of it", va="center"); ax = strip(.565, .155, T0, T1)
for n, g, u in C: wave(ax, u, g, g + KEEP, BLUE, 300); fig.text(.02 + .96 * (g + KEEP / 2 - T0) / (T1 - T0), .54, "DEPTH " + n, ha="center", va="center")
a, z = C[2][1] - .2, C[2][1] + .15; fig.text(.02, .455, "Close up of the second join, a third of a second", va="center")
A *= .5; ax = strip(.26, .165, a, z); lost(ax); t = np.arange(i(a), i(z)) / R; ax.plot(t, Y[i(a):i(z)], color=INK, lw=2.5)
ax = strip(.075, .165, a, z)
for n, g, u in C[1:]: ax.plot(g + np.arange(len(u)) / R, u, color=BLUE, lw=2.5)
f = lambda t: .02 + .96 * (t - a) / (z - a); m = f(C[2][1] - .025); fig.text(m - .09, .035, "DEPTH 43 ends", ha="right", va="center"); fig.text(m + .09, .035, "DEPTH 37 starts", va="center"); fig.text(m, .158, "lost", ha="center", va="center", color=ORANGE); fig.savefig(O + "depth-cuts.png", dpi=100)
