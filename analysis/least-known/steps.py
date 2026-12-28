"""UPRIGHT: does the picture move on every frame or on every second one? HULL and LOVE beside it.
Mean change of a pixel (0 to 255) on arriving at each frame, frames counted from 0. Run in the project folder: nice python3 -B analysis/least-known/steps.py > analysis/least-known/steps.txt"""
import sys; sys.path.insert(0, 'analysis/least-known')
from measure import *
for name, n in (('UPRIGHT', 50), ('HULL', 50), ('LOVE', 32)):
    f = [x for x in glob.glob(O + '*') if x.split('/')[-1].lstrip('♐').startswith(name + '-')][0]
    p = frames(f, n).astype(np.float32); d = np.r_[np.nan, np.abs(np.diff(p, axis=0)).mean((1, 2, 3))]; i = np.arange(len(d))
    e, o = d[(i % 2 == 0) & (i > 0)], d[i % 2 == 1]
    print(name, len(p), 'frames | middle change arriving at even frames', round(float(np.median(e)), 2), 'at odd frames', round(float(np.median(o)), 2), '| changes of 4 or more: even', int((e >= 4).sum()), 'odd', int((o >= 4).sum()), '| of 1 or more: even', int((e >= 1).sum()), 'odd', int((o >= 1).sum()))
    if name == 'UPRIGHT':
        c = np.ptp(p, axis=3); k = np.flatnonzero((c > 40).any((1, 2))); r, q = np.unravel_index(c[k].max(0).argmax(), (50, 50)); print('  frames with a coloured pixel (colours over 40 apart):', k[0], 'to', k[-1], len(k), '| place: row', r + 1, 'column', q + 1, '| its colour in the middle one', p[k[len(k) // 2], r, q])
        s = p.std((1, 2, 3)); g = np.flatnonzero(s < 40); print('  frames whose spread is under 40:', g[0], 'to', g[-1], '| the last change of 4 or more is at frame', np.flatnonzero(d >= 4)[-1])
        a = np.abs(p[1:] - p[:-1]).mean((1, 2, 3)); print('  frame 131 against 165:', round(float(np.abs(p[131] - p[165]).mean()), 1), '| 131 against 130:', round(float(a[130]), 1))
