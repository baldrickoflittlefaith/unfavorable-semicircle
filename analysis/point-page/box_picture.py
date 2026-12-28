"""The picture of the small box of POINT to which small faces 4,497 to 4,512 belong.   nice PYTHON -B analysis/point-page/box_picture.py > analysis/point-page/box_picture.txt      Makes box.png
Left: all colours of the series, red across and green up, and the place of the box. Right: a diagram, not to scale, of its six sides unfolded; the neighbours come from the calculated surface, the 16 equal points from sixteen_left.txt (S2). Colours of the drawing are ours."""
import sys, numpy as np; sys.path[:0] = ["analysis/shorter-pages", "analysis/point-source"]
from kit import *; from faces import load
X = load(); ok = np.isfinite(X[:, 0]); six = [53, 125, 280, 281, 282, 283]; Q = X[:2667 * 96].reshape(-1, 16, 6, 3)[:, :, [0, 1, 2, 4]][six]; P = Q.reshape(-1, 3)
print("larger faces, counted from 1", [s + 1 for s in six], "; clips", {s + 1: [s * 96 // 44, (s * 96 + 95) // 44] for s in six}, "; red, green, blue from", P.min(0).tolist(), "to", P.max(0).tolist(), "; size", np.ptp(P, 0).tolist())
a = X[281 * 96:282 * 96]; print("the 282nd: colors", 281 * 96, "to", 282 * 96 - 1, "; begins with color", 281 * 96 % 44 + 1, "of clip", 281 * 96 // 44, ", ends with color", (282 * 96 - 1) % 44 + 1, "of clip", (282 * 96 - 1) // 44, "; from", a.min(0).tolist(), "to", a.max(0).tolist())
im, d = sheet(760); words(d, 20, 48, "All colors of POINT", INK, 38); 
H = np.histogram2d(X[ok, 1], X[ok, 0], bins=(np.arange(0, 241, 1), np.arange(0, 241, 1)))[0]; im.paste(Image.fromarray(np.stack([(np.minimum(np.sqrt(H) / 5, 1) * v + 12).astype(np.uint8) for v in (90, 160, 235)], 2)[::-1]).resize((480, 480), Image.BICUBIC), (10, 90))
x, y = 10 + P[:, 0].mean() * 2, 90 + 480 - P[:, 1].mean() * 2; ring(d, x, y, 26, ORANGE, 5); words(d, 20, 620, "Across: red. Up: green", DIM, 34); words(d, 20, 672, "Ring: the box", ORANGE, 34)
S = 112; X0, Y0 = 632, 250      # the box unfolded: the 282nd in the middle, its four neighbours round it, the side opposite at the right end
for name, a, b in ((282, 0, 0), (54, 0, -1), (126, 0, 1), (283, -1, 0), (284, 1, 0), (281, 2, 0)):
    x, y = X0 + a * S, Y0 + b * S; me = name == 282; c = ORANGE if me else BLUE; d.rectangle([x, y, x + S, y + S], fill="#7a3a12" if me else "#17324d")
    for k in range(5): d.line([x + k * S / 4, y, x + k * S / 4, y + S], fill=c, width=2); d.line([x, y + k * S / 4, x + S, y + k * S / 4], fill=c, width=2)
    d.rectangle([x, y, x + S, y + S], outline=c, width=5); words(d, x + S / 2, y + S / 2, str(name), INK, 38, "mm")
for k in range(16): q = k % 4 * S / 4; x, y = ((q, 0), (S, q), (S - q, S), (0, S - q))[k // 4]; d.ellipse([X0 + x - 7, Y0 + y - 7, X0 + x + 7, Y0 + y + 7], fill=INK)
words(d, 520, 48, "The box, unfolded", INK, 38); words(d, 520, 520, "Number: place in the list", DIM, 34); words(d, 520, 572, "Orange: the 16 small faces", ORANGE, 34); words(d, 520, 624, "White: 16 points, each with", INK, 34); words(d, 520, 668, "exactly a neighbor's color", INK, 34); im.save("analysis/point-page/box.png", optimize=True); print("box.png", im.size)
