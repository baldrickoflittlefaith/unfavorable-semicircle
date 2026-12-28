"""tempo.py > tempo.txt : steady pulse of each of the seven soundtracks, and exact loops by wave."""
import numpy as np; from feat import *
def onsets(x, sr=SR, n=1024, h=80):
    F = np.concatenate([np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, n)[a:a+h*4000:h]*np.hanning(n), axis=1)) for a in range(0, len(x)-n, h*4000)]); f = np.fft.rfftfreq(n, 1/sr); e = np.geomspace(40, 6000, 25); i = np.searchsorted(f, e); i = np.maximum(i, np.arange(25)+1)
    B = np.stack([F[:, i[j]:i[j+1]].sum(1) for j in range(24)], 1); B = np.log(B+.01*B.mean(0)+1e-9); d = np.maximum(B[2:]-B[:-2], 0).sum(1); return d-np.convolve(d, np.ones(200)/200, "same")
def line(o, lo=1., hi=14., pad=16):
    w = o*np.hanning(len(o)); S = np.abs(np.fft.rfft(w, len(o)*pad)); f = np.fft.rfftfreq(len(o)*pad, .005); k = (f > lo) & (f < hi); S, f = S[k], f[k]; m = np.median(S); r = []
    for _ in range(6): j = int(S.argmax()); r.append((round(float(f[j]), 3), round(float(S[j]/m), 1))); S = np.where(np.abs(f-f[j]) < 3*200/len(o), 0, S)
    return r
def at(o, f):
    t = np.arange(len(o))*.005; w = np.hanning(len(o)); z = lambda q: abs((o*w*np.exp(-2j*np.pi*q*t)).sum()); wr = [z(q) for q in np.random.default_rng(1).uniform(3, 13, 400)]; return z(f)/np.median(wr), (np.array(wr) >= z(f)).mean()
for k in SEV:
    x = seven(k)[:, 0]
    if k == "STRAND 0": x = x[:int(39.2*SR)]
    if k == "SECOND 737": x = x[:int(67.8*SR)]
    o = onsets(x); h = len(o)//2; print(k, "| whole", line(o), "\n    halves", line(o[:h])[:4], line(o[h:])[:4], "\n    pulse 8.2667 a second (124 beats): %.1f times the middle, as strong at %.3f of 400 other rates; 4.1333: %.1f, %.3f" % (*at(o, 8.26667), *at(o, 4.13333)))
print("\nLoops by wave (100-3000 Hz, 1 s pieces): best distance near the given one, share of pieces over 0.5, middle likeness; the same at distances 0.7 s off")
def band(x): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); F[(f < 100) | (f > 3000)] = 0; return np.fft.irfft(F, len(x))
for k, ds in (("SECOND 737", (43.6256,)), ("SECOND 2054", (46.4515, 23.2258, 3.75, 1.93548)), ("SECOND 2057", (38.7097, 1.93548, 7.7419, 3.87097)), ("SECOND 2055", (12.472,)), ("SECOND 2106", (1.93548, 8.788)), ("STRAND 0", (1., 14.6675)), ("STRAND 1", (1.,))):
    x = band(seven(k)[:, 0].astype(float))
    for d in ds:
        o = []
        for dd in (d, d+.7):
            v = []
            for a in range(0, int(len(x)-(dd+1.2)*SR), SR//2):
                p = x[a:a+SR]; q = x[a+int((dd-.05)*SR):a+int((dd+1.05)*SR)]
                if p.std() < 1e-3 or q.std() < 1e-3: continue
                n = 1 << 16; c = np.fft.irfft(np.fft.rfft(q, n)*np.conj(np.fft.rfft(p, n)), n)[:len(q)-len(p)+1]; cs = np.r_[0, np.cumsum(q*q)]; c = c/np.sqrt((p@p)*(cs[len(p):]-cs[:-len(p)])[:len(c)]+1e-9); j = int(c.argmax()); v.append((c[j], j/SR+dd-.05, a/SR))
            v = np.array(v); g = v[v[:, 0] > .5]; o.append("%.2f over 0.5, middle %.2f%s" % ((v[:, 0] > .5).mean(), np.median(v[:, 0]), (", at %.5f (spread %.5f), pieces from %.0f to %.0f s" % (np.median(g[:, 1]), np.percentile(abs(g[:, 1]-np.median(g[:, 1])), 68), g[0, 2], g[-1, 2])) if len(g) > 2 else ""))
        print(" ", k, d, "|", o[0], "| off:", o[1])
