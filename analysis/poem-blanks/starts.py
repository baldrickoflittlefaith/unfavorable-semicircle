"""starts.py   Section 4b: where the jumps of the edit control start.   nice -n 19 python3 -B starts.py E > starts.txt; the same with S > starts-S.txt"""
import sys
import numpy as np
from layout import *
NAME = sys.argv[1] if len(sys.argv) > 1 else "E"; g = np.random.default_rng(3); path = fit(pieces(NAME))[3]; n_of = {}; a = n = 0
while a < M: n_of[a] = n; a = arrow(a); n += 1
free = [(a, j) for a, e, j, f in path if f]; at = [a for a, _ in free]; y = np.array([j for _, j in free]); N = len(y); print("places with a choice", N, "| jumps", y.sum())
def start(a):
    while a > 0 and T[a - 1] not in " \n": a -= 1
    return a
def ids(v): u = sorted(set(v)); return np.array([u.index(q) for q in v])
word = [start(a) for a in at]; stop = [next((i for i in range(a, M) if T[i] in " \r"), M) for a in at]; line = [T[:a].count("\n") for a in at]; begin = [T.rfind("\n", 0, a) + 1 for a in at]; size = [(T + "\r").find("\r", a) - b for a, b in zip(at, begin)]
K = {"letter": ids([T[a].lower() for a in at]), "place in the word": np.array([min(a - w, 7) for a, w in zip(at, word)]), "letters left in the word": np.array([min(s - a, 8) for a, s in zip(at, stop)]), "fifth of the line": np.array([5 * (a - b) // z for a, b, z in zip(at, begin, size)]), "line": np.array(line)}
p0 = y.mean()
def chi(c, y): n = np.bincount(c); k = np.bincount(c, y, len(n)); ok = n > 0; return ((k[ok] - n[ok] * p0) ** 2 / (n[ok] * p0 * (1 - p0))).sum()
def modulus(v):
    v = np.array(v); C = [v % m for m in range(2, 31)]
    return lambda y: max((chi(c, y) - (m - 1)) / (2 * (m - 1)) ** .5 for m, c in zip(range(2, 31), C))
def row(y): b = np.flatnonzero(np.diff(np.concatenate([[0], y, [0]]))); return (b[1::2] - b[::2]).max()
F = {k: (lambda y, c=c: chi(c, y)) for k, c in K.items()}; F["number of the choice, best modulus"] = modulus(range(N)); F["number of the character, best modulus"] = modulus([n_of[a] for a in at])
F["neighbours alike"] = lambda y: ((y[1:] - p0) * (y[:-1] - p0)).sum(); F["longest row of jumps"] = row
Y = [g.permutation(y) for _ in range(10000)]
print("test | value | mean of permutations | p   (mark %.4f)" % (.05 / len(F)))
for k, f in F.items(): x = f(y); r = np.array([f(q) for q in Y]); print("%s | %.2f | %.2f | %.4f" % (k, x, r.mean(), (1 + (r >= x - 1e-9).sum()) / 10001))
for k in ("place in the word", "letters left in the word", "fifth of the line"): print(k + ":", " ".join("%d: %d/%d" % (v, y[K[k] == v].sum(), (K[k] == v).sum()) for v in sorted(set(K[k]))))

# follow-ups, added later
first = np.array([a == w and T[a] != " " for a, w in zip(at, word)]); last = np.array([s - a == 1 for a, s in zip(at, stop)]); prev = {}; q = 0
for a, e, j, f in path: prev[a] = q; q = j
before = np.array([prev[a] for a in at])
def table(name, sel, by):
    a, b = y[sel & (by == 1)], y[sel & (by == 0)]; d = a.mean() - b.mean(); z = np.concatenate([a, b]); r = []
    for _ in range(10000): w = g.permutation(z); r.append(w[:len(a)].mean() - w[len(a):].mean())
    print("%s: %d of %d, against %d of %d | p %.4f" % (name, a.sum(), len(a), b.sum(), len(b), (1 + (np.array(r) >= d - 1e-9).sum()) / 10001))
print(); table("jump at a word's first letter, move before a jump, against not", first, before); table("jump on the last letter (not the first), against other letters after the first", ~first & (np.array([T[a] for a in at]) != " "), last.astype(int))
s, bad = broken(path); stops = [e for a, e, *_ in path if e < M]; begins = lambda i: T[i].isalpha() and (i == 0 or T[i - 1] in " \n"); lost = []
for k in bad:
    if SEEN[k] < sum(s[IDX[k]:IDX[k + 1]]): lost.append(IDX[k + 1])
print("stops", len(stops), "| before a word's first letter", sum(map(begins, stops)), "| steps with a block missing", len(lost), "| of these up to a word's first letter", sum(map(begins, lost)), "| at the start of a line", sum(T[i - 1] == "\n" for i in lost))
