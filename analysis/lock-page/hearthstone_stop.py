"""hearthstone_stop.py LOCK_VIDEO HEARTHSTONE.exe : is Hearthstone's program heard until LOCK's sound ends, and which byte is heard there?
The program is read backwards at 32 samples of 48,000 a byte. Its place is measured in 4 s from 1,600 s on over the whole program; then windows of 0.3 s are compared at that place (within 0.02 s) and at 60 wrong places.
Slow changes (49 values of 8,000 a second) are subtracted from bytes and sound."""
import sys, subprocess, numpy as np
from scipy.signal import fftconvolve
R = 8000; T0 = 1595.0; K = 32/6; D = np.fromfile(sys.argv[2], np.uint8).astype(float); N = len(D)
x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(T0),"-i",sys.argv[1],"-map","0:a:0","-ac","2","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout, "<f4").reshape(-1,2)[:,0].astype(float)
def flat(v): return v-fftconvolve(v, np.ones(49)/49, "same")
def like(a, w): a = a-a.mean(); c = fftconvolve(w, a[::-1], "valid"); s = np.sqrt(np.maximum(fftconvolve(w**2, np.ones(len(a)), "valid"), 50*len(a))); return np.abs(c/s/np.sqrt((a**2).sum()))
f = flat(x); P = lambda t, d: f[int((t-T0)*R):int((t+d-T0)*R)]; r = np.random.default_rng(1)
# The whole program was searched first (a run of 100 s, results: backwards 0.51 at 1,600 s and 0.49 at 1,625 s, with byte 8,840,036 of build 9554 heard at 1,600 s; forwards 0.16). Here that place is used.
B = flat(D[::-1][(np.arange(int(3200000*K))/K).astype(int)]); off = (N-8840036)*K/R-1600
print("size of the program", N)
# Changed after a first run with a margin of 0.02 s, which found nothing after 1,641 s: the place may drift, so the margin is 0.4 s, the windows are 1 s, and the best place is printed.
def at(t, d, u):
    i = int((u+off)*R); c = like(P(t, d), B[i-3200:i+int(d*R)+3200]); return c.max(), (int(c.argmax())-3200)/R
print("start of window, likeness, seconds from the calculated place, highest of 40 wrong places with the same margin")
for t in [1596, 1600, 1605, 1610, 1615, 1620, 1625, 1628, 1630, 1632, 1634, 1635, 1636, 1637, 1638, 1639, 1640, 1641, 1641.5, 1642, 1642.4, 1642.8]:
    v, q = at(t, 1, t); print("  %.1f  %.2f  %+.4f  %.2f" % (t, v, q, max(at(t, 1, u)[0] for u in r.uniform(100, 1500, 40))), flush=True)
