"""Is the line at 1/6 a diagonal pattern over the whole picture? See CHECKS.txt. PYTHON -B analysis/harvest-bands/hatch.py"""
import numpy as np
from scipy.ndimage import uniform_filter1d as U
raw = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3); p = raw[:, [c for c in range(750) if c % 15 != 8]].astype(float); L = p @ [.299, .587, .114]; rng = np.random.default_rng(1)
def look(r0, r1, c0, c1, add=0., ph=0., clip=4):
    x = L[r0 - 1:r1, c0 - 1:c1].copy(); r, c = np.mgrid[r0 - 1:r1, c0 - 1:c1]; x += add * np.where((c + r + ph) % 6 < 3, .5, -.5); y = (x - U(x, 15, axis=1)).clip(-clip, clip); y -= y.mean(1, keepdims=True)
    q = y * np.exp(-2j * np.pi * c / 6); z = q.sum(1); R = r[:, 0]; at = lambda f: (z * np.exp(-2j * np.pi * f * R)).sum(); n = len(R); fs = np.arange(n) / n; P = np.array([abs(at(f)) ** 2 for f in fs]); a = at(1 / 6)
    return abs(a) ** 2 / (np.median(P) / np.log(2)), np.degrees(np.angle(a)), 2 * abs(a) / y.size, fs[P.argmax()], P.max() / (np.median(P) / np.log(2))
A = [("bands, rows 630-674", 630, 674, 1, 700), ("bands, rows 676-699", 676, 699, 1, 700), ("striped rectangle", 39, 138, 35, 152), ("  its upper half", 39, 88, 35, 152), ("  its lower half", 89, 138, 35, 152), ("black, top right", 170, 285, 470, 520), ("bottom panel, all", 327, 627, 1, 700), ("top left panel", 200, 320, 150, 370)]
for n, *b in A: v = look(*b); print("%-22s at (1/6, 1/6): %6.1f times chance, phase %4.0f, size %.3f levels | strongest row frequency %.3f with %.1f" % (n, *v))
for add in (.2, .1):
    w = [look(39, 138, 35, 152, add, rng.uniform(0, 6))[0] for _ in range(100)]; print("a pattern %.1f levels high added to the rectangle is seen over 6 times in %d of 100, middle %.1f" % (add, sum(v > 6 for v in w), np.median(w)))
