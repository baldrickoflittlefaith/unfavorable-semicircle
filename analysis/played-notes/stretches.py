"""stretches.py DECODED NAME ...: cuts a sound at silences of 3 s or more and saves the stretches of 5 s or more as NAME.sNN.npz beside it. Silence: every sample of a tenth of a second within 30 of 32,768 of the resting value."""
import sys, numpy as np
D = sys.argv[1]
for n in sys.argv[2:]:
    z = np.load(f'{D}/{n}.npz'); a, fs = z['a'], int(z['fs']); h = fs // 10; m = len(a) // h; b = np.median(a[::97], 0) if np.abs(a[::97]).max() else 0
    on = np.array([np.abs(a[i * h:(i + 1) * h] - b).max() > 30 for i in range(m)]); i = np.flatnonzero(on); cut = np.flatnonzero(np.diff(i) >= 30); s = np.r_[i[0], i[cut + 1]]; e = np.r_[i[cut], i[-1]] + 1; k = 0
    for p, q in zip(s, e):
        if len(s) > 1 and q - p >= 50: k += 1; np.savez(f'{D}/{n}.s{k:02d}.npz', a=a[p * h:q * h], fs=fs); print(f'{n}.s{k:02d}\t{p / 10:.1f}\t{(q - p) / 10:.1f}')
    if len(s) == 1: print(f'{n}\tone stretch\t{i[0] / 10:.1f}\t{(e[0] - s[0]) / 10:.1f}')
