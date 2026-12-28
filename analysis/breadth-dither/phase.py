"""F1: does one smooth number explain the states?   nice PYTHON -B analysis/breadth-dither/phase.py > analysis/breadth-dither/phase.txt"""
import sys; sys.path.insert(0, "analysis/breadth-dither"); from stats import *; from dither import *; from scipy.ndimage import gaussian_filter as gf
RING = {"green cyan blue unchanged/red": (3, 0, 0, 1, 2, 2, 3), "green blue cyan unchanged/red": (3, 0, 0, 2, 1, 1, 3), "green cyan unchanged/red blue": (2, 0, 0, 1, 3, 3, 2)}
h, w = 12, 24; Y, X = np.mgrid[:h, :w]
def score(q, ok, rng, n=128):
    """plane from a random half, share right in the other half; also turns per row and column"""
    t = ok & (rng.random(ok.shape) < .5); c = np.where(t, np.exp(.5j * np.pi * q), 0); F = np.fft.fft2(c, (n, n)); i, j = np.unravel_index(np.abs(F).argmax(), F.shape); p = np.angle(F[i, j]) / (2 * np.pi) + i * Y / n + j * X / n
    v = ok & ~t; return float((np.round(4 * p[v]).astype(int) % 4 == q[v]).mean()), i / n, j / n
def windows(H, ring, rng, mix=False, sets=True):
    out = {"no red": [], "no unchanged": [], "all states": []}
    for y in range(0, 128 - h + 1, 6):
        for x in range(1, 1023 - w + 1, 12):
            s = H[y:y + h, x:x + w]; ok = s >= 0
            if ok.sum() < 180: continue
            f = np.bincount(s[ok], minlength=7) / ok.sum(); k = "no red" if f[[0, 1, 5]].sum() < .01 else "no unchanged" if f[6] < .01 else "all states"
            q = np.array(ring + (0,))[s]
            if mix: q = q.copy(); q[ok] = rng.permutation(q[ok])
            out[k].append(score(q, ok, rng) + (y, x))
    return out
if __name__ == "__main__":
    rng = np.random.default_rng(3); say = lambda nm, o: print(nm.ljust(52), {k: (len(v), round(float(np.mean([a[0] for a in v])), 3)) for k, v in o.items() if v}, flush=True)
    r0 = RING["green cyan blue unchanged/red"]; W = windows(H0, r0, rng); say("BREADTH", W); say("control: shuffled inside the window", windows(H0, r0, rng, True))
    for k in list(RING)[1:]: say("control: ring " + k, windows(H0, RING[k], rng))
    for m in range(3):
        a = np.stack([gf(rng.normal(size=(128, 1024)), (12, 50)) for _ in range(3)], 2); a = np.array([.2, .47, .52]) + .12 * a / a.std(); q = diffuse(np.clip(a, 0, 1)); say(f"control: Floyd-Steinberg, picture {m + 1} by us", windows(spoil(states(q), rng), r0, rng))
    v = np.array([a[1:3] for k in ("no red", "no unchanged") for a in W[k] if a[0] > .6]); f = lambda t: (t + .5) % 1 - .5; print("turns per row (0 to 1), deciles:", np.percentile(v[:, 0], range(10, 100, 10)).round(2).tolist()); print("turns per column (-.5 to .5), deciles:", np.percentile(f(v[:, 1]), range(10, 100, 10)).round(2).tolist())
