"""ruler.py: H (does the recording go above 2,500 Hz?) and G (on and off, joins, the hiss underneath) of CHECKS.txt.  nice PYTHON -B ruler.py > ruler.txt"""
from lib import *; import warnings; warnings.filterwarnings("ignore"); STEP = 101529
def bp(x, u, v): F = sf.rfft(x); f = np.arange(len(F))*R/len(x); F[(f < u) | (f > v)] = 0; return sf.irfft(F, len(x))
def like(a, b): return float(a@b/np.sqrt((a@a)*(b@b)+1e-30))
def place(x, y, u=200, v=1500):
    """where the short x lies in y: start in samples (fractions by a parabola), likeness"""
    n = len(x); m = sf.next_fast_len(len(y)+n); a, b = bp(x, u, v), bp(y, u, v); c = sf.irfft(sf.rfft(b, m)*np.conj(sf.rfft(a, m)), m)[:len(y)-n+1]; e = np.r_[0, np.cumsum(b*b)]; c = c/np.sqrt((e[n:]-e[:-n])*(a@a)+1e-20); i = int(np.argmax(c))
    q = 0 if i in (0, len(c)-1) else .5*(c[i-1]-c[i+1])/(c[i-1]-2*c[i]+c[i+1]); return i+q, float(c[i])
t = load(T5).mean(0); a = load(WAV); d = a[1]-a[0]/G; B = [(50, 150), (150, 400), (400, 800), (800, 1200), (1200, 1600), (1600, 2000), (2000, 2400), (2600, 3500), (3500, 5000), (5000, 8000)]
if __name__ == "__main__":
    print("== H: likeness band by band", B)
    def bands(n, x, y):
        h = np.hanning(len(x)); mv = np.roll(y, 4410)*h; x, y = x*h, y*h; print(f"{n:44s}", " ".join(f"{like(bp(x, *b), bp(y, *b)):6.2f}" for b in B), "| y moved 0.1 s:", " ".join(f"{like(bp(x, *b), bp(mv, *b)):5.2f}" for b in B))
    for k in (36, 45, 51, 52, 95, 26, 71, 48, 6):
        c = cut(k); i, s = place(c, t); i = int(round(i)); bands(f"T against D, sound {k} ({s:.2f})", t[i:i+len(c)], c)
    for k, (p, q) in ((38, ON[0]), (60, ON[2]), (50, ON[2])):
        c = cut(k); w = d[int(p*R):int(q*R)]; best = (0,)
        for z in range(0, len(w)-int(.8*R), int(.1*R)): x = w[z:z+int(.8*R)]; i, s = place(x, c); best = max(best, (s, z, int(round(i))))
        s, z, i = best; bands(f"W against D, sound {k} ({s:.2f}, 0.8 s)", w[z:z+int(.8*R)], c[i:i+int(.8*R)])
    f = lambda x: 10*np.log10(np.array([np.mean(bp(x*np.hanning(len(x)), *b)**2)/(b[1]-b[0]) for b in B])); g = lambda S: np.concatenate([d[int(p*R):int(q*R)] for p, q in S])
    print("level per Hz, dB, whole pieces: W", np.round(f(g(ON)), 1), "\n   hiss only, same subtraction    ", np.round(f(g(OFF)), 1), "\n   574016                         ", np.round(f(t[int(.1*R):int(21*R)]), 1))
