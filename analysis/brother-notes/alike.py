"""The comparison of tests 3a and 3b on the graphics card. A window of notes (time, label group, pitch) of A is laid on B at every start, time factor and common step of pitch.
sum = notes of the window that have a partner in B of the same group and pitch (after the step) within about 0.05 s."""
import numpy as np, torch
G = "cuda"; BINW = .05
def factors(lo=.6, hi=1.67, step=.004): return torch.tensor(np.exp(np.arange(np.log(lo), np.log(hi), step)), device=G, dtype=torch.float32)
class Target:
    def __init__(s, t, g, p, F, steps=12, wmax=60.): s.t = torch.tensor(np.asarray(t), device=G, dtype=torch.float32); s.g = torch.tensor(np.asarray(g), device=G); s.p = torch.tensor(np.asarray(p), device=G); s.F = F; s.K = steps; s.lo = -wmax * float(F.max()) - 1; s.nb = int((float(s.t.max()) - s.lo) / BINW) + 4
    def best(s, t, g, p, where=False):           # t from 0; g, p arrays
        t = torch.tensor(np.asarray(t), device=G, dtype=torch.float32); g = torch.tensor(np.asarray(g), device=G); p = torch.tensor(np.asarray(p), device=G); d = s.p[None] - p[:, None]; I, J = torch.nonzero((g[:, None] == s.g[None]) & (d.abs() <= s.K), as_tuple=True)
        if not len(I): return (0, 1., 0, 0.) if where else 0
        dd = d[I, J] + s.K; ku = torch.unique(dd); top = (0, 1., 0, 0.)
        for q in range(0, len(s.F), 64):
            F = s.F[q:q + 64]; b = ((s.t[J][None] - F[:, None] * t[I][None] - s.lo) / BINW); key = (torch.arange(len(F), device=G)[:, None] * (2 * s.K + 1) + dd[None]) * s.nb + b.long().clamp(0, s.nb - 2); h = torch.bincount(key.flatten(), minlength=len(F) * (2 * s.K + 1) * s.nb); h[:-1] += h[1:].clone(); v, k = h.max(0); v = int(v)
            if v > top[0]: k = int(k); f, r = divmod(k, (2 * s.K + 1) * s.nb); e, b0 = divmod(r, s.nb); top = (v, float(F[f]), e - s.K, s.lo + (b0 + 1) * BINW)
        return top if where else top[0]
