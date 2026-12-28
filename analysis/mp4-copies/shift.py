"""shift.py : distance between the WebM and YouTube's MP4 of CLEAN, both channels, from the waves (whole samples and fraction)"""
from base import *; import numpy as np
from lib import left, video, FS
for n in (0, 1, 2):
    for side, a, b in ((1, 990., 997.), (1, 100., 107.), (0, 800., 807.)):
        x, y = left(video(n), a, b, side), left(video(n, "rar"), a, b, side); m = min(len(x), len(y)); x, y = x[:m] - x[:m].mean(), y[:m] - y[:m].mean(); c = np.fft.irfft(np.fft.rfft(y, 2 * m) * np.conj(np.fft.rfft(x, 2 * m))); k = np.arange(-2500, 2501); v = c[k]; j = int(v.argmax()); d = (v[j-1] - v[j+1]) / 2 / (v[j-1] - 2 * v[j] + v[j+1])
        print("CLEAN %d %s %d s: MP4 later by %.2f samples = %.5f s, likeness %.4f" % (n, "right" if side else "left", a, k[j] + d, (k[j] + d) / FS, v[j] / np.sqrt((x @ x) * (y @ y))))
