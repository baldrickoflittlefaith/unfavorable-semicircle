"""BROTHER in colour.  u3, u8, u19 = red, green, blue (order assumed).
Step 1, exact: values fixed by the bars.  They only ever take a few combinations, and three groups of pixels have just one:
   red 255 blue 0  -> green always 128 (183 exact values, and no limit above it in 1,478 pixels)
   red 128 blue >0 -> green always 255 (no exact 128 in 1,158 pixels, 286 limits above 128), blue 128
   red 192         -> all 192
Step 2, filled: the other pixels are a choice between two or three colours.  The faint box edges give a score, misfit(38) - misfit(19).
   How that score behaves for a true 19 and a true 38 is learned from step 1's groups (real pixels, known answer).
Prints how often the choice is right on known pixels held out of the learning."""
import numpy as np, sys
from PIL import Image
T = sys.argv[1]; OUT = "analysis/sn-bars/pictures/"
L = np.fromfile(T + "/brother.low", "u1").reshape(-1, 37).astype(int); X = np.fromfile(T + "/brother.exact", "u1").reshape(-1, 37) > 0
g = np.fromfile(T + "/brother.fit2", np.dtype([("u", "u1", 37), ("g", "f4", (4, 39))]))["g"]
r, l8, l19, x8, x19 = L[:, 1], L[:, 6], L[:, 17], X[:, 6], X[:, 17]; zero = l19 == 0; N = len(r)
bins = np.array([-1e9, -200, -100, -50, -20, -5, 5, 15, 30, 60, 100, 200, 400, 800, 1e9])
def score(j): return np.digitize(np.clip(g[:, j, 38] - g[:, j, 19], -1e8, 1e8), bins) - 1
def ratio(s, A, B):  # how much likelier each score is for A (true 19) than B (true 38)
    a = np.bincount(s[A], minlength=len(bins)) + .5; b = np.bincount(s[B], minlength=len(bins)) + .5; return (a / a.sum() / (b / b.sum()))[s]
s8, s19 = score(0), score(1)
open8 = ~x8 & (l8 <= 18); A8 = open8 & (r == 38) & zero; B8 = open8 & (r == 19) & ~zero
A19 = ~x19 & (l19 <= 18) & (r == 19) & ~zero | ~x19 & (l19 <= 18) & (r == 38) & ~zero & x8; B19 = ~x19 & (l19 <= 18) & (r == 38) & (l8 > 19)
R8, R19 = ratio(s8, A8, B8), ratio(s19, A19, B19)
half = np.arange(N) % 2 == 0; t = ratio(s8, A8 & half, B8 & half); t2 = ratio(s19, A19 & half, B19 & half)
print(f"held-out half: green, true 128 called right {np.mean(t[A8 & ~half] > 1):.2f}, true 255 called right {np.mean(t[B8 & ~half] <= 1):.2f}; blue, true 128 {np.mean(t2[A19 & ~half] > 1):.2f}, blue 255 (mostly) {np.mean(t2[B19 & ~half] <= 1):.2f}")
rgb = np.zeros((N, 3), int); how = np.zeros(N, int)  # how: 0 guess, 1 fixed by the combination rule, 2 all three exact from bars
rgb[:, 0] = r; conf = np.ones(N)
m = (r == 38) & zero; rgb[m, 1] = 19; how[m] = 1
m = (r == 19) & ~zero; rgb[m, 1:] = (38, 19); how[m] = 1
m = r == 29; rgb[m, 1:] = 29; how[m] = 1
m = (r == 19) & zero; p = 63 / .124 / 2526; q = np.where(x8, 1., np.where(l8 > 19, 0., p * R8 / (p * R8 + 1 - p)))
rgb[m, 1] = np.where(q[m] > .5, 19, 38); conf[m] = np.maximum(q, 1 - q)[m]; how[m & (x8 | (l8 > 19))] = 1
m = (r == 38) & ~zero  # pink 255 128 128, pale yellow 255 255 128, white
f = np.array([.405, .09, .505]); P = np.stack([R8 * R19, R19, np.ones(N)], 1); P[x8, 1:] = 0; P[l8 > 19, 0] = 0; P[l19 > 19, :2] = 0; P[~x8 & (l8 <= 18), 0] += 0
# How common each colour is depends on the surroundings: learn it separately by how many of the 24 neighbours have red 128 (exact, from bar 3)
nb = np.pad((r == 19).reshape(100, 100).astype(int), 2); near = (sum(nb[i:i + 100, j:j + 100] for i in range(5) for j in range(5)).ravel() - (r == 19)); group = np.digitize(near, [1, 2, 4, 7, 10])
w = np.zeros((m.sum(), 3))
for b in range(6):
    k = group[m] == b; h = f.copy()
    for _ in range(200): v = P[m][k] * h; v /= v.sum(1, keepdims=True); h = v.mean(0)
    w[k] = v; e8 = (x8 & (l8 == 19))[m][k]; print(f"   neighbours with red 128, group {b}: {k.sum()} pixels, pink / pale yellow / white {h.round(2)};  bars alone: pink {e8.sum() / .124 / max(k.sum(), 1):.2f}, limit above 128 {np.mean(l8[m][k] > 19):.2f} (about 0.25 if none is pink)")
c = w.argmax(1); rgb[m, 1:] = np.array([(19, 19), (38, 19), (38, 38)])[c]; conf[m] = w.max(1); how[m & x8] = 1; how[x8 & x19] = 2
print("pixels: all three exact from the bars %.3f; settled by bars plus the combination rule %.3f more; filled %.3f, of which average confidence %.2f" % ((how == 2).mean(), (how == 1).mean(), (how == 0).mean(), conf[how == 0].mean()))
print("exact separately: red 1.000, green %.3f, blue %.3f" % (x8.mean(), x19.mean()))
im = np.minimum(rgb * 255 / 38 + .5, 255).astype(np.uint8); im[im == 195] = 192
sv = lambda a, n: Image.fromarray(np.asarray(a, np.uint8).reshape(100, 100, 3)).save(OUT + n)
sv(im, "brother-colour-filled.png"); e = im.copy(); e[how == 0] = (0, 0, 0); sv(e, "brother-colour-settled-only.png"); e = im.copy(); e[how < 2] = (0, 0, 0); sv(e, "brother-colour-exact-only.png")
b = im.reshape(100, 100, 3).astype(float); p = np.pad(b, ((2, 2), (2, 2), (0, 0)), "edge"); sv(sum(p[i:i + 100, j:j + 100] for i in range(5) for j in range(5)) / 25, "brother-colour-smoothed.png")
u, n = np.unique(im, axis=0, return_counts=True); print("colours used:", [(tuple(map(int, u[i])), int(n[i])) for i in np.argsort(-n)])
