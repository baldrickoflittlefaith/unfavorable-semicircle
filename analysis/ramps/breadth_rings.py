"""BREADTH: is it drawn ring by ring? Finds the ring length, fits a circle to every ring, draws red against green."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from common import *
x = load([DATA + "/breadth-0.s1.rgb"]); c = np.median(x, 0); h = len(x) * 2 // 5; y = x[h:] - c
best = []
for T in np.arange(60, 130, .02):                       # fold: rotate back by one turn every T frames, see how well it adds up
    w = np.exp(-2j * np.pi * np.arange(60000) / T); z = (y[:60000, 0] + 1j * y[:60000, 1]) * w; best.append((max(np.abs(z.mean()), 0), T))
print("best turn lengths, frames", [(round(float(t), 2), round(float(a), 2)) for a, t in sorted(best)[::-1][:3]])
def rings(z, b, T):
    """Per window of T frames: radius spread / radius for the best circle about the centre, and spread of blue."""
    k = int(len(z) / T); r = []
    for i in range(k):
        a, e = int(round(i * T)), int(round((i + 1) * T)); q = np.abs(z[a:e]); r.append((q.mean(), q.std(), b[a:e].std()))
    return np.array(r)
T = 256 / 3
for nm, z, b in (("real", y[:, 0] + 1j * y[:, 1], y[:, 2]), ("red paired with unrelated green", y[:-5000, 0] + 1j * y[5000:, 1], y[:-5000, 2])):
    r = rings(z, b, T); big = r[:, 0] > 8; print(nm, "rings", big.sum(), "median radius %.1f" % np.median(r[big, 0]), "radius spread/radius %.3f" % np.median(r[big, 1] / r[big, 0]), "blue spread %.2f" % np.median(r[big, 2]))
im = []
for a, b in ((0, 1), (0, 2), (1, 2)):
    for p in (x[h:h + 3000], x): 
        k = np.zeros((256, 256)); np.add.at(k, (255 - p[:, b].astype(int), p[:, a].astype(int)), 1); im.append(np.log1p(k) / np.log1p(k).max())
save(np.concatenate([np.concatenate(im[::2], 1), np.concatenate(im[1::2], 1)]), OUT + "/breadth-xy-3000-frames-and-all.png", 2)
s = x[h:h + 1500]; H = 256; t = np.zeros((H, 1500, 3))
for k in range(3): t[(255 - s[:, k]).astype(int), np.arange(1500), k] = 1; t[(254 - s[:, k]).astype(int), np.arange(1500), k] = 1
save(t, OUT + "/breadth-1500-frames-as-waves.png", 1)
