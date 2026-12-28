"""The three sounds of season 21 by themselves: length, level, strongest lines (no comparison with anything).
Usage: python -B lines.py FOLDER   (FOLDER holds s21-*.wav, 44,100 Hz mono)"""
import sys, glob, numpy as np
from scipy.io import wavfile
from scipy.signal import find_peaks
for f in sorted(glob.glob(sys.argv[1] + "/s21-*.wav")):
    r, x = wavfile.read(f); x = x / 32768.
    print(f.split("/")[-1], len(x), "samples, rms by half second (dB):", [round(20*np.log10(np.sqrt(np.mean(x[i:i+22050]**2))+1e-9), 1) for i in range(0, len(x)-22049, 22050)], "peak %.3f" % abs(x).max())
    n = len(x); S = np.abs(np.fft.rfft(x*np.hanning(n), 4*n)); q = np.fft.rfftfreq(4*n, 1/r)
    P = np.convolve(S**2, np.hanning(int(3/(q[1])))/1, "same"); d = 10*np.log10(P/P.max()+1e-12); p, _ = find_peaks(d, height=-40, prominence=6, distance=int(10/q[1]))
    p = p[np.argsort(-d[p])][:22]; print("   ", "  ".join(f"{q[i]:.1f}({d[i]:.0f})" for i in sorted(p)))
