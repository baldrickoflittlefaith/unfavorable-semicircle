"""The sentence near the beginning of LOCUS 2: heights expected and heard, and the text that the nearest bytes give.
  python -B analysis/locus-page/v5/sentence.py DIR      DIR holds s2.f32 (see analysis/fresh-reader/locus_files_by_hand.py).  Draws sentence.png beside this file"""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); DIR = sys.argv[1]; sys.argv = ['x', DIR, 'none']; sys.path.insert(0, H + '/../../shorter-pages')
exec(open(H + '/../../fresh-reader/locus_files_by_hand.py').read().split("if WHAT in ('sentence'")[0])
from kit import font, sheet, words, ring, INK, DIM, ORANGE, BLUE
x = load(2); h = heights(x, 0, 3000, 34); a, b, _ = restore(h[0::2], h[1::2]); a, b = a[0][106:145], b[0][106:145]; code = np.frombuffer(SAID.encode(), 'u1'); e = expect(code, a > -9); got = tobytes(b, a)
print('miss %.2f units on average; nearest byte right for %d of 39; within 3 of the code for %d; first character at %.3f s' % (np.abs(b - e).mean(), (got == code).sum(), (np.abs(got.astype(int) - code) <= 3).sum(), (106 * 2 + 34 / 32) / 360))
print('likeness %.4f' % like(b, e)); print('nearest bytes:', ''.join(chr(v) if 32 <= v < 127 else '?' for v in got))
im, d = sheet(860); words(d, 18, 50, 'One sentence in the sound of LOCUS 2', INK, 36); words(d, 18, 100, 'Rings: calculated from the text. Dots: heard', DIM, 34)
for r, (i, j) in enumerate(((0, 20), (20, 39))):
    top = 130 + r * 365; Y = lambda v: top + 215 - v * 1.75; X = lambda k: 130 + k * 44
    for v in (0, 100): d.line([110, Y(v), 985, Y(v)], fill='#333333', width=2); d.text((100, Y(v)), str(v), font=font(34), fill=DIM, anchor='rm')
    d.line([(X(k - i), Y(b[k])) for k in range(i, j)], fill='#6a6a68', width=3)
    for k in range(i, j):
        ring(d, X(k - i), Y(e[k]), 13, ORANGE, 4); d.ellipse([X(k - i) - 6, Y(b[k]) - 6, X(k - i) + 6, Y(b[k]) + 6], fill=BLUE)
        if SAID[k] == ' ': d.line([X(k - i) - 11, top + 302, X(k - i) + 11, top + 302], fill=DIM, width=4)
        else: d.text((X(k - i), top + 300), SAID[k], font=font(40), fill=INK, anchor='ms')
im.save(H + '/sentence.png', optimize=True)
