"""How many blank characters stand before the poem's first letter, in each copy? One character lasts 441 samples at 44,100 a second (rate checked below).
   nice python -B analysis/poem-start/start.py FIGURE.png"""
import subprocess, sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
A = "archive-org/unfavorablesemicircle_201912/youtube2/"
def rd(f, a, t):
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a", "-af", f"atrim={a}:{a+t}", "-ac", "2", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, "f4").reshape(-1, 2)
    return y
fig, ax = plt.subplots(4, 1, figsize=(15, 13))
for k, (n, f, c, a, t) in enumerate((("FEND 12", A + "FEND 12-aHdHjDQxbOo.webm", 0, 0, 5), ("FEND 2 (alphabet)", None, 0, 0, 5), ("FOND 0 right, start (alphabet)", A + "FOND 0-3a9LSIXuKNc.webm", 1, 0, 5), ("FOND 0 right, alphabet to poem", A + "FOND 0-3a9LSIXuKNc.webm", 1, 84, 7))):
    if f is None:
        import glob; f = glob.glob(A + "FEND 2-*.webm")[0]
    y = rd(f, a, t)[:, c]; T = a + np.arange(len(y)) / 44100
    ax[k].plot(T, y, lw=.7); ax[k].set_title(n); ax[k].grid(alpha=.4); ax[k].set_xticks(np.arange(a, a + t + .1, .5))
    m = y[: len(y) // 441 * 441].reshape(-1, 441).mean(1); base = np.median(m)
    print(n, "| level of a blank %.4f" % base, "| first samples", np.round(y[[0, 50, 100, 200, 400, 800]], 3))
    big = np.flatnonzero(np.abs(m - base) > .04); g = np.split(big, np.flatnonzero(np.diff(big) > 2) + 1)
    print("   away from the blank level at", [("%.2f-%.2f s" % (a + x[0] / 100, a + (x[-1] + 1) / 100), round(float(m[x].max() if abs(m[x].max() - base) > abs(m[x].min() - base) else m[x].min()), 2)) for x in g[:12]])
plt.tight_layout(); plt.savefig(sys.argv[1])
import glob
print("exact peaks, in characters (100 a second) from the start of the sound")
def peak(f, c, at):
    y = rd(f, at - .04, .08)[:, c]; from_ = max(at - .04, 0); i = int(y.argmax()); i = min(max(i, 40), len(y) - 41); p = np.polyfit(np.arange(-40, 41), y[i - 40:i + 41], 2); return (from_ + (i - p[1] / 2 / p[0]) / 44100) * 100
F2, F12, FO = glob.glob(A + "FEND 2-*.webm")[0], A + "FEND 12-aHdHjDQxbOo.webm", A + "FOND 0-3a9LSIXuKNc.webm"
for n, f, c, L in (("FEND 12", F12, 0, (.68, 2.34, 4.70)), ("FEND 2", F2, 0, (2.35, 4.71)), ("FOND right", FO, 1, (2.35, 4.71, 87.30, 87.99, 89.65))):
    print("  ", n, [round(float(peak(f, c, t)), 2) for t in L])
y = rd(F2, 84, 6)[:, 0]; m = np.abs(y[:len(y) // 441 * 441].reshape(-1, 441)).max(1); print("   FEND 2 from 87.2 s, loudest in each 0.01 s:", np.round(m[320:400:2], 2))
y = rd(F12, 1214, 8)[:, 0]; m = np.abs(y[:len(y) // 441 * 441].reshape(-1, 441)).max(1); print("   FEND 12 sound falls silent at", 1214 + np.flatnonzero(m > .05)[-1] / 100)
