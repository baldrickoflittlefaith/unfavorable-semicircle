"""Later addition D: copies that agree at one move only   -> sharp.tsv"""
import sys; names = sys.argv[1:]; sys.path[:0] = ["analysis/copied-parts"]
from whole import *
import torch.nn.functional as U
def peaks(z, k, z0, k0, top=6):
    h, w = z.shape; n = 2 * max(h, w); cu = lambda a: torch.tensor(np.ascontiguousarray(a, dtype=np.float32), device=DEV); F = lambda a: torch.fft.rfft2(cu(a), (n, n)); a, b = F(z), F(k); sd = float((z[k > 0]**2).mean()); R = []; e = torch.arange(n, device=DEV); e = torch.where(e >= n // 2, e - n, e)
    for p in A8:
        t, u = turned(z0, k0, p); c = torch.fft.irfft2(a * torch.conj(F(t)), (n, n)); m = torch.fft.irfft2(b * torch.conj(F(u)), (n, n)); v = c / torch.sqrt(torch.clamp(m, min=1)) / sd; low = m < .2 * k.sum(); v[low] = 0
        if p == (0, 0): v[(e.abs()[:, None] < 7) & (e.abs()[None] < 7)] = 0
        sy, sx = (h - t.shape[0]) / 2, (w - t.shape[1]) / 2; c = v.clone()
        for j in range(0, n, 128):                                   # middle value of the 9 x 9 round each move, only where it can matter
            i = torch.nonzero(v[j:j + 128] > 3.5); 
            if len(i) == 0: continue
            if len(i) > 20000: i = i[torch.topk(v[j:j + 128][i[:, 0], i[:, 1]], 20000).indices]
            g = torch.arange(-4, 5, device=DEV); y = (i[:, 0, None, None] + j + g[None, :, None]) % n; x = (i[:, 1, None, None] + g[None, None]) % n; c[i[:, 0] + j, i[:, 1]] = v[i[:, 0] + j, i[:, 1]] - v[y, x].flatten(1).median(1).values.clamp(min=0)
        c[v <= 3.5] = 0
        for _ in range(top):
            i = int(c.argmax()); y, x = divmod(i, n); dy, dx = int(e[y]), int(e[x]); R.append((float(c[y, x]), float(v[y, x]) / max(float(m[y, x]), 1)**.5, p, (dy - sy, dx - sx), int(m[y, x]))); c[((e - dy).abs()[:, None] <= 3) & ((e - dx).abs()[None] <= 3)] = 0
    return sorted(R, reverse=True)
if __name__ == "__main__":
    for name in names:
        f, ok, d = P[name]
        def prep(f, ok): w = ok.astype(np.float32); x = (f > 30).astype(np.float32) if d else f.astype(np.float32); z = (x - smooth(x, w, 4)) * w; return ((z - z.sum() / w.sum()) * w).astype(np.float32), w
        z, w = prep(f, ok); R = peaks(z, w, z, w); rng = np.random.default_rng(1); null = [peaks(z, w, *prep(*(cut if i < 30 else stretched)(f, ok, rng)), 1)[0][0] for i in range(60)]; r = R[0]; H = np.array(z.shape); T = np.array(r[3])
        def same(q):
            if q[2] == r[2] == (0, 0): return any(abs((np.array(q[3]) - j * T + H / 2) % H - H / 2).max() <= 3 for j in (-4, -3, -2, -1, 1, 2, 3, 4))
            p, t = inverse(r); return any(q[2] == a and abs((np.array(q[3]) - b + H / 2) % H - H / 2).max() <= 3 for a, b in ((p, t), (r[2], T)))
        s = next((q for q in R[1:] if not same(q)), R[-1]); g = lambda q: f"{q[0]:.1f}\t{q[1]:.3f}\t{'m' if q[2][0] else ''}{q[2][1]}\t{q[3][0]:g} {q[3][1]:g}\t{q[4]}"
        line = f"{name}\t{g(r)}\tnext\t{g(s)}\taltered\t{max(null[:30]):.1f}\t{max(null[30:]):.1f}\t{'PASS' if r[0] > max(null) and r[0] >= 1.25 * s[0] else '-'}"; print(line, flush=True); print(line, file=open(OUT + "sharp.tsv", "a"))
