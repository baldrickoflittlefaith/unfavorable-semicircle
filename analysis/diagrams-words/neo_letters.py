"""Draws how eight real frames of NEO are eight letters (neo-letters.png). Run from the project folder:
nice python3 -B analysis/diagrams-words/neo_letters.py
Needs the archived video of NEO. The letters are checked against analysis/widths-and-delock/texts/neo.txt."""
import sys; sys.path.insert(0, "analysis/diagrams-words")
from style import *
F = frames("archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐NEO.mp4", 11); text = open("analysis/widths-and-delock/texts/neo.txt", "rb").read()
S = [np.median(x.reshape(-1, 3), 0) for x in F]; H = [(int(round(c[0] / 16)), int(round(c[1] / 16))) for c in S]; print([c.astype(int).tolist() for c in S], H)
L = [chr(16 * r + g) for r, g in H]; assert "".join(L).encode() == text[:11]; print("".join(L))
f, a = canvas(9.2); a.text(20, 34, "The first eleven frames of NEO", va="center", fontsize=27); u = 88
for i, x in enumerate(F):
    X = 20 + i * u; a.imshow(x, extent=(X, X + 78, 148, 70), interpolation="nearest", zorder=2, aspect="auto"); a.text(X + 39, 186, L[i] if L[i] != " " else "space", ha="center", va="center", fontsize=34 if L[i] != " " else 19, color=INK if L[i] != " " else DIM); a.text(X + 39, 229, str(ord(L[i])), ha="center", va="center", fontsize=23, color=DIM)
a.set_xlim(0, 1000); a.set_ylim(920, 0)
a.add_patch(plt.Rectangle((14, 64), 90, 186, fill=False, ec=ORANGE, lw=4, zorder=4)); a.plot([59, 59], [250, 282], color=ORANGE, lw=4)
a.text(20, 306, "The first frame, enlarged", va="center", fontsize=27)
a.imshow(F[0], extent=(20, 330, 650, 340), interpolation="nearest", aspect="auto"); r, g = H[0]; c = S[0].astype(int)
for y, n, v, h, col in ((376, "Red", c[0], r, (c[0], 0, 0)), (484, "Green", c[1], g, (0, c[1], 0)), (592, "Blue", c[2], None, (0, 0, c[2]))):
    box(a, 370, y - 36, 72, 72, "#%02x%02x%02x" % tuple(int(k) for k in col), DIM); a.text(462, y, f"{n} {v}", va="center", fontsize=27)
    a.text(660, y, f"÷ 16, about {h}" if h is not None else "not used", va="center", fontsize=27, color=INK if h is not None else DIM)
a.text(20, 716, "Put the two halves together", va="center", fontsize=27)
a.text(20, 788, f"{r} × 16  +  {g}  =  {16 * r + g}", va="center", fontsize=40); a.text(20, 856, f"In computer text, {16 * r + g} is the letter {L[0]}", va="center", fontsize=27)
save(f, "neo-letters.png")
