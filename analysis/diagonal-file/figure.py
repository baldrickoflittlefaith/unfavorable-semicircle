"""The sides of DIAGONAL's values around the 22 groups of high, high, low, one line a group.   PY -B figure.py WORK"""
from common import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
b = diagonal(); A = [22849, 28562, 36874, 42530, 48993, 55413, 61382, 67454, 73525, 79791, 85184, 91237, 97130, 103508, 109951, 116046, 122379, 129527, 135317, 141607, 148207]; q = 20
M = np.array([[b[a + i:a + i + q].mean() for i in range(-1000, 5200, q)] for a in A])
f, x = plt.subplots(figsize=(11, 4.6), facecolor="#0c0c0c"); x.set_facecolor("#0c0c0c"); m = x.imshow(M, aspect="auto", cmap="inferno", extent=(-1000, 5200, len(A) + .5, .5), interpolation="nearest"); c = f.colorbar(m); c.set_label("share of high values, by 20", color="#ddd"); c.ax.tick_params(colors="#ddd")
x.set_xlabel("values after the beginning of the group", color="#ddd"); x.set_ylabel("group", color="#ddd"); x.set_title("DIAGONAL's sound: groups of high, high, low (two thirds high) and what follows them", color="#ddd", fontsize=11); x.tick_params(colors="#ddd"); f.tight_layout(); f.savefig("groups.png", dpi=110, facecolor="#0c0c0c")
