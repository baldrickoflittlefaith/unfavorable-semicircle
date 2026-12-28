"""Q2, the six corners: see CHECKS.txt. From the project folder: PYTHON -B analysis/harvest-bands/fold.py"""
import numpy as np
from scipy.ndimage import uniform_filter1d as U
raw = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3); p = raw[:, [c for c in range(750) if c % 15 != 8]].astype(float)[629:699]
y = (p - U(p, 18, axis=1)).clip(-4, 4)[:, 12:-12]; y = y[:, :, :]; col = np.arange(12, 688); rng = np.random.default_rng(1)
for name, s in (("rows 630-674", np.arange(45)), ("rows 676-699", np.arange(46, 70))):
    F = np.array([[y[r][(col + r) % 6 == k].mean(0) for k in range(6)] for r in s]); H = lambda f: np.fft.fft(f.mean(0), axis=0)[1:4] / 6
    h = H(F); B = np.array([H(F[rng.integers(0, len(s), len(s))]) for _ in range(200)]); e = np.sqrt((np.abs(B - h) ** 2).mean(0))
    m = F.mean(0); print(name, "| mean of the six places less their middle, red:", m[:, 0].round(3), "green:", m[:, 1].round(3), "blue:", m[:, 2].round(3))
    for i, c in enumerate(("red", "green", "blue")): print("   %-5s harmonics 1, 2, 3 (size over error): %s" % (c, ", ".join("%.3f (%.1f)" % (abs(h[k, i]), abs(h[k, i]) / e[k, i]) for k in range(3))), "| angle of the first %.0f" % np.degrees(np.angle(h[0, i])))
    print("   green after red by %.0f degrees" % np.degrees(np.angle(h[0, 0] / h[0, 1])))
