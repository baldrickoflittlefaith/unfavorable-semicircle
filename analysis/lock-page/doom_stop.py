"""doom_stop.py LOCK_VIDEO DOOM3.exe : when does Doom 3's program stop in LOCK's last seconds, and does it go on from another place of the file? Added after doom_end.py.
Byte p is heard at 2.64 + (5,836,800 - p) x 32.697826 / 48,000 s. Slow changes (49 values of 8,000 a second) are subtracted from bytes and sound.
1: likeness at the calculated place (within 0.02 s) in windows of 0.3 s, and the highest at 60 wrong places. 2: the last second against the whole program, forwards and backwards, at the usual speed;
control: a second from 1,640 s, treated in the same way."""
import sys, subprocess, numpy as np
from scipy.signal import fftconvolve
R = 8000; T0 = 1630.0; K = 32.697826/6; D = np.fromfile(sys.argv[2], np.uint8).astype(float)
x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(T0),"-i",sys.argv[1],"-map","0:a:0","-ac","2","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout, "<f4").reshape(-1,2)[:,0].astype(float)
def flat(v): return v-fftconvolve(v, np.ones(49)/49, "same")
def like(a, w): a = a-a.mean(); c = fftconvolve(w, a[::-1], "valid"); s = np.sqrt(np.maximum(fftconvolve(w**2, np.ones(len(a)), "valid"), 50*len(a))); return np.abs(c/s/np.sqrt((a**2).sum()))
f = flat(x); W = {n: flat(b[(np.arange(int(len(b)*K))/K).astype(int)]) for n, b in (("backwards", D[::-1]), ("forwards", D))}; P = lambda t, d: f[int((t-T0)*R):int((t+d-T0)*R)]; B = W["backwards"]; r = np.random.default_rng(1)
def at(t, d, u): i = int((u-2.64)*R); return like(P(t, d), B[i-160:i+int(d*R)+160]).max()
print("middle of window, likeness at the calculated place, highest of 60 wrong places")
for t in np.arange(1640, 1643.56, .15): print("  %.2f  %.2f  %.2f" % (t+.15, at(t, .3, t), max(at(t, .3, u) for u in r.uniform(100, 3900, 60))))
for t in (1640.0, 1642.8):
    for n, w in W.items(): c = like(P(t, 1), w); q = int(c.argmax()); print("%.1f to %.1f s against the whole program, %s: best %.2f%s" % (t, t+1, n, c.max(), ", %.3f s from the calculated place" % (q/R+2.64-t) if n == "backwards" else ""))
