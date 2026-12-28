"""The lead's own check of the landscape in FORM 2. Averages the large pictures (131,072 samples each) and, separately, the middle ones stored before them (32,768 each), one number per 16 samples and nothing cleaned.
If both hold one scene, the large mean shrunk by half must match the middle mean at one place only. python3 -B lead_check.py FORM2.npy OUT.png [FIGURE.png]
The odd and even means agree at any length that is a multiple of 16, because of the fixed pattern inside each 16 samples, so that line proves nothing."""
import sys, numpy as np
from PIL import Image
x = np.load(sys.argv[1], mmap_mode="r")[0]; R = 44100
def mean(a, b, n): s = np.asarray(x[int(a * R):int(b * R)], float); k = len(s) // n; return s[:k * n].reshape(k, n), k
L, kl = mean(678, 803, 131072); M, km = mean(643.9, 675.8, 32768); print("pictures averaged: large", kl, "middle", km)
z = lambda v: (v - v.mean()) / v.std(); c = lambda u, v: float((z(u) * z(v)).mean())
print("odd against even large pictures, all samples: %.2f" % c(L[::2].mean(0), L[1::2].mean(0)), "| with a wrong picture length (131,072 + 2,048 + 16): %.2f" % (lambda W: c(W[::2].mean(0), W[1::2].mean(0)))(mean(678, 803, 133136)[0]))
def match(j):
    big = L.mean(0).reshape(64, 128, 16)[:, :, j]; mid = M.mean(0).reshape(32, 64, 16); out = []
    for jm in range(16):
        m = z(mid[:, :, jm]); F = np.fft.fft2
        for oy in (0, 1):
            for ox in (0, 1): b = np.roll(big, (oy, ox), (0, 1)).reshape(32, 2, 64, 2).mean((1, 3)); r = np.fft.ifft2(F(m) * F(z(b)).conj()).real / m.size; i = np.unravel_index(r.argmax(), r.shape); q = r.copy(); [q.__setitem__(((i[0] + d) % 32, (i[1] + e) % 64), -9) for d in range(-3, 4) for e in range(-3, 4)]; out.append((float(r.max()), float(q.max()), jm, i, oy, ox))
    return max(out)
best = max(((match(j), j) for j in range(16)), key=lambda t: t[0][0]); (r, q, jm, i, oy, ox), j = best; print(f"large shrunk by half against the middle size: best {r:.2f}, best at any other place {q:.2f} (16 x 16 samples and every place tried)")
big = L.mean(0).reshape(64, 128, 16)[:, :, j]; mid = M.mean(0).reshape(32, 64, 16)[:, :, jm]; b2 = np.roll(big, (oy + 2 * i[0], ox + 2 * i[1]), (0, 1))
g = lambda v, k: np.kron(np.clip((v - np.percentile(v, 1)) / np.ptp(np.percentile(v, (1, 99))) * 255, 0, 255).astype(np.uint8), np.ones((k, k), np.uint8))
A, B = g(b2, 8), g(mid, 16); Image.fromarray(np.vstack([A, np.full((16, A.shape[1]), 0, np.uint8), B])).save(sys.argv[2])
# the figure for the wiki: both means, slid so that the ground is at the bottom and the slope at the left. OUT.png's folder gets nothing else
if len(sys.argv) > 3:
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    BG, INK = "#0c0c0c", "#f3f3f1"; plt.rcParams.update({"font.family": "Noto Sans", "font.size": 24, "figure.facecolor": BG, "savefig.facecolor": BG, "text.color": INK}); fig = plt.figure(figsize=(10, 11))
    for k, (v, t) in enumerate(((np.roll(b2, (-20, -28), (0, 1)), "Average of 42 large pictures"), (np.roll(mid, (-10, -14), (0, 1)), "Average of 42 smaller ones, stored before them"))):
        lo, hi = np.percentile(v, (1, 99)); ax = fig.add_axes([.02, .51 - k * .5, .96, .96 * 10 / 11 / 2]); ax.imshow(v, cmap="gray", vmin=lo, vmax=hi, interpolation="nearest", aspect="auto"); ax.axis("off"); fig.text(.02, .97 - k * .5, t, va="center")
    fig.savefig(sys.argv[3], dpi=100)
