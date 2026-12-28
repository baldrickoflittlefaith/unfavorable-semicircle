# Added after the result (see CHECKS.txt, later notes): evening by rows and columns hides a band that runs across the whole frame, so the unevened totals of
# rows and columns are looked at here. Part 1: every real video, compared with the 30 made ones without a drawing. Part 2: JALVINSACH frame by frame.
# Use: python3 -B band.py WORK JALVINSACH.mp4 JALVINSACH.webm
import subprocess, sys
import numpy as np
from count import count
from gate import F, thin
from real import names
S = sys.argv[1]
def lines(M):                        # largest excess of a row or column total over the usual total of the lines at the same place of the 4 grid, the outer two left out
    o = []
    for t in (M.sum(1), M.sum(0)):
        t = t / t.mean(); o += [(t[k] / np.median(t[2:48][(np.arange(2, 48) % 4) == k % 4]), k) for k in range(2, 48)]
    i = int(np.argmax([a for a, k in o])); return o[i][0], 'row' if i < 46 else 'column', o[i][1] + 1
made = {x: max(lines(thin(np.load('%s/%s-%s.npz' % (S, l.split('\t')[0], x))['H']).astype(float).sum((0, 1)).reshape(50, 50))[0] for l in open('gate.tsv') if l[5] in 'nf') for x in F}
print('Fullest row or column against the usual one (rows and columns counted from 1). Highest of 30 made videos without a drawing: MP4 %.2f, WebM %.2f' % (made['mp4'], made['webm'])); G = {}
R = [(n, [lines(np.load('%s/real/%s-%s.npz' % (S, n, x))['H'].astype(float).sum((0, 1)).reshape(50, 50)) for x in F]) for n in names()]
R.sort(key=lambda r: -min(a[0] for a in r[1]))
for n, a in R[:8]: print('%s\tMP4 %.2f %s %d\tWebM %.2f %s %d' % (n, *a[0], *a[1]))
print('Above the made videos in both formats, on the same line: ' + (', '.join(n for n, a in R if a[0][0] > made['mp4'] and a[1][0] > made['webm'] and a[0][1:] == a[1][1:]) or 'none') + '. Of %d videos' % len(R))
def short(H):                        # largest share of a stretch's dots in one row or column, stretches of 100 dots or more
    q = H.astype(float).sum(1).reshape(-1, 50, 50); t = q.sum((1, 2)); k = t >= 100; return np.maximum(q.sum(2).max(1), q.sum(1).max(1))[k] / t[k]
U = [(n, [short(np.load('%s/real/%s-%s.npz' % (S, n, x))['H']) for x in F]) for n in names()]; u = [max(short(np.load('%s/%s-%s.npz' % (S, l.split('\t')[0], x))['H']).max() for l in open('gate.tsv') if l[5] in 'nf') for x in F]
print('Single stretches of 500 frames: highest share of the dots in one row or column (even: 0.02). Made videos MP4 %.3f, WebM %.3f' % (*u,))
for n, a in sorted(U, key=lambda z: -min(b.max() for b in z[1]))[:6]: print('%s\tMP4 %.3f\tWebM %.3f\tstretches over 0.06: %d and %d of %d' % (n, a[0].max(), a[1].max(), (a[0] > .06).sum(), (a[1] > .06).sum(), len(a[0])))
print('\nJALVINSACH, rows counted from 1, whole video')
for x, f in zip(F, sys.argv[2:4]):
    H = np.load('%s/real/JALVINSACH-%s.npz' % (S, x))['H'].astype(float); M = H.sum((0, 1)).reshape(50, 50); q = H.sum(1).reshape(-1, 50, 50); s = q[:, 24:27].sum((1, 2)) / q.sum((1, 2))
    r = M.sum(1) / M.sum(); print('%s: %d dots; share in rows 25, 26, 27, 28: %.3f %.3f %.3f %.3f; in the 46 others together %.4f; rows 25 to 27 in the 500-frame stretches: lowest %.3f' % (x, M.sum(), *r[24:28], 1 - r[24:28].sum(), s.min()))
    c = M[24:27].sum(0); print('   along the band, the 50 columns against their mean: %.2f to %.2f, by place in the 4 grid %s' % (c.min() / c.mean(), c.max() / c.mean(), np.array([np.median(c[k::4]) / c.mean() for k in range(4)]).round(2)))
    d = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-threads', '1', '-i', f, '-an', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE); T = {k: np.zeros(3) for k in ('black', 'colored')}
    while True:
        b = d.stdout.read(2500 * 4000); n = len(b) // 2500
        if not n: break
        Y = np.frombuffer(b[:n * 2500], np.uint8).reshape(n, 50, 50).astype(np.int16); m = np.median(Y, axis=(1, 2)); a = np.abs(Y - m[:, None, None]) > 30
        for k, w in (('black', m <= 5), ('colored', m >= 30)): T[k] += (w.sum(), a[w].sum(), a[w][:, 24:27].sum())
    for k, v in T.items(): print('   %s frames: %d, pixels over 30 levels from the ground: %.1f a frame, of them in rows 25 to 27: %.4f' % (k, v[0], v[1] / v[0], v[2] / v[1]))
