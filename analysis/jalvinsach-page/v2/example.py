"""The two worked examples on JALVINSACH's page: how far row 2 was moved (figures and row-2.png), and ten values of the sound (figures).
python3 -B analysis/jalvinsach-page/v2/example.py [jal.s16 [values after 10:00, 105 for the page]]     run in the project folder
jal.s16: ffmpeg -nostdin -i JALVINSACH.webm -map 0:a -f s16le jal.s16 </dev/null"""
import sys; sys.path.insert(0, 'analysis/shorter-pages')
import numpy as np
from kit import *
O2 = 'viewer/composites/one-offs/'; J = np.fromfile(O2 + 'jalvinsach.rgb', np.uint8).reshape(250, 1000, 3).max(2); H = np.fromfile(O2 + 'harvest.rgb', np.uint8).reshape(700, 750, 3)[0]; H = np.delete(H, np.arange(8, 750, 15), 0).min(1) > 128
x = np.flatnonzero(J[1] >= 50); sh = np.arange(-40, 41); n, w = [], []
for s in sh: y = x - s; y = y[(y >= 0) & (y < 700)]; n.append(len(y)); w.append(int(H[y].sum()))
n, w = np.array(n), np.array(w); share = 100 * w / n; o = np.argsort(share)
print('HARVEST: white', int(H.sum()), 'black', int((~H).sum()), '| row 2 of JALVINSACH: lit pixels', len(x), '| best places (shift, under white, of):', [(int(sh[i]), int(w[i]), int(n[i]), round(float(share[i]), 1)) for i in o[:4]], '| at 0:', int(w[40]), int(n[40]), '| middle of all places %.0f%%' % np.median(share))
im, d = sheet(620); words(d, 20, 48, 'Row 2: dots under white marks, in percent', INK, 36); X = lambda s: 110 + (s + 40) * 10.6; Y = lambda p: 520 - p * 5.6
for p in (0, 25, 50, 75): d.line([110, Y(p), 962, Y(p)], fill='#3a3a3a', width=2); d.text((96, Y(p)), str(p), font=font(34), fill=DIM, anchor='rm')
for s in (-40, -20, 0, 20, 40): d.text((X(s), 556), ('%+d' % s).replace('-', '−') if s else '0', font=font(34), fill=DIM, anchor='mm')
d.line([(X(s), Y(p)) for s, p in zip(sh, share)], fill='#3987e5', width=4, joint='curve'); b = o[0]; ring(d, X(sh[b]), Y(share[b]), 11, '#d95926', 6); words(d, X(sh[b]) + 24, Y(6), '%+d: %d of %d' % (sh[b], w[b], n[b]), INK, 34, 'lm')
d.text((536, 600), 'HARVEST’s marks moved by, in pixels', font=font(34), fill=DIM, anchor='mm'); im.save('analysis/jalvinsach-page/v2/row-2.png', optimize=True)
if len(sys.argv) > 1:
    a = np.memmap(sys.argv[1], '<i2', 'r'); R, f = 44100, 933.5705401; k0 = int(600 * f) + int(sys.argv[2]) if len(sys.argv) > 2 else int(600 * f); k = np.arange(k0, k0 + 10); D = 3369744; best = min(np.arange(0, 1, .05), key=lambda q: abs(np.abs(a[((np.arange(k0, k0 + 4000) + q) * R / f).astype(int)] / 15650.) - np.rint(np.abs(a[((np.arange(k0, k0 + 4000) + q) * R / f).astype(int)] / 15650.))).mean())
    v = lambda t: np.asarray(a[((t + best) * R / f).astype(int)], float) / 31300; p, q = v(k), v(k + D); r = lambda z: np.rint(z).astype(int); A = np.where(r(p), r(p), r(q)); print('from %.3f s, ten values' % (k0 / f)); print('  first playing ', r(p).tolist(), np.round(p, 2).tolist()); print('  second playing', r(q).tolist(), np.round(q, 2).tolist()); print('  A', ['?' if c == 0 else int(c) for c in A]); print('  B first', ['?' if c == 0 else int(2 * u - c) for c, u in zip(A, r(p))]); print('  B second', ['?' if c == 0 else int(2 * u - c) for c, u in zip(A, r(q))])
