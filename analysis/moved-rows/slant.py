"SLOW pictures: does each row fit the next better at 0 or at a slant? A wrong width would make every kind of detail, the finest too, fit best at the same slant.   PY -B analysis/moved-rows/slant.py > .../slant.txt"
import sys; sys.path.insert(0, "analysis/moved-rows")
from engine import *; from pictures import load
P = load()
for n, side in (("DELOCK still", "rows"), ("SN BROTHER", "columns"), ("HARVEST top left, first", "rows"), ("HARVEST", "rows"), ("RAPID", "rows"), ("RAPID, 499 wide", "rows"), ("BROTHER", "rows"), ("BROTHER, 511 wide", "rows")):
    a = P[n] if side == "rows" else P[n].transpose(1, 0, 2); z, m = prepare(a); r = np.arange(len(a))
    for k, (sd, al) in SET.items(): A = Side(z, m, m[0] * 0 + 1, sd, al, min(60, a.shape[1] // 4)); print(f"{n}, {side}, {k}: likeness at slants", "  ".join(f"{s:+.1f}: {like(A.judge(np.round(s * r).astype(int))):.3f}" for s in (-2, -1.5, -1, -.5, 0, .5, 1, 1.5, 2)))
