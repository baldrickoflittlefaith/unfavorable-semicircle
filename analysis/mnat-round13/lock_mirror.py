"""Test 7 of CHECKS.txt: LOCK's mirror line. nice PY -B analysis/mnat-round13/lock_mirror.py > analysis/mnat-round13/lock_mirror.txt   (from the project folder; the picture and the measure are those of analysis/mnat-round2/links/lock_mirror.py)"""
import numpy as np; from scipy.ndimage import gaussian_filter as gf
a = np.fromfile("viewer/composites/one-offs/lock.rgb", np.uint8).reshape(-1, 3).astype(float); N, W = 250, 197.36; yy, xx = np.mgrid[0:N, 0:N]; P = a[np.clip(np.round(yy * W + (xx + .5) * W / N - .5).astype(int), 0, len(a) - 1)]; c = (N - 1) / 2; q = np.hypot(yy - c, xx - c); r = q < N / 2 - 1; ri = q.astype(int); rn = np.maximum(np.bincount(ri.ravel()), 1)
rings = lambda p: p - (np.bincount(ri.ravel(), p.ravel()) / rn)[ri]; ANG = np.arange(0, 180, 3.); G = []
for t in ANG:
    s = np.radians(2 * t); dx, dy = xx - c, -(yy - c); X = np.cos(s) * dx + np.sin(s) * dy; Y = np.sin(s) * dx - np.cos(s) * dy; G.append((np.clip(np.round(c - Y), 0, N - 1).astype(int) * N + np.clip(np.round(c + X), 0, N - 1).astype(int))[r])
def scan(u, v):
    a = u[r] - u[r].mean(); a = a / np.linalg.norm(a); v = v.ravel(); o = []
    for g in G: b = v[g]; b = b - b.mean(); o.append(a @ b / np.linalg.norm(b))
    return np.array(o)
rng = np.random.default_rng(7); Q = [rings(P[..., k]) for k in range(3)]; F = [np.fft.rfft2(P[..., k] - P[..., k].mean()) for k in range(3)]
def ph(): return np.exp(1j * np.angle(np.fft.rfft2(rng.normal(size=(N, N)))))
print(len(a), "frames")
for i, j in ((0, 2), (2, 1), (0, 1), (0, 0), (1, 1), (2, 2)):
    z = scan(Q[i], Q[j]); own, one = [], []
    for _ in range(1000):
        h1 = ph(); h2 = ph() if i != j else h1; u = rings(np.fft.irfft2(F[i] * h1, (N, N))); own.append(scan(u, rings(np.fft.irfft2(F[j] * h2, (N, N)))).max()); one.append(scan(u, rings(np.fft.irfft2(F[j] * h1, (N, N)))).max()) if i != j else one.append(own[-1])
    print(f"{'RGB'[i]} against mirrored {'RGB'[j]}: best {z.max():.3f} at {ANG[z.argmax()]:.0f} degrees; 1,000 with phases drawn for each colour: highest {max(own):.3f}, as high {np.mean(np.array(own) >= z.max()):.3f}; with one set of phases: middle {np.median(one):.3f}, highest {max(one):.3f}, as high {np.mean(np.array(one) >= z.max()):.3f}", flush=True)
g43 = None
t = np.radians(86.); dx, dy = xx - c, -(yy - c); X = np.cos(t) * dx + np.sin(t) * dy; Y = np.sin(t) * dx - np.cos(t) * dy; m43 = np.clip(np.round(c - Y), 0, N - 1).astype(int) * N + np.clip(np.round(c + X), 0, N - 1).astype(int)
for s in (3, 6, 12, 24):
    H = [Q[k] - gf(Q[k], s) for k in range(3)]; z = scan(H[0], H[2]); lone = [scan(H[0], H[2][rng.integers(20, 230):, :].copy() if False else np.roll(H[2], tuple(rng.integers(20, 230, 2)), (0, 1))).max() for _ in range(200)]
    B = H[2] / 2 + H[0].ravel()[m43].reshape(N, N) / 2; y = scan(H[0], B)
    print(f"broad shapes over {s} pixels taken off, R against mirrored B: best {z.max():.3f} at {ANG[z.argmax()]:.0f} degrees (at 42: {z[14]:.3f}); 200 moved copies: highest {max(lone):.3f}; planted mirror of half the detail: {y.max():.3f} at {ANG[y.argmax()]:.0f}")
