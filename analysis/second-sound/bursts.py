"""bursts.py > bursts.txt : the short bursts of SECOND 2054 and 2057: start, length, pitch (step 3 of CHECKS.txt)."""
import numpy as np; from feat import *
rng = np.random.default_rng(3); SR2 = 8000
def track(k, lo, hi):
    """loudness of the band lo-hi against 50 ms rows, 10 ms apart, as share of the sound under 3 kHz"""
    x = seven(k, SR2)[:, 0]; n = 1024; h = 80; F = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, n)[::h]*np.hanning(n), axis=1))**2; f = np.fft.rfftfreq(n, 1/SR2)
    return F, f, n/2/SR2, h/SR2
def runs(on, dt, t0, mn=.2):
    e = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0])); return [(a*dt+t0, (b-a)*dt) for a, b in zip(e[::2], e[1::2]) if (b-a)*dt >= mn]
def grid(st, units=np.exp(np.arange(np.log(.05), np.log(1.), .0005))):
    d = np.asarray(st); best = (9, 0)
    for u in units:
        z = np.exp(2j*np.pi*d/u).mean(); miss = np.sqrt(np.mean((((d/u-np.angle(z)/2/np.pi)+.5) % 1-.5)**2))
        if miss < best[0]: best = (miss, u)
    return best
for k, lo, hi in (("SECOND 2054", 230, 480), ("SECOND 2057", 270, 400)):
    F, f, t0, dt = track(k, lo, hi); b = (f >= lo) & (f <= hi); o = (f >= 520) & (f <= 1500); s = np.log(F[:, b].sum(1)/(F[:, o].sum(1)+1e-9)) if "2054" in k else np.log(F[:, b].sum(1)+1e-9)
    s = np.convolve(s, np.ones(5)/5, "same"); lo_, hi_ = np.percentile(s, (15, 85)); on = s > (lo_+hi_)/2; R = runs(on, dt, t0); P = []
    for a, l in R:
        q = F[int((a-t0)/dt)+2:int((a-t0+l)/dt)-2][:, b].mean(0); P.append(float((q*f[b]).sum()/q.sum()))
    print(k, len(R), "bursts: start / length / middle pitch"); print("  "+"  ".join("%.2f/%.2f/%.0f" % (a, l, p) for (a, l), p in zip(R, P)))
    print("  lengths: quarter points", np.percentile([l for _, l in R], (0, 25, 50, 75, 100)).round(2)); st = np.array([a for a, _ in R]); g = grid(st); d = np.diff(st); N = 1000; bad = 0
    for _ in range(N): w = rng.permutation(d)+rng.normal(0, .1, len(d)); bad += grid(np.r_[0, np.cumsum(w)], np.exp(np.arange(np.log(.05), np.log(1.), .002)))[0] <= g[0]
    print("  best unit for the starts %.4f s, miss %.3f of it; as good in %d of %d lists with jittered distances" % (g[1], g[0], bad, N)); print("  distances", d.round(2).tolist())
