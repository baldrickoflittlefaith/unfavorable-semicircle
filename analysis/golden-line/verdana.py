"""The drawing with Verdana's widths and an I with cross strokes (imitation: Verdana is not installed here). python -B analysis/golden-line/verdana.py"""
import sys; sys.path.insert(0, 'analysis/golden-line')
import frozen as f
from frozen import *
VW = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', (684, 686, 698, 771, 632, 575, 775, 751, 421, 455, 693, 557, 843, 748, 787, 603, 787, 695, 684, 616, 732, 684, 989, 685, 615, 685)))
VW.update(zip('abcdefghijklmnopqrstuvwxyz', (601, 623, 521, 623, 596, 352, 623, 633, 274, 344, 592, 274, 973, 633, 607, 623, 623, 427, 521, 394, 633, 592, 818, 592, 592, 525)))
VW.update({' ': 352, ',': 364, '.': 364, '–': 636, "'": 269})
def vstep(c, s): return int(np.floor(s * VW[c] / 1000 + .5))
@lru_cache(None)
def vletter(c, s):
    if c != 'I': return letter(c, F0, s)
    im = Image.new('L', (30 * BIG, 28 * BIG), 0); d = ImageDraw.Draw(im); X0, Y0, u = 8 * BIG, FOOT * BIG, s * BIG
    for x0, x1, y0, y1 in ((.066, .355, .652, .727), (.162, .259, 0, .727), (.066, .355, 0, .075)): d.rectangle((X0 + x0 * u, Y0 - y1 * u, X0 + x1 * u - 1, Y0 - y0 * u - 1), fill=255)
    return np.asarray(im).astype(np.float32).reshape(28, BIG, 30, BIG).mean((1, 3))
def vwide(t, s=4): return sum(vstep(c, s) for c in t)
def vgrey(t, s=4):
    w = vwide(t, s); g = np.zeros((28, w + 46)); u = 0
    for c in t:
        if c != ' ': g[:, u:u + 30] = np.minimum(255, g[:, u:u + 30] + vletter(c, s))
        u += vstep(c, s)
    return g, w
def round_of(t, s=4):
    g, w = vgrey(t, s); r = g[:, 8:8 + w].copy(); r[:, :8] = np.minimum(255, r[:, :8] + g[:, 8 + w:16 + w]); r[:, w - 8:] += g[:, :8]; return r
def form(t): return t if vwide(t) == P else t + ' ' if vwide(t + ' ') == P else None
def vfit(t, T, keep=None):
    o = marks(round_of(t) > LIMIT).astype(float); c = unit(np.array([o[FOOT - 6 - y:FOOT + 3 - y] for y in range(-4, 5)])); q = np.fft.fft(c, axis=2); out = []
    for tt in T:
        z = np.fft.ifft(np.conj(q * tt), axis=2).real.sum(1)
        if keep: out.append((float(z[keep[0] + 4, keep[1]]),) + keep); continue
        i = np.unravel_index(z.argmax(), z.shape); out.append((float(z[i]), int(i[0]) - 4, int(i[1])))
    return out
def rnd(rng, by, k): return ' '.join(str(rng.choice(by[i])) for i in k)
def anyk(rng):
    while True:
        k = rng.integers(2, 10, rng.integers(2, 7))
        if 17 <= sum(k) + len(k) - 1 <= 24: return k
def mixed(rng): l = iter(rng.permutation(list(SAY.replace(' ', '')))); return ''.join(' ' if c == ' ' else next(l) for c in SAY)
def until(fn):
    while True:
        t = form(fn())
        if t and t.strip() != SAY: return t
if __name__ == '__main__':
    rng = np.random.default_rng(6); by = words(); T0, S = harvest()
    g, w = vgrey(S, 5); o = outline(np.pad(g > LIMIT, ((8, 8), (8, 60)))).astype(float); print('HARVEST in this drawing: width', w, 'likeness %.3f' % max(float((unit(o[8 + FOOT - 8 + y:8 + FOOT + 4 + y, 16 + x:338 + x]).ravel() @ T0)) for y in range(-4, 5) for x in range(-6, 7)))
    g, v, M = halves(); T = targets(M); t0 = form(SAY); G = vfit(t0, T); print('GOLDEN: width without space at the end', vwide(SAY), '| proposed phrase:', [(round(a, 3), b, c) for a, b, c in G])
    f = open('analysis/golden-line/scores-verdana.tsv', 'w'); f.write('group\tphrase\tfirst half\tsecond half\tboth halves\n')
    wr = lambda n, t, r: f.write('%s\t%s\t%s\n' % (n, t.strip(), '\t'.join('%.4f' % x[0] for x in r))); wr('proposed', SAY, G)
    for n, fn, k in (('A same length', lambda: rnd(rng, by, anyk(rng)), 500), ('B same word lengths', lambda: rnd(rng, by, (5, 2, 6, 4)), 500), ('C letters mixed', lambda: mixed(rng), 200)):
        s = [until(fn) for _ in range(k)]; R = [vfit(t, T) for t in s]; [wr(n, t, r) for t, r in zip(s, R)]
        for j in range(3): c = np.array([r[j][0] for r in R]); print('%-20s %-12s phrase %.3f | highest %.3f, mean %.3f, spread %.3f | equal or better %d of %d' % (n, NAMES[j], G[j][0], c.max(), c.mean(), c.std(), (c >= G[j][0]).sum(), k))
        print('      highest:', [(t, round(x, 3)) for x, t in sorted(zip([r[2][0] for r in R], s), reverse=True)[:3]])
    print('ONE WORD EXCHANGED, same width, same place'); W = SAY.split(); keep = G[2][1:]
    for i, a in enumerate(W):
        l = [b for b in by[2] + by[3] + by[4] + by[5] + by[6] + by[7] + by[8] if vwide(b) == vwide(a) and b != a]; r = sorted(((vfit(' '.join(W[:i] + [b] + W[i + 1:]), T[2:], keep)[0][0], b) for b in l), reverse=True)
        print('  %-7s %.3f | others %d, better %d, equal %d | first: %s' % (a, G[2][0], len(l), sum(x > G[2][0] + 1e-9 for x, _ in r), sum(abs(x - G[2][0]) <= 1e-9 for x, _ in r), [(b, round(x, 3)) for x, b in r[:6]]))
    print('PUNCTUATION AND CASE'); [print('  %-24r %s' % (t, 'width %d' % vwide(t) if vwide(t) != P else '%.3f' % vfit(t, T)[2][0])) for t in (SAY, SAY + ' ', SAY + '.', SAY.lower(), SAY.capitalize())]
    o = np.roll(marks(round_of(t0) > LIMIT), G[2][2], 1)[FOOT - 6 - G[2][1]:FOOT + 3 - G[2][1]]; m = M[2] > .5; print()
    for y in range(9): print('  ' + ''.join('#' if a and b else 'v' if a else 'd' if b else '.' for a, b in zip(m[y], o[y])))
