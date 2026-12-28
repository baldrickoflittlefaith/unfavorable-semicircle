"1c and 1e, change 2: the border between dim and bright dots.   PY -B analysis/jalvinsach-whole/border.py > .../border.txt"
import sys; sys.path.insert(0, "analysis/jalvinsach-whole")
from common import *
g = np.random.default_rng(3); sk = np.flatnonzero(GRID).tolist() + LINES; s = shifts(skip=sk)[0]
m, h = MID.any(2) & ~HIGH.any(2), HIGH.any(2); X0, X1 = 80, 420
C = np.zeros((250, 1002)); C[:, 1:1001] = np.cumsum(np.where(np.arange(1000) < X0, 0, np.where(np.arange(1000) < X1, h.astype(int) - m, 0)), 1)     # bright left of b counts +, dim left of b counts -
base = m[:, X0:X1].sum(1)          # all dim dots right of b = wrong
def wrong(b, rows): return base[rows] + C[rows, np.clip(np.round(b).astype(int), X0, X1)]
def fit(rows, move, quad=(0,)):
    best = (1e9,); r = rows - 0.
    for c1 in np.arange(-.5, 2.01, .05):
        for c2 in quad:
            for c0 in range(60, 260, 2):
                t = wrong(c0 + c1 * r + c2 * r * r + move, rows).sum()
                if t < best[0]: best = (int(t), c0, round(c1, 2), c2)
    return best
top = np.arange(1, 44); n = int((m | h)[1:44, X0:X1].sum()); print("rows 2 to 44:", n, "dots in columns 81 to 420")
for a in np.arange(-1.5, 1.6, .25): print(f"   a = {a:+.2f}: misplaced, row 0 place, slope:", *fit(top, a * s[:43])[:3])
c = [fit(top, g.permutation(s[:43]))[0] for _ in range(100)]; print("100 orders of the shifts, a = 1: fewest", min(c), "middle", np.median(c))
al = np.arange(1, 250); print("\nall rows, straight border standing still:", fit(al, 0)); print("all rows, bent:", fit(al, 0, np.arange(-.003, .0031, .0005)), "of", int((m | h)[1:, X0:X1].sum()), "dots")
f = fit(al, 0, np.arange(-.003, .0031, .0005)); b = f[1] + f[2] * al + f[3] * al ** 2
print("\nshare of MID among lit places by distance from the border (rows 2 to 250):")
for lo in list(range(-60, 60, 10)) + [100, 200, 400]:
    q = np.zeros((250, 1000), bool)
    for r, e in zip(al, b): q[r, max(0, int(e) + lo):max(0, int(e) + lo + 10)] = 1
    print(f"   {lo:+d} to {lo+9:+d}: dim {int((m&q).sum())}, bright {int((h&q).sum())}, share dim {(m&q).sum()/max(1,((m|h)&q).sum()):.2f}")
