"""Are a video's three colour channels delayed copies of one signal? Best lag and correlation between channels, section by section.
Usage: delays.py FILE.rgb [SECTIONS] [MAXLAG]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
p = load([sys.argv[1]]); k = int(sys.argv[2]) if len(sys.argv) > 2 else 10; M = int(sys.argv[3]) if len(sys.argv) > 3 else 400; n = len(p) // k
for s in range(k):
    x = p[s * n:(s + 1) * n]; x = (x - x.mean(0)) / (x.std(0) + 1e-6); m = 1 << (2 * n).bit_length(); F = np.fft.rfft(x, m, axis=0); out = []
    for a, b in ((0, 1), (1, 2), (0, 2)):
        c = np.fft.irfft(F[:, b] * F[:, a].conj(), m) / n; c = np.r_[c[-M:], c[:M + 1]]; i = np.abs(c).argmax(); out.append(f"{'RGB'[a]}->{'RGB'[b]} lag {i-M:+d} r={c[i]:.3f}")
    print(f"{s*n:>8d}", " | ".join(out))
