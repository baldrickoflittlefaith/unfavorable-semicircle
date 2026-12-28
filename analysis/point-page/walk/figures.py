"""Three pictures of the POINT page.   nice PYTHON -B analysis/point-page/walk/figures.py FOLDER_WITH_POINT.pgm
join.png: three clips, the faces that run across them, and one larger face. losses.png: which numbers are saved, known from the picture, missing, and never sent. program-picture.png: POINT.pgm as the program writes it."""
import sys, numpy as np; sys.path[:0] = ["analysis/shorter-pages", "analysis/point-source"]
from kit import *; from faces import load
O = "analysis/point-page/walk/"; X = load(); keep = lambda im, n: (im.save(O + n, optimize=True), print(n, im.size)); PINK = "#ff4f7b"; GREY = "#5a5a58"
im, d = sheet(560); A = X[3600 * 44:3603 * 44].astype(int); x = lambda k: 20 + k * 7.27; mid = lambda a, b, y, t, c, n=34: d.text(((a + b) / 2, y), t, font=font(n), fill=c, anchor="mm")
words(d, 20, 44, "Three clips in a row, 44 colors each", INK, 38)
for c in range(3): a, b = x(44 * c), x(44 * c + 44) - 5; mid(a, b, 90, f"POINT {3600 + c}", DIM); d.line([a, 116, b, 116], fill=DIM, width=4)
for k in range(132): d.rectangle([x(k), 128, x(k + 1) - 1, 208], fill=tuple(A[k]))
for c in (1, 2): d.line([x(44 * c) - 2, 108, x(44 * c) - 2, 292], fill=INK, width=4)
for g in range(22):
    over = any(6 * g < 44 * c < 6 * g + 6 for c in (1, 2)); d.rectangle([x(6 * g) + 1, 224, x(6 * g + 6) - 4, 280], fill=ORANGE if over else "#2d6fb8")
words(d, 20, 330, "Each block is one small face, six colors.", BLUE, 34); words(d, 20, 376, "Orange: begins in one clip, ends in the next.", ORANGE, 34)
d.rectangle([x(0) + 1, 410, x(96) - 4, 480], fill="#1c1c1b", outline=GREEN, width=4); mid(x(0), x(96), 445, "one larger face, 16 small ones", GREEN); d.line([x(132), 410, x(96) + 1, 410, x(96) + 1, 480, x(132), 480], fill=GREY, width=4); mid(x(96), x(132), 445, "the next", DIM)
words(d, 20, 532, "The clips are pieces of one long list.", INK, 34); keep(im, "join.png")

miss = [n for n in range(5819) if np.isnan(X[n * 44, 0])]; im, d = sheet(700); words(d, 20, 44, "The numbers of POINT", INK, 38)
def bar(y, a, b, h, few):
    p = lambda n: 20 + (n - a) / (b - a) * 960
    for u, v, c in ((0, 2562, "#8a8a88"), (2562, 5819, BLUE)):
        if v > a: d.rectangle([p(max(u, a)), y, p(v), y + h], fill=c)
    for m in miss:
        if m >= a: d.rectangle([p(m) - (1 if few else 2), y - 14, max(p(m) + 2, p(m + 1)), y + h], fill=ORANGE)
    d.rectangle([p(5819), y - (0 if few else 14), p(5830), y + h], fill=PINK); return p
p = bar(100, 0, 5830, 80, False)
for n, a in ((0, "lm"), (2562, "mm"), (5829, "rm")): d.text((p(n), 212), str(n), font=font(34), fill=DIM, anchor=a)
words(d, 20, 290, "The last 30, enlarged", INK, 38); p = bar(320, 5800, 5830, 80, True)
for n in range(5801, 5830): d.line([p(n), 320, p(n), 400], fill=BG, width=3)
for n in (5800, 5818, 5829): d.text((p(n + .5), 430), str(n), font=font(34), fill=DIM, anchor="lm" if n == 5800 else "rm" if n == 5829 else "mm")
for k, (c, t) in enumerate((("#8a8a88", "Colors known from the community's picture"), (BLUE, "Clip saved"), (ORANGE, f"Missing: {len(miss)} numbers"), (PINK, "Never seen: about 11, calculated"))): y = 482 + k * 54; d.rectangle([20, y, 56, y + 36], fill=c); words(d, 74, y + 31, t, INK, 34)
keep(im, "losses.png")
im = Image.open(sys.argv[1] + "/POINT.pgm").convert("RGB"); keep(im, "program-picture.png")
