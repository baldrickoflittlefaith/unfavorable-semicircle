"""dither.png: the noise in HOLDOUT's quiet channel against the noise that Audacity adds and the nearest other kind. Reads analysis/holdout-source/dither.txt. Run from the project folder."""
import re, sys
sys.path[:0] = ["analysis/shorter-pages"]; import kit as k
t = open("analysis/holdout-source/dither.txt").read()
def row(name): return [float(v) for v in re.search(re.escape(name) + r".*?\[([^\]]*)\]", t)[1].split()][1:]      # the first share was known before the test
H, A, B = row("HOLDOUT, 25 halves"), row("Audacity (Lipshitz)  saved 1"), row("SoX low Shibata")
print("HOLDOUT ", H, "\nAudacity", A, "largest difference", round(max(abs(a - b) for a, b in zip(H, A)), 3), "\nSoX low Shibata", B, "largest difference", round(max(abs(a - b) for a, b in zip(H, B)), 3))
im, d = k.sheet(700); X = lambda i: 150 + (i - 2) * 100; Y = lambda v: 520 - (v - .2) * 900
k.words(d, 17, 44, "Share of numbers that have changed side", n=36)
for v in (.2, .3, .4, .5, .6): d.line([110, Y(v), 985, Y(v)], fill="#3a3a3a", width=2); k.words(d, 95, Y(v) + 12, f"{100 * v:.0f}%", k.DIM, 34, "rs")
d.line([(X(i + 2), Y(v)) for i, v in enumerate(B)], fill=k.DIM, width=4); d.line([(X(i + 2), Y(v)) for i, v in enumerate(A)], fill=k.ORANGE, width=6)
for i, v in enumerate(H): k.ring(d, X(i + 2), Y(v), 13, k.BLUE, 6); k.words(d, X(i + 2), 572, str(i + 2), k.DIM, 34, "ms")
k.words(d, 17, 622, "Distance between the two numbers", k.DIM, 34)
k.words(d, 17, 678, "Rings: HOLDOUT", k.BLUE, 34); k.words(d, 330, 678, "Audacity", k.ORANGE, 34); k.words(d, 530, 678, "Nearest other kind, in SoX", k.DIM, 34)
im.save("analysis/holdout-page/v2/dither.png", optimize=True)
