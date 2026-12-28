"""Dots of accepted and disputed videos, ringed. The frames are the ones draw_frames.py picked at random (seed 1); of the three from each video, the one with the most dots is shown. Drawn: the first, middle and last video of each side by date; all ten are counted.
A dot follows the survey's rule: over 10 levels from the background and at least 0.3 of the strongest pixel within two. From the project folder:
nice python3 -B analysis/shorter-pages/dots.py"""
import sys; sys.path.insert(0, "analysis/shorter-pages")
from kit import *; from scipy.ndimage import maximum_filter
src = open("analysis/dots-survey/draw_frames.py").read().split("BG, INK, OR")[0]; ns = {}; exec(src, ns)
def dots(f): y = f.astype(float) @ (.299, .587, .114); m = y - np.median(y); a = abs(m); return m, (a > 10) & (a >= .3 * maximum_filter(a, 5)) & (a == maximum_filter(a, 3))
S = 470; im, d = sheet(3 * (S + 70) + 60); words(d, 10, 44, "Accepted accounts", INK, 42); words(d, 520, 44, "Third channel", ORANGE, 42)
for c, L in enumerate((ns["A"], ns["D"])):
    for r, (n, f) in enumerate(L):
        F = ns["frames"](f); m, k = max((dots(x) for x in F), key=lambda z: z[1].sum()); f_ = F[int(np.argmax([dots(x)[1].sum() for x in F]))]; x, y = 10 + c * 510, 60 + r // 2 * (S + 70) + 56; n = n.replace("FORM, Dec 2019", "FORM, Jan 2020"); lt, dk = int((k & (m > 0)).sum()), int((k & (m < 0)).sum()); print(n, "light", lt, "dark", dk, "| dots in the three frames", [int(dots(q)[1].sum()) for q in F])
        if r % 2: continue
        words(d, x, y - 14, f"{n.split(',')[0]}: {lt} light, {dk} dark", INK, 34); put(im, f_, x, y, S, S); z = S / 50
        for v, u in zip(*np.nonzero(k)): ring(d, x + (u + .5) * z, y + (v + .5) * z, 17, "#ffffff" if m[v, u] > 0 else "#000000", 5)
save(im, "dots.png")
