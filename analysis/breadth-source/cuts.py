"""Stage A2: as coarse.py, but every candidate is cut into above / not above at 32 levels.   nice TORCH -B analysis/breadth-source/cuts.py WORK > analysis/breadth-source/cuts.txt   (after "controls.py WORK 2")
Leaves WORK/cuts.npz: r, info = size, cut + 32 x channel, way round, row, column, sign."""
from coarse import *
M = torch.tensor(np.load(W + "/maps2.npz")["M"].astype(np.int64), device=D); K = len(M); NQ = 32
def cut(R):
    """channels x places -> (32 x channels) x places, 0 or 1"""
    f = R.flatten(1); s = f[:, ::max(1, f.shape[1] // 200000)].sort(1).values; q = s[:, (torch.linspace(.02, .98, NQ, device=D) * (s.shape[1] - 1)).long()]; return q
class Cuts:
    def __init__(s, M, lst=False):
        s.lst = lst; s.p = (1, 8) if lst else (4, 8); s.t = pics(M, *s.p); s.St, s.Sw = (s.t[:, :, i].sum((-2, -1)) for i in (0, 1)); s.key = None
        if lst: s.t = s.t.flatten(-2)
    def run(s, x):
        """x: 3 x rows x columns, or 3 x entries"""
        R = torch.cat([x, (x * LUM.reshape(3, *[1] * (x.dim() - 1))).sum(0, keepdim=True)]); R = R[:1] if bool((R[0] == R[1]).all() and (R[1] == R[2]).all()) else R; q = cut(R); a, b = s.p; cells = []
        for c in range(len(R)):
            for i in range(0, NQ, 8):
                y = (R[c][None] > q[c, i:i + 8].reshape(-1, *[1] * (x.dim() - 1))).float(); cells.append(F.avg_pool1d(y[:, None], 8)[:, 0] if s.lst else F.avg_pool2d(y[:, None], (a, b))[:, 0])
        B = torch.cat(cells); N = len(B); K = len(s.t)
        if s.lst: m = B.shape[1]; T = s.t.shape[-1]; n = (1 << int(np.ceil(np.log2(m + T))),); rf, ir = (lambda y: torch.fft.fft(y, n[0])), torch.fft.ifft
        else: h, w = B.shape[1:]; th, tw = s.t.shape[-2:]; n = (-(-h // 32) * 32, -(-w // 32) * 32); rf, ir = (lambda y: torch.fft.fft2(y, n)), torch.fft.ifft2
        if s.key != n: s.f = None; s.f = rf(s.t).conj(); s.key = n
        A = rf(torch.complex(B[::2], B[1::2])); best = torch.full((K,), -1., device=D); info = torch.zeros((K, 5), dtype=torch.long, device=D); size = int(np.prod(n)); step = max(1, int(5e7 / (size * 4 * N)))
        if s.lst: V = rf(torch.ones(m, device=D)); 
        for i in range(0, K, step):
            for j in range(0, len(A), 16):
                f = s.f[i:i + step]; g = lambda y: torch.view_as_real(ir(y)); tB, wB = g(f[:, :, 0, None] * A[j:j + 16]), g(f[:, :, 1, None] * A[j:j + 16]); St, Sw = (v[i:i + step].reshape(-1, 4, *[1] * (tB.dim() - 2)) for v in (s.St, s.Sw))
                if s.lst: St, Sw = ir(f[:, :, 0] * V).real[:, :, None, :, None], ir(f[:, :, 1] * V).real[:, :, None, :, None].clamp(min=1e-3)
                elif True: tB, wB = tB[..., :h - th + 1, :w - tw + 1, :], wB[..., :h - th + 1, :w - tw + 1, :]
                vt, vb = Sw - St ** 2 / Sw, (wB - wB ** 2 / Sw).clamp(min=0); r = (tB - St * wB / Sw) / torch.sqrt((vt * vb).clamp(min=1e-6)); r = torch.where((vb > .02 * Sw) & (vt > .3 * Sw), r, 0.)
                if s.lst: full = s.Sw[i:i + step].reshape(-1, 4, 1, 1, 1); r = torch.where(Sw >= .25 * full, r, 0.)
                r = r.movedim(-1, 3).flatten(2, 3); num = r[0, 0, 0].numel(); mx, k = r.abs().flatten(1).max(1); sg = r.flatten(1).gather(1, k[:, None])[:, 0].sign().long(); lag = k % num; k = k // num; P = r.shape[2]; c = k % P + 2 * j; way = k // P
                row, col = (torch.zeros_like(lag), torch.where(lag > m, lag - n[0], lag) * 8) if s.lst else (lag // r.shape[-1] * a, lag % r.shape[-1] * b); u = mx > best[i:i + step]; best[i:i + step] = torch.where(u, mx, best[i:i + step]); info[i:i + step] = torch.where(u[:, None], torch.stack([c, way, row, col, sg], 1), info[i:i + step])
        return best, info
if __name__ == "__main__":
    P, Q = Cuts(M), Cuts(M, True); r = np.full((len(L), K), -1.); I = np.zeros((len(L), K, 6), int); t0 = time.time(); order = sorted(range(len(L)), key=lambda i: (L[i]["kind"], int(L[i]["width"]), int(L[i]["height"])))
    if len(sys.argv) > 2: order = order[::int(sys.argv[2])]
    for c, i in enumerate(order):
        a = np.load(f"{W}/c/{L[i]['number']}.npy")
        for k, (b, q) in ([(4, Q.run(torch.tensor(a, device=D).T.float()))] if L[i]["kind"] == "l" else ((k, P.run(x)) for k, x in sizes(a))):
            b, q = b.cpu().numpy(), q.cpu().numpy(); u = b > r[i]; r[i][u] = b[u]; I[i][u, 0] = k; I[i][u, 1:] = q[u]
        if c % 200 == 0: print(c, round(time.time() - t0), "s", file=sys.stderr, flush=True); np.savez(W + "/cuts.npz", r=r, info=I)
    np.savez(W + "/cuts.npz", r=r, info=I); print(len(order), "candidates,", K, "maps, seconds:", round(time.time() - t0))
