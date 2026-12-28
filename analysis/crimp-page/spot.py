"""Is the flicker of RECOVER at 4 seconds the same as that at the start and the end of CRIMP?   python3 spot.py RECOVER.webm CRIMP.webm
RECOVER is 52 x 52, CRIMP 50 x 50: RECOVER's outer pixels are left out (tried at all 9 shifts of up to one pixel).
A run of 20 frames of CRIMP is laid over every run of 20 frames of RECOVER; likeness of all pixels of all frames together (1 is identical)."""
import subprocess, sys, numpy as np
def vid(p, n): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout, "u1").reshape(-1, n, n).astype(float)
r, c = vid(sys.argv[1], 52), vid(sys.argv[2], 50); N = 20
print("brightness summed over the frame, thousands. CRIMP from frame 0:", (c[:22].sum((1, 2)) / 1000).round(1).tolist()); print("RECOVER from frame 120:", (r[120:142].sum((1, 2)) / 1000).round(1).tolist())
e = c[2640:].sum((1, 2)) / 1000; print("CRIMP after the last pause: first and last lit frame, and their values:", *( (int(2640 + np.flatnonzero(e > .5)[0]), int(2640 + np.flatnonzero(e > .5)[-1])) if (e > .5).any() else ("none",)), e.round(1).tolist()[-22:])
def like(a, b): return float(np.corrcoef(a.ravel(), b.ravel())[0, 1])
S = sorted(((like(c[:N], r[k:k + N, 1 + y:51 + y, 1 + x:51 + x]), k, y, x) for k in range(208 - N + 1) for y in (-1, 0, 1) for x in (-1, 0, 1)), reverse=True)
print("best places in RECOVER (likeness, first frame, shift down, shift right):", [(round(a, 3), *b) for a, *b in S[:4]], "| best with another first frame:", [(round(a, 3), *b) for a, *b in S if b[0] != S[0][1]][:2])
k = S[0][1]; m = lambda q: q.sum((1, 2)); a, b = m(c[:N]), m(r[k:k + N]); print("the brightness alone, frame by frame: likeness %.3f; the same after shuffling the frames, highest of 10,000: %.3f" % (like(a, b), max(like(a, np.random.default_rng(i).permutation(b)) for i in range(10000))))
