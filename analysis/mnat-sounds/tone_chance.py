"""Claim A, A4: how often do other places have the two main tones of season 21? Usage: python -B tone_chance.py WORK > tone_chance.txt
Every 0.4 s window, every 0.2 s: the strongest peak of 250 to 450 Hz and of 550 to 750 Hz. Counted: interval within 10 cents of 1,157; pitch too, within 10 cents of 333.5 Hz; and levels within 6 dB."""
import sys, glob, numpy as np
from scipy.io import wavfile
W = sys.argv[1]; SR = 44100; n = int(.4 * SR); w = np.hanning(n); Z = 8 * n; f = np.fft.rfftfreq(Z, 1 / SR); A, B = [np.where((f > a) & (f < b))[0] for a, b in ((250, 450), (550, 750))]
def go(x, sl=1.):
    c = np.zeros(4, int)
    if sl != 1: x = np.interp(np.arange(0, len(x) - 1, sl), np.arange(len(x)), x)
    sd = .1 * x.std()
    for a in range(0, len(x) - n, int(.2 * SR)):
        p = x[a:a + n]
        if p.std() < sd: continue
        S = np.abs(np.fft.rfft(p * w, Z)); i, j = A[S[A].argmax()], B[S[B].argmax()]; iv = 1200 * np.log2(f[j] / f[i]); ok = abs(iv - 1157) <= 10; pt = ok and abs(1200 * np.log2(f[i] / 333.5)) <= 10; c += [1, ok, pt, pt and abs(20 * np.log10(S[j] / S[i])) <= 6]
        if pt and x is D: print("      DELOCK at %.1f s" % ((a + n / 2) / SR))
    return c
D = wavfile.read(W + "/delock.wav")[1] / 32768.; print("windows, interval, interval and pitch, and levels"); print("   DELOCK", go(D)); t = np.zeros(4, int)
for g in sorted(glob.glob(W + "/other/[rh]*.wav")) + [W + "/retio.wav", W + "/loyal.wav"]: x = wavfile.read(g)[1] / 32768.; t += go(x); t += go(x[:len(x) * 5 // 8], .625)
print("   22 other recordings, own speed and slowed 1.6 times", t, "shares", np.round(t / t[0], 5))
