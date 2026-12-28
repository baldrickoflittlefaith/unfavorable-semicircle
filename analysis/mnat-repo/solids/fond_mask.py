"""FOND: are the pixels in which one colour number is missing also part of the list of squares, with that number switched off? Corner 3 is sent twice in a row and corner 1 first and last. If one of
the two has all three numbers and the other only two, those two must have the same ratio. Set before the run: median difference under half of that between other neighbours. Run: python3 fond_mask.py"""
import numpy as np
from fond_load import colours
c = colours(); g = c.reshape(-1, 6, 3); lit = g >= 12; off = g < 6; full = lit.all(2); two = (lit.sum(2) == 2) & (off.sum(2) == 1)
def test(i, j):
    d = []
    for p, q in ((i, j), (j, i)):
        for f in np.where(full[:, p] & two[:, q])[0]:
            k = lit[f, q]; a, b = g[f, p][k], g[f, q][k]; d.append(abs(np.degrees(np.arctan2(a[0], a[1]) - np.arctan2(b[0], b[1]))))
    return np.median(d), len(d)
print("median difference of the angle between the two numbers that are left, in degrees, and number of pairs")
for n, i, j in (("places 3 and 4, same corner", 2, 3), ("places 1 and 6, same corner", 0, 5), ("places 1 and 2", 0, 1), ("places 2 and 3", 1, 2), ("places 4 and 5", 3, 4), ("places 5 and 6", 4, 5), ("places 1 and 4, opposite corners", 0, 3)): print("  %-34s %.2f  %d" % (n, *test(i, j)))
p = c.reshape(228, 200, 3); on = p >= 8; code = on @ [1, 2, 4]; names = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
print("numbers switched on, all pixels:", {names[i]: int((code == i).sum()) for i in range(8)})
r = code[30:]; print("rows 31 to 228: the pixel above has the same three switches: %.3f; the pixel to the left %.3f, two to the left %.3f" % ((r[1:] == r[:-1]).mean(), (r[:, 1:] == r[:, :-1]).mean(), (r[:, 2:] == r[:, :-2]).mean()))
