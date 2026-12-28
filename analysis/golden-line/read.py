"""Letters read from GOLDEN's marks without a word list. python -B analysis/golden-line/read.py"""
import sys; sys.path.insert(0, 'analysis/golden-line')
from frozen import *
import string
ABC = string.ascii_uppercase + string.ascii_lowercase + string.digits + " .,'?!-()[]:;/\"&"
H = 8                                                      # rows: 0 is one row above the marks' upper line; row 2 is the capitals' top
def shape(c):
    if c == ' ': return step(c, F0, 4), [0] * 7
    a = letter(c, F0, 4) > LIMIT; top = FOOT - 5            # capitals: rows FOOT-3 to FOOT-1 = rows 2 to 4
    return step(c, F0, 4), [int(sum(1 << y for y in range(H) if a[top + y, 7 + x])) for x in range(7)]   # columns -1 to 5
SH = {c: shape(c) for c in ABC}; FULL = (1 << H) - 1
def mark(l, m, r): return (l | r | (m << 1) | (m >> 1)) & ~m & FULL
def decode(M, keep=3000, rounds=4, only=ABC):
    """M: 8 rows x 51, share lit. Returns (cost of one round, text of the whole)."""
    W = M.shape[1]; V = np.array([[(b >> y) & 1 for y in range(H)] for b in range(1 << H)], float); C = ((V[:, :, None] - M[None]) ** 2).sum(1)   # cost of a column pattern at a column
    n = W * rounds; S = [dict() for _ in range(n + 8)]
    for x0 in range(4): S[x0][(0,) * 7] = (0., '')         # state: letters of columns x-2 .. x+4 ; cost counted for columns < x-1
    end = (1e9, '')
    for x in range(n):
        for st, (cost, txt) in sorted(S[x].items(), key=lambda z: z[1][0])[:keep]:
            for c in only:
                w, g = SH[c]; b = list(st) + [0] * 5
                for i in range(7): b[1 + i] |= g[i]
                k = cost
                for j in range(w):                         # columns x-1+j are now final once the next letter's column -1 cannot reach them
                    q = x - 1 + j
                    if q >= 1: k += C[mark(b[j], b[j + 1], b[j + 2]), q % W]
                # the next letter may still add to column x+w-1 (its column -1): the count above ends at x+w-2, whose right neighbour is x+w-1
                z = (tuple(b[w:w + 7])); y = x + w
                if y >= n:
                    if k < end[0]: end = (k, txt + c)
                elif z not in S[y] or k < S[y][z][0]: S[y][z] = (k, txt + c)
        S[x] = None
    return end[0] / rounds, end[1]
def cost_of(t, M):
    """The same sum for a text that goes round, at its best place."""
    r = cells(t); o = marks(r)[FOOT - 5:FOOT + 3].astype(float); return min((float(((np.roll(o, k, 1) - M) ** 2).sum()), k) for k in range(M.shape[1]))
if __name__ == '__main__':
    rng = np.random.default_rng(5); g, v, Ms = halves(); by = words(); good = tot = 0; whole = 0
    from difflib import SequenceMatcher as SM
    for i in range(20):
        while True:
            t = ' '.join(str(rng.choice(by[k])) for k in rng.integers(2, 8, 4)) + ' '
            if wide(t) == P: break
        o = marks(cells(t))[FOOT - 5:FOOT + 3].astype(float); n = rng.random(o.shape) < .05; o = np.where(n, 1 - o, o); c, s = decode(o, 300)
        s2 = s[len(s) // 4:]; m = max(SM(None, (t * 2)[k:k + len(t)], s2[:len(t)], False).ratio() for k in range(len(t))); good += m; whole += t in s
        if i < 4: print('ours:', t, '| read:', s)
    print('20 phrases of ours, 5%% of the marks turned over: mean share of letters right %.2f, whole phrase right in %d' % (good / 20, whole), flush=True)
    for nm, M in zip(NAMES, Ms):
        M = M[1:9]; c, s = decode(M); print(nm, '| best row of letters, difference %.2f a round: %r' % (c, s)); c, s = decode(M, only=string.ascii_uppercase + ' '); print('    capitals and space only %.2f: %r' % (c, s))
        for t in (SAY + ' ', SAY): print('    %r width %d: difference %.2f at column %d' % ((t, wide(t)) + cost_of(t, M)) if wide(t) == P else '    %r width %d' % (t, wide(t)), flush=True)
