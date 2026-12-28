"""BRILL 49999, right side: do the returning passages begin at places of the grid?   PY turned.py PCM > turned.txt"""
from common import *; from scipy.signal import resample_poly
P0, B = .71512, .78331644; q = 4410; x = resample_poly(sound("brill", 2, 1).astype(float), 1, 10); x = x - np.convolve(x, np.ones(441) / 441, "same"); F = 1 << 23; X = np.fft.rfft(x, F); c = np.r_[0, np.cumsum(x * x)]; n = int(B * q); den = np.sqrt(np.maximum(c[n:] - c[:-n], 1e-9)); floor = np.median(den) * .05
for lab, off, step in (("blocks from place to place", 0., 2), ("a third of a block later", 1 / 3, 10)):
    H = []
    for k in range(0, int((len(x) / q - P0 - 2 * B) / B), step):
        i = int(round((P0 + (k + off) * B) * q)); y = x[i:i + n]; ny = np.sqrt((y * y).sum())
        if ny < floor: continue
        for d, z in (("forwards", y), ("turned", y[::-1])):
            C = np.fft.irfft(X * np.conj(np.fft.rfft(z, F)), F)[:len(den)] / np.maximum(den, floor) / ny; C[max(0, i - q):i + q] = 0
            j = int(C.argmax()); 
            if C[j] >= .8:
                a, b, e = C[j - 1:j + 2]; u = (j + .5 * (a - e) / (a - 2 * b + e)) / q; H.append((k, d, u, b, (u - P0) / B))
    for d, want in (("forwards", off), ("turned", (1 - off) % 1)):
        h = [v for v in H if v[1] == d]; r = np.array([(v[4] - want + .5) % 1 - .5 for v in h]); print(f"{lab}, {d}: {len(h)} finds; {(np.abs(r) < .02).sum()} within 2% of the place expected; middle of the error {np.median(np.abs(r)) * B * 1000 if len(r) else 0:.2f} ms")
        if off == 0: 
            s = [(v[0], round(v[4])) for v, w in zip(h, r) if abs(w) < .02]; key = {}
            for a, b in s: key.setdefault(b - a if d == "forwards" else a + b + 1, []).append(a)
            print("   " + "; ".join(f"{'moved by ' + str(m) if d == 'forwards' else 'mirror at place ' + str(m / 2) + ' = ' + format(P0 + m / 2 * B, '.3f') + ' s'}: blocks {min(v)} to {max(v)} ({len(v)})" for m, v in sorted(key.items(), key=lambda g: -len(g[1])) if len(v) > 1)); print("   off the grid: " + "; ".join(f"{v[0]}->{v[4]:.2f} ({v[3]:.2f})" for v, w in zip(h, r) if abs(w) >= .02)[:900], flush=True)
