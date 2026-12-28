"""Rounds 2 and 3, whose tinted marks were left out of every fit. python -B analysis/golden-line/heldout.py"""
import sys; sys.path.insert(0, 'analysis/golden-line')
from verdana import *
rng = np.random.default_rng(8); by = words(); g, v, M = halves(); x0 = 387; hi = g.max(2); w = np.where(hi < 16, 0., np.where(g[..., 1] >= 16, 1., np.nan))
for r in range(7): c = slice(x0 + r * P, x0 + (r + 1) * P); q = v[363:368, c]; z = g[363, c][hi[363, c] >= 16]; print('round', r + 1, 'marks used before:', int(np.nansum(q)), '| marks by the new rule:', int(np.nansum(w[363:368, c])), '| middle colour of the marks in row 363:', np.median(z, 0).tolist())
used = v[R0:R1, x0 + P:x0 + 3 * P] == 1; b = w[R0:R1, x0 + P:x0 + 3 * P].copy(); b[used] = np.nan; ok = np.isfinite(b); print('marks tested here that no fit had used:', int(np.nansum(b)))
def like(t, k=0):
    o = np.roll(marks(round_of(t) > LIMIT)[FOOT - 6:FOOT + 3], k, 1); o = np.hstack([o, o]).astype(float); n = np.maximum(ok.sum(1, keepdims=True), 1); c = np.where(ok, o - (o * ok).sum(1, keepdims=True) / n, 0); y = np.where(ok, b, 0); d = np.where(ok, y - y.sum(1, keepdims=True) / n, 0); return float((c * d).sum() / np.sqrt((c * c).sum() * (d * d).sum()))
s = like(SAY); print('phrase, nothing free: %.3f' % s)
for n, f in (('A', lambda: rnd(rng, by, anyk(rng))), ('B', lambda: rnd(rng, by, (5, 2, 6, 4)))):
    o = [max(like(t, k) for k in range(P)) for t in (until(f) for _ in range(500))]; print('500 of', n, 'at their best place: highest %.3f, mean %.3f, equal or better %d' % (max(o), np.mean(o), sum(x >= s for x in o)))
