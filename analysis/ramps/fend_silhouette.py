"""FEND's silhouette, three ways: the 99 x 99 chart (blue channel), the 303,930 sorted colours put back at x = red, y = green
(brightness = blue), and both together at one size."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from colourplace import *
C = np.load(TMP + "/fendC2.npy"); Q = np.load(TMP + "/fend.npy")[29404:]
n = 254; m, k = place(Q, 0, 1, 2, 256); m, k = m[:n, :n], k[:n, :n]; print("cells filled", (k > 0).mean(), "colours per filled cell", k[k > 0].mean())
w = (k > 0).astype(float); f = blur(m * k, .6) / np.maximum(blur(k.astype(float), .6), 1e-3); f[blur(w, .6) < .15] = 0
b = np.asarray(Image.fromarray(C[..., 2].astype(np.float32)).resize((n, n), Image.BICUBIC)).copy()
g = lambda a: np.where(a > 0, (a - 25) / 155, 0).clip(0, 1)
hi = np.where(f > 0, f, b)
save(np.concatenate([g(b), g(f), g(hi)], 1), OUT + "/fend-silhouette-chart-sorted-both.png", 3, smooth=True)
o = f > 0; print("agreement of sorted colours with the chart: r = %.3f" % np.corrcoef(f[o], b[o])[0, 1]); r = np.random.default_rng(0)
print("shuffled blue, max of 200: %.3f" % max(np.corrcoef(r.permutation(f[o]), b[o])[0, 1] for _ in range(200)))
