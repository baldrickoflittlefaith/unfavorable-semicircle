"""joins.py NAME SIDE RATE [n] : is a steady rate in R or B one of narrow joins, a buzz, or a slow coming and going? (CHECKS.txt, omissions)
For the n (6) stretches where the rate is strongest among 24: exact rate; how R (what cannot be foretold) and the loudness run over one period, in 24 parts: height of the peak over the middle in dB, share of the period over half of it; and the strength of the wave's OWN lines at the first 30 multiples of the rate against the places half way between (1 = no buzz)."""
import sys, numpy as np, torch; from sounds import *; import scan; from follow import find
def fold(v, rate, F):
    t = np.arange(len(v))/rate; p = ((t*F) % 1*24).astype(int); return np.array([v[p == i].mean() for i in range(24)])
def one(x, sr, F, w=.04):
    X = torch.from_numpy(x.copy()); r = scan.lines_out(X, sr); R = torch.log(scan.loud(r**2, 11)+1e-2).numpy(); B, rb = scan.bands(X, sr); B = B.numpy(); rr = 11025/11; g = np.arange(F-w, F+w, .002); s = np.zeros(len(g))
    for v, rt in [(R, rr)]+[(b, rb) for b in B]:
        v = (v-np.median(v)); v = np.clip(v/(1.48*np.median(np.abs(v))+1e-9), -5, 5)*np.hanning(len(v)); t = np.arange(len(v))/rt
        for h in (1, 2, 3): s += np.abs(np.exp(-2j*np.pi*h*np.outer(g, t))@v)**2/len(v)
    G = g[s.argmax()]; pr = fold(R, rr, G); q = [fold(b, rb, G) for b in B]; d = pr-np.median(pr); k = np.abs(d).argmax(); wid = (np.abs(d) > np.abs(d[k])/2).mean(); n = len(x); S = np.abs(np.fft.rfft((x-x.mean())*np.hanning(n)))**2; at = lambda f: S[max(0, int(round(f*n/sr))-1):int(round(f*n/sr))+2].max()+1e-20; own = np.exp(np.mean([np.log(at(h*G)/np.sqrt(at((h-.37)*G)*at((h+.41)*G))) for h in range(1, 31)])); i = int(np.argmax([np.ptp(b) for b in q])); return G, 4.343*d[k], wid, own, i+1, 4.343*np.ptp(q[i]), s.max()/np.median(s), pr
if __name__ == "__main__":
    n, side, F = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); m = int(sys.argv[4]) if len(sys.argv) > 4 else 6; f, ch, sr, D = find(n); z = np.load(D/("%s_%d.npz" % (n.replace("/", "~"), side))); at = np.unique(z["at"][np.linspace(0, len(z["at"])-1, 24).round().astype(int)]); T = []
    for a in at: x = read(f, a, float(z["L"]), ch, sr)[side].astype(float); T.append((a, *one(x, sr, F)))
    T.sort(key=lambda q: -q[7]); print("%s side %d, rate asked %.3f" % (n, side, F))
    for a, G, d, w, own, i, db, s, pr in T[:m]: print("  %7.0f s: rate %.3f (gathers %.0f) | R: peak %+.1f dB, over half in %.0f%% of %.1f ms | loudness: band %d swings %.1f dB | wave's own lines %.1f times the places between" % (a, G, s, d, 100*w, 1000/G, i, db, own), flush=True)
