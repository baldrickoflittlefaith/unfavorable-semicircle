"""Draws DELOCK's still picture from delock.py's averages, lines greyed out, and checks how it is built: are the three colours one picture or three, does the
moving part follow the still one, and how smooth is it? Run after delock.py."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
z = np.load(DATA + "/delock-average.npz"); m, safe = z["mean"], z["safe"]; bright = m.mean(2) > 100      # the lines themselves, not specks that flashed once
yy, xx = np.mgrid[:100, :100]; dist = np.sqrt(np.stack([(yy - r) ** 2 + (xx - c) ** 2 for r, c in zip(*np.where(bright))]).min(0)); use = dist >= 2; Z = 8
def lv(x): l, h = np.percentile(x[use], 1), np.percentile(x[use], 99); return ((x - l) / (h - l)).clip(0, 1)
def out(im, name): im = np.where((dist < 2)[..., None], .5, im); Image.fromarray((im * 255).astype(np.uint8)).resize((100 * Z, 100 * Z), 0).save(f"{HERE}/pictures/{name}")
C = [lv(m[:, :, c]) for c in range(3)]; out(np.stack(C, 2), "delock-still-colour.png")
for c, n in enumerate(("red", "green", "blue")): out(np.stack([C[c]] * 3, 2), f"delock-still-{n}.png")
# lines filled from the nearest clean pixels, for a whole picture
f = m.copy(); w = (dist >= 2).astype(float)
def blur(x, s): k = np.exp(-np.arange(-9, 10) ** 2 / (2 * s * s)); k /= k.sum(); x = np.apply_along_axis(lambda v: np.convolve(v, k, "same"), 0, x); return np.apply_along_axis(lambda v: np.convolve(v, k, "same"), 1, x)
wb = blur(w, 1.5); wide = blur(w, 3.5)
for c in range(3): s = blur(m[:, :, c] * w, 1.5) / np.maximum(wb, 1e-9); t = blur(m[:, :, c] * w, 3.5) / np.maximum(wide, 1e-9); f[:, :, c] = np.where(w > 0, m[:, :, c], np.where(wb > .05, s, t))
g = np.stack([lv(f[:, :, c]) for c in range(3)], 2); Image.fromarray((g * 255).astype(np.uint8)).resize((800, 800), 0).save(HERE + "/pictures/delock-still-lines-filled.png")
print("colours against each other in the still picture, safe pixels: red-green %.2f, green-blue %.2f, red-blue %.2f" % tuple(np.corrcoef(m[:, :, a][safe], m[:, :, b][safe])[0, 1] for a, b in ((0, 1), (1, 2), (0, 2))))
for c, n in enumerate(("red", "green", "blue")):
    x = m[:, :, c]; r = []
    for k in (1, 2, 3, 4, 6, 8, 12): 
        u, v = use[:, k:] & use[:, :-k], use[k:] & use[:-k]; r.append("%d: %.2f across, %.2f down" % (k, np.corrcoef(x[:, k:][u], x[:, :-k][u])[0, 1], np.corrcoef(x[k:][v], x[:-k][v])[0, 1]))
    print(n, "range %.0f to %.0f;" % tuple(np.percentile(x[use], [1, 99])), "likeness to itself, pixels apart:", "; ".join(r))
