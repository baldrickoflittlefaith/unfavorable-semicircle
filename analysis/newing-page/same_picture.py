"""Do bars 4, 8 to 14 and 19 to 36 show the picture of bar 3 in all three series?  Likeness (correlation) of bar 3 with every other bar, after averaging squares of pixels.
Control: the other bar with its rows moved by every possible number of rows from 10 up. Run from the project folder: nice python3 -B analysis/newing-page/same_picture.py > analysis/newing-page/same_picture.txt"""
import numpy as np
r = lambda x, y: np.corrcoef(x.ravel(), y.ravel())[0, 1]
for n, w, s in (("rate", 128, 8), ("brother", 100, 10), ("belt", 365, 5)):
    a = np.fromfile(f"viewer/composites/columns/{n}.col", np.uint8).reshape(50, w, w).astype(float); m = w // s * s
    B = lambda x: x[:m, :m].reshape(m // s, s, m // s, s).mean((1, 3)); ref = B(a[2])
    print(f"{n}, squares of {s} x {s} pixels. Bar: likeness to bar 3 (largest with the rows moved)")
    print("  ", " ".join(f"{k}: {r(ref, B(a[k - 1])):.2f} ({max(abs(r(ref, B(np.roll(a[k - 1], g, 0)))) for g in range(10, w - 9, 5)):.2f})" for k in (2, 4, 5, 8, 14, 15, 19, 36, 37, 50)))
    if n == "brother":
        for k in (8, 9, 14, 19):
            h = (a[k - 1] > 19).astype(float); print(f"   bar {k} higher than 19: {int(h.sum())} pixels; likeness to bar 3 in squares {r(ref, B(h)):.2f} (moved: {max(abs(r(ref, B(np.roll(h, g, 0)))) for g in range(10, 91, 5)):.2f})")
        from itertools import product
        h8 = (a[7] > 19); print("   share of bar 8 above 19 where bar 3 is 38, and where it is 19:", round(h8[a[2] == 38].mean(), 3), round(h8[a[2] == 19].mean(), 3), "; if number 8 were always 38:", round((19 / 38) ** 3, 3))
