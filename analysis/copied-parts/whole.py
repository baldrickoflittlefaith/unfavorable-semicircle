"""Later addition B: every picture as a whole against itself   -> whole.tsv"""
import sys; sys.path[:0] = ["analysis/copied-parts"]
from lib import *; from pics import load
from scipy.ndimage import map_coordinates
P = load(); P["BRING, 3 pixels left out"] = None
def turned(z, k, p):
    "z and its shown map k turned about the middle, on a canvas n x n"
    h, w = z.shape; M = np.linalg.inv(matrix(*p)); n = h + w if p[1] % 90 else max(h, w); off = .5 if p[1] % 90 == 0 and 0 else 0
    H, W = (h, w) if p[1] % 180 == 0 else (w, h)
    if p[1] % 90: H = W = int(np.ceil(np.hypot(h, w)))
    y, x = np.mgrid[:H, :W]; q = np.stack([y - (H - 1) / 2, x - (W - 1) / 2], -1) @ M.T + ((h - 1) / 2, (w - 1) / 2)
    if p[1] % 90 == 0: r, c = np.round(q[..., 0]).astype(int), np.round(q[..., 1]).astype(int); return z[r, c], k[r, c]
    g = map_coordinates(k, [q[..., 0], q[..., 1]], order=1); return map_coordinates(z, [q[..., 0], q[..., 1]], order=1) * (g > .99), (g > .99).astype(np.float32)
def heights(z, k, z0, k0, pos):
    "z against the turned z0: per position list of (height, likeness, move of the middle, pairs)"
    h, w = z.shape; n = int(2 * np.ceil(np.hypot(h, w))) if len(pos) > 8 else 2 * max(h, w); n += n % 2; cu = lambda a: torch.tensor(np.ascontiguousarray(a, dtype=np.float32), device=DEV); F = lambda a: torch.fft.rfft2(cu(a), (n, n)); a, b = F(z), F(k); sd = float((z[k > 0]**2).mean()); R = []
    for p in pos:
        t, u = turned(z0, k0, p); c = torch.fft.irfft2(a * torch.conj(F(t)), (n, n)); m = torch.fft.irfft2(b * torch.conj(F(u)), (n, n)); v = c / torch.sqrt(torch.clamp(m, min=1)) / sd; v[m < .2 * k.sum()] = -9
        sy, sx = (h - 1) / 2 - (t.shape[0] - 1) / 2, (w - 1) / 2 - (t.shape[1] - 1) / 2; e = torch.arange(n, device=DEV); e = torch.where(e >= n // 2, e - n, e)
        if p == (0, 0): v[(e.abs()[:, None] < 32) & (e.abs()[None] < 32)] = -9
        for _ in range(3):
            i = int(v.argmax()); y, x = divmod(i, n); dy, dx = int(e[y]), int(e[x]); q = float(v[y, x]); R.append((q, q / max(float(m[y, x]), 1)**.5, p, (dy - sy, dx - sx), int(m[y, x])))
            v[((e - dy).abs()[:, None] <= 3) & ((e - dx).abs()[None] <= 3)] = -9
    return sorted(R, reverse=True)
def inverse(r): p = r[2]; return p if p[0] else (0, -p[1] % 360), -np.linalg.inv(matrix(*p)) @ np.array(r[3])
def second(R, shape):
    "the next find that is not the inverse of the first, nor the same move with the edges joined"
    H = np.array(shape); same = lambda r, p, t: r[2] == p and abs((np.array(r[3]) - t + H / 2) % H - H / 2).max() <= 3
    return next(r for r in R[1:] if not same(r, *inverse(R[0])) and not (R[0][2][1] % 180 == 0 and same(r, R[0][2], R[0][3])))
A8 = [(m, a) for m in (0, 1) for a in (0, 90, 180, 270)]

if __name__ == "__main__":
    for name in sys.argv[1:] or P:
        if name.endswith("left out"):
            import bring; a = bring.lay(3, 147); v = raw(a)
        else: v = P[name]
        f, ok, d = v; k = ok.astype(np.float32)
        def prep(f, ok, soft):
            w = ok.astype(np.float32)
            if soft: z = feature(f, ok, d) * w
            else: x = (f > 30).astype(np.float32) if d else f.astype(np.float32); z = (x - smooth(x, w, 4)) * w
            return ((z - z.sum() / w.sum()) * w).astype(np.float32), w
        for soft, pos in ((0, A8), (1, ALL16)):
            z, w = prep(f, ok, soft); R = heights(z, w, z, w, pos); s = second(R, z.shape); null = []; rng = np.random.default_rng(1)
            for i in range(60): g, o = (cut if i < 30 else stretched)(f, ok, rng); null.append(heights(z, w, *prep(g, o, soft), pos)[0][0])
            r = R[0]; good = r[0] > max(null) and r[0] >= 1.25 * s[0]; g = lambda r: f"{r[0]:.1f}\t{r[1]:.3f}\t{'m' if r[2][0] else ''}{r[2][1]}\t{r[3][0]:g} {r[3][1]:g}\t{r[4]}"
            line = f"{name}\t{'soft' if soft else 'pixels'}\t{g(r)}\tnext\t{g(s)}\taltered\t{max(null[:30]):.1f}\t{max(null[30:]):.1f}\t{'PASS' if good else '-'}"; print(line, flush=True); print(line, file=open(OUT + "whole.tsv", "a"))
