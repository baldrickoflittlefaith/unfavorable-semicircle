"""Later addition A, after its results: the mirror at the diagonal without close pairs, places lit or not, and the figure   -> bring2.txt, bring-turned.png"""
import sys; sys.path[:0] = ["analysis/copied-parts"]
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
import bring as B
from bring import *
log2 = open("analysis/copied-parts/bring2.txt", "w")
def say(*a): print(*a); print(*a, file=log2)
P = lay(3, 147); y, x = np.mgrid[:147, :147]; bw = np.where(np.isfinite(P[..., 0]), P.max(2) > 30, np.nan); kinds["lit or not"] = None
for n, f in kinds.items():
    z = less(f(P) if f else bw); t = np.rot90(z[:, ::-1], 3); ty, tx = np.rot90(y[:, ::-1], 3), np.rot90(x[:, ::-1], 3); r = []
    for d in range(-6, 7):
        far = np.maximum(abs(np.roll(ty, (d, d), (0, 1)) - y), abs(np.roll(tx, (d, d), (0, 1)) - x)) > 10; r.append(round(like(np.where(far, z, np.nan), np.roll(t, (d, d), (0, 1)))[0], 3))
    say(n, "| quarter turn %.3f" % like(z, np.rot90(z))[0], "half turn %.3f" % like(z, np.rot90(z, 2))[0], "| mirrored at a diagonal, moved along it by -6 to 6, pairs over 10 pixels apart:", *r)
z = less(bw); t = np.rot90(z); k = np.isfinite(z) & np.isfinite(t); a, b, w = np.where(k, z, 0), np.where(k, t, 0), k.astype(float); g = lambda v: G(v, 7) / G(w, 7)
L = (g(a * b) - g(a) * g(b)) / np.sqrt((g(a * a) - g(a)**2) * (g(b * b) - g(b)**2)); say("likeness of the surroundings (Gauss 7): share of places above 0.1: %.2f, above 0.2: %.2f, below -0.1: %.2f" % ((L > .1).mean(), (L > .2).mean(), (L < -.1).mean())); C = []
for d in range(8, 41, 4):
    for e in ((d, 0), (0, d), (d, d), (d, -d)):
        t2 = np.roll(t, e, (0, 1)); k2 = np.isfinite(z) & np.isfinite(t2); C.append(like(z, t2)[0])
say("quarter turn at 36 other moves: at most %.3f" % max(C))
f = np.nan_to_num(P); w = np.isfinite(P[..., 0]).astype(float)[..., None]; s = np.stack([G(f[..., i], 1.2) for i in range(3)], -1) / G(w[..., 0], 1.2)[..., None]; m = np.clip(L, 0, .6) / .6 * 255
im = lambda v: np.asarray(Image.fromarray(np.clip(v, 0, 255).astype(np.uint8)).resize((588, 588), 0)); gap = np.full((588, 12, 3), 128, np.uint8)
Image.fromarray(np.concatenate([im(s), gap, im(np.rot90(s)), gap, im(np.stack([m] * 3, -1))], 1)).save("analysis/copied-parts/bring-turned.png")
