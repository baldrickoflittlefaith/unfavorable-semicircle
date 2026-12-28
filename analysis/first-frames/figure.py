"""first-frames.png: the first six frames of eight videos.   PYTHON -B analysis/first-frames/figure.py WORK   (WORK/frames from ends.py)"""
import sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R = [("DIAGONAL, WebM", "DIAGONAL webm", ["1", "2", "3", "4", "5", "6"]), ("DIAGONAL, MP4", "DIAGONAL mp4 2023", ["1", "1 again", "2", "3", "4", "5"]), ("MOTH 4", "MOTH 4 webm", ["1", "2", "3", "4", "5", "6"]), ("MOTH 5", "MOTH 5 webm", ["1", "1 again", "2", "3", "4", "5"]),
     ("RAPID", "RAPID webm", ["1", "1 again", "2", "3", "4", "5"]), ("SLIM 2", "SLIM 2 webm", ["3", "1", "2", "2, new dots", "3", "4"]), ("BRINE 3", "BRINE 3 webm", ["1", "2 or 3", "2 or 3", "4", "5", "6 or 7"])]
fig, ax = plt.subplots(len(R), 6, figsize=(9, 12.2), facecolor="#0c0c0c")
for r, (n, f, l) in enumerate(R):
    x = np.load(f"{sys.argv[1]}/frames/{f}.npy")
    for c in range(6):
        a = ax[r, c]; a.imshow(x[c], interpolation="nearest"); a.set_xticks([]); a.set_yticks([]); a.set_xlabel(l[c], color="#ffb454" if "again" in l[c] or "new" in l[c] else "#d8d8d8", fontsize=10); [s.set_color("#666666") for s in a.spines.values()]
        if not r: a.set_title(f"frame {c}", color="#d8d8d8", fontsize=10)
    ax[r, 0].set_ylabel(n, color="#ffffff", fontsize=11)
fig.tight_layout(); fig.savefig("analysis/first-frames/first-frames.png", dpi=95, facecolor="#0c0c0c")
