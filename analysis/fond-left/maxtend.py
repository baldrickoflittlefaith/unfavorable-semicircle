"""Does MAX TEND, or FEND's sound A, hold FOND's left channel at the same speed?  PY -B maxtend.py FOND.f32 FILE ...   (80 to 400 Hz, one-bit pieces of 20 s, any lag within the file)"""
import sys, subprocess, numpy as np
from scipy.fft import rfft, irfft, rfftfreq
SR = 2000; dec = lambda c: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *c, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "f4")
def bit(x): F = rfft(x); f = rfftfreq(len(x), 1 / SR); F[(f < 80) | (f > 400)] = 0; y = irfft(F, len(x)); return np.sign(y)
a = bit(dec(["-f", "f32le", "-ar", "44100", "-ac", "2", "-i", sys.argv[1], "-af", "pan=mono|c0=c0"]))
for f in sys.argv[2:]:
    b = bit(dec(["-i", f, "-map", "0:a"])); N = 1 << int(np.ceil(np.log2(len(a) + 40000))); A = rfft(a, N); r = []; q = []
    for t in range(0, 1600, 100):
        p = b[t * SR:(t + 20) * SR]
        if len(p) < 20 * SR: break
        for o, y in ((r, p), (q, p[::-1])): z = irfft(A * np.conj(rfft(y, N)), N)[:len(a)] / len(p); k = np.abs(z).argmax(); o.append((round(float(z[k]), 3), round(k / SR - t, 2)))
    print(f.split("/")[-1][:20], "highest", max(r, key=lambda u: abs(u[0])), "middle %.3f" % np.median([abs(u[0]) for u in r]), "; reversed highest", max(q, key=lambda u: abs(u[0])))
