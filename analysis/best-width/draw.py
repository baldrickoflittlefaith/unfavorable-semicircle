"""Figures of the method and of what it changes.   nice python3 -B analysis/best-width/draw.py   (project folder; numpy, Pillow, matplotlib)"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, "analysis/best-width")
from cases import *
OUT = "analysis/best-width/"
plt.rcParams.update({"figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "text.color": "#e8e8e8", "axes.labelcolor": "#e8e8e8", "xtick.color": "#b0b0b0", "ytick.color": "#b0b0b0", "axes.edgecolor": "#555", "font.size": 11})


def rows_apart_figure():
    """BRINE's 16 videos joined: likeness of rows 1, 10 and 40 apart, and the score that joins them."""
    joined = np.concatenate(load("brine/*.rgb"))
    curve = B.measure(joined)[0]
    widths = np.arange(539.2, 542.2, .01)
    figure, axes = plt.subplots(4, 1, figsize=(8.4, 7.2), sharex=True)
    for axis, k in zip(axes, (1, 10, 40)):
        distance = widths * k
        whole = distance.astype(int)
        axis.plot(widths, curve[whole] * (1 - distance + whole) + curve[whole + 1] * (distance - whole), color="#6fb7ff", lw=1.8)
        axis.set_title(f"Rows {k} apart" if k > 1 else "Neighboring rows", loc="left", fontsize=11)
    axes[3].plot(widths, B.score(curve, widths), color="#ffb454", lw=1.8)
    axes[3].set_title("Score of the width, all distances up to 80 rows together", loc="left", fontsize=11)
    for axis in axes:
        axis.axvline(540.699, color="#e8e8e8", lw=.8, ls=":")
        axis.spines[["top", "right"]].set_visible(False)
    axes[3].set_xlabel("Row length in frames. The dotted line is at 540.699")
    figure.supylabel("Times the usual value at other lengths", fontsize=11)
    figure.tight_layout()
    figure.savefig(OUT + "rows-apart.png", dpi=110)


def lay(colours, width, columns=None, rows=None):
    count = int(np.ceil(len(colours) / width))
    page = np.full((count, int(np.ceil(width)), 3), 12, np.uint8)
    for y in range(count):
        a, b = int(np.floor(y * width + .5)), int(np.floor((y + 1) * width + .5))
        piece = colours[a:b][:page.shape[1]]
        page[y, :len(piece)] = piece
    return page[:rows]


def pairs(cases, name):
    """Each case at two widths, side by side, stretched to the full range of brightness."""
    from PIL import Image
    strips = []
    for colours, before, after, enlarge, rows in cases:
        low, high = np.quantile(colours, [.005, .995])
        colours = ((colours - low) * 255 / max(1, high - low)).clip(0, 255)
        a, b = (lay(colours, w, rows=rows).repeat(enlarge, 0).repeat(enlarge, 1) for w in (before, after))
        height = max(len(a), len(b))
        fill = lambda p: np.vstack([p, np.full((height - len(p), p.shape[1], 3), 12, np.uint8)])
        strips.append(np.hstack([fill(a), np.full((height, 16, 3), 12, np.uint8), fill(b)]))
    width = max(s.shape[1] for s in strips)
    page = []
    for s in strips:
        page += [np.hstack([s, np.full((len(s), width - s.shape[1], 3), 12, np.uint8)]), np.full((16, width, 3), 12, np.uint8)]
    Image.fromarray(np.vstack(page[:-1])).save(OUT + name)


if __name__ == "__main__":
    rows_apart_figure()
    join = lambda pattern: np.concatenate(load(pattern))
    pairs([(join("one-offs/lock.rgb"), 197.4, 197.368, 2, None)], "lock-before-after.png")
    pairs([(join("series/clean-*.rgb"), 495.484, 495.531, 1, None)], "clean-before-after.png")
    pairs([(join("series/fond-*.rgb"), 1500, 1500.035, 1, None)], "fond-before-after.png")
    pairs([(join("one-offs/brill-49999-long.rgb"), 789.5, 789.474, 1, None)], "brill-before-after.png")
    pairs([(join("brine/0.rgb"), 540.7, 540.54, 1, None), (join("brine/8.rgb"), 540.7, 540.54, 1, None)], "brine-single-before-after.png")
    pairs([(join("series/clean-0.rgb"), 178, 495.484, 1, None)], "clean-0-before-after.png")
    pairs([(join("one-offs/form-0.rgb"), 337, 1664, 1, None)], "form-0-before-after.png")
    pairs([(join("series/breadth-0.rgb"), 888, 1214.118, 1, None)], "breadth-0-before-after.png")
    pairs([(join("one-offs/rate.rgb"), 127.8, 128, 2, None)], "rate-before-after.png")
