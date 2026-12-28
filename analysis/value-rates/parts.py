"""parts.py NAME SIDE CURVE RATE CUT [...] : wave at R/6, R/5, R/4, R/3, R/2, R (geometric mean over the stretches, against 201 bins round each), and the line after all these pitches +- CUT Hz are taken out of a windowed stretch."""
import sys, numpy as np, torch; from rates import *; from track import find
print("name side curve rate | wave at R/6 R/5 R/4 R/3 R/2 R | line before, after")
for k in range(1, len(sys.argv), 5):
    n0, s, cu, R, W = sys.argv[k:k+5]; R, W = float(R), float(W); i, d, ch, f = find(n0); c, sr = probe(P/f); T = min(30., d/3.02); n = int(T*sr)//2*2; o = []; h = torch.hann_window(n, device=dev)
    for a in stretches(P/f, ch, sr, n):
        z = sides(a); x = z.get(s, a[0] if s != "R" or len(a) == 1 else a[1])
        if x.std() < 1e-5: continue
        X = torch.tensor(x[None].copy(), device=dev); X = (X-X.mean())*h; F = torch.fft.rfft(X); p = F.abs()**2; m = med(p, 201)/np.log(2); fr = sr/n; g = lambda q: float((p/m)[0, max(0, round(q/fr)-1):round(q/fr)+2].max()); w = lambda y: (lambda S, k0, r: float(S[0, max(0, round(R/r)-k0-1):round(R/r)-k0+2].max()))(*score(curves(y, sr)[cu], sr)); G = F; q = torch.arange(F.shape[-1], device=dev)*fr
        for e in (6, 5, 4, 3, 2, 1.5, 4/3, 1): G = torch.where((q-R/e).abs() <= W, torch.zeros_like(G), G)
        o.append([g(R/e) for e in (6, 5, 4, 3, 2, 1)]+[w(X), w(torch.fft.irfft(G, n))])
    o = np.exp(np.log(np.array(o)+1e-3).mean(0)); print(f"{n0} {s} {cu} {R} cut {W} |", " ".join("%.1f" % v for v in o[:6]), "| %.1f %.1f" % tuple(o[6:]), flush=True)
