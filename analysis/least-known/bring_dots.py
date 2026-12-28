"""BRING: does each frame hold stray dots? Written after dots were seen in the player's still, so it describes, and is no blind test.
A dot = connected pixels (8 neighbours) whose largest colour difference from the frame's median is over 60. WebM and MP4 are read alike.
Run in the project folder with numpy, scipy: nice PYTHON -B analysis/least-known/bring_dots.py > analysis/least-known/bring_dots.txt"""
import sys; sys.path[:0] = ['analysis/least-known', 'analysis/shorter-pages']
from measure import *; from scipy import ndimage as N; from kit import *
S = 'one-offs/second-channel/*'
for name, f in [('BRING WebM', glob.glob(S + 'BRING-*webm')[0]), ('BRING MP4', glob.glob(S + 'BRING-*mp4')[0])]:
    p = frames(f, 50).astype(np.int16); m = np.median(p, axis=(1, 2)); d = np.abs(p - m[:, None, None]).max(3); c = []; xy = []; size = []
    for q in d:
        l, n = N.label(q > 60, np.ones((3, 3))); c.append(n)
        if n: xy += N.maximum_position(q, l, range(1, n + 1)); size += list(np.bincount(l.ravel())[1:])
    c = np.array(c); xy = np.array(xy); dark = m.max(1) < 15; light = m.min(1) > 240
    print(name, len(p), 'frames | dots a frame: mean', c.mean().round(2), 'middle', np.median(c), 'most', c.max(), '| frames without', (c == 0).sum(), '| on black', c[dark].mean().round(2), 'on white', c[light].mean().round(2), 'on others', c[~dark & ~light].mean().round(2))
    print('  pixels in a dot, middle', np.median(size), '| dots in each fifth of the height', np.histogram(xy[:, 0], 5, (0, 50))[0], 'and of the width', np.histogram(xy[:, 1], 5, (0, 50))[0])
    s = [set(map(tuple, np.argwhere(q > 60))) for q in d]; same = [len(s[i] & s[i + 1]) / max(1, len(s[i])) for i in range(len(s) - 1)]; print('  share of dot pixels still marked in the next frame', round(float(np.mean(same)), 3), '| 100 frames later', round(float(np.mean([len(s[i] & s[i + 100]) / max(1, len(s[i])) for i in range(len(s) - 100)])), 3))
    if 'WebM' in name:
        im, dr = sheet(790); k = np.linspace(500, 10300, 6).astype(int)
        for i, t in enumerate(k): x, y = i % 3 * 340, 50 + i // 3 * 400; put(im, p[t].astype(float), x, y, 320, 320); dr.rectangle([x, y, x + 319, y + 319], outline='#4a4a48'); words(dr, x, y - 10, f'Frame {t:,}', n=34)
        im.save('analysis/least-known/bring-dots.png', optimize=True)
