"""HARVEST's control, then GOLDEN's proposed phrase against 500 + 500 + 200 others. FREETYPE_PROPERTIES chooses the way of fitting letters.
python -B analysis/golden-line/main.py harvest|golden"""
import sys; sys.path.insert(0, 'analysis/golden-line')
from lib import *
rng = np.random.default_rng(1 if os.environ.get('LIMITS') == 'first' else 2); by = words(); way = os.environ.get('FREETYPE_PROPERTIES', '')[-2:]
def say(n, g, c):
    v = np.array([x[0] for x in c]); print('%-46s phrase %.3f | others: highest %.3f, mean %.3f, spread %.3f | equal or better %d of %d' % (n, g[0], v.max(), v.mean(), v.std(), (v >= g[0]).sum(), len(v)), g[1:], flush=True)
if sys.argv[1] == 'harvest':
    L = np.delete(np.fromfile(ONE + 'harvest.rgb', np.uint8).reshape(700, 750, 3), np.arange(8, 750, 15), 1).max(2); T = unit((L[288:300, 378:700] > 25).astype(float)).ravel()
    S = "Art is a diverse range of human activities in creating visual, auditory or performing artifacts – artworks, expressing the author's"
    lo = {k: [w.lower() for w in v] for k, v in by.items()}
    def fit(t):
        m = (-1.,)
        for p in FONTS:
            for s in range(4, 9):
                w = width(t, p, s)
                if not 300 <= w <= 345: continue
                top = 8 + font(p, s).getbbox('H')[1]
                for hard, thr in VAR:
                    a = np.pad(grey(t, p, s, hard, w, 40, 40) > thr, ((8, 8), (0, 0)))
                    for kind, o in (('outline', outline(a)), ('letters', a)):
                        o = o.astype(float); at = [(y, x) for y in range(-4, 5) for x in range(-6, 7)]; q = unit(np.array([o[top + 5 + y:top + 17 + y, 40 + x:362 + x] for y, x in at])).reshape(len(at), -1) @ T; i = np.abs(q).argmax()
                        if abs(q[i]) > m[0]: m = (float(abs(q[i])), os.path.basename(p), s, 'hard' if hard else 'smooth', thr, kind + ('' if q[i] > 0 else ' negative')) + at[i]
        return m
    def other(): return re.sub(r'[A-Za-z]+', lambda z: str(rng.choice(lo[len(z[0])])) if len(z[0]) in lo else ''.join(rng.choice(list('etaoinsrhl'), len(z[0]))), S)
    g = fit(S); c = []
    while len(c) < 200:
        r = fit(other()); c += [r] if r[0] > 0 else []
    say('way %s HARVEST' % way, g, c)
else:
    g, v = picture(); ms = [fold(v, u) for u in (~SECOND, SECOND, np.ones_like(SECOND))]; T = targets([m for m, _ in ms]); names = ('first half', 'second half', 'both halves')
    if way == '40':
        for n, (m, k) in zip(names, ms):
            print(n, '| copies at each place: %d to %d | places that are the same in all copies: %.3f' % (k[2:7].min(), k[2:7].max(), ((m < .001) | (m > .999)).mean()))
        for row in ms[2][0]: print('   ' + ''.join('#' if x > .5 else '.' for x in row))
    need = len(combos(SAY)); print('way', way, '| typefaces and sizes of the right width:', [(os.path.basename(p), s, width(SAY + ' ', p, s)) for p, s in combos(SAY)])
    def rnd(k): return ' '.join(str(rng.choice(by[i])) for i in k)
    def A():
        while True:
            k = rng.integers(2, 10, rng.integers(2, 7))
            if 17 <= sum(k) + len(k) - 1 <= 24:
                t = rnd(k)
                if len(combos(t)) >= need and t != SAY: return t
    def B():
        while True:
            t = rnd((5, 2, 6, 4))
            if len(combos(t)) >= need and t != SAY: return t
    def C():
        l = iter(rng.permutation(list(SAY.replace(' ', '')))); return ''.join(' ' if c == ' ' else next(l) for c in SAY)
    G = best(SAY, T); out = open('analysis/golden-line/scores-%s.tsv' % way, 'w'); out.write('group\tphrase\tfirst half\tsecond half\tboth halves\n')
    row = lambda n, t, r: out.write('%s\t%s\t%s\n' % (n, t, '\t'.join('%.4f' % x[0] for x in r))); row('proposed', SAY, G)
    for n, f, k in (('A same length', A, 500), ('B same word lengths', B, 500), ('C letters mixed', C, 200)):
        S = [f() for _ in range(k)]; R = [best(t, T) for t in S]; [row(n, t, r) for t, r in zip(S, R)]
        for j in range(3): say('way %s %s, %s' % (way, n, names[j]), G[j], [r[j] for r in R])
        o = sorted(zip([r[2][0] for r in R], S), reverse=True)[:4]; print('      highest:', [(t, round(x, 3)) for x, t in o])
