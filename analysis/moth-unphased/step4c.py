"""Step 4c: the most likely source under the limit's conditions (best case). Run: python -B step4c.py"""
from step4b import *
rng = np.random.default_rng(9); n = 1 << 18; f = np.fft.rfftfreq(n, 1 / SR); u = np.pi * f / SR; u[-1] *= .9999; col = (1 + (f / 23) ** 2) ** -.5; K = 1 / np.sqrt(np.mean(col[f > 100] ** 2) * (f > 100).mean()) * 10 ** .5
for c in (.2, .05, .01):
    A = np.exp(-48j * np.arctan(np.tan(u) / c)); H = (.5 * A / (1 - .99 * np.exp(-2j * u) * A) + .5) * col * K; w = rng.standard_normal(n); y = np.fft.irfft(np.fft.rfft(w) * H, n); obs = np.clip(y, -1, 1); at = np.abs(y) >= 1; sg = np.sign(y); H2 = np.abs(H) ** 2; q = obs.copy(); d = np.zeros(n); rho = 1 / np.median(H2) 
    proj = lambda v: np.where(at, sg * np.maximum(sg * v, 1), obs)
    for i in range(600):                                                   # alternating directions: w small, y inside its conditions
        W_ = np.conj(H) * np.fft.rfft(q - d) * rho / (1 + rho * H2); v = np.fft.irfft(W_ * H, n); q = proj(v + d); d += v - q
    e = np.abs(v - proj(v)).mean(); west = np.fft.irfft(W_, n); lin = np.fft.irfft(np.fft.rfft(obs) / H, n)
    print(f"c {c}: share between the levels {1 - at.mean():.3f}; plain inverse {np.round(like(lin, w), 3)}; most likely source {np.round(like(west, w), 3)}; mean breach of the conditions {e:.3f}; under 100 Hz: {np.round([np.corrcoef(*[np.fft.irfft(np.fft.rfft(a) * ((f > 1) & (f < 100)), n) for a in (b, w)])[0, 1] for b in (lin, west)], 3)}", flush=True)
