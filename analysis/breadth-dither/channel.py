"""F5: is each channel a regular on/off wave?   nice PYTHON -B analysis/breadth-dither/channel.py > analysis/breadth-dither/channel.txt"""
import sys; sys.path.insert(0, "analysis/breadth-dither"); from stats import *; from dither import *; from scipy.ndimage import gaussian_filter as gf
rng = np.random.default_rng(8)
def fit(v, ok, n=64):
    h, w = v.shape; Y, X = np.mgrid[:h, :w]; t = ok & (rng.random(ok.shape) < .5); s = np.where(v, 1., -1.) * t; F = np.fft.fft2(s, (n, 2 * n))[:, :n]; A = np.abs(F); A[0, 0] = 0; i, j = np.unravel_index(A.argmax(), A.shape); p = np.angle(F[i, j]) + 2 * np.pi * (i * Y / n + j * X / (2 * n)); u = ok & ~t
    return float(((np.cos(p[u]) > 0) == v[u]).mean()), i / n, j / (2 * n)
def run(H, zones, st, h, w, mix=False):
    o = []
    for y in range(0, 129 - h, h):
        for x in range(1, 1024 - w, w):
            s = H[y:y + h, x:x + w]; ok = s >= 0
            if ok.mean() < .7: continue
            f = np.bincount(s[ok], minlength=7) / ok.sum()
            if zones and f[[0, 1, 5]].sum() > .01 and f[6] > .01: continue
            v = np.isin(s, st)
            if mix: v = v.copy(); v[ok] = rng.permutation(v[ok])
            o.append(fit(v, ok))
    return np.array(o)
if __name__ == "__main__":
    a = np.stack([gf(rng.normal(size=(128, 1024)), (12, 50)) for _ in range(3)], 2); a = np.array([.2, .5, .5]) + .05 * a / a.std(); FS, TB = (spoil(states(steps(a, k)), rng) for k in ("Floyd-Steinberg", "three below, equal"))
    for h, w in ((6, 12), (8, 16), (12, 24)):
        for nm, st in (("green", (1, 2, 3)), ("blue", (3, 4, 5))): r = run(H0, True, st, h, w); print(f"{h} x {w} {nm}: BREADTH {r[:, 0].mean():.3f} ({len(r)} windows), shuffled {run(H0, True, st, h, w, True)[:, 0].mean():.3f}, Floyd-Steinberg {run(FS, False, st, h, w)[:, 0].mean():.3f}, three below {run(TB, False, st, h, w)[:, 0].mean():.3f}", "| turns per row, tenths:", np.percentile(r[:, 1], (10, 50, 90)).round(2).tolist(), "per column", np.percentile(r[:, 2], (10, 50, 90)).round(2).tolist(), flush=True)
