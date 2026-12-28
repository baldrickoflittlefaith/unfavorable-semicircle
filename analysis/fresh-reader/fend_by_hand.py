"""The pictures of FEND with only the words of its page. FOLDER holds fend0.rgb to fend19.rgb: one colour a frame, made with
ffmpeg -nostdin -i VIDEO -vf scale=1:1:flags=area -pix_fmt rgb24 -f rawvideo fendN.rgb      python -B fend_by_hand.py FOLDER"""
import sys
import numpy as np
D = sys.argv[1] + '/'; like = lambda a, b: float(np.corrcoef(np.ravel(a), np.ravel(b))[0, 1])
v = [np.fromfile(D + 'fend%d.rgb' % n, np.uint8).reshape(-1, 3).astype(float) for n in range(20)]
print('frames in a video', {len(a) for a in v}, '| last two against the one before, greatest difference', max(abs(a[-2:] - a[-3]).max() for a in v))
s = np.concatenate([a[:50000] for a in v]); ch = [s[2 + 29403 * i:2 + 29403 * (i + 1)].reshape(99, 99, 3, 3).mean(2) for i in range(3)]; c3 = ch[2]; yy, xx = np.mgrid[:99, :99]
print('chart 3: likeness of red with the place across %.4f, of green with the place down %.4f' % (like(c3[..., 0], xx), like(c3[..., 1], yy)))
o = (np.arange(9801) % 2) == 0; a, b = ch[0].reshape(-1, 3), ch[1].reshape(-1, 3); A, B = a[o] - a[o].mean(0), b[o] - b[o].mean(0); U, _, V = np.linalg.svd(A.T @ B); R = V.T @ np.diag([1, 1, np.sign(np.linalg.det(V.T @ U.T))]) @ U.T
print('chart 1 to chart 2: turn of %.2f degrees, miss on the other squares %.2f' % (np.degrees(np.arccos((np.trace(R) - 1) / 2)), np.median(np.linalg.norm((a[~o] - a[o].mean(0)) @ R.T + b[o].mean(0) - b[~o], axis=1))))
r = s[88211:999998]; m = r.reshape(-1, 3, 3).mean(1); print('second list: squares', len(m), '| greatest red of a frame', r[:, 0].max())
ax, ay = np.polyfit(c3[..., 0].ravel(), xx.ravel(), 1), np.polyfit(c3[..., 1].ravel(), yy.ravel(), 1); x, y = np.polyval(ax, m[:, 0]).round().astype(int).clip(0, 98), np.polyval(ay, m[:, 1]).round().astype(int).clip(0, 98)
n = np.bincount(y * 99 + x, minlength=9801); g = n > 0; blue = (np.bincount(y * 99 + x, m[:, 2], 9801) / np.maximum(n, 1))[g]; t = c3[..., 2].ravel()[g]; rng = np.random.default_rng(1)
print('squares of chart 3 reached', g.sum(), '| likeness of the two blues %.3f | shuffled, best of 200 %.3f' % (like(blue, t), max(like(blue, rng.permutation(t)) for _ in range(200))))
d = np.flatnonzero(abs(np.diff(s[88211:], axis=0)).max(1) > 6); print('changes over 6 in one of the three numbers', len(d), '| by place in three', np.bincount(d % 3))
f = s[58808:88202]
for name, mid in (('middle of the averages of three frames', (c3.min((0, 1)) + c3.max((0, 1))) / 2), ('middle of the single frames', (f.min(0) + f.max(0)) / 2), ('middle given by the project, not on the page', np.array((127.69, 127.44, 98.19)))):
    k = (m > mid) @ (4, 2, 1); print('boxes, cut at the', name, mid.round(1), np.bincount(k, minlength=8))
