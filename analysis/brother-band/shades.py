"""A second, assumed filling for viewing: the shade changes at every outline along a line across the bars.   ... shades.py PICTURE"""
import runpy, sys
F = runpy.run_path("analysis/brother-band/fill.py"); globals().update({k: v for k, v in F.items() if not k.startswith("__")})
f = open(OUT + "shades.txt", "w")
def lattice(w, k0, k1, v0, v1, r0, c0):
    k, v = np.meshgrid(np.arange(k0, k1), np.arange(v0, v1)); k = k - (k + v) % 2; r, c = (k - v) // 2 - r0, (k + v) // 2 - c0; i = (r >= 0) & (c >= 0) & (r < w.shape[0]) & (c < w.shape[1]); return np.where(i, w[r.clip(0, w.shape[0] - 1), c.clip(0, w.shape[1] - 1)], False)
def shades(l, half=5):
    from scipy.ndimage import uniform_filter1d
    p = np.pad(l.astype(float), ((half, half), (0, 0)), mode="edge"); w = uniform_filter1d(p, 2 * half + 1, axis=0)[half:-half] > .5
    s = np.diff(np.c_[np.zeros(len(w), int), w.astype(int)], axis=1) == 1; e = np.cumsum(s, 1) % 2; return e, w
k0, k1 = 366, 494
def view(e, w, Z=6): u = Z / 2 ** .5; h, k = e.shape; X, Y = np.meshgrid(np.arange(int(k * u)), np.arange(int(h * u))); j, i = (X / u).astype(int), h - 1 - (Y / u).astype(int); return np.where(e[i, j] > 0, 225, 25)
for n, img, t, v0, v1 in (("corner copy", corner, 30, -403, -361), ("middle copy", middle, 30, -400, -361), ("average of both", mean, 50, -403, -361), ("middle copy, whole length", middle, 30, -400, -308)):
    e, w = shades(lattice(img > t, k0, k1, v0, v1, H["r0"], H["c0"])); say2 = f"{n}: lines that end in the ground's shade {(e[:, -1] == 0).mean():.3f} of {len(e)}; neighbouring lines agree in {(e[1:] == e[:-1]).mean():.3f} of the places; outlines on a line, middle {np.median((np.diff(np.c_[np.zeros(len(w), int), w.astype(int)], axis=1) == 1).sum(1)):.0f}"
    print(say2); print(say2, file=f)
ok = []; rng = np.random.default_rng(8)
for t in range(20):
    I = np.zeros((190, 190)); k = 45
    while k < 150: q = rng.integers(3, 9); I[60:130, k:min(k + q, 150)] = 1; k += q + rng.integers(3, 9)
    I = (rotate(I, -45, reshape=False, order=1) > .5).astype(float); o = I > minimum_filter(I, 3); T = lattice(I > 0, 95, 285, -12, 13, 0, 0); e, w = shades(lattice(o, 95, 285, -12, 13, 0, 0)); ok.append(((T & (e > 0)).sum() / (T | (e > 0)).sum(), (T == (e > 0)).mean()))
ok = np.array(ok); s_ = f"control, 20 sets of drawn bars, turned and outlined: overlap {np.median(ok[:, 0]):.3f}, lowest {ok[:, 0].min():.3f}; places right {np.median(ok[:, 1]):.3f}"; print(s_); print(s_, file=f)
# the pictures it drew were deleted: the control failed
