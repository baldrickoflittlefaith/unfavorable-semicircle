"""Test 3i: the bright and dark lines read directly. Run with scipy and matplotlib: python -B moth_lines.py"""
import sys, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); from moth_turn import *
from scipy.signal import welch, find_peaks
from scipy.ndimage import gaussian_filter1d
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
x = load(V["MOTH 0 WebM"], 6900.0, 679); fig, ax = plt.subplots(6, 1, figsize=(10, 13), constrained_layout=True)
for a, T in zip(ax, (100, 200, 250, 300, 330, 362)):
    i = int((T + .4928 - 2) * SR); P = []
    for ch in (0, 1): F, p = welch(x[i:i + 4 * SR, ch], SR, nperseg=8192); P.append(10 * np.log10(p + 1e-16))
    y = gaussian_filter1d(np.mean(P, 0), 1); m = (F > 20) & (F < 20000); a.semilogx(F[m], y[m], color="#2a78d6", lw=1); a.set_title(f"{T} s", loc="left"); a.set_ylabel("dB")
    pk = find_peaks(y, prominence=4)[0]; dp = find_peaks(-y, prominence=4)[0]; pk = pk[(F[pk] > 30) & (F[pk] < 18000)]; dp = dp[(F[dp] > 30) & (F[dp] < 18000)]
    print(f"{T} s: bright lines, highest first: {[round(F[k]) for k in pk[::-1][:14]]}\n      dark lines, highest first: {[round(F[k]) for k in dp[::-1][:14]]}")
    for lab, q, g in (("bright", pk, lambda n: np.tan(np.arange(1, n // 2) * np.pi / n)), ("dark", dp, lambda n: np.tan((2 * np.arange(1, n // 2 + 1) - 1) * np.pi / 2 / n))):
        t = np.tan(np.pi * F[q[-10:]] / SR); R = []
        if len(t) < 3: continue
        for n in range(4, 42, 2):
            l = np.sort(g(n)); best = 9e9
            for sh in (0, 1, 2):                       # the highest line heard may be the highest, second or third of the model
                k = min(len(t), len(l) - sh)
                if k < 3: continue
                u = np.log(t[::-1][:k]) - np.log(l[::-1][sh:sh + k]); best = min(best, (u - u.mean()).std())
            if best < 9e9: R.append((round(100 * float(best), 1), n))
        print(f"      {lab}: error of the best numbers of stages, %: {sorted(R)[:5]}")
fig.savefig("analysis/mnat-round14/moth_lines.png", dpi=70)
