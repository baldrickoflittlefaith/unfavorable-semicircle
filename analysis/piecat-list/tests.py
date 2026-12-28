"""Small tests on Piecat's list of December 25, 2026. Marks in CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=2 nice PYTHON -B analysis/piecat-list/tests.py > analysis/piecat-list/tests.txt      (numpy, scipy, ffmpeg; under 1 GB)"""
import glob, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt
from scipy.spatial import ConvexHull
rng = np.random.default_rng(1)
raw = lambda f, *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", *a[:0], "-i", f, *a, "-"], capture_output=True).stdout
like = lambda a, b: float(np.corrcoef(a, b)[0, 1])

print("1. LANYARD"); R = 2000; T = 3.33326 / 5
x = np.frombuffer(raw(glob.glob("one-offs/second-channel/*LANYARD*.mp4")[0], "-map", "0:a", "-ac", "1", "-f", "f32le", "-ar", "44100"), np.float32).astype(float)
b = sosfiltfilt(butter(6, 150, fs=44100, output="sos"), x)
n = len(b) // 441; e = np.sqrt((b[:n * 441].reshape(n, 441) ** 2).mean(1)); t = (np.arange(n) + .5) / 100
def fold(a, z, beats, order=None):
    """mean loudness in 4 bins a beat; 'order' puts the beats in another order"""
    k0 = int(np.ceil(a / T)); K = int(z / T) - k0; q = np.floor((t / T - k0) * 4).astype(int); ok = (q >= 0) & (q < 4 * K); g = (np.bincount(q[ok], e[ok], 4 * K) / np.bincount(q[ok], minlength=4 * K)).reshape(K, 4)
    if order is not None: g = g[order(K)]
    g = g - g.mean(0); r = (np.arange(K) + k0) % beats; return np.array([g[r == i].mean(0) for i in range(beats)]).ravel()
Q = [(0, 22.2), (22.2, 44.5), (44.5, 66.7), (66.7, 88.9)]
for m in (3, 4, 5, 6, 7):
    f = [fold(a, z, m) for a, z in Q]
    for j in (1, 2, 3):
        c = np.array([like(f[0], fold(*Q[j], m, rng.permutation)) for _ in range(2000)]); s = [round(like(f[0], np.roll(f[j], 4 * i)), 2) for i in range(m)]
        print(f"   groups of {m}, quarter {j + 1} against quarter 1: likeness {s[0]:.2f}; share of random orders as high {np.mean(c >= s[0]):.4f}; by shift in beats {s}")

print("3. MOTH and DIAGONAL")
def ratio(p):
    h = p[ConvexHull(p).vertices]; area = ConvexHull(p).volume; d = np.roll(h, -1, 0) - h; d /= np.linalg.norm(d, axis=1)[:, None]
    w = np.ptp(h @ np.c_[-d[:, 1], d[:, 0]].T, 0); sin = np.abs(d[:, None, 0] * d[None, :, 1] - d[:, None, 1] * d[None, :, 0]); np.fill_diagonal(sin, 0)
    with np.errstate(divide="ignore"): A = np.where(sin > .02, w[:, None] * w[None] / np.maximum(sin, 1e-9), np.inf)
    return area / A.min()
def trim(p, share):
    """without the outermost points, by distance along 180 directions"""
    if not share: return p
    k = np.pi * np.arange(180) / 180; q = (p - p.mean(0)) @ np.linalg.inv(np.linalg.cholesky(np.cov(p.T))).T; v = q @ np.array([np.cos(k), np.sin(k)]); lo, hi = np.quantile(v, [share / 20, 1 - share / 20], 0); return p[((v >= lo) & (v <= hi)).all(1)]
def flat(c): u = np.linalg.svd(c - c.mean(0), full_matrices=False)[2]; return (c - c.mean(0)) @ u[:2].T
C = lambda f: np.frombuffer(open(f, "rb").read(), np.uint8).reshape(-1, 3).astype(float)
D = C("viewer/composites/one-offs/diagonal.rgb"); D = D[D.max(1) > 0]
M = {n: C(f"viewer/composites/series/moth-{n}.rgb") for n in (0, 1)}; M = {n: v[rng.choice(len(v), min(len(v), 60000), False)] for n, v in M.items()}
u = rng.normal(size=(2000, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
for s in (0, .01):
    print(f"   {s:.0%} taken off: MOTH 0 {ratio(trim(flat(M[0]), s)):.3f}, MOTH 1 {ratio(trim(flat(M[1]), s)):.3f}", end="; ")
    r = []
    for a in u: b1 = np.cross(a, [1, 0, 0] if abs(a[0]) < .9 else [0, 1, 0]); b1 /= np.linalg.norm(b1); P = D @ np.c_[b1, np.cross(a, b1)]; r.append(ratio(trim(P, s)))
    g = [ratio(trim(flat(M[0]) @ (rng.normal(size=(2, 2))) + rng.normal(size=(len(M[0]), 2)) * 1.5, s)) for _ in range(30)]
    print(f"DIAGONAL, {len(D)} points, 2,000 directions: highest {max(r):.3f}, middle {np.median(r):.3f}; MOTH squashed with scatter: lowest {min(g):.3f}, middle {np.median(g):.3f}")

print("4. dots on even rows (counted from 0)")
A = "archive-org/unfavorablesemicircle_201912/youtube2/"
def rows(f, parts=20, k=150):
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout); n = np.zeros(50, int)
    for i in range(parts):
        o = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", f"{d * (i + .5) / parts:.3f}", "-i", f, "-map", "0:v", "-frames:v", str(k), "-fps_mode", "passthrough", "-vf", "format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
        for y in np.frombuffer(o, np.uint8).reshape(-1, 50, 50).astype(float):
            v = y - np.median(y)
            if np.mean(np.abs(v) < 12) < .97: continue
            a = np.abs(np.pad(v, 1)); nb = np.max([np.roll(a, (p, q), (0, 1)) for p in (-1, 0, 1) for q in (-1, 0, 1) if p or q], 0); n += ((a > 25) & (a > nb))[1:-1, 1:-1].sum(1)
    return n
for f in [*glob.glob("one-offs/second-channel/*RAPID*"), *sorted(glob.glob(A + "*BROAD 4*") + glob.glob(A + "*DUAL 5*"))]:
    n = rows(f); print(f"   {f.split('/')[-1]}: {n.sum()} dots, {n[::2].sum() / max(n.sum(), 1):.1%} on even rows")
