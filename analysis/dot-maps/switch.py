# Added after the result: the frame of JALVINSACH from which its dots lie in rows 25 to 27 only. Use: python3 -B switch.py JALVINSACH.mp4 JALVINSACH.webm
import subprocess, sys
import numpy as np
for f in sys.argv[1:3]:
    b = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-an', '-fps_mode', 'passthrough', '-frames:v', '3000', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
    Y = np.frombuffer(b, np.uint8).reshape(-1, 50, 50).astype(np.int16); a = np.abs(Y - np.median(Y, axis=(1, 2))[:, None, None]) > 30
    r = a.sum(2); out = r.sum(1) - r[:, 23:28].sum(1); n = r.sum(1); w = out / np.maximum(n, 1)
    print(f.rsplit('.', 1)[1], 'pixels over 30 levels from the ground, share outside rows 24 to 28, frames counted from 0')
    for i in range(0, 1300, 100): print('   %d to %d: %.2f of %d' % (i, i + 99, out[i:i + 100].sum() / max(1, n[i:i + 100].sum()), n[i:i + 100].sum()))
    k = [out[:c].sum() / max(1, n[:c].sum()) - out[c:].sum() / n[c:].sum() for c in range(100, 2900)]; c = 100 + int(np.argmin([(w[:c] < .5).sum() + (w[c:] >= .5).sum() for c in range(100, 2900)]))
    print('   best single switch at frame %d; frames on the wrong side: %d before, %d after' % (c, (w[:c][n[:c] > 0] < .5).sum(), (w[c:][n[c:] > 0] >= .5).sum())); print('   frames %d to %d, pixels outside / all: ' % (c - 6, c + 5) + ' '.join('%d/%d' % (out[i], n[i]) for i in range(c - 6, c + 6)))
    g = np.median(Y, axis=(1, 2)); print('   brightness of the ground around it: ' + ' '.join('%d' % v for v in g[c - 6:c + 6]), '; frames 896 to 903:', ' '.join('%d' % v for v in g[896:904]))
