"""GOLDEN's line with the drawing settled on HARVEST: DejaVu Sans, not fitted to pixels, whole-pixel widths, letters over 2 of 255.
python -B analysis/golden-line/frozen.py"""
import sys; sys.path.insert(0, 'analysis/golden-line')
from ways3 import *
F0 = FONTS[0]; LIMIT = 2
def wide(t, s=4): return sum(step(c, F0, s) for c in t)
def cells(t, s=4, limit=LIMIT):
    """The letters of one round (rows FOOT-8 to FOOT+4 of the drawing), phrase with its own spaces."""
    g, w = line(t, F0, s); a = g > limit; r = a[:, 8:8 + w].copy(); r[:, :8] |= a[:, 8 + w:16 + w]; r[:, w - 8:] |= a[:, :8]; return r
def marks(r): b = np.hstack([r[:, -1:], r, r[:, :1]]); return outline(b)[:, 1:-1]
def fit(t, T, s=4, limit=LIMIT):
    """(likeness, rows down, column of the picture's round where the phrase begins) for each target of 9 rows; row 3 of it is the letters' top."""
    o = marks(cells(t, s, limit)).astype(float); c = unit(np.array([o[FOOT - 6 - y:FOOT + 3 - y] for y in range(-4, 5)])); q = np.fft.fft(c, axis=2); out = []
    for tt in T: z = np.fft.ifft(np.conj(q * tt), axis=2).real.sum(1); i = np.unravel_index(z.argmax(), z.shape); out.append((float(z[i]), int(i[0]) - 4, int(i[1])))
    return out
def halves():
    g, v = picture(); return g, v, [fold(v, u)[0] for u in (~SECOND, SECOND, np.ones_like(SECOND))]
NAMES = ('first half', 'second half', 'both halves')
if __name__ == '__main__':
    rng = np.random.default_rng(4); by = words(); T0, S = harvest(); lo = {k: [w.lower() for w in v] for k, v in by.items()}
    h = compare(S, T0, F0, 5, LIMIT)[0]; o = []
    while len(o) < 200:
        t = re.sub(r'[A-Za-z]+', lambda z: str(rng.choice(lo[len(z[0])])) if len(z[0]) in lo else ''.join(rng.choice(list('etaoinsrhl'), len(z[0]))), S)
        if 318 <= wide(t, 5) <= 328: o.append(compare(t, T0, F0, 5, LIMIT)[0])
    print('HARVEST %.3f | 200 others of 318 to 328 columns: highest %.3f, mean %.3f' % (h, max(o), np.mean(o)))
    g, v, M = halves(); T = targets(M); G = fit(SAY + ' ', T); print('width', wide(SAY + ' '), '| proposed phrase:', G)
    def rnd(k): return ' '.join(str(rng.choice(by[i])) for i in k)
    def until(f):
        while True:
            t = f()
            if t != SAY and wide(t + ' ') == P: return t
    def anyk():
        while True:
            k = rng.integers(2, 10, rng.integers(2, 7))
            if 17 <= sum(k) + len(k) - 1 <= 24: return rnd(k)
    def mixed(): l = iter(rng.permutation(list(SAY.replace(' ', '')))); return ''.join(' ' if c == ' ' else next(l) for c in SAY)
    f = open('analysis/golden-line/scores-frozen.tsv', 'w'); f.write('group\tphrase\tfirst half\tsecond half\tboth halves\n')
    w = lambda n, t, r: f.write('%s\t%s\t%s\n' % (n, t, '\t'.join('%.4f' % x[0] for x in r))); w('proposed', SAY, G)
    for n, fn, k in (('A same length', anyk, 500), ('B same word lengths', lambda: rnd((5, 2, 6, 4)), 500), ('C letters mixed', mixed, 200)):
        s = [until(fn) for _ in range(k)]; R = [fit(t + ' ', T) for t in s]; [w(n, t, r) for t, r in zip(s, R)]
        for j in range(3): c = np.array([r[j][0] for r in R]); print('%-20s %-12s phrase %.3f | highest %.3f, mean %.3f, spread %.3f | equal or better %d of %d' % (n, NAMES[j], G[j][0], c.max(), c.mean(), c.std(), (c >= G[j][0]).sum(), k))
        print('      highest:', [(t, round(x, 3)) for x, t in sorted(zip([r[2][0] for r in R], s), reverse=True)[:4]])
    o = np.roll(marks(cells(SAY + ' ')), G[2][2], 1)[FOOT - 6 - G[2][1]:FOOT + 3 - G[2][1]]; m = M[2] > .5; print()
    for y in range(9): print('  ' + ''.join('#' if a and b else 'v' if a else 'd' if b else '.' for a, b in zip(m[y], o[y])))
    print('  # in both, v only in the video, d only in the drawing')
