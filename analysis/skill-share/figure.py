"""Envelope spectra of DELOCK and RELOCK, 300 to 1,000 Hz. Run from the project folder: ... python -B analysis/skill-share/figure.py"""
import sys; sys.path.insert(0, "analysis/skill-share")
import glob, numpy as np, envelope as v, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"text.color": "#ddd", "axes.labelcolor": "#ddd", "xtick.color": "#ccc", "ytick.color": "#ccc", "axes.edgecolor": "#555", "axes.facecolor": "#0c0c0c", "font.size": 12})
D, fs = v.sound(glob.glob("one-offs/first-channel/*DELOCK*")[0]); R, _ = v.sound(glob.glob("one-offs/second-channel/RELOCK*")[0], 60, 173); t = np.arange(len(D)) / fs
fig, ax = plt.subplots(3, 1, figsize=(11, 7), sharex=True, sharey=True, facecolor="#0c0c0c")
for a, (n, x) in zip(ax, (("DELOCK", D[:, 0]), ("DELOCK with a modulation of 4% at 67 Hz added by this project", D[:, 0] * (1 + .04 * np.sin(2 * np.pi * 67 * t))), ("RELOCK, 1:00 to 3:53", R[:, 0]))):
    e, r = v.envelope(x, fs, (300, 1000)); f, s = v.spectrum(e, r); m = (f > 50) & (f < 72); a.plot(f[m], 200 * s[m] / e.mean(), color="#6cb6ff", lw=1); a.set_title(n, loc="left", fontsize=12); a.set_ylabel("depth, %")
ax[-1].set_xlabel("changes of loudness per second (Hz)"); fig.tight_layout(); fig.savefig("analysis/skill-share/delock-relock-61.png", dpi=100, facecolor="#0c0c0c")
