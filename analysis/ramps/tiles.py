"""MOTH as a list of tiles. Every colour gives a place (u from red minus blue, v from green). A row is one sweep of u;
a tile is a run of rows of one length whose v moves steadily. Prints one line per tile. Usage: tiles.py K ..."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from common import *


def uv(x):
    """u: 0 at red, 1 at blue. v: 0 at the red/blue edge, 1 at the yellow/cyan edge."""
    return np.stack([(x[:, 2] - x[:, 0] + 185) / 355, (x[:, 1] - 10) / 192], 1)


def rows(x):
    """(start, length, direction, v at mid row) for each sweep."""
    p = uv(x); u = p[:, 0]; w = 3
    cut = [0]
    for i in np.flatnonzero(np.abs(u[w:] - u[:-w]) > .6) + w - 1:
        if i - cut[-1] > 30: cut.append(int(i))
    cut.append(len(x)); out = []
    for a, b in zip(cut[:-1], cut[1:]):
        out.append((a, b - a, 1 if u[max(a, b - 6):b].mean() > u[a:a + 6].mean() else -1, float(np.median(p[a:b, 1]))))
    return out


if __name__ == "__main__":
    for k in sys.argv[1:]:
        R = rows(moth(k)); i = 0; print("== MOTH", k)
        while i < len(R):
            j = i + 1; s = 0
            while j < len(R) and abs(R[j][1] - R[i][1]) <= 4 and R[j][2] == R[i][2]:
                d = R[j][3] - R[j - 1][3]
                if abs(d) > .2: break
                j += 1
            print(f"{R[i][0]:>7d} len={R[i][1]:<6d} hold={R[i][1]/99:<7.2f} rows={j-i:<4d} {'red>blue' if R[i][2]>0 else 'blue>red'} v {R[i][3]:.2f}->{R[j-1][3]:.2f}"); i = j
