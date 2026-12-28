"""Test 3n: are the two highest lines where the fitted course puts them? Run with scipy: python -B moth_top.py"""
import sys, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); from moth_loop import *
def cc(t): L = (1 + np.cos(2 * np.pi * .000997 * (361.83 - abs(t - 361.83)) + np.radians(.35))) / 2; h = 97.09 / 255 * np.expm1(4 * L) / np.expm1(4); return h / (2 - h)
def lines(t, d, top=21000.):
    f = np.linspace(20, top, 400000); u = np.pi * f / SR; p = (48 * np.arctan(np.tan(u) / cc(t)) + 2 * d * u) / (2 * np.pi); k = np.flatnonzero(np.diff(np.floor(p)) != 0); return f[k]          # crossings of whole turns
if __name__ == "__main__":
    x = load(V["MOTH 0 WebM"], 6900.0, 679); bad = {0: 0, 1: 0, 2: 0}
    for t in (200, 250, 300, 330, 362, 400, 450, 500):
        i = int((t + .4928 - 2) * SR); s = np.mean([spectrum(x[i:i + 4 * SR, k]) for k in (0, 1)], 0); s = np.convolve(s, np.ones(5) / 5, "same"); o = []
        for d in (0, 1, 2):
            l = np.sort(lines(t, d))[::-1]; l = l[l < 18500][:2]; r = []
            for v in l: m = np.abs(np.log(F[1:-1] / v)) < .12; j = np.flatnonzero(m)[s[m].argmax()]; h = s[j] - np.median(s[m]); r.append((round(float(v)), round(float(F[1:-1][j])), round(float(h), 1))); bad[d] += abs(F[1:-1][j] / v - 1) > .02 or h < 3
            o.append(f"d={d}: " + ", ".join(f"calculated {a}, heard {b} ({c:+} dB)" for a, b, c in r))
        print(f"{t} s | " + " | ".join(o))
    print("lines missed (over 2% off, or under 3 dB), of 16:", bad)
