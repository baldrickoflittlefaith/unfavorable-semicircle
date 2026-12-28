"""One line of the poem read from FEND 12 and from FOND 0, with only the words of the pages FEND and FOND:
100 characters a second, rows of 236, a blank is 32, the alphabet page as the key, "ripples" of each character on its neighbours.
The ripple is not given on the pages; here it is measured on the lone letters b to z of the alphabet page.
python -B fend_fond_text_by_hand.py FEND2.f32 FEND12.f32 FOND0.f32     (made with ffmpeg -i VIDEO -map 0:a -f f32le OUT)"""
import sys
import numpy as np
B, C, F = np.fromfile(sys.argv[1], '<f4'), np.fromfile(sys.argv[2], '<f4'), np.fromfile(sys.argv[3], '<f4').reshape(-1, 2)[:, 1]
W = 40
def key(x):
    """phase, ripple and scale from the 25 letters b to z, which stand 236 places apart"""
    n = 8600; X = x[:n * 441].reshape(n, 441).astype(float); X = X - np.median(X)
    best = max((X[:, p][X[:, p] > 0].max(), p) for p in range(441))[1]
    y = X[:, best]; k0 = 200 + int(y[200:280].argmax()); k = k0 + 236 * np.arange(25)
    shape = np.mean([y[i - W:i + W + 1] / y[i] for i in k], 0)
    fit = np.polyfit(y[k], np.arange(98, 123), 1)
    print('  letters at', k[:3], '... | heights b, z: %.4f %.4f | number = %.1f + %.1f x height | ripple beside the peak %s' % (y[k[0]], y[k[-1]], fit[1], fit[0], shape[W + 1:W + 5].round(3)))
    return shape, float(np.mean((np.arange(98, 123) - 32) / y[k]))
def read(x, start, rows, shape, scale):
    n = rows * 236 + 300; out = []
    for p in range(0, 441, 7):
        y = x[start + p:start + p + n * 441:441].astype(float).copy(); y -= np.median(x[start:start + n * 441:7]); y = np.pad(y, W); f = np.zeros_like(y)
        for _ in range(2500):
            k = W + int(abs(y[W:-W]).argmax())
            if abs(y[k]) * scale < 6: break
            a = y[k]; f[k] += a; y[k - W:k + W + 1] -= a * shape
        for _ in range(10):
            for k in np.flatnonzero(f):
                a = y[k]; f[k] += a; y[k - W:k + W + 1] -= a * shape
        out.append((y.std(), p, f[W:-W]))
    r, p, f = min(out, key=lambda t: t[0]); print('  phase %d of 441, left over %.5f; worst phase %.5f' % (p, r, max(o[0] for o in out))); return 32 + f * scale
def places(v):
    """NOT ON THE TWO PAGES (taken from the page on the poem's extraction): a symbol is two or three high numbers, but takes one place in its row"""
    out, k = [], 0
    while k < len(v): out.append(v[k]); k += 1 if v[k] < 150 else 2 if v[k] < 212 else 3
    return np.array(out)
def follow(v, k, end):
    """FEND's page: the next character is the one below or on the right; where there is none, one blank is skipped"""
    text = chr(int(round(v[k]))); way = [k]
    while k < end:
        for move in (236, 1, 237, 472, 2, 473, 238):
            if v[k + move] != 32: break
        else: break
        a = v[k + move]; k += move; way.append(k); text += (' ' if move not in (236, 1) else '') + ('#' if a > 150 else '/' if a < 20 else chr(int(round(a))))
    return text, way
TRUE = 'By the swing of the square man'
for name, a, x, start in (('FEND 12, from 0:00', B, C, 0), ('FOND 0, right channel, from 1:27', F, F, 8700 * 441)):
    print(name); shape, scale = key(a); v = read(x, start, 60, shape, scale)
    k = next(i for i in np.flatnonzero(v > 40) if 60 < v[i] < 72 and v[i + 236] > 40)
    for name2, u in (('every number one place', v), ('a symbol one place', places(v))):
        text, _ = follow(u, k, k + 236 * 50); print('  first capital at place', k, '|', name2, '| path:', text)
        w, q = text.replace(' ', ''), TRUE.replace(' ', ''); near = sum(abs(ord(m) - ord(n)) <= 1 for m, n in zip(w, q)); print('    first line: %d of %d letters exact, %d within one place of the alphabet' % (sum(m == n for m, n in zip(w, q)), len(q), near))
