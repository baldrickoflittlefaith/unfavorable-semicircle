"""look.py : a look at the sound beneath, before part 3: fine spectrum, repeats, transfer of the letters. Descriptive, no marks."""
from common import *; import json
from scipy.signal import welch, coherence, csd
P = json.load(open(W+"place.json")); L = dec(LOCK, 2, 0, 62); x = dec(READ, 1)
Q = [(p, q) for c, p, q in P["pauses"] if q-p > 40000]
for s, w in ((0, "left"), (1, "right")):
    f, a = welch(np.concatenate([L[p:q, s] for p, q in Q]), SR, nperseg=9600); _, b = welch(L[8*SR:25*SR, s], SR, nperseg=9600); _, c = welch(L[36*SR:58*SR, s], SR, nperseg=9600)
    print(w, "strongest tones in the pauses, Hz", f[np.argsort(-a)[:12]].tolist()); print("  Hz: pause, before, after (dB per Hz)"); print("  ", " ".join(f"{int(f[i])}:{10*np.log10(a[i]):.0f},{10*np.log10(b[i]):.0f},{10*np.log10(c[i]):.0f}" for i in list(range(1, 60, 3))+list(range(60, 400, 12))))
    r = []
    for p, q in Q:
        v = L[p:q, s]-L[p:q, s].mean(); n = len(v); z = np.fft.irfft(np.abs(np.fft.rfft(v, 2*n))**2)[:n]; e = np.cumsum(v**2); k = np.arange(n); z = z/np.sqrt(np.maximum(e[n-1-k]*(e[-1]-np.r_[0, e][k]), 1e-9)); r.append(z[:40000])
    r = np.mean(r, 0); lo = 600; pk = [int(k) for k in np.argsort(-r[lo:])[:4000]+lo]; got = []
    for k in pk:
        if all(abs(k-g) > 200 for g in got): got.append(k)
        if len(got) == 8: break
    print("  best repeats (samples, likeness, mean of the pauses):", [(k, round(float(r[k]), 2)) for k in got])
for c in "LOCK":
    o = P["letters"][c]; a, b, l = o["a"], o["b"], o["lag"]
    for s in (0, 1): f, h = csd(x[a:b], L[a+l:b+l, s], SR, nperseg=2400); _, q = welch(x[a:b], SR, nperseg=2400); _, co = coherence(x[a:b], L[a+l:b+l, s], SR, nperseg=2400); print(c, "LR"[s], "gain dB (shared part) by Hz:", [(int(f[i]), round(float(db(abs(h[i]/q[i])))), round(float(co[i]), 2)) for i in (5, 7, 10, 15, 20, 30, 40, 50, 60, 75, 300, 450)])
