"""The last block of the WAV file that begins in LOCUS 3 and the first that begins in LOCUS 1: noise calculated from the starting number alone, and heard.
  python -B analysis/locus-page/v5/join.py DIR       DIR holds s3.f32 and s1.f32 (see analysis/fresh-reader/locus_files_by_hand.py)
Prints the likeness at the place and beside it, and draws join.png beside this file."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); DIR = sys.argv[1]; sys.argv = ['x', DIR, 'none']; sys.path.insert(0, H + '/../../shorter-pages')
src = open(H + '/../../fresh-reader/locus_files_by_hand.py').read(); exec(src.split('SAID =')[0])
i = src.index("    SEED, BLOCK"); j = src.index("    N = {b"); import textwrap; exec(textwrap.dedent(src[i:j]))
from kit import font, sheet, words, ring, INK, DIM, ORANGE, BLUE
START = {3: int(sys.argv[3]) if len(sys.argv) > 3 else 20106942, 1: None}; PHASE = {}
def low(t, block, start, ph): x = load(t); p = block * BLOCK - start; h = heights(x, 2 * (p - 200), 2 * 600, ph); return restore(h[0::2], h[1::2])[0][0], p
import re
said = open(H + '/places.txt').read(); im, d = sheet(900); top = 0
for t in (3, 1):
    m = re.search(r'LOCUS %d: phase (\d+)/32.*?, (\d+) to (\d+);.*?value (-?\d+) of' % t, said, re.S); ph, b0, b1, start = map(int, m.groups()); block = b1 if t == 3 else b0
    a, p = low(t, block, start, ph); q = alaw(noise(block, 150) & 255); s = (2 * p + ph / 32) / 360
    print('LOCUS %d: value %d (block %d) is byte %d of the reading, %.2f s = %d:%02d:%05.2f; likeness of 150 values %.3f; moved by -3 to 3 values: %s' % (t, block * BLOCK, block, p, s, s // 3600, s % 3600 // 60, s % 60, like(a[200:350], q), [round(like(a[200 + k:350 + k], q), 2) for k in range(-3, 4)]))
    print('   of the 30 heights drawn, %d are within 4 units of the calculated ones' % (np.abs(a[200:230] - q[:30]) < 4).sum())
    words(d, 18, top + 50, 'LOCUS %d, from %d:%02d:%05.2f' % (t, s // 3600, s % 3600 // 60, s % 60), INK, 36); words(d, 18, top + 98, 'Values %s to %s of the WAV file' % (f'{block * BLOCK:,}', f'{block * BLOCK + 29:,}'), DIM, 34)
    Y = lambda h: top + 255 - h * 4.6; X = lambda k: 120 + k * 29.5
    for h in (-20, 0, 20): d.line([110, Y(h), 985, Y(h)], fill='#333333', width=2); d.text((100, Y(h)), str(h).replace('-', '−'), font=font(34), fill=DIM, anchor='rm')
    d.line([(X(k), Y(a[200 + k])) for k in range(30)], fill='#8a8a88', width=3)
    for k in range(30): ring(d, X(k), Y(q[k]), 13, ORANGE, 4); d.ellipse([X(k) - 6, Y(a[200 + k]) - 6, X(k) + 6, Y(a[200 + k]) + 6], fill=BLUE)
    top += 410
words(d, 18, 870, 'Rings: calculated from the starting number. Dots: heard', DIM, 34); im.save(H + '/join.png', optimize=True)
