"""tone.py NAME SIDE CURVE RATE [...] : is the line only twice a steady tone? Strength of the wave at R/2 and R; the line before and after 2 Hz round R/2 (and R/4, 3R/4, R) are taken out."""
import sys, numpy as np, torch; from rates import *; from track import find
def test(k, side, cu, R0, T=30.):
    i, d, ch, f = find(k); c, sr = probe(P/f); T = min(T, d/3.02); n = int(T*sr)//2*2; o = []
    for a in stretches(P/f, ch, sr, n):
        s = sides(a); x = s.get(side, a[0] if side != "R" or len(a) == 1 else a[1])
        if x.std() < 1e-5: continue
        X = torch.tensor(x[None].copy(), device=dev); F = torch.fft.rfft((X-X.mean())*torch.hann_window(n, device=dev)).abs()**2; fr = sr/n; m = med(F, 201)/np.log(2); g = lambda h: float((F/m)[0, max(0, round(h/fr)-1):round(h/fr)+2].max()); w = lambda y: (lambda S, k0, r: float(S[0, max(0, round(R0/r)-k0-1):round(R0/r)-k0+2].max()))(*score(curves(y, sr)[cu], sr))
        G = torch.fft.rfft(X); q = torch.arange(G.shape[-1], device=dev)*fr
        for h in (.25, .5, .75, 1): G = torch.where((q-R0*h).abs() <= 1., torch.zeros_like(G), G)
        o.append((g(R0/2), g(R0), w(X), w(torch.fft.irfft(G, n))))
    o = np.array(o); return len(o), np.exp(np.log(o+1e-3).mean(0))
if __name__ == "__main__":
    print("name side curve rate | stretches | wave at R/2, at R | line before, after taking the tones out  (geometric means; chance about 1 to 2)")
    for k in range(1, len(sys.argv), 4): n, s, c, R = sys.argv[k:k+4]; K, g = test(n, s, c, float(R)); print(f"{n} {s} {c} {R} | {K} | {g[0]:.1f} {g[1]:.1f} | {g[2]:.1f} {g[3]:.1f}  {'TONE' if g[0] >= 3 else ''}", flush=True)
