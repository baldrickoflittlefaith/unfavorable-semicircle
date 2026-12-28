"""lib.py   A case = the poem with one choice of blocks. The same tests are run on the real case and on planted ones."""
import numpy as np, re, collections
from common import *
class Case:
    def __init__(s, idx, blocks, text=TEXT, first=233):
        s.idx = np.array(idx); s.b = np.array(blocks); s.r = np.diff(s.idx); s.text = text; s.first = first; n = len(s.b); s.full = lambda b: (b >= s.r).astype(int)
        s.words = [(m.start(), m.end()) for m in re.finditer(r"[^ \r\n]+", text)]; at = {int(i): k for k, i in enumerate(s.idx)}
        s.inner = [[at[i] for i in range(a, e - 1)] for a, e in s.words]                 # step numbers inside each word
        s.gaps = []; used = {k for w in s.inner for k in w}
        for u in range(len(s.words) - 1): s.gaps.append([k for k in range(n) if s.words[u][1] - 1 <= s.idx[k] < s.words[u + 1][0]])
        assert len(used) + sum(map(len, s.gaps)) == n
        s.str1 = np.where(s.r == 1)[0]; s.str2 = np.where(s.r == 2)[0]
        s.gw = collections.defaultdict(list); [s.gw[len(w)].append(u) for u, w in enumerate(s.inner) if w]
    def ended(s, b, u): w = s.inner[u]; return "one" if not w else "right" if b[w[-1]] == 0 else "down"
    def A(s, g):
        b = s.b.copy(); b[s.str1] = g.permutation(b[s.str1]); b[s.str2] = g.permutation(b[s.str2]); return b
    def B(s, g):
        b = s.b.copy(); src = {}
        for us in s.gw.values():
            q = g.permutation(us)
            for u, v in zip(us, q): b[s.inner[u]] = s.b[s.inner[v]]
        old = collections.defaultdict(list)
        for u, w in enumerate(s.gaps): old[(tuple(s.r[w]), s.ended(s.b, u))].append(s.b[w])
        for u in g.permutation(len(s.gaps)):                                             # equal numbers of each ending: the words keep their endings as a set
            w = s.gaps[u]; key = (tuple(s.r[w]), s.ended(b, u))
            if old[key]: b[w] = old[key].pop(g.integers(len(old[key])))
            else: b[w] = -1
        left = collections.defaultdict(list); [left[k[0]].extend(v) for k, v in old.items()]
        for u, w in enumerate(s.gaps):
            if len(w) and b[w][0] == -1: L = left[tuple(s.r[w])]; b[w] = L.pop(g.integers(len(L)))
        return b
    def cuts(s, b):                                                                      # c = singles before the last chunk
        out = []
        for w in s.inner:
            n = len(w) + 1; c = n - 1
            while c > 0 and b[w[c - 1]] == 0: c -= 1
            out.append((c, n))
        return out
    def places(s, b): return s.first + np.concatenate([[0], np.cumsum(235 * b + s.r)])
real = Case(IDX, BL)
def p_of(x, null): null = np.asarray(null); return (1 + (null >= x - 1e-9).sum()) / (1 + len(null))
