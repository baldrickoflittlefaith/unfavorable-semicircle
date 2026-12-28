"""Draws the page the poem is on (poem-page.png) and a close-up of a turn (poem-turn.png). Run from the project folder:
nice python3 -B analysis/diagrams-words/poem_page.py      (half a minute; needs FEND 12)
Reads the page from FEND 12 as analysis/poem/read_poem.py does, from one copy only. The poem's own places are in analysis/poem/letters.tsv."""
import sys; sys.path[:0] = ["analysis/diagrams-words", "analysis/sound-files"]
from style import *
from textread import values; from sparse_read import shape, read
v = values("archive-org/unfavorablesemicircle_201912/youtube2/FEND 12-aHdHjDQxbOo.webm", 0, 100, ph=.983)[0].astype(float); v = v[:np.nonzero(np.abs(v - 128) > 1.5)[0][-1] + 1]
x, _, sup, _ = read(v, shape()); t = .9899 * (32 + x) + .249                                # the numbers from analysis/poem/read_poem.txt
more = sup & (t >= 123.5) & (t <= 191.5); more[1:] &= (t[:-1] >= 123.5) & sup[:-1]; more[0] = False; place = np.cumsum(~more) - 1    # later bytes of one symbol
lead = np.flatnonzero(sup & ~more); wide = np.r_[more[1:], False]
R = [l.split("\t") for l in open("analysis/poem/letters.tsv", encoding="utf-8").read().split("\n")[1:] if l.strip()]; poem = {(int(r[1]), int(r[2])): r[5] for r in R}
page = {divmod(int(place[i]), 236): (None if wide[i] else int(round(t[i]))) for i in lead}; rest = {k: c for k, c in page.items() if k not in poem}
print("bytes", len(v), "characters", place[-1] + 1, "lines %.1f" % ((place[-1] + 1) / 236), "| poem", len(poem), "of them found here", len(set(poem) & set(page)), "| other characters", len(rest), "symbols of two bytes or more", sum(c is None for c in rest.values()), "blank share %.1f%%" % (100 - 100 * len(page) / (place[-1] + 1)))
LINES = int(np.ceil((place[-1] + 1) / 236)); S = 2.2; X0, Y0 = 20, 66; f, a = canvas((Y0 + LINES * S + 24) / 100); a.text(20, 34, "The whole page, 236 characters wide", va="center", fontsize=27)
box(a, X0, Y0, 236 * S, LINES * S, "#17171b"); P = lambda r, c: (X0 + (c + .5) * S, Y0 + (r + .5) * S)
a.scatter(*zip(*[P(*k) for k in rest]), s=5, color="#8a8a88", lw=0); a.scatter(*zip(*[P(*k) for k in poem]), s=13, color=ORANGE, lw=0, zorder=3)
T = X0 + 236 * S + 34
def note(line, words, dy=0, col=None):
    y = P(line, 0)[1]; x1 = P(line, col if col is not None else 235)[0]; a.plot([x1 + 6, T - 8], [y, y + dy], color=DIM, lw=2); a.text(T, y + dy, words, va="center", fontsize=23, linespacing=1.05)
wrap = next(i for i in range(1, len(R)) if int(R[i][2]) < int(R[i - 1][2]) - 100); L = int(R[wrap][1]); w0 = int(R[0][1]); print("wraps at poem letter", wrap, "page line", L, "".join(r[5] for r in R[max(0, wrap - 6):wrap + 4]))
note(w0 + 2, "The poem starts here,\n“By the swing …”", 26); note(L, "In “square” it runs off\nthe right edge and\ncarries on at the left", 112)
k = "".join(r[5] if len(r[5]) == 1 else "|" for r in R).index("synchronized"); m = int(R[k][1]); note(m, "“synchronized” is\nenlarged below", 0, int(R[k][2]))
note(int(R[-1][1]), "The last word, “split.”", -20, int(R[-1][2])); y = P(250, 0)[1]
a.scatter([T + 8], [y], s=90, color=ORANGE); a.text(T + 28, y, "The poem", va="center", fontsize=23); a.scatter([T + 8], [y + 42], s=40, color="#8a8a88"); a.text(T + 28, y + 42, "Random characters", va="center", fontsize=23)
save(f, "poem-page.png")
C = [(int(r[1]) * 236 + int(r[2]), r[5]) for r in R if r[5] not in "\ufffd("]      # steps back to the left; symbols caught beside the column are left out
for (p, c), (q, d) in zip(C, C[1:]):
    down, across = divmod(q - p + 100, 236); across -= 100
    if across < 0: print("moves left: line", q // 236, repr(c), "to", repr(d), "down", down, "across", across)
r0, r1, c0, c1 = m - 3, m + 14, int(R[k][2]) - 8, int(R[k][2]) + 18; u = 960 / (c1 - c0); f, a = canvas((86 + (r1 - r0) * u + 20) / 100); a.text(20, 34, "“A synchronized system”. Each ¶ is half a line end", va="center", fontsize=27)
for r in range(r0, r1):
    for c in range(c0, c1):
        X, Y = 20 + (c - c0) * u, 70 + (r - r0) * u; p = (r, c) in poem; box(a, X + 1, Y + 1, u - 2, u - 2, "#3d2212" if p else "#17171b")
        ch = poem[r, c] if p else page.get((r, c), 32)
        if ch == "<line end>": ch = "¶"
        if not isinstance(ch, str): ch = "?" if ch is None else chr(ch)
        if ch != " ": a.text(X + u / 2, Y + u / 2, ch.replace("\ufffd", "?").replace("$", r"\$"), ha="center", va="center", fontsize=25, color=INK if p else "#77777c")
save(f, "poem-turn.png")
