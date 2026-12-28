"""tone_mono.py : the tone of 1,203 Hz in RECOVER and RUN, and LONE's tone, measured by phase over one stretch."""
import numpy as np; from values import load
for n, s, a, d, lo, hi in (("RECOVER", "L", 0, 6.8, 1195, 1210), ("RECOVER", "R", 0, 6.8, 1195, 1210), ("RUN.mp4", "L", 0, 60, 1195, 1210), ("LONE", "one", 17, 16, 1290, 1298), ("LONE", "one", 52, 20, 1290, 1298)):
    x, sr = load(n, s, a, d); N = len(x)*8; F = np.abs(np.fft.rfft((x-x.mean())*np.hanning(len(x)), N)); f = np.fft.rfftfreq(N, 1/sr); g = (f > lo) & (f < hi); k = np.flatnonzero(g)[F[g].argmax()]; print(n, s, f"{f[k]:.3f} Hz, {F[k]/np.median(F[(f > lo-60) & (f < hi+60)]):.0f} times its surroundings, resolution {1/d:.2f} Hz")
