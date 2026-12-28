"""draw.py PACKAGE : draws points-and-package.png for a dark page and a phone, from reconstruction-44100.wav, points.tsv and the public Blueprint package named in CHECKS.txt.
It replaces the picture that sound.py makes. No value is changed; the place in the package is the one where bytes 4,590 to 4,860 of the sound fit best."""
import sys, os, wave, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
D = os.path.dirname(os.path.abspath(__file__)) + "/"
w = wave.open(D + "reconstruction-44100.wav"); x = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, 2) / 32768
P = np.array([float(l.split("\t")[1]) for l in open(D + "points.tsv") if l[0].isdigit()]); b = np.fromfile(sys.argv[1], "i1").astype(float)
i = np.arange(4590, 4860); q = P[i]; ok = np.isfinite(q)
r = [np.corrcoef(q[ok], b[s + np.flatnonzero(ok)])[0, 1] if b[s:s + 270].std() > 1 else 0 for s in range(len(b) - 270)]; S = int(np.argmax(r)); print("place in the package: %d; likeness %.3f" % (S, r[S]))
L = 44106.16 / 35.28; AL = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "; HEARD = set("abcdefghiklmnopqrstuvwyzABFHISTVW ")
plt.rcParams.update({"font.size": 23, "text.color": "#eee", "axes.labelcolor": "#eee", "xtick.color": "#ccc", "ytick.color": "#ccc", "axes.edgecolor": "#555", "axes.facecolor": "#0c0c0c", "figure.facecolor": "#0c0c0c"})
fig, ax = plt.subplots(2, 1, figsize=(10, 10.5)); k = np.arange(len(x)) / L
for c, col, off in ((0, "#ff8a3c", 0), (1, "#5aa9ff", -1.6)): ax[0].plot(k, x[:, c] + off, color=col, lw=.6)
for n, a in enumerate(AL):
    if a not in HEARD: ax[0].axvspan(n, n + 1, color="#3a3a3a", lw=0)
ax[0].set_xlim(0, 53); ax[0].set_ylim(-2.6, 1.25); ax[0].set_yticks([0, -1.6], ["left", "right"]); ax[0].set_xticks([AL.index(a) + .5 for a in "ahsAFSZ"], list("ahsAFSZ")); ax[0].set_title("The long sound, by character", fontsize=25)
ax[1].plot(i - i[0], b[S:S + 270], color="#ff8a3c", lw=1.6); ax[1].plot(i - i[0], q, ".", color="#5aa9ff", ms=9); ax[1].set_title("Line: public Blueprint. Dots: HOLDOUT", fontsize=25); ax[1].set_xlabel("place, one byte a step"); ax[1].set_ylabel("value of the byte")
plt.tight_layout(); plt.savefig(D + "points-and-package.png", dpi=100, facecolor="#0c0c0c")
