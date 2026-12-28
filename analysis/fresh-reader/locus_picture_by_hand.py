"""The shape of one LOCUS video from its frames, with the words of its page alone.  Marked 'mine': not on the page.
  ffmpeg -nostdin -i "LOCUS 0.webm" -an -vf scale=1:1:flags=area,format=rgb24 -f rawvideo v0.rgb      (the average of all pixels of each frame)
  python -B locus_picture_by_hand.py v0.rgb OUT.png"""
import sys
import numpy as np
from PIL import Image
v = np.fromfile(sys.argv[1], 'u1').reshape(-1, 3).astype(float); N = len(v); print('frames', N, '| lasts %.2f s at 30 a second' % (N / 30))
black = v.max(1) < 12                                              # mine: the limit for a black frame
print('black frames %d, one in %.1f' % (black.sum(), N / black.sum()))
q = v[1:].reshape(-1, 6, 3); ok = ~black[1:].reshape(-1, 6); print('squares of six frames after the first frame:', len(q))
use = ok.sum(1) >= 3; m = (q * ok[..., None]).sum(1)[use] / ok.sum(1)[use, None]
lo, hi = np.percentile(m, (.01, 99.99), axis=0); print('squares used', len(m), '| extent in red, green, blue', (hi - lo).round(0), '| middle', np.median(m, 0).round(0))
step = np.abs(np.diff(v, axis=0)).sum(1); good = ~(black[1:] | black[:-1])
print('average change after frame k of six:', *('%.2f' % step[np.arange(len(step)) % 6 == k][good[np.arange(len(step)) % 6 == k]].mean() for k in range(6)))
S = 4; W = 150; ims = []
for a, b in ((0, 1), (2, 1), (0, 2)):                              # red across and green up, as the page says; then two other sides
    h = np.histogram2d(-m[:, b], m[:, a], bins=W, range=((-m[:, b].mean() - 75, -m[:, b].mean() + 75), (m[:, a].mean() - 75, m[:, a].mean() + 75)))[0]
    ims.append(np.clip(h / np.percentile(h[h > 0], 99), 0, 1) ** .6 * 243 + 12)
im = np.hstack(ims).astype('u1'); Image.fromarray(im).resize((im.shape[1] * S // 2, im.shape[0] * S // 2), 1).save(sys.argv[2])
