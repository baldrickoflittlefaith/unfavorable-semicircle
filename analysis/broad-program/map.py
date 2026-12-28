"""map.py VIDEO FOLDER : draws which file of Silverlight plays when (cover.tsv), and writes 5 s of BROAD followed by the same bytes played by this project."""
import csv, subprocess, sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 12, "text.color": "#e6e6e6", "axes.labelcolor": "#e6e6e6", "xtick.color": "#e6e6e6", "ytick.color": "#e6e6e6", "axes.edgecolor": "#666", "figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c"})
N = [("coreDLL", "agcore.dll", "#58a6ff"), ("System.WindowsDLL", "System.Windows.dll", "#f0883e"), ("silverlightconfigurationuiDLL", "Silverlight.ConfigurationUI.dll", "#56d364"), ("systemruntimeserializationDLL", "System.Runtime.Serialization.dll", "#d2a8ff")]
L = [r for r in csv.reader(open("analysis/broad-program/cover.tsv"), delimiter="\t") if r and r[0][0].isdigit()]
fig, ax = plt.subplots(figsize=(10, 3.4))
for k, (f, n, c) in enumerate(N):
    ax.broken_barh([(float(r[0])/60, max(float(r[1])-float(r[0]), 1)/60) for r in L if r[3] == f], (3-k-.35, .7), color=c)
ax.set_yticks([3, 2, 1, 0], [n for _, n, _ in N]); ax.set_xlim(0, 53.31); ax.set_ylim(-.6, 3.6); ax.set_xlabel("minutes of BROAD's sound"); [ax.spines[s].set_visible(False) for s in ("top", "right")]
plt.tight_layout(); plt.savefig("analysis/broad-program/map.png", dpi=110)
sr = 44100; R = 4419.19; r = next(r for r in L if r[0].startswith("1873.5")); t = 1900.0; p = float(r[4])+(t-float(r[0]))*R; b = np.fromfile(f"{sys.argv[2]}/coreDLL", "u1").astype(float)-128
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-t", "5", "-i", sys.argv[1], "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float); y = np.interp(p+np.arange(5*sr)*R/sr, np.arange(len(b)), b); y -= y.mean(); x = x/x.std()*.06; y = y/y.std()*.06
w = np.clip(np.r_[x, np.zeros(sr//2), y], -1, 1); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-b:a", "128k", "analysis/broad-program/broad-then-file.mp3"], input=w.astype("<f4").tobytes())
n = min(len(x), len(y)); print("likeness as cut", max(np.corrcoef(x[300:n-300], y[300+k:n-300+k])[0, 1] for k in range(-300, 301, 10)))
