"""describe.py : part 6 of CHECKS.txt. The two sounds beneath the voice in numbers."""
from common import *
from scipy.signal import find_peaks
X = dec(LOCK, 2, 0, 620); 
def spec(v, f):
    v = v*np.hanning(len(v)); t = np.arange(len(v))/SR; n = 48; c = np.exp(-2j*np.pi*f.mean()*t)*v; m = len(c)//n*n; c = c[:m].reshape(-1, n).mean(1); tt = (np.arange(len(c))*n)/SR; return np.abs(np.exp(-2j*np.pi*np.outer(f-f.mean(), tt))@c)**2
def edge(v):
    F = np.abs(np.fft.rfft(v*np.hanning(len(v))))**2; f = np.fft.rfftfreq(len(v), 1/SR); g = np.arange(250, 401, 2.); L = np.array([10*np.log10(F[(f >= a-6) & (f < a+6)].mean()+1e-12) for a in g]); d = L[8:]-L[:-8]; i = d.argmin(); return g[i]+8, d[i]
P = [edge(X[p:q, 1]) for p, q in PAUSES]; print("(a) right, steepest fall (Hz, dB within 16 Hz): pauses", [(float(a), round(float(b), 1)) for a, b in P])
O = [edge(X[int((40+i*14)*SR):int((40+i*14)*SR)+50000, 1]) for i in range(40)]; e = np.array([a for a, _ in O]); print("    LOCK's own, 40 pieces: middle", np.median(e), "middle 90%", np.percentile(e, [5, 95]), "dB", round(float(np.median([b for _, b in O])), 1))
G = np.arange(340, 420.01, .1)
def rhythm(v):
    a = [spec(v, G*k) for k in (1, 2)]; z = sum(10*np.log10(x/np.median(x)) for x in a)/2; i = z.argmax(); g = G[i]; extra = []
    for k in (3, 4): f = np.arange(g*k-30, g*k+30, .1); s = spec(v, f); extra.append((round(float(f[s.argmax()]/k), 2), round(float(10*np.log10(s[300]/np.median(s))), 1)))
    return round(float(g), 1), round(float(z[i]), 1), extra
print("(b) left, common rhythm g with 2g (Hz, dB; then strongest near 3g and 4g, as g, and dB exactly there)")
for k, (p, q) in enumerate(PAUSES): print("    pause", k+1, rhythm(X[p:q, 0]))
S = [rhythm(X[int((40+i*14)*SR):int((40+i*14)*SR)+50000, 0]) for i in range(40)]; g = np.array([s[0] for s in S]); print("    LOCK's own, 40 pieces: within 0.5 Hz of 375:", int((abs(g-375) < .5).sum()), "| dB middle", np.median([s[1] for s in S]), "| the others", g[abs(g-375) >= .5])
for sh in ("shuffled",):
    rng = np.random.default_rng(4); o = []
    for i in range(100):
        p, q = PAUSES[i % 4]; F = np.fft.rfft(X[p:q, 0]); f = np.fft.rfftfreq(q-p, 1/SR); n = 50; z = np.abs(F).copy(); sm = np.sqrt(np.convolve(z**2, np.ones(121)/121, "same")); o.append(rhythm(np.fft.irfft(sm*(rng.normal(size=len(F))+1j*rng.normal(size=len(F))), q-p))[1])
    print("    noise with the smoothed spectrum of the pauses, 100 pieces: dB middle", np.median(o), "highest", max(o))
# (c)
from scipy.signal import resample_poly
w = np.load(W+"pulse.npy"); w = w/np.abs(w).max(); r = 1000
env = np.sqrt(np.convolve(w**2, np.ones(17)/17, "same")); print("(c) mean pulse,", len(w), "ms: loudest at", int(env.argmax()), "ms; over half of its loudness for", int((env > env.max()/2).sum()), "ms; over a tenth for", int((env > env.max()/10).sum()), "ms; loudness of the quietest 50 ms, dB under the loudest:", round(float(-20*np.log10(np.sort(env)[:50].mean()/env.max())), 1))
F = np.abs(np.fft.rfft(w*np.hanning(len(w)), 65536))**2; f = np.fft.rfftfreq(65536, 1/r); k = find_peaks(F, distance=300)[0]; k = k[np.argsort(-F[k])][:8]; print("    its strongest tones (Hz, dB):", [(round(float(f[i]), 1), round(float(10*np.log10(F[i]/F.max())), 1)) for i in k])
z = np.concatenate([X[p:q, 1] for p, q in PAUSES]); o = np.concatenate([X[int((40+i*14)*SR):int((40+i*14)*SR)+50000, 1] for i in range(4)])
for nm, v in (("pauses", z), ("LOCK's own", o)):
    h = np.histogram(v, 201, (-v.std()*3, v.std()*3))[0]; h = np.convolve(h, np.ones(5)/5, "same"); pk = find_peaks(h, prominence=.15*h.max())[0]; print(f"    {nm}: separate levels in the histogram {len(pk)}, resting level: {100*np.mean(np.abs(v-np.median(v)) < .05*np.abs(v).max()):.0f}% of the time within 5% of the peak around the middle value; largest {np.abs(v).max():.2f}")
print("    in units of LOCK's own right side (73.846 samples a value): short gap", round(11562.6/73.84625, 2), "long", round(12389/73.84625, 2), "one turn", round(825.93/73.84625, 3), "| one turn in Hz", round(SR/825.93, 3))
