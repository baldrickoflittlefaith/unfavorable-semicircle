"""Addition to question 1: exact returns in lists that share only DIAGONAL's short habits.   PY -B markov.py WORK > markov.txt"""
from common import *
b = diagonal().astype(int); n = len(b); r = returns(b.astype(bool)); print("DIAGONAL: %d returns; longest (changes, length, first, second): %s" % (len(r), r[:4]))
for c, m, i, j in r[:3]: print("   ", "".join(".#"[v] for v in b[i:i + m]))
g = np.random.default_rng(4)
for k, lists in ((8, 40), (12, 40), (16, 10)):
    code = np.zeros(n - k, int)
    for q in range(k): code = code * 2 + b[q:n - k + q]
    hi = np.bincount(code, weights=b[k:], minlength=1 << k); al = np.bincount(code, minlength=1 << k); p = np.where(al > 0, hi / np.maximum(al, 1), .135).tolist(); mask = (1 << k) - 1; top = []; num = []; groups = []
    for _ in range(lists):
        s = int(code[g.integers(0, len(code))]); u = g.random(n).tolist(); o = bytearray(n)
        for t in range(n): v = u[t] < p[s]; o[t] = v; s = (s * 2 + v) & mask
        q = returns(np.frombuffer(o, "u1").astype(bool)); top.append(q[0][0] if q else 0); num.append(len(q))
    print("next side after the last %2d: %d lists; changes in the longest return: middle %d, highest %d; at or above DIAGONAL's %d in %d; number of returns: middle %d, highest %d; at or above %d in %d" % (k, lists, np.median(top), max(top), r[0][0], sum(t >= r[0][0] for t in top), np.median(num), max(num), len(r), sum(t >= len(r) for t in num)), flush=True)
