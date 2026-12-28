"""Step 6: every picture as a whole against itself at every second degree   -> every.tsv"""
import sys; sys.path[:0] = ["analysis/copied-parts"]
from lib import *; from pics import load
from scipy.ndimage import map_coordinates
P = load()
def soft(f, ok, d): w = ok.astype(np.float32); z = feature(f, ok, d) * w; z = (z - z.sum() / w.sum()) * w; return z / np.sqrt((z**2).sum() / w.sum()), w
for name in sys.argv[1:] or P:
    f, ok, d = P[name]; ok = ok.copy(); q = 2 if name.endswith('left, second') else 1
    if name.startswith('HARVEST top left'): ok[36 // q:136 // q, 34 // q:152 // q] = False       # the striped rectangle
    h, w = f.shape; n = 2 * int(np.ceil(np.hypot(h, w))); T = [soft(f, ok, d)]; rng = np.random.default_rng(1)
    for i in range(60): T.append(soft(*cut(f, ok, rng), d))
    F = lambda a: torch.fft.rfft2(torch.tensor(np.ascontiguousarray(a, dtype=np.float32), device=DEV), (n, n)); FT = [(F(a).cpu(), F(b).cpu()) if n > 2200 else (F(a), F(b)) for a, b in T]; e = torch.arange(n, device=DEV); e = torch.where(e >= n // 2, e - n, e); top = np.zeros(61); R = []; H = int(np.ceil(np.hypot(h, w))); y, x = np.mgrid[:H, :H]; z, k = T[0]
    for m in (0, 1):
        for a in range(0, 360, 2):
            q = np.stack([y - (H - 1) / 2, x - (H - 1) / 2], -1) @ np.linalg.inv(matrix(m, a)).T + ((h - 1) / 2, (w - 1) / 2); g = map_coordinates(k, [q[..., 0], q[..., 1]], order=1) > .98; t = map_coordinates(z, [q[..., 0], q[..., 1]], order=1) * g; A, B = torch.conj(F(t)), torch.conj(F(g.astype(np.float32)))
            for i, (u, v) in enumerate(FT):
                c = torch.fft.irfft2(u.to(DEV) * A, (n, n)); p = torch.fft.irfft2(v.to(DEV) * B, (n, n)); s = c / torch.sqrt(torch.clamp(p, min=1)); s[p < .2 * k.sum()] = -9
                near = m == 0 and min(a, 360 - a) <= 10       # nearly as it is: moves under 32 pixels left out
                if near: r = (e + (H - h) // 2).abs()[:, None] < 32; r = r & ((e + (H - w) // 2).abs()[None] < 32); s[r] = -9
                j = int(s.argmax()); val = float(s.flatten()[j])
                if i: top[i] = max(top[i], val)
                else: yy, xx = divmod(j, n); R.append((val, val / float(p.flatten()[j])**.5, m, a, int(e[yy]) + (H - h) / 2, int(e[xx]) + (H - w) / 2, int(p.flatten()[j])))
    R.sort(reverse=True); r = R[0]; M = np.linalg.inv(matrix(r[2], r[3])); it = -M @ np.array(r[4:6]); ia = r[3] if r[2] else -r[3] % 360; near = lambda q, a, t: q[2] == r[2] and min((q[3] - a) % 360, (a - q[3]) % 360) <= 3 and abs(np.array(q[4:6]) - t).max() <= 6
    s = next(q for q in R[1:] if not near(q, r[3], np.array(r[4:6])) and not near(q, ia, it)); good = r[0] > top.max() and r[0] >= 1.25 * s[0]; g = lambda q: f"{q[0]:.1f}\t{q[1]:.3f}\t{'m' if q[2] else ''}{q[3]}\t{q[4]:g} {q[5]:g}\t{q[6]}"
    line = f"{name}\t{g(r)}\tnext\t{g(s)}\taltered\t{top[1:31].max():.1f}\t{top[31:].max():.1f}\t{'PASS' if good else '-'}"; print(line, flush=True); print(line, file=open(OUT + "every.tsv", "a"))
