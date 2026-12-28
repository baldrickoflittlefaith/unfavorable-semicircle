"""python layout.py SCRATCH : check 2. The marks of PORT, RUN, NODE beside H and L. Writes words.txt (g = neither black nor white)."""
import sys, itertools, numpy as np
S = sys.argv[1]; H, L = open("analysis/harvest-marks/marks.txt").read().split()
def frames(n):
    y = np.load(f"{S}/{n}.npy").astype(int); y = y[np.arange(len(y)) % 6 != 4]; g = np.abs(y[:, 1:] - 128).max(1) <= 6
    return "".join("0" if a[0] < 40 and k else "1" if a[0] > 215 and k else "g" for a, k in zip(y, g)), y
W = {"PORT": 332, "RUN": 449, "NODE": 699}; T = {}
for n, w in W.items(): s, y = frames(n); T[n] = s; print(n, "first 200 of row 1:", s[:200])
print("NODE row 4, first 60:", T["NODE"][3 * 699:3 * 699 + 60]); print()
def words(s, st, k): return s[st:st + 9 * k - 1]
V = {"PORT": words(T["PORT"], 18, 7), "RUN": words(T["RUN"], 0, 20), "NODE help": words(T["NODE"], 0, 4), "NODE song": words(T["NODE"], 3 * 699, 4)}
def rd(s): return "".join(chr(int(x, 2)) for x in s.split("g"))
for n, s in V.items(): print(n, repr(rd(s)), s)
open("analysis/harvest-marks/words.txt", "w").write("".join(f"{n}\t{s}\n" for n, s in V.items()))
print("\n%-10s %5s %6s %5s %6s %8s %7s %7s | constant place, best share, groups of 7, 8, 9" % ("", "marks", "third", "runs", "mean", "longest", "white", "runs=1"))
def cons(s, n):
    a = np.array([" 01g".index(c) for c in s]); r = []
    for st in range(n):
        q = a[st::n]
        if len(q) >= 3: r.append(max((q == v).mean() for v in (1, 2, 3)))
    return max(r)
for n, s in {"HARVEST H": H, "HARVEST L": L, **V}.items():
    b = s.replace("g", ""); R = [len(list(g)) for _, g in itertools.groupby(b)]
    R2 = [len(list(g)) for k, g in itertools.groupby(s) if k != "g"]
    print("%-10s %5d %6d %5d %6.2f %8d %7.2f %7.2f |" % (n, len(b), s.count("g"), len(R2), np.mean(R2), max(R2), b.count("1") / len(b), np.mean(np.array(R2) == 1)), " ".join("%.2f" % cons(b, k) for k in (7, 8)), "%.2f" % cons(s, 9))
from collections import Counter
for c in "01": print("H, runs of", "black" if c == "0" else "white", sorted(Counter(len(list(g)) for k, g in itertools.groupby(H) if k == c).items()))
r = np.random.default_rng(1); h = np.array(list(H)); q = [max(cons("".join(r.permutation(h)), k) for k in (7, 8, 9)) for _ in range(300)]; print("H in random order, best of the three: middle %.2f highest %.2f" % (np.median(q), max(q)))
