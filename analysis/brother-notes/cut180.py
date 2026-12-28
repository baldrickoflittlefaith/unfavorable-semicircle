"""Test 6c: are the soundtracks one piece cut every 180 s?   python -B cut180.py > cut180.txt"""
from lib import *
Y = {v: ready(v) for v in VID}; LEN = {v: RL.dec(path(v), 44100).shape[1] / 44100 for v in VID}; N = 1 << 21; F = {v: torch.fft.rfft(torch.tensor(y, device=G), N) for v, y in Y.items()}; E = {v: torch.nn.functional.pad((torch.tensor(y, device=G).double() ** 2).cumsum(1), (1, 0)) for v, y in Y.items()}
def corr(piece, v, H):
    p = torch.tensor(piece.copy(), device=G); n = Y[v].shape[1]; c = torch.fft.irfft((torch.fft.rfft(p, N).conj() * F[v]).sum(0), N)[:n - H]; e = (E[v][:, H:] - E[v][:, :-H]).sum(0)[:n - H].float(); return c / (e.clamp(min=.2 * 2 * H).sqrt() * p.norm().clamp(min=1e-3))
tol = 9; print("overlaps expected (ms):", {v: round(1000 * (l - 180), 1) for v, l in LEN.items()}); false = np.r_[np.linspace(.02, .5, 150), np.linspace(-.15, -.02, 50)]; votes = collections.Counter(); JJ = {}
for sec in (1., 2., 3.):
    H = int(sec * SR); C1 = {(x, r): corr(Y[x][:, int(180 * SR) - H:int(180 * SR)], r, H) for x in VID for r in VID}; C2 = {(y, r): torch.nn.functional.max_pool1d(corr(Y[y][:, :H], r, H)[None, None], 2 * tol + 1, 1, tol)[0, 0] for y in VID for r in VID}       # X taken up to 180.000 s exactly, so Y begins where X's piece ends
    def J(x, y, d=0.):
        b = (0., 0, 0.); k = int(H - d * SR)
        for r in VID:
            a, c = C1[x, r], C2[y, r]; n = min(len(a), len(c) - k); lo = max(0, -k); m = torch.minimum(a[lo:n], c[lo + k:n + k])
            if r == x: m = m[:-2 * int(.1 * SR)]
            if len(m): v, i = m.max(0); b = max(b, (float(v), r, (int(i) + lo) / SR))
        return b
    T = {(x, y): J(x, y) for x in VID for y in VID if x != y}; fl = {q: np.array([J(*q, d)[0] for d in false]) for q in T}; print("pieces of %.0f s; false overlaps: middle %.3f, highest %.3f" % (sec, np.median(np.concatenate(list(fl.values()))), max(f.max() for f in fl.values())))
    for q in sorted(T, key=lambda q: -T[q][0])[:16]:
        x, y = q; v = T[q][0]; a = v > fl[q].max(); b = v >= max(T[x, z][0] for z in VID if z != x) and v >= max(T[z, y][0] for z in VID if z != y); votes[q] += a and b; print("  %d then %d: J %.3f, false highest %.3f middle %.3f, both in %s at %.2f s%s%s" % (x, y, v, fl[q].max(), np.median(fl[q]), T[q][1], T[q][2], "  above false" if a else "", "  best both ways" if b else ""), flush=True)
print("JOINS (two of three lengths):", [("%d-%d" % q, n) for q, n in votes.most_common() if n >= 2])
