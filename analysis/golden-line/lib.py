"""Drawing and comparing, common to the programs of this folder. See CHECKS.txt. Run from the project folder."""
import os, re, sys, glob, collections
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ONE = 'viewer/composites/one-offs/'
FONTS = open('analysis/golden-line/fonts.txt').read().split()
SAY = 'THERE IS ALWAYS MORE'; P = 51; R0 = 361; R1 = 370; C0 = 384
VAR = [(0, 60), (0, 110), (0, 160), (1, 127)] if os.environ.get('LIMITS') == 'first' else [(0, k) for k in (0, 10, 30, 60, 110, 160)] + [(1, 127)]   # letters are over this; 1 = drawn without grey levels
_f = {}
def font(p, s):
    if (p, s) not in _f: _f[p, s] = ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.BASIC)
    return _f[p, s]
def width(t, p, s): return int(round(font(p, s).getlength(t)))
def grey(t, p, s, hard=0, w=None, pad=8, h=28):
    """The text on black, its line's top at row 8; pad columns before it."""
    im = Image.new('L', ((w or width(t, p, s)) + 2 * pad, h), 0); d = ImageDraw.Draw(im); d.fontmode = '1' if hard else 'L'
    d.text((pad, 8), t, 255, font(p, s)); return np.asarray(im)
def outline(a):
    q = np.pad(a, 1); return (q[:-2, 1:-1] | q[2:, 1:-1] | q[1:-1, :-2] | q[1:-1, 2:]) & ~a
def picture():
    g = np.fromfile(ONE + 'golden.rgb', np.uint8).reshape(769, 769, 3).astype(int); hi, lo = g.max(2), g.min(2)
    v = np.where(hi < 16, 0., np.where(hi - lo < 16, 1., np.nan)); return g, v
Y, X = np.mgrid[0:769, 0:769]; SECOND = (Y % 2 == 1) & (X % 2 == 1)
def fold(v, use, r0=R0, r1=R1, c0=C0, c1=769, p=P):
    s = np.zeros((r1 - r0, p)); n = s.copy(); a = np.where(use, v, np.nan)[r0:r1, c0:c1]
    for i in range(a.shape[1]): k = np.isfinite(a[:, i]); s[k, i % p] += a[k, i]; n[k, i % p] += 1
    return s / np.maximum(n, 1), n
def unit(m): m = m - m.mean(-1, keepdims=True); return m / (np.sqrt((m * m).sum((-1, -2), keepdims=True)) + 1e-9)
def ring(t, p, s, hard, thr, P=P):
    """The phrase and its space, repeated for ever, cut to one round of P columns: letters."""
    w = width(t + ' ', p, s)
    if abs(w - P) > 1: return None
    g = grey(t + ' ', p, s, hard, w) > thr; a = g[:, 8:8 + w].copy(); a[:, :8] |= g[:, 8 + w:16 + w]; a[:, w - 8:] |= g[:, :8]
    return a[:, :P] if w >= P else np.pad(a, ((0, 0), (0, P - w)))
def combos(t, P=P): return [(p, s) for p in FONTS for s in range(4, 9) if abs(width(t + ' ', p, s) - P) <= 1]
def targets(ms):
    """Each folded line at 9 heights in a field of 28 rows is the same as the drawing at 9 heights; done with Fourier sums round the 51 columns."""
    return [np.conj(np.fft.fft(unit(m), axis=1)) for m in ms]
def best(t, T, sign=True, cs=None):
    """For each target: (likeness, typeface, size, hard, thr, kind, row, column)."""
    H = T[0].shape[0]; out = [(-1.,)] * len(T)
    for p, s in cs or combos(t, T[0].shape[1]):
        top = 8 + font(p, s).getbbox('H')[1]
        for hard, thr in VAR:
            a = ring(t, p, s, hard, thr, T[0].shape[1])
            if a is None or not a.any(): continue
            b3 = np.hstack([a[:, -1:], a, a[:, :1]])
            for kind, o in (('outline', outline(b3)[:, 1:-1]), ('letters', a)):
                pad = np.pad(o.astype(float), ((12, 12), (0, 0))); ys = range(-4, 5); y0 = top + 12 - 8 - 3
                c = unit(np.array([pad[y0 + top * 0 + 8 + y:y0 + 8 + y + H] for y in ys])); F = np.fft.fft(c, axis=2)
                for j, tt in enumerate(T):
                    q = np.fft.ifft(F * tt, axis=2).real.sum(1); q2 = np.abs(q) if sign else q; i = np.unravel_index(q2.argmax(), q2.shape)
                    if q2[i] > out[j][0]: out[j] = (float(q2[i]), os.path.basename(p), s, 'hard' if hard else 'smooth', thr, kind + ('' if q[i] > 0 else ' negative'), ys[i[0]], int(i[1]))
    return out
def words():
    """words.txt: words of 2 to 9 letters that occur 5 times or more in wiki/pages on 25 December 2026, by length."""
    by = {}
    for w in open('analysis/golden-line/words.txt').read().split(): by.setdefault(len(w), []).append(w)
    return by
