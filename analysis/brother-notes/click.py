"""Test 6d.   python -B click.py > click.txt"""
from lib import *; import scipy.signal as ss
SF = 44100; X = {v: RL.dec(path(v), SF).astype(float) for v in VID}; hp = ss.butter(6, 3000, "high", fs=SF, output="sos"); C = 180 * SF
def K(x, y, d=0):                                # d: Y begins d values before 180 s
    e = 0; r = 0
    for c in (0, 1): z = np.r_[X[x][c, C - d - 8820:C - d], X[y][c, :8820]]; h = ss.sosfiltfilt(hp, z) ** 2; e += h[8820 - 44:8820 + 44].sum(); r += h.sum() / len(h) * 88 * 0 + np.median(h[2000:-2000].reshape(-1, 40).sum(1)) * 2.2
    return 10 * np.log10(e / r)
def table(d=0): return {(x, y): K(x, y, d) for x in VID for y in VID if x != y}
T = table(); print("K in dB; rows X, columns Y:", VID)
for x in VID: print("%3d" % x, " ".join("  -  " if x == y else "%5.1f" % T[x, y] for y in VID))
def mutual(T): return [(x, y) for (x, y), v in T.items() if v <= min(T[x, z] for z in VID if z != x) and v <= min(T[z, y] for z in VID if z != y)]
m = mutual(T); print("lowest both ways:", ["%d-%d (%.1f)" % (x, y, T[x, y]) for x, y in m]); J = [(2, 5), (15, 45), (48, 2), (5, 4), (16, 13), (32, 16), (0, 48), (13, 1)]
for q in J: r = sorted(z for (a, b), z in T.items() if a == q[0]); s = sorted(z for (a, b), z in T.items() if b == q[1]); print("%d-%d: K %.1f, place %d of 10 followers, %d of 10 forerunners" % (*q, T[q], r.index(T[q]) + 1, s.index(T[q]) + 1))
f = [mutual(table(d)) for d in np.unique(np.linspace(44, 882, 40).astype(int))]; print("at 40 wrong overlaps: of the 8 joins lowest both ways, on average %.2f" % np.mean([len(set(J) & set(x)) for x in f]))
