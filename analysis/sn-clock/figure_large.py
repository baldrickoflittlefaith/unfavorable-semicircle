"""clocks.png again, 1,000 pixels wide with larger letters.   PYTHON -B analysis/sn-clock/figure_large.py OLD.png     from the project's top folder
OLD.png is the drawing of figure.py: its two pictures of one sample are cut out of it unchanged. The counts are drawn anew from survey-BE.tsv and survey-RATE.tsv as in figure.py."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
old = plt.imread(sys.argv[1])[..., :3]; ink, dim, bg = "#f3f3f1", "#a5a5a2", "#0c0c0c"
light = (old.max(2) > .3); rows = np.flatnonzero(light[:, 25:245].mean(1) > .55); top, end = rows[0], rows[-1] + 1            # the frame of the pictures
cols = np.flatnonzero(light[top:end, :570].mean(0) > .25); cut = np.flatnonzero(np.diff(cols) > 30)[0]; boxes = (cols[0], cols[cut] + 1), (cols[cut + 1], cols[-1] + 1)
plt.rcParams.update({"font.family": ["Noto Sans", "DejaVu Sans"], "font.size": 24, "text.color": ink, "axes.labelcolor": ink}); f, ax = plt.subplots(2, 2, figsize=(10, 11.8), facecolor=bg)
for a, (l, r), t in ((ax[0, 0], boxes[0], "⊕BELT 1, 0:34.6\n14,932 values a second"), (ax[0, 1], boxes[1], "⊕BELT 1, 0:50.5\n13,290 values a second")):
    a.imshow(old[top:end, l:r], aspect="auto", interpolation="nearest"); a.set_title(t, fontsize=24, loc="left"); a.set_xlabel("36 values to a row"); a.set_xticks([]); a.set_yticks([])
for a, s, n in ((ax[1, 0], "BE", "⊕BELT"), (ax[1, 1], "RATE", "⊕RATE")):
    R = [l.split("\t") for l in open(f"analysis/sn-clock/survey-{s}.tsv")][1:]
    q = np.array([float(t[2]) for t in {(r[0], r[1], round(float(r[6]), 2)) for r in R if r[11].strip() == "1"}])
    a.hist((q + .005) % .25 - .005, np.arange(-.005, .2451, .01), color="#5aa9ff"); a.axhline(len(q) / 25, color=ink, lw=2, ls="--"); a.set_facecolor(bg); a.set_title(f"{n}: {len(q)} rates", fontsize=24, loc="left")
    a.set_xticks([0, .1, .2]); a.set_xlabel("semitones from the\nnearest quarter step"); a.tick_params(colors=dim); [a.spines[k].set_color("#555555" if k in ("left", "bottom") else bg) for k in a.spines]
ax[1, 0].set_ylabel("number of rates"); f.subplots_adjust(.1, .14, .98, .925, .2, .4); f.savefig("analysis/sn-clock/clocks.png", dpi=100, facecolor=bg); print("frame", top, end, boxes)
