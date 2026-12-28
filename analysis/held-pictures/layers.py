"""python -B layers.py > layers.txt : change 11 of CHECKS.txt."""
from lib import *
import blend, cells
from scipy.ndimage import map_coordinates, binary_dilation as bd
A, C, free, N, K = blend.A, blend.C, blend.free, blend.N, blend.K; yy, xx, v, w, px, py, W = blend.yy, blend.xx, blend.v, blend.w, blend.px, blend.py, blend.W; rng = np.random.default_rng(1)
def crop(M, cnt): m = M.reshape(W, W, 3); k = cnt.reshape(W, W); return m[26:95, 39:124], k[26:95, 39:124] >= 5
def near(m, ok, ds):
    q = np.where(ok[..., None], m - m[ok].mean(0), 0); w_ = ok.astype(float); var = (q ** 2).sum((0, 1)) / w_.sum(); o = []
    for dy, dx in ds: a = q[dy:, dx:] if dx >= 0 else q[dy:, :dx]; b = q[:q.shape[0] - dy, :q.shape[1] - dx] if dx >= 0 else q[:q.shape[0] - dy, -dx:]; wa = w_[dy:, dx:] if dx >= 0 else w_[dy:, :dx]; wb = w_[:w_.shape[0] - dy, :w_.shape[1] - dx] if dx >= 0 else w_[:w_.shape[0] - dy, -dx:]; o.append(float(((a * b).sum((0, 1)) / max((wa * wb).sum(), 1) / var).mean()))
    return np.array(o)
D = [(0, 1), (1, 0), (0, 2), (2, 0), (0, 4), (4, 0)]
s, M, cnt = blend.fit(A, 1, 0, np.arange(N)); s2, M2, _ = blend.fit(C, 1, 0, np.arange(N)); m, ok = crop(M, cnt); m2, _ = crop(M2, cnt); print("moving layer:", ok.sum(), "cells; the two copies alike:", [round(cells.like(m[ok][:, c], m2[ok][:, c]), 3) for c in range(3)], "; still layer:", [round(cells.like(s[:, c], s2[:, c]), 3) for c in range(3)])
print("a) likeness of neighbours (sideways 1, down 1, 2, 2, 4, 4):", near(m, ok, D).round(2).tolist(), "; reupload:", near(m2, ok, D).round(2).tolist())
def made(crf, vals, k=10):                                     # both layers independent cells; k = parts of a pixel in drawing
    big = lambda L, oy, ox: L[np.floor((np.arange(100 * k) / k - oy + .05) / w).astype(int) + 60][:, np.floor((np.arange(100 * k) / k - ox + .05) / w).astype(int) + 90]
    L1 = rng.permutation(vals[:, 0])[rng.integers(0, len(vals), (W, W, 3))]; L2 = rng.permutation(vals[:, 1])[rng.integers(0, len(vals), (W, W, 3))]; F = []; line = A.mean(0); ln = ~free
    for i in range(N): p = big(L1, 0, 0) * big(L2, max(i - 51, 0) * v, min(i, 51) * v); p = p.reshape(100, k, 100, k, 3).mean((1, 3)); p[ln] = line[ln]; F += [p.clip(0, 255).astype(np.uint8)] * 30
    f = S / "made.mp4"; subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "100x100", "-r", "30", "-i", "-", "-c:v", "libx264", "-threads", "1", "-crf", str(crf), "-pix_fmt", "yuv420p", str(f)], input=np.array(F).tobytes(), check=True)
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, stdin=None).stdout; x = np.frombuffer(b, np.uint8).reshape(N, 30, 100, 100, 3).astype(np.float32).mean(1); return x, f.stat().st_size
q = np.sort(m[ok].mean(1)); vals = np.stack([np.quantile(s.ravel(), np.linspace(0, 1, 2000)), np.quantile(m[ok].ravel(), np.linspace(0, 1, 2000))], 1)
for crf in (18, 26, 32): x, size_ = made(crf, vals); e, l = blend.test(x, 1, 0); _, Mx, cx = blend.fit(x, 1, 0, np.arange(N)); mx, okx = crop(Mx, cx); print(f"   made video, strength {crf}: {size_ * 8 / 87 / 1000:.0f} kbit/s; left-out likeness {np.median(l):.3f}; neighbours {near(mx, okx, D).round(2).tolist()}")
print("b) still layer in the moving layer"); lg = lambda z: np.log(np.maximum(z, .05)); lm = lg(m); ls = lg(np.maximum(s, 1)); y0, x0 = yy / w, xx / w; res = {}; good = ok.astype(float)
for t in range(8):
    B = lm.transpose(1, 0, 2) if t & 4 else lm; G = good.T if t & 4 else good; B = B[::-1] if t & 1 else B; G = G[::-1] if t & 1 else G; B = B[:, ::-1] if t & 2 else B; G = G[:, ::-1] if t & 2 else G; best = []
    for oy in np.arange(-10, B.shape[0] - 25, .25):
        for ox in np.arange(-10, B.shape[1] - 25, .25):
            iy, ix = np.floor(y0 + oy).astype(int), np.floor(x0 + ox).astype(int); u = (iy >= 0) & (ix >= 0) & (iy < B.shape[0]) & (ix < B.shape[1]); u[u] = G[iy[u], ix[u]] > 0
            if u.sum() < 2000: continue
            c = [cells.like(ls[u, k], B[iy[u], ix[u], k]) for k in range(3)]; best.append((np.mean(c), float(oy), float(ox), [round(z, 2) for z in c]))
    best.sort(key=lambda z: -z[0]); res[t] = best[0]; print("  ", "as it is" if t == 0 else f"version {t} (mirrored or turned)", round(best[0][0], 3), best[0][1:], flush=True)
ds = [(0, d) for d in range(6, 31)] + [(d, 0) for d in range(6, 31)] + [(d, d) for d in range(5, 25)] + [(d, -d) for d in range(5, 25)]; a = near(m, ok, ds); z = near(m, ok, [(dy, dx) for dy in range(0, 6) for dx in range(-5, 6)])
P = np.zeros((128, 128)); 
for (dy, dx), r in zip([(dy, dx) for dy in range(0, 6) for dx in range(-5, 6)], z): P[dy % 128, dx % 128] = r; P[-dy % 128, -dx % 128] = r
amp = np.sqrt(np.maximum(np.fft.fft2(P).real, 0)); top = []
for _ in range(200): n_ = np.stack([np.fft.ifft2(np.fft.fft2(rng.normal(size=(128, 128))) * amp).real for _ in range(3)], 2)[:69, :85]; top.append(np.abs(near(n_, ok, ds)).max())
print(f"c) far likeness: largest {np.abs(a).max():.3f} at (down, right) {ds[int(np.abs(a).argmax())]}; noise with the same near likeness: 99% under {np.quantile(top, .99):.3f}, most {max(top):.3f}")
np.savez(S / "layers.npz", m=(m + m2 * m[ok].mean() / m2[ok].mean()) / 2, one=m, ok=ok, s=s, s2=s2, yy=yy, xx=xx)
