# Added after the result: are the dots of JALVINSACH's first 900 frames those of 574016, posted 26 days earlier with the same colors? 574016 lacks 127 of the 900 frames
# (the 16th and every seventh after it). Compares the places of pixels over 20 levels from the ground. Use: python3 -B same574016.py 574016.mp4 JALVINSACH.mp4 JALVINSACH.webm
import subprocess, sys
import numpy as np
def read(f, n):
    b = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-an', '-fps_mode', 'passthrough', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
    Y = np.frombuffer(b, np.uint8).reshape(-1, 50, 50).astype(np.int16); g = np.median(Y, axis=(1, 2)); return g, (np.abs(Y - g[:, None, None]) > 20).reshape(len(Y), -1)
g, a = read(sys.argv[1], 2000); print('574016: %d frames, %.1f pixels over 20 levels a frame' % (len(a), a.sum(1).mean()))
for f in sys.argv[2:4]:
    G, b = read(f, 1000); print(f.rsplit('.', 1)[1])
    for s in range(-3, 4):
        i = np.array([k for k in range(900) if k < 15 or (k - 15) % 7]); j = np.arange(len(i)); w = (j < len(a)) & (i + s >= 0); i, j = i[w] + s, j[w]
        x, y = a[j], b[i]; n = x.sum(1) * y.sum(1) / 2500
        print('   moved by %+d frames: ground differs by %.1f levels; pixels in both %d, by chance %.0f, of %d and %d' % (s, np.abs(g[j] - G[i]).mean(), (x & y).sum(), n.sum(), x.sum(), y.sum()))
