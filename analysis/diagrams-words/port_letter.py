"""Draws the first letter hidden in the corner of PORT, frame by frame (port-letter.png). Run from the project folder:
nice python3 -B analysis/diagrams-words/port_letter.py
Needs the archived video of PORT. Which frames are repeats comes from analysis/widths-and-delock/check/corner_words.txt (every sixth, place 4)."""
import sys; sys.path.insert(0, "analysis/diagrams-words")
from style import *
A, N = 20, 11; F = frames("archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐PORT.mp4", N, A); m = np.median(F.reshape(N, -1, 3), 1).mean(1); rep = [(A + i) % 6 == 4 for i in range(N)]
bit = ["g" if 60 < v < 200 else str(int(v > 200)) for v in m]; keep = [b for b, r in zip(bit, rep) if not r]; print(m.round(1).tolist(), bit, keep)
assert keep[0] == "g" and len(keep) == 9 and all(bit[i] == bit[i - 1] for i in range(N) if rep[i]); n = int("".join(keep[1:]), 2); print(n, chr(n)); assert chr(n) == "h"
f, a = canvas(8.6); a.text(20, 34, "Eleven frames in a row, from PORT", va="center", fontsize=27); u = 88
for i, x in enumerate(F):
    X = 20 + i * u; a.imshow(x, extent=(X, X + 78, 148, 70), interpolation="nearest", aspect="auto", zorder=2, vmin=0, vmax=255); a.add_patch(plt.Rectangle((X, 70), 78, 78, fill=False, ec=DIM, lw=2, zorder=3))
    if rep[i]: a.plot([X, X + 78], [70, 148], color=ORANGE, lw=5, zorder=4); a.plot([X, X + 78], [148, 70], color=ORANGE, lw=5, zorder=4)
a.text(20, 184, "Crossed out by us: repeats of the frame before", va="center", fontsize=23, color=DIM)
a.text(20, 262, "Without the repeats", va="center", fontsize=27); K = [i for i in range(N) if not rep[i]]; w = 106
for j, i in enumerate(K):
    X = 20 + j * w; a.imshow(F[i], extent=(X, X + 94, 390, 296), interpolation="nearest", aspect="auto", zorder=2); a.add_patch(plt.Rectangle((X, 296), 94, 94, fill=False, ec=DIM, lw=2, zorder=3)); c = X + 47
    if j == 0: a.text(c, 428, "start", ha="center", va="center", fontsize=23, color=DIM); continue
    on = bit[i] == "1"; a.text(c, 430, bit[i], ha="center", va="center", fontsize=36, color=ORANGE if on else INK); a.text(c, 520, str(2 ** (8 - j)), ha="center", va="center", fontsize=27, color=ORANGE if on else "#77777c")
a.text(20, 476, "What each place is worth", va="center", fontsize=23, color=DIM); a.set_xlim(0, 1000); a.set_ylim(860, 0)
a.text(20, 610, "Add up the places that are white", va="center", fontsize=27)
a.text(20, 684, " + ".join(str(2 ** (8 - j)) for j, i in enumerate(K) if j and bit[i] == "1") + f"  =  {n}", va="center", fontsize=40, color=INK); a.text(20, 752, f"In computer text, {n} is the letter {chr(n)}", va="center", fontsize=27)
a.text(20, 820, "The next letters are e, l, p, a space, m and e", va="center", fontsize=23, color=DIM)
save(f, "port-letter.png")
