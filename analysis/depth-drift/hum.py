"""Step 1 of CHECKS.txt, second part: steady lines, how long the rumble keeps its phase, and drift in the uncut copies (574016 and BRINE)."""
import sys; sys.argv += [""]*3
from lib import *; from scipy.ndimage import median_filter; sys.path.insert(0, str(P/"analysis/depth-bytes"))
import importlib.util as iu; sp = iu.spec_from_file_location("dblib", P/"analysis/depth-bytes/lib.py"); d = iu.module_from_spec(sp); sp.loader.exec_module(d)
t = d.load(d.T5).mean(0)[int(1.2*R):int(21*R)]; n = len(t)
def lines(x):
    m = sf.next_fast_len(4*len(x)); F = np.abs(sf.rfft(x*np.hanning(len(x)), m))**2; g = np.arange(len(F))*R/m; k = (g > 17) & (g < 5003); F, g = F[k], g[k]; r = F/(median_filter(F, int(3/(g[1]-g[0])))+1e-30); return g, r
g, r = lines(t); o = np.argsort(-r); s = []
for i in o[:4000]:
    if all(abs(g[i]-a) > .3 for a, _ in s): s.append((round(float(g[i]), 2), round(float(r[i]), 1)))
    if len(s) == 8: break
print(f"== steady lines in 574016 ({n/R:.1f} s, handshake left out): frequency, times the middle of the 3 Hz around it. Mark 30. The highest:", s)
bp = lambda x, a, b: sf.irfft(np.where((lambda q: (q >= a) & (q < b))(np.arange(len(x)//2+1)*R/len(x)), sf.rfft(x), 0), len(x)); lv = np.sqrt(np.mean(bp(t, 45, 75)**2))
for db in (-10, -20, -30):
    o = []
    for fr in (50.3, 60.2, 101.1, 121.7, 300.4, 1000.3): y = t+np.sqrt(2)*lv*10**(db/20)*np.sin(2*np.pi*fr*np.arange(n)/R); g, r = lines(y); o.append((fr, round(float(r[np.abs(g-fr) < .05].max()), 1)))
    print(f"  put in by us, {db} dB against the rumble at 45 to 75 Hz:", o)
print("== how long the rumble keeps its phase: largest correlation of the wave with itself around that distance (s)")
for a, b in ((45, 75), (120, 150)):
    x = bp(t, a, b); F = sf.rfft(x, 2*n); c = sf.irfft(np.abs(F)**2, 2*n)[:n]; c = c/c[0]*n/(n-np.arange(n)); m = int(.02*R); e = [np.abs(c[max(0, int(z*R)-m):int(z*R)+m]).max() for z in (.02, .05, .1, .2, .3, .5, 1, 1.5, 2.3, 3, 5)]; env = np.array([np.abs(c[i:i+2*m]).max() for i in range(0, int(5*R), m)]); u = np.flatnonzero(env >= .2)[-1]*m/R
    first = np.argmax(env < .2)*m/R; print(f"{a}-{b} Hz:", dict(zip((.02, .05, .1, .2, .3, .5, 1, 1.5, 2.3, 3, 5), np.round(e, 2).tolist())), f"| first under 0.2 after {first:.2f} s, last over 0.2 at {u:.2f} s")
print("== uncut copies: mean squared difference of windows of 1.1 s by distance in time, over that of all pairs at 6 s or more in 574016")
def tab(X): F = [feats(x) for x in X]; return {g: np.array([q[g] for q in F]) for g in ("N", "L", "F")}
st = np.arange(0, n-SEG, R//4); A = tab([t[i:i+SEG] for i in st]); far = {}
for q in A:
    A[q] /= A[q].std(0); D = dist(A[q], A[q]); la = np.abs(st[:, None]-st[None])/R; far[q] = D[la >= 6].mean(); print(f"574016 {q}:", " ".join(f"{z:g} s {D[np.abs(la-z) < .13].mean()/far[q]:.2f}" for z in (1.25, 1.75, 2.25, 3.5, 4.5, 7, 10)))
B = [(3, 130.80, 133.90), (2, 104.75, 110.0), (7, 84.03, 89.3), (8, 98.80, 105.4), (9, 174.67, 177.6)]; S = []
for v, a, b in B: y = d.load(d.video(v), a, b-a); S.append((y[1]-np.median([(u[0]@u[1])/(u[0]@u[0]) for u in (d.load(d.video(v), s, 5) for s in (20, 40, 60))])*y[0]))
y = d.load(d.WAV); y = y[1]-y[0]/d.G; S += [y[int(a*R):int(b*R)] for a, b in ((33.9, 35.35), (105.27, 106.72), (134.71, 137.18))]
X, w, z0 = [], [], []
for i, x in enumerate(S):
    x = x/np.sqrt(np.mean(bp(x, 20, 200)**2))
    for j in range(0, len(x)-SEG+1, R//4): X.append(x[j:j+SEG]); w.append(i); z0.append(j/R)
A = tab(X); w = np.array(w); z0 = np.array(z0)
for q in ("L", "F"):
    a = A[q]/A[q].std(0); D = dist(a, a); la = np.abs(z0[:, None]-z0[None]); sm = w[:, None] == w[None]; print(f"BRINE {q} (against other stretches):", " ".join(f"{z:g} s {D[sm & (np.abs(la-z) < .13)].mean()/D[~sm].mean():.2f} ({int((sm & (np.abs(la-z) < .13)).sum()//2)})" for z in (1.25, 1.75, 2.25, 3.5)))
