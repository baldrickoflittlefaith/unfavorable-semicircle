"""Draws the pauses between tweets, with the doubled one at a skipped number (pauses.png). A copy of analysis/diagrams-words/pauses.py with one heading reworded. Run from the project folder:
nice python3 -B analysis/posting-page/v2/pauses.py
Reads the post times out of the tweet numbers saved in analysis/tweets/, as analysis/tweets/gaps.py does."""
import json, re, sys; sys.path.insert(0, "analysis/diagrams-words")
from style import *
ms = lambda i: (int(i) >> 22) + 1288834974657
D = [(int(re.search(r"(\d+)\s+http", x["text"])[1]), ms(x["id"])) for x in json.load(open("analysis/tweets/depth.json", encoding="utf-8"))]
N = [(int(n), ms(t)) for n, t in re.findall(r"</td><td>(\d+)</td>.*?status/(\d+)'", open("analysis/tweets/nil.html", encoding="utf-8", errors="replace").read())]
near, skip = [], []
for name, R in (("DEPTH", D), ("NIL", N)):
    R.sort(key=lambda r: r[1]); n = np.array([r[0] for r in R]); g = np.diff([r[1] / 1000 for r in R]); k = np.diff(n); usual = np.array([np.median(g[max(0, i - 15):i + 16]) for i in range(len(g))]); r = g / usual
    near += r[k == 1].tolist(); skip += r[k == 2].tolist(); print(name, "no skip", (k == 1).sum(), "one skipped", (k == 2).sum(), "range %.2f to %.2f" % (r[k == 2].min(), r[k == 2].max()))
near, skip = np.array(near), np.array(skip); print("together", len(near), len(skip), "| no skip: within 10%% of the usual %.1f%%, below 0.9 %d, 1.1 to 1.7 %d, 1.7 to 2.3 %d, above 2.3 %d" % (100 * (abs(near - 1) < .1).mean(), (near < .9).sum(), ((near >= 1.1) & (near <= 1.7)).sum(), ((near > 1.7) & (near < 2.3)).sum(), (near >= 2.3).sum()), "| one skipped: 1.8 to 2.2", ((skip > 1.8) & (skip < 2.2)).sum(), "others", np.round(np.sort(skip[(skip <= 1.8) | (skip >= 2.2)]), 2).tolist())
T = dict(N); A, B = 215, 221; have = [n for n in range(A, B + 1) if n in T]; t0 = T[A]; sec = {n: (T[n] - t0) / 1000 for n in have}; print({n: round(s, 1) for n, s in sec.items()})
f, a = canvas(10.4); X = lambda s: 60 + s / sec[B] * 880; y = 150
a.text(20, 34, "NIL 215 to 221, by the time each was posted", va="center", fontsize=27); a.plot([X(0), X(sec[B])], [y, y], color=DIM, lw=3)
for p, q in zip(have, have[1:]):
    d = sec[q] - sec[p]; two = q - p == 2; c = ORANGE if two else BLUE; a.annotate("", (X(sec[q]) - 12, y + 52), (X(sec[p]) + 12, y + 52), arrowprops=dict(arrowstyle="<->", color=c, lw=3)); a.text(X((sec[p] + sec[q]) / 2), y + 86, f"{d:.0f} seconds" if two else f"{d:.0f} s", ha="center", va="center", fontsize=25)
    if two: x = X((sec[p] + sec[q]) / 2); a.scatter([x], [y], s=520, facecolor=BG, edgecolor=ORANGE, lw=3, ls=(0, (2, 1.5)), zorder=4); a.text(x, y - 50, f"no {p + 1}", ha="center", va="center", fontsize=25, color=ORANGE)
for n in have: a.scatter([X(sec[n])], [y], s=520, color=BLUE, zorder=4); a.text(X(sec[n]), y - 50, str(n), ha="center", va="center", fontsize=25)
a.text(20, 292, "The script waited its usual time twice, once for each number", va="center", fontsize=23, color=DIM)
a.text(20, 380, "All pauses in the saved lists of NIL and DEPTH", va="center", fontsize=27); lo, hi = .4, 2.6; Z = lambda r: 40 + (r - lo) / (hi - lo) * 920; rng = np.random.default_rng(1)
for v, c, y0, title in ((near, BLUE, 500, f"No number skipped: {len(near):,} pauses"), (skip, ORANGE, 740, f"One number skipped: {len(skip)} pauses")):
    s = v[(v > lo) & (v < hi)]; a.text(20, y0 - 62, title, va="center", fontsize=25); box(a, 40, y0 - 36, 920, 130, "#17171b"); a.scatter(Z(s), y0 + 29 + rng.uniform(-52, 52, len(s)), s=16, color=c, lw=0, alpha=.75, rasterized=True); print(title, "off the scale", len(v) - len(s))
for r in (.5, 1, 1.5, 2, 2.5):
    a.text(Z(r), 868, {1: "usual", 2: "double"}.get(r, f"{r:g} ×"), ha="center", va="center", fontsize=25, color=INK if r in (1, 2) else DIM); a.plot([Z(r)] * 2, [838, 850], color=DIM, lw=2)
off = [len(v) - ((v > lo) & (v < hi)).sum() for v in (near, skip)]
a.text(20, 930, "Length of the pause, against the usual pause at that time", va="center", fontsize=23, color=DIM); a.text(20, 970, f"Each dot is one pause. Up and down means nothing. {sum(off)} longer", va="center", fontsize=23, color=DIM); a.text(20, 1006, "stops are off the scale", va="center", fontsize=23, color=DIM)
save(f, "../posting-page/v2/pauses.png")
