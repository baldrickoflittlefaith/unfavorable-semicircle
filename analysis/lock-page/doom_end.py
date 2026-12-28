"""doom_end.py LOCK_VIDEO DOOM3.exe : is Doom 3's program still heard in the last seconds of LOCK, and how does the sound end?
A byte at place p is heard at 2.64 + (5,836,800 - p) x 32.697826 / 48,000 s. The bytes are laid out as a wave; from bytes and sound the average of nine bytes' length is subtracted. For each window the likeness at the
calculated place (within 0.05 s) is compared with the highest at 100 wrong places of the program (seed 1), each with the same freedom."""
import sys, subprocess, numpy as np
from scipy.signal import fftconvolve
R = 8000; K = 32.697826*R/48000; T0 = 1494.0;   # 8,000 values a second suffice for 1,468 bytes a second; only the sound from T0 on is read
b = np.fromfile(sys.argv[2], np.uint8).astype(float)[::-1]
x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(T0),"-i",sys.argv[1],"-map","0:a:0","-ac","2","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout, "<f4").reshape(-1,2)[:,0].astype(float)
def flat(v): n = int(9*K)|1; return v-fftconvolve(v, np.ones(n)/n, "same")
def wave(t0, n): i = (np.arange(n)+t0*R-2.64*R)/K; j = np.clip(i.astype(int), 0, len(b)-1); return flat(b[j])
def like(a, w): # a: sound n, w: wave n+2m
    a = a-a.mean(); c = fftconvolve(w, a[::-1], "valid"); s = np.sqrt(np.maximum(fftconvolve(w**2, np.ones(len(a)), "valid"), 1e-9)); return np.abs(c/s/np.sqrt((a**2).sum())).max()
r = np.random.default_rng(1); m = int(.05*R); end = np.flatnonzero(np.abs(x) > .003)[-1]/R+T0; print("sound ends %.3f s, file %.3f s" % (end, len(x)/R+T0)); f = flat(x)
for t, d in [(1500, 5), (1600, 5), (1620, 5), (1630, 5), (1635, 3), (1638, 2), (1640, 2), (1641.8, 2), (1642.8, 1)]:
    a = f[int((t-T0)*R):int((t+d-T0)*R)]; z = b[int((t-2.64)*R/K):int((t+d-2.64)*R/K)]; g = like(a, wave(t-.05, len(a)+2*m)); o = max(like(a, wave(q, len(a)+2*m)) for q in r.uniform(100, 3900, 100))
    print("%.1f to %.1f s: likeness %.2f | highest of 100 wrong places %.2f | zero bytes there %.0f%% | loudness %.3f" % (t, t+d, g, o, 100*(z == 0).mean(), x[int((t-T0)*R):int((t+d-T0)*R)].std()), flush=True)
e = int((end-T0)*R); print("loudness in steps of 0.1 s over the last 1.5 s before the end:", np.round([x[e-int((k+1)*.1*R):e-int(k*.1*R)].std() for k in range(14, -1, -1)], 3))
