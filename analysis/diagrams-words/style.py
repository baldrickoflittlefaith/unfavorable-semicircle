"""Colours, type and small helpers shared by the drawings in this folder. It draws nothing by itself."""
import datetime, subprocess, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
BG, INK, DIM, FAINT, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#3a3a40", "#338ced", "#e76624"; O = "analysis/diagrams-words/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "xtick.color": INK, "ytick.color": DIM, "axes.edgecolor": DIM})
def canvas(h, w=10):
    """a figure whose one axes covers it all, measured in pixels from the top left"""
    f = plt.figure(figsize=(w, h)); a = f.add_axes([0, 0, 1, 1]); a.set_xlim(0, w * 100); a.set_ylim(h * 100, 0); a.axis("off"); return f, a
def save(f, name): f.savefig(O + name, dpi=100, pil_kwargs={"optimize": True}); plt.close(f); print("wrote", O + name)
def frames(path, n, start=0):
    """n whole frames of a 50 x 50 video, as they decode, from frame number start"""
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", path, "-map", "0:v:0", "-fps_mode", "passthrough", "-frames:v", str(start + n), "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, 50, 50, 3)[start:start + n]
def box(a, x, y, w, h, fill, edge=None, lw=2): a.add_patch(plt.Rectangle((x, y), w, h, fc=fill, ec=edge or fill, lw=lw))
def year(d): d = datetime.date.fromisoformat(d); return d.year + (d.timetuple().tm_yday - 1) / (366 if d.year % 4 == 0 else 365)
