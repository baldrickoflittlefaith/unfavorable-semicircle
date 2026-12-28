"""golden_panels.py: which panels of GOLDEN hold a second picture on every second pixel of every second row?
If a panel is one picture, the four sets of places (even or odd row, even or odd column) are alike. If another picture is woven in, the set odd row, odd column stands out.
Input: viewer/composites/one-offs/golden.rgb, the average colour of each frame of the video. A pixel is lit if one of its colours is over 40 of 255, and pure if each of its colours is under 40 or over 215.
From the project folder: python3 -B analysis/audit/golden_panels.py > analysis/audit/golden_panels.txt"""
import numpy as np
v = np.fromfile("viewer/composites/one-offs/golden.rgb", np.uint8)[:769 * 769 * 3].reshape(769, 769, 3).astype(float)
P = {"top left": (0, 376, 0, 384), "top right": (0, 376, 386, 769), "bottom left": (386, 674, 0, 384), "bottom right": (386, 674, 386, 769), "strip": (676, 769, 0, 769)}   # as in analysis/woven-sources/common.py
print("sets: even row even column | even odd | odd even | odd odd, the places of the second picture. z: odd odd against the other three together, in standard errors")
for name, (a, b, c, d) in P.items():
    y, x = np.mgrid[a:b, c:d]; q = v[a:b, c:d]; lit = q.max(2) > 40; pure = ((q < 40) | (q > 215)).all(2); s = (y % 2) * 2 + x % 2
    def row(m, base):
        n = [int(base[s == k].sum()) for k in range(4)]; h = [int((m & base)[s == k].sum()) for k in range(4)]; p, r = h[3] / n[3], sum(h[:3]) / sum(n[:3]); t = sum(h) / sum(n)
        return " ".join(f"{i / j:.3f}" for i, j in zip(h, n)) + f"   z {(p - r) / (t * (1 - t) * (1 / n[3] + 1 / sum(n[:3]))) ** .5:+.1f}"
    print(f"{name:13s} lit, share of all      {row(lit, np.ones_like(lit))}\n{'':13s} pure, share of the lit  {row(pure, lit)}")
a, b, c, d = P["bottom left"]; y, x = np.mgrid[a:b, c:d]; q = v[a:b, c:d]; lit = q.max(2) > 40; pure = ((q < 40) | (q > 215)).all(2); code = ((q > 127) * [4, 2, 1]).sum(2); o = (y % 2 == 1) & (x % 2 == 1)
A, B = (np.bincount(code[lit & pure & m], minlength=8)[1:] for m in (o, ~o)); E = (A + B) * A.sum() / (A + B).sum(); F = (A + B) * B.sum() / (A + B).sum()
print("bottom left, the seven pure colours other than black (blue, green, cyan, red, magenta, yellow, white), shares: odd odd", (A / A.sum()).round(3), "others", (B / B.sum()).round(3), f"chi-square {((A - E) ** 2 / E).sum() + ((B - F) ** 2 / F).sum():.1f} with 6 degrees of freedom (12.6 is the 5% point)")
print("lit pixels of the bottom left that are not pure: odd odd", int((lit & ~pure & o).sum()), "others", int((lit & ~pure & ~o).sum()))
