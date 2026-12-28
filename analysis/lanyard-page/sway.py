"""LANYARD: the displacement of each picture against the average one; the pulse by pitch. Later additions 8 and 9 of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lanyard-page/sway.py MP4 > analysis/lanyard-page/sway.txt"""
import sys; sys.path.insert(0, "analysis/lanyard-page")
from tens import *
from scipy.ndimage import gaussian_filter
from scipy.signal import welch
def displacement(P):
    P = np.array([gaussian_filter(q, 1) for q in P]); m = P.mean(0); gy, gx = np.gradient(m); c = slice(2, -2); A = np.stack([-gx[c, c].ravel(), -gy[c, c].ravel(), m[c, c].ravel(), np.ones(46 * 46)], 1); return np.linalg.lstsq(A, (P[:, c, c] - m[c, c]).reshape(len(P), -1).T, rcond=None)[0][:2]
def power(u, f): u = (u - np.polyval(np.polyfit(np.arange(len(u)), u, 1), np.arange(len(u)))) * np.hanning(len(u)); return np.abs(np.exp(-2j * np.pi * np.outer(f, np.arange(len(u)))) @ u) ** 2 / (u ** 2).sum() / len(u)
if __name__ == "__main__":
    b, K = pictures(sys.argv[1]); a = frames(FILE).astype(np.float32).mean(3); wide, near = 1 / np.linspace(2, 60, 1500), 1 / np.linspace(3, 5, 200)
    for n, Q in (("archive", b[K]), ("here", a[K])):
        D = displacement(Q); print(n, "| spread of the displacement: sideways %.2f, vertical %.2f pixels" % tuple(D.std(1)))
        for ax, u in zip(("sideways", "vertical"), D):
            for s in (0, 97, 194):
                v = u[s:s + 97]; z, y = power(v, wide), power(v, near); c = np.array([power(rng.permutation(v), wide).max() for _ in range(500)]); print(f"  {ax}, pictures {s} to {s + 96}: strongest {1 / wide[z.argmax()]:.2f} pictures ({z.max():.2f}); random orders at most {np.percentile(c, 99):.2f} in 99% | near 3.8: {1 / near[y.argmax()]:.2f} ({y.max():.2f}) | amplitude at the strongest {2 * np.sqrt(z.max() * (np.hanning(97) * (v - v.mean())).var() * 97 * 97 / np.hanning(97).sum() ** 2):.2f}")
        if len(sys.argv) > 2 and n == "archive": np.save(sys.argv[2], D)
    x = sound(FILE); print("\nTHE PULSE BY PITCH: depth of the fold at 0.6666 s in dB, share of 200 other lengths as deep, moment of the peak"); L = np.linspace(.4, 1.1, 230); L = L[abs(L - .6666) > .02][:200]
    for lo, hi in ((0, 150), (150, 400), (400, 1000), (1000, 2000), (2000, 2400), (2400, 2850), (2850, 3380), (3420, 3520), (3560, 3800), (4000, 5000)): l = level(band(x, lo, hi), 441); l = np.maximum(l, np.median(l) - 25); v = folds(l, [.6666])[0]; o = folds(l, L)[:, 0]; print(f"  {lo} to {hi} Hz: {v[0]:.1f} dB, {100 * (o >= v[0]).mean():.0f}%, {v[1]:.2f} s")
    f, p = welch(x, R, "hann", 8192); q = dB(p); w = (f > 2300) & (f < 3000); i = np.flatnonzero(w)[1:-1]; top = sorted([(round(float(q[k]), 1), round(float(f[k]))) for k in i if q[k] > q[k - 1] and q[k] > q[k + 1]], reverse=True)[:4]; print("  strongest peaks from 2,300 to 3,000 Hz:", top)
    for g in range(3500, 4300, 100): print(f"  {g} to {g + 100} Hz: {dB(p[(f >= g) & (f < g + 100)].mean()):.1f} dB")
