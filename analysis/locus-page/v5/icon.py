"""One pixel of the first icon in LOCUS 2, followed from the wave to its colour, and the whole icon from one copy and from 17.
  python -B analysis/locus-page/v5/icon.py DIR       DIR holds s2.f32, h1.npy and h2.npy, which
  analysis/fresh-reader/locus_files_by_hand.py DIR icon OUT.png   needs and writes (heights of every pair of LOCUS 2, read from the sound alone)
Draws icon-steps.png beside this file and prints every number of the table on the page."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); DIR = sys.argv[1]; OWN = sys.argv
sys.argv = ['x', DIR, 'none']; sys.path.insert(0, H + '/../../shorter-pages')
exec(open(H + '/../../fresh-reader/locus_files_by_hand.py').read().split('SAID =')[0])
from PIL import Image
from kit import font, sheet, words, ring, INK, DIM, ORANGE, BLUE, GREEN
A, B = np.load(DIR + '/h1.npy'), np.load(DIR + '/h2.npy'); x = load(2); PH = 34
FIRST = 1943948; LEN = 48 * 48 * 3; places = [FIRST + 33832 * k for k in range(16)] + [3494416]
read = lambda p: tobytes(B[p + 40:p + 40 + LEN], A[p + 40:p + 40 + LEN])
copies = np.array([read(p) for p in places]); many = np.median(copies, 0).astype(int)
print('17 places of the head, in bytes of the reading:', places); print('times:', ', '.join('%d:%02d:%04.1f' % (p / 180 // 3600, p / 180 % 3600 // 60, p / 180 % 60) for p in places))
print('likeness of each copy with the median of all:', np.round([like(c, many) for c in copies], 3).tolist())
print('bytes of one copy equal to the median: %.3f to %.3f, within 8: %.3f to %.3f' % (min((c == many).mean() for c in copies), max((c == many).mean() for c in copies), min((abs(c - many) <= 8).mean() for c in copies), max((abs(c - many) <= 8).mean() for c in copies)))
row, col = 37, 34; at = ((47 - row) * 48 + col) * 3; pair = FIRST + 40 + at
raw = heights(x, 2 * pair, 6, PH); hi = [None] * 3
print('pixel: row %d from the top, column %d (counted from 1); byte %d of the picture, reading place %d, %.3f s = 3:00:%05.2f' % (row + 1, col + 1, at + 1, pair, pair / 180, pair / 180 - 10800))
CODE = alaw(np.arange(256)); rows = []
for k, name in enumerate(('blue', 'green', 'red')):
    a, b = A[pair + k], B[pair + k]; low = [254, 255, 0, 1, 2, 3, 4, 5][int(np.abs(LOW - a).argmin())]; h = int(np.abs(CODE - b).argmin())
    n = low + 256 * h; v = n - 65536 if n > 32767 else n; by = int(round(v / 256)) + 128
    rows.append((name, raw[2 * k], raw[2 * k + 1], a, b, low, h, v, by, many[at + k])); print('%-5s | wave %.1f, %.1f | restored %.1f, %.1f | bytes of the WAV file %d, %d | number %d | byte %d | 17 copies %d' % rows[-1])
# drawing
im, d = sheet(1330); words(d, 18, 50, "The wave of LOCUS 2 at 3:00:08.5", INK, 36)
n0 = pair - 3; t = np.arange(0, 18, .05); w = resample_poly(x[n0 * 8 - 64:(n0 + 9) * 8 + 128], 32, 1, window=('kaiser', 8.)); W = lambda u: w[((u * 4 + 64) * 32 + PH * 4).astype(int)]
X = lambda u: 125 + u * 50; Y = lambda h: 250 - h * 1.35
for h in (-100, 0, 100): d.line([110, Y(h), 985, Y(h)], fill="#333333", width=2); d.text((100, Y(h)), str(h).replace('-', '−'), font=font(34), fill=DIM, anchor="rm")
d.line([(X(u), Y(v)) for u, v in zip(t, W(t))], fill="#a5a5a2", width=4)
for u in range(18):
    k = u // 2; v = (A if u % 2 == 0 else B)[n0 + k]; mine = 3 <= k < 6; c = (BLUE if u % 2 == 0 else ORANGE) if mine else "#5a5a58"; r = 11 if mine else 8
    d.line([X(u), Y(W(np.array([float(u)]))[0]), X(u), Y(v)], fill=c, width=3); d.ellipse([X(u) - r, Y(v) - r, X(u) + r, Y(v) + r], fill=c)
words(d, 18, 440, "Dots: heights after the lost pitches are restored", DIM, 34)
def line(y, name, vals, c=INK): words(d, 18, y, name, DIM, 34); [d.text((a, y), s, font=font(36), fill=c, anchor="ms") for a, s in zip((430, 640, 850), vals)]
m = lambda v: str(v).replace('-', '−'); f = lambda v: f"{v:,}".replace('-', '−')
line(510, "First height", [m('%.1f' % r[3]) for r in rows], BLUE); line(560, "Second height", [m('%.1f' % r[4]) for r in rows], ORANGE)
line(610, "Two bytes", ["%d, %d" % (r[5], r[6]) for r in rows]); line(660, "Number", [f(r[7]) for r in rows]); line(710, "Byte", [str(r[8]) for r in rows], GREEN); line(760, "Meaning", ["blue", "green", "red"])
d.rectangle([925, 480, 985, 765], fill=tuple(int(r[8]) for r in rows[::-1]))
pic = lambda b: Image.fromarray(b.reshape(48, 48, 3)[::-1, :, ::-1].astype('u1')).resize((432, 432), 0)
words(d, 18, 845, "Icon, one copy", INK, 36); words(d, 540, 845, "Median of 17 copies", INK, 36)
im.paste(pic(copies[0]), (18, 870)); im.paste(pic(many), (540, 870))
for x0 in (18, 540): ring(d, x0 + col * 9 + 4, 870 + row * 9 + 4, 20, "#ffffff", 5)
im.save(H + '/icon-steps.png', optimize=True)
