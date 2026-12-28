"""Shared by the drawings in this folder: the wiki's dark colours and large type, and a reader for sound. Not run by itself."""
import subprocess, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
BG, INK, DIM, FAINT, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#3a3a40", "#338ced", "#e76624"; O = "analysis/diagrams-sound/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "xtick.color": INK, "ytick.color": DIM, "axes.edgecolor": DIM})
def sound(path, start, seconds, rate=44100):
    """both sides, as saved, -1 to 1"""
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(start), "-i", path, "-t", str(seconds), "-map", "0:a:0", "-ac", "2", "-ar", str(rate), "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).T.astype(float)
def bare(x):
    x.set_xticks([]); x.set_yticks([]); [s.set_visible(False) for s in x.spines.values()]; return x
def wave(x, y, x0=0., x1=None, color=INK, bins=1000, **k):
    """a long wave as its highest and lowest value in each bin"""
    x1 = len(y) if x1 is None else x1; b = min(bins, len(y) // 2); e = np.linspace(0, len(y), b + 1).astype(int); t = np.linspace(x0, x1, b)
    x.fill_between(t, [y[i:j].min() for i, j in zip(e, e[1:])], [y[i:j].max() for i, j in zip(e, e[1:])], color=color, lw=.6, **k)
