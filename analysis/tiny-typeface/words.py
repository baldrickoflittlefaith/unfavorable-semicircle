"""One word exchanged, real Verdana, 4 pixels, same place. python -B analysis/tiny-typeface/words.py FOLDER_WITH_TTF"""
import sys; sys.path.insert(0, 'analysis/tiny-typeface')
from real import *
g, v, M = halves(); T = targets(M)[2]; W = CAP.split(); by = [w for l in words().values() for w in l]; q0, dy, k = place(ringed(CAP, V, 4), [T])[0]; t2 = unit(M[2])
def at(t): o = np.roll(marks(ringed(t, V, 4) > LIMIT).astype(float), k, 1)[FOOT - 6 - dy:FOOT + 3 - dy]; return float((unit(o) * t2).sum())
print('phrase %.3f' % at(CAP))
for i, a in enumerate(W):
    r = sorted(((at(' '.join(W[:i] + [b] + W[i + 1:])), b) for b in set(by) if b != a and len(b) > 1 and wide(b, V, 4) == wide(a, V, 4)), reverse=True); print('%-7s others %d, better %d, equal %d | first: %s' % (a, len(r), sum(x > q0 + 1e-9 for x, _ in r), sum(abs(x - q0) < 1e-9 for x, _ in r), [(b, round(x, 3)) for x, b in r[:5]]))
