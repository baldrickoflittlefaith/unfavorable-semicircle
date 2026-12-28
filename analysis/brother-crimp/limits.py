"""What would the two tests have missed? CRIMP's own sound from 29 s, slowed by us, laid under ⊕BROTHER 2 from 2:30 to 3:00 at several strengths, cut off at 2.4 kHz and saved as Vorbis. PY -B limits.py wave|outline"""
from common import *; sys.path.insert(0, P+"/analysis/stretching"); from make import stretch, codec; from scipy.signal import resample
os.makedirs(W+"/lim", exist_ok=True); B, C = read("SNB 2"), read("CRIMP"); b = B[150*SR:180*SR, 0]; a0 = 29. ; J, mp = sounding(C); rng = np.random.default_rng(1)
def slowed(q, how):
    x = C[int(a0*SR):int((a0+min(4.1, 32/q+.3))*SR), 0]
    y = resample(x, int(len(x)*q)) if how == "tape" else stretch(x, how, q, W+"/lim", rng, 2048); y = np.asarray(y[:30*SR], float); F = np.fft.rfft(y, 30*SR); F[int(2400*30):] = 0; F[:600] = 0; return np.fft.irfft(F, 30*SR), min(30, len(y)/SR)
def mix(q, how, r):
    y, l = slowed(q, how); n = int(l*SR); y = y/y[:n].std(); z = y if r is None else r*y+b/b.std(); return codec((.2*z).astype(np.float32), "vorbis", W+"/lim")[:n]
if sys.argv[1] == "wave":
    for q in (2, 6.25, 12, 20, 40, 64):
        for r in (None, 1, .5, .25, .1):
            z = mix(q, "tape", r); d = max(.25, 400/min(2300, 17500/q)); ts = np.arange(.2, len(z)/SR-d-.1, .5); w = Wave(np.c_[z, z], J, ts, chB=(0,)); f = np.array([w.run(q*np.exp(u*w.step(q)))[:, 0] for u in np.linspace(-1.5, 1.5, 13)]); s = abs(f).max(0); off = np.maximum(abs(w.run(q*.99)[:, 0]), abs(w.run(q*1.01)[:, 0]))
            print("wave, %5.2f times slower, %s: %d pieces, score middle %.2f, best %.2f; %d at 0.5 or more" % (q, "alone" if r is None else "%.2f as strong as ⊕BROTHER" % r, len(ts), np.median(s), s.max(), (s >= .5).sum()), flush=True)
else:
    from outline import search, report
    for how in ("tape", "rubber2", "soundstretch", "paul"):
        for q in (6.25, 12, 20):
            for r in (None, 1, .5):
                z = mix(q, how, r); ts, R = search(z, J[:, 0], 0, 0, q/2, q*2); report("outline, %s, %.2f times slower, %s, speeds within half to double" % (how, q, "alone" if r is None else "%.2f as strong" % r), ts, R, 8.)
