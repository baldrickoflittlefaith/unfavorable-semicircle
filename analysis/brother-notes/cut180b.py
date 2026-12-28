"""Test 6e.   python -B cut180b.py > cut180b.txt"""
from lib import *
Y = {v: ready(v) for v in VID}; N = 1 << 21; H = SR; tol = 9; F = {v: torch.fft.rfft(torch.tensor(y, device=G), N) for v, y in Y.items()}; E = {v: torch.nn.functional.pad((torch.tensor(y, device=G).double() ** 2).cumsum(1), (1, 0)) for v, y in Y.items()}; C = 180 * SR; rg = np.random.default_rng(7)
def corr(piece, v): p = torch.tensor(piece.copy(), device=G); n = Y[v].shape[1]; c = torch.fft.irfft((torch.fft.rfft(p, N).conj() * F[v]).sum(0), N)[:n - H]; e = (E[v][:, H:] - E[v][:, :-H]).sum(0)[:n - H].float(); return c / (e.clamp(min=.4 * H).sqrt() * p.norm().clamp(min=1e-3))
M = min(y.shape[1] for y in Y.values()) - H
C1 = {(x, a): torch.stack([corr(Y[x][:, C - (a + 1) * H:C - a * H], r)[:M] for r in VID]).half() for x in VID for a in range(4)}; C2 = {(y, b): torch.nn.functional.max_pool1d(torch.stack([corr(Y[y][:, b * H:(b + 1) * H], r)[:M] for r in VID])[:, None], 2 * tol + 1, 1, tol)[:, 0].half() for y in VID for b in range(4)}
false = np.r_[rg.uniform(.03, .6, 15), rg.uniform(-.6, -.03, 15)]; R = {}
for x in VID:
    for y in VID:
        if x == y: continue
        n = 0; hit = []
        for a in range(4):
            for b in range(4):
                if a + b == 0: continue
                v = []
                for d in np.r_[0., false]:
                    k = int(round((1 + a + b + d) * H)); m = torch.minimum(C1[x, a][:, :M - k], C2[y, b][:, k:])
                    m[VID.index(x), max(0, C - (a + 1) * H - 600):] = 0; q = C2[y, b]; v.append(m.max())
                v = torch.stack(v).cpu().numpy(); 
                if v[0] > v[1:].max(): n += 1; hit.append("%d+%d:%.2f/%.2f" % (a, b, v[0], v[1:].max()))
        R[x, y] = n, hit
print("votes of 15; rows X, columns Y:", VID); [print("%3d |" % x, " ".join(" - " if x == y else "%2d " % R[x, y][0] for y in VID)) for x in VID]
for (x, y), (n, h) in sorted(R.items(), key=lambda q: -q[1][0]):
    if n >= 3: print("%d then %d: %d votes%s   %s" % (x, y, n, "  JOIN" if n >= 4 and n > max(R[x, z][0] for z in VID if z not in (x, y)) and n > max(R[z, y][0] for z in VID if z not in (x, y)) else "", " ".join(h)))
