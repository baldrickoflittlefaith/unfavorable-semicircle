# Four panels from JALVINSACH's WebM: a frame of the first 900 and all their dots added up; a later frame, black like most, and all later dots added up. Use: python3 -B band_picture.py WORK JALVINSACH.webm OUT.png
import subprocess, sys
import numpy as np
from PIL import Image
from count import count
S, f, out = sys.argv[1:]
b = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-an', '-fps_mode', 'passthrough', '-frames:v', '3000', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
Y = np.frombuffer(b, np.uint8).reshape(-1, 50, 50, 3); g = Y.astype(int).mean(3); m = np.median(g, axis=(1, 2)); n = (np.abs(g - m[:, None, None]) > 30).sum((1, 2))
early = [i for i in range(300, 900) if 60 < m[i] < 160 and n[i] >= 9][0]; late = [i for i in range(1000, 3000) if m[i] <= 1 and n[i] >= 9][0]
A = count(f, 900)[0].astype(float).sum((0, 1)); B = np.load(S + '/real/JALVINSACH-webm.npz')['H'].astype(float).sum((0, 1)) - A
P = [Y[early], Y[late]]; Q = [np.repeat((np.clip(z / np.quantile(z, .995), 0, 1) * 255).astype(np.uint8).reshape(50, 50, 1), 3, 2) for z in (A, B)]; w = np.full((300, 12, 3), 128, np.uint8)
big = lambda z: np.kron(z, np.ones((6, 6, 1), np.uint8))
Image.fromarray(np.hstack([big(P[0]), w, big(Q[0]), w, big(P[1]), w, big(Q[1])])).save(out, optimize=True); print('frames shown: %d and %d, counted from 0' % (early, late))
