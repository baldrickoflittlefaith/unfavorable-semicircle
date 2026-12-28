"""Q2, the added part of CHECKS.txt. From the project folder: PYTHON -B analysis/harvest-bands/phase.py"""
import numpy as np
from scipy.ndimage import uniform_filter1d as U
raw = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3); p = raw[:, [c for c in range(750) if c % 15 != 8]].astype(float)[629:699]
y = (p - U(p, 15, axis=1)).clip(-4, 4) * np.hanning(700)[None, :, None]; c = np.arange(700)
def ray(a): n = len(a); R = abs(np.exp(1j * a).mean()); return R, np.exp(-n * R * R), np.degrees(np.angle(np.exp(1j * a).mean()))
for f, name in ((1 / 6, "1/6"), (1 / 6 + 3 / 700, "check, 1/6 + 3/700"), (1 / 6 - 3 / 700, "check, 1/6 - 3/700")):
    Z = (y * np.exp(-2j * np.pi * f * c)[None, :, None]).sum(1); print("frequency", name)
    for L, s in (("rows 630-674", slice(0, 45)), ("rows 676-699", slice(46, 70))):
        z = Z[s, :2]; w, v = np.linalg.eigh(z.conj().T @ z); u = z @ v[:, -1].conj() if False else z @ v[:, -1]       # the direction in red and green in which the line is strongest
        a = np.angle(u); print("  %s: share of the line in its strongest direction %.2f; phases (degrees) %s" % (L, w[-1] / w.sum(), np.degrees(a).round().astype(int).tolist()))
        print("     ONE place: R %.2f p %.1e at %.0f | THREE: R %.2f p %.1e at %.0f | STEP: R %.2f p %.1e, %.0f degrees a row" % (*ray(a), *ray(3 * a), *ray(np.diff(a))))
