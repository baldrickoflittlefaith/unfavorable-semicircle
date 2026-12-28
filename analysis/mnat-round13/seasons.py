"""Test 16 of CHECKS.txt: how wide are the eight large seasons? nice PY -B analysis/mnat-round13/seasons.py > analysis/mnat-round13/seasons.txt   (from the project folder)"""
import glob, numpy as np; Z = np.load("analysis/layout/tab.npz", allow_pickle=True); rng = np.random.default_rng(16); LAG = np.arange(60, 141); s, C = Z["season"], Z["rgb"].astype(float)
print("seasons in the table:", {str(k): int((s == k).sum()) for k in np.unique(s)})
def flat(x): k = np.ones(401) / 401; return x - np.stack([np.convolve(np.pad(x[:, c], 200, "edge"), k, "valid") for c in range(3)], 1)
def like(y): e = (y * y).sum(1).mean(); return np.array([(y[l:] * y[:-l]).sum(1).mean() / e for l in LAG])
def local(y): return y[np.argsort(np.arange(len(y)) + rng.uniform(0, 25, len(y)))]
P = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(-1, 3).astype(float) if glob.glob("viewer/composites/one-offs/harvest.rgb") else None
from PIL import Image
photo = np.array(Image.open("wiki/_site/x.png").convert("RGB")) if False else None
def picture(h):
    a = np.fft.ifft2(np.fft.fft2(rng.normal(size=(h + 40, 140, 3)), axes=(0, 1)) / (.004 + np.hypot(*np.meshgrid(np.fft.fftfreq(h + 40), np.fft.fftfreq(140), indexing="ij")))[..., None] ** 1.3, axes=(0, 1)).real[:h, :100]; return a.reshape(-1, 3)
for k in (4, 5, 6, 7, 9, 10, 16, 17):
    x = C[s == k]; y = flat(x); r = like(y); sh = np.array([like(local(y)) for _ in range(200)]); top = sh.max(0); o = np.argsort(r)[::-1]; r1 = (y[1:] * y[:-1]).sum() / (y * y).sum(); h = 0; got = []
    for _ in range(10):
        n = len(y); p = picture(n // 100 + 60)[: int(n / .97)]; p = p[rng.random(len(p)) > .03][:n]; p = p[np.argsort(np.arange(len(p)) + rng.uniform(0, 3, len(p)))]; p = flat(p); q = (p[1:] * p[:-1]).sum() / (p * p).sum(); a = max(q / max(r1, .02) - 1, 0); p = p / p.std() + rng.normal(size=p.shape) * a ** .5; z = like(p); b = LAG[z.argmax()]; got.append(int(b)); h += abs(b - 100) <= 2
    print(f"season {k:2d}, {len(y)} videos, neighbours {r1:.2f}: best distances {[(int(LAG[i]), round(r[i], 3)) for i in o[:6]]}; at 100: {r[40]:.3f}, rank {int((r > r[40]).sum()) + 1} of 81; shuffles beaten 200 of 200 at {int((r > top).sum())} distances (100 among them: {bool(r[40] > top[40])}); plants named at 100: {h} of 10 {sorted(got)}", flush=True)
