"""Where the likeness of rows nearly ties (GOLDEN 769 or 770, REVI 31 or 32, RAPID 499 or 500): do upright edges stand upright? An upright edge that crosses many rows
is a column where the colour changes strongly from one pixel to the next in most rows. At a wrong width it is spread over many columns.
Printed for each width: the largest column mean of the change from pixel to pixel, divided by the middle of all columns, and its column.
Run from the project folder: nice python3 -I analysis/true-sizes-page/edges.py > analysis/true-sizes-page/edges.txt"""
import numpy as np
rgb = lambda n: np.fromfile(f"viewer/composites/one-offs/{n}.rgb", np.uint8).reshape(-1, 3).astype(float).mean(1)
def test(a, w):
    m = a[:len(a) // w * w].reshape(-1, w); e = np.abs(np.diff(m, axis=1)).mean(0); i = int(np.argmax(e)); return e[i] / np.median(e), i + 1
def once(a, x):
    d = np.r_[False, np.abs(np.diff(x.astype(int), axis=0)).max(1) > 1]; R = [np.r_[False, np.diff(np.floor(np.arange(len(x)) * 25 / 30 + p + 1e-9).astype(int)) == 0] for p in np.arange(0, 1, 1 / 60)]; return a[~min(R, key=lambda r: d[r].sum())]
rv = np.fromfile("viewer/composites/one-offs/revi.rgb", np.uint8).reshape(-1, 3)
for n, a, W in (("GOLDEN", rgb("golden"), range(765, 774)), ("RAPID", rgb("rapid")[1:], range(497, 504)), ("REVI", once(rgb("revi"), rv), range(29, 36))):
    print(n, "; ".join(f"{w}: {t[0]:.2f} at column {t[1]}" for w in W for t in [test(a, w)]), flush=True)
