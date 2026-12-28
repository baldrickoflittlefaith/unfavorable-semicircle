"""The two copies frame by frame.   nice python3 -B copies.py RECOVER.webm RECOVER.mp4 > copies.txt"""
import sys, subprocess, numpy as np
film = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 52, 52, 3).astype(float).mean(3)
a, b = film(sys.argv[1]), film(sys.argv[2]); n = lambda x: (lambda q: (q - q.mean(1, keepdims=True)) / q.std(1, keepdims=True))(x.reshape(208, -1)); m = n(a) @ n(b).T / 2704; d = np.diag(m)
print("same frame of both copies: lowest likeness %.3f (frame %d), middle %.3f" % (d.min(), d.argmin(), np.median(d)))
w = m.argmax(1); q = np.arange(17, 154); part = lambda i: np.searchsorted([17, 20, 40, 60, 80, 100, 120, 140, 154], i, "right")
print("frames 17 to 153: the nearest frame of the other copy is the same one for %d of 137, and lies in the same part for %d" % ((w[q] == q).sum(), (part(w[q]) == part(q)).sum()))
print("likeness of frame 20 with frame 19: %.3f" % np.corrcoef(b[19].ravel(), b[20].ravel())[0, 1])
