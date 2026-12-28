"""Stage A: the two red areas against every candidate.   nice TORCH -B analysis/breadth-source/coarse.py WORK > analysis/breadth-source/coarse.txt   (after controls.py)
Leaves WORK/coarse.npz: r = best |r|, info = size, channel (0 to 3 values, 4 to 7 ranks), way round, row, column, sign for every candidate and map."""
import sys, csv, json, time, numpy as np, torch, torch.nn.functional as F
W = sys.argv[1]; L = list(csv.DictReader(open(W + "/list.tsv"), delimiter="\t")); D = "cuda"; torch.set_grad_enabled(False); LUM = torch.tensor([.299, .587, .114], device=D); torch.backends.cuda.cufft_plan_cache.max_size = 8
M = torch.tensor(np.load(W + "/maps.npz")["M"].astype(np.int64), device=D); K = len(M); SIZE = ["as it is", "1024 wide", "2048 wide", "squeezed"]
def pics(M, py, px):
    z, o = (M == 0).float(), (M == 2).float(); t, w = o - z, o + z; q = torch.stack([torch.stack([torch.flip(u, [d for d, b in ((-1, 1), (-2, 2)) if f & b]) if f else u for f in range(4)], 1) for u in (t, w)], 2)      # maps, ways, (t, w), rows, columns
    return F.avg_pool2d(q.flatten(0, 2)[:, None], (py, px))[:, 0].unflatten(0, (len(M), 4, 2)) if py * px > 1 else q
def ranks(R):
    f = R.flatten(1); s = f.sort(1).values.contiguous(); a = torch.searchsorted(s, f.contiguous()); b = torch.searchsorted(s, f.contiguous(), right=True); return ((a + b) * (127.5 / f.shape[1])).reshape(R.shape)
def values(R): R = torch.cat([R, (R * LUM[:, None, None]).sum(0, keepdim=True)]); return torch.cat([R, ranks(R)])
def sizes(a):
    x = torch.tensor(a, device=D).permute(2, 0, 1).float()[None]; h, w = a.shape[:2]
    if h >= 128 and w >= 1024: yield 0, x[0]
    for k, n in ((1, 1024), (2, 2048)):
        m = round(h * n / w)
        if 128 <= m <= 4096 and w != n: yield k, F.interpolate(x, (m, n), mode="bicubic", antialias=True, align_corners=False)[0].clamp(0, 255)
    if not (h == 128 and w == 1024): yield 3, F.interpolate(x, (128, 1024), mode="bicubic", antialias=True, align_corners=False)[0].clamp(0, 255)
class Picture:
    def __init__(s, M, py=2, px=4): s.t = pics(M, py, px); s.py, s.px = py, px; s.St, s.Sw = (s.t[:, :, i].sum((-2, -1)) for i in (0, 1)); s.vt = s.Sw - s.St ** 2 / s.Sw; s.key = None
    def run(s, x):
        """x: 3 x rows x columns -> best score of every map: r, channel, way, row, column, sign"""
        R = values(F.avg_pool2d(x[:, :x.shape[1] // s.py * s.py, :x.shape[2] // s.px * s.px][None], (s.py, s.px))[0]); C, h, w = R.shape; R = R - R.mean((1, 2), keepdim=True); th, tw = s.t.shape[-2:]; n = (-(-h // 32) * 32, -(-w // 32) * 32); K = len(s.t)
        if s.key != n: s.f = None; s.f = torch.fft.rfft2(s.t, n).conj(); s.key = n
        A, B = torch.fft.rfft2(R, n), torch.fft.rfft2(R * R, n); best = torch.full((K,), -1., device=D); info = torch.zeros((K, 5), dtype=torch.long, device=D); q = (h - th + 1, w - tw + 1); step = max(1, int(6e7 / (n[0] * n[1] * C * 4 * 3)))
        for i in range(0, K, step):
            f = s.f[i:i + step, :, :, None]; g = lambda y: torch.fft.irfft2(y, n)[..., :q[0], :q[1]]; tR, wR, wRR = g(f[:, :, 0] * A), g(f[:, :, 1] * A), g(f[:, :, 1] * B); St, Sw, vt = (v[i:i + step, :, None, None, None] for v in (s.St, s.Sw, s.vt))
            r = (tR - St * wR / Sw) / torch.sqrt(vt * ((wRR - wR ** 2 / Sw).clamp(min=0) + .25 * Sw)); m, j = r.abs().flatten(1).max(1); sg = r.flatten(1).gather(1, j[:, None])[:, 0].sign().long(); best[i:i + step] = m; ny = q[0] * q[1]; info[i:i + step] = torch.stack([(j // ny) % C, j // ny // C, (j % ny) // q[1] * s.py, (j % ny) % q[1] * s.px, sg], 1)
        return best, info
class Lists:
    """rows of 1,024 from any entry (steps of 4), whole or at least a quarter"""
    def __init__(s, M): s.t = pics(M, 1, 4).flatten(-2); s.key = None; s.St, s.Sw = s.t[:, :, 0].sum(-1), s.t[:, :, 1].sum(-1)
    def run(s, a):
        x = torch.tensor(a[:len(a) // 4 * 4], device=D).float().reshape(-1, 4, 3).mean(1).T[:, None]; R = values(x)[:, 0]; C, m = R.shape; R = R - R.mean(1, keepdim=True); T = s.t.shape[-1]; n = 1 << int(np.ceil(np.log2(m + T))); K = len(s.t)
        if s.key != n: s.f = None; s.f = torch.fft.rfft(s.t, n).conj(); s.key = n
        V = torch.fft.rfft(torch.ones(m, device=D), n); A, B = torch.fft.rfft(R, n), torch.fft.rfft(R * R, n); best = torch.full((K,), -1., device=D); info = torch.zeros((K, 5), dtype=torch.long, device=D); step = max(1, int(1e8 / (n * C * 4 * 5)))
        for i in range(0, K, step):
            f = s.f[i:i + step, :, :, None]; g = lambda y: torch.fft.irfft(y, n); ft, fw = f[:, :, 0], f[:, :, 1]; tR, wR, wRR, tV, wV = g(ft * A), g(fw * A), g(fw * B), g(ft * V), g(fw * V).clamp(min=1); ok = wV >= .25 * s.Sw[i:i + step, :, None, None]
            vt = wV - tV ** 2 / wV; r = (tR - tV * wR / wV) / torch.sqrt((vt * ((wRR - wR ** 2 / wV).clamp(min=0) + .25 * wV)).clamp(min=1)); r = torch.where(ok & (vt > .3 * wV), r, 0.); mx, j = r.abs().flatten(1).max(1); sg = r.flatten(1).gather(1, j[:, None])[:, 0].sign().long(); lag = j % n; lag = torch.where(lag > m, lag - n, lag); best[i:i + step] = mx; info[i:i + step] = torch.stack([(j // n) % C, j // n // C, torch.zeros_like(lag), lag * 4, sg], 1)
        return best, info
if __name__ == "__main__":
    P, Q = Picture(M), Lists(M); r = np.full((len(L), K), -1.); I = np.zeros((len(L), K, 6), int); t0 = time.time(); order = sorted(range(len(L)), key=lambda i: (L[i]["kind"], int(L[i]["width"]), int(L[i]["height"])))
    if len(sys.argv) > 2: order = order[::int(sys.argv[2])]
    for c, i in enumerate(order):
        a = np.load(f"{W}/c/{L[i]['number']}.npy")
        for k, (b, q) in ([(4, Q.run(a))] if L[i]["kind"] == "l" else ((k, P.run(x)) for k, x in sizes(a))):
            b, q = b.cpu().numpy(), q.cpu().numpy(); u = b > r[i]; r[i][u] = b[u]; I[i][u, 0] = k; I[i][u, 1:] = q[u]
        if c % 250 == 0: print(c, round(time.time() - t0), "s", file=sys.stderr, flush=True)
    np.savez(W + "/coarse.npz", r=r, info=I); print(len(order), "candidates,", K, "maps, seconds:", round(time.time() - t0))
