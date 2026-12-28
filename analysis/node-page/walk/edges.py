"""How sharp are the edges of the parts of NODE's picture?  At each border between two rows (or columns) the likeness of the smoothed pixels on both sides, inside the part's width, is compared with that at the borders near it.
   nice python3 -B analysis/node-page/walk/edges.py > analysis/node-page/walk/edges.txt       (project folder; numpy, PIL)"""
import numpy as np
from PIL import Image
P = np.asarray(Image.open("analysis/widths-and-delock/pictures/node-699.png").convert("RGB")).astype(float)
def step(A, k, lo, hi, w=3):   # mean difference in levels between the averages of 3 rows on both sides of border k (after row k), in blocks of 6 columns
    a = A[k - w:k, lo:hi].mean(0); b = A[k:k + w, lo:hi].mean(0); m = (hi - lo) // 6 * 6; f = lambda x: x[:m].reshape(-1, 6, 3).mean(1); return np.abs(f(a) - f(b)).mean()
T = P.transpose(1, 0, 2)
for name, A, lo, hi, at in (("part 3, lower edge", P, 172, 270, 104), ("part 3, left edge", T, 0, 104, 172), ("part 3, right edge", T, 0, 104, 270), ("part 4, upper edge", P, 514, 583, 105), ("part 4, left edge", T, 105, 193, 514), ("part 4, right edge", T, 105, 193, 583),
    ("parts 4 and 5, border", P, 514, 583, 193), ("part 5, left edge", T, 193, 261, 498), ("part 5, right edge", T, 193, 261, 584), ("band 6, upper edge", P, 0, 699, 261), ("rectangle 2, upper edge", P, 9, 52, 15), ("rectangle 2, left edge", T, 15, 58, 9), ("rectangle 2, right edge", T, 15, 58, 52)):
    s = {k: step(A, k, lo, hi) for k in range(max(3, at - 25), min(len(A) - 3, at + 26))}; best = max(range(at - 5, at + 6), key=s.get); far = [v for k, v in s.items() if abs(k - best) > 5]
    print(f"{name}: strongest step within 5 of the given place after line {best} (given {at}), {s[best]:.0f} levels; elsewhere within 25 lines: middle {np.median(far):.0f}, highest {max(far):.0f}")
print("\nBand 6: likeness of the two sides at each border from row 250 to 275, whole width, blocks of 6 columns, averages of 3 rows")
f = lambda x: x[:696].reshape(-1, 6, 3).mean(1).ravel()
print("  ", " ".join(f"{k}:{np.corrcoef(f(P[k-3:k].mean(0)), f(P[k:k+3].mean(0)))[0, 1]:.2f}" for k in range(250, 276)))
print("\nAll borders between columns, rows 1 to 261, the ten strongest:", sorted(((round(step(T, k, 0, 261), 1), k) for k in range(3, 696)), reverse=True)[:14])
print("All borders between rows, the ten strongest:", sorted(((round(step(P, k, 0, 699), 1), k) for k in range(3, 296)), reverse=True)[:10])
