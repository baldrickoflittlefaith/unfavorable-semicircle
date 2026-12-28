"""foldp.py NAME SIDE PIECE [PIECE ...] : the sound cut at an exact piece length, all in one phase from start to end; how R (order 32, full rate) and the bands run over the piece; agreement of the four quarters of the sound (likeness of their profiles, mean of the 6 pairs). Then the same agreement for 300 other lengths."""
import sys, numpy as np; from sounds import *; from follow import find
from scipy.signal import lfilter, butter, sosfiltfilt
from scipy.linalg import solve_toeplitz
def resid(x, o=32, L=22050):
    r = np.zeros(len(x)); w = np.hanning(2*L)
    for a in range(0, len(x)-2*L+1, L):                      # half-overlapping blocks, joined by their windows
        z = x[a:a+2*L].astype(float)
        if z.std() < 1e-5: continue
        q = np.fft.irfft(np.abs(np.fft.rfft(z*w, 4*L))**2)[:o+1]; q[0] *= 1+1e-6; c = solve_toeplitz(q[:o], q[1:]); e = lfilter(np.r_[1, -c], 1, z); e /= np.median(np.abs(e))+1e-12; r[a:a+2*L] += e*w*w
    return r
def curves(x, sr, h=16):
    C = {"R": resid(x)**2}
    for a, b in ((100, 400), (400, 1600), (1600, 6000), (6000, 12000), (12000, 16000)): C["%d-%d" % (a, b)] = sosfiltfilt(butter(3, [a, b], "band", fs=sr, output="sos"), x)**2
    o = {}
    for k, e in C.items():
        m = len(e)//h; v = np.log(e[:m*h].reshape(m, h).mean(1)+1e-3*e.mean()+1e-15); w = int(.15*sr/h)|1; c = np.cumsum(np.r_[0, np.pad(v, w//2, "edge")]); v = v-(c[w:]-c[:-w])/w; s = 1.48*np.median(np.abs(v)); o[k] = np.clip(v, -4*s, 4*s)
    return o
def prof(v, P, h, n=48, parts=4):
    t = (np.arange(len(v))+.5)*h; b = ((t/P) % 1*n).astype(int); q = np.minimum(np.arange(len(v))*parts//len(v), parts-1); s = np.bincount(q*n+b, v, parts*n)/np.maximum(np.bincount(q*n+b, minlength=parts*n), 1); return s.reshape(parts, n)
def agree(p): p = p-p.mean(1, keepdims=True); p = p/(np.linalg.norm(p, axis=1, keepdims=True)+1e-12); g = p@p.T; return g[np.triu_indices(len(p), 1)].mean()
if __name__ == "__main__":
    n, side = sys.argv[1], int(sys.argv[2]); f, ch, sr, D = find(n); x = read(f, 0, 600, ch, sr)[side].astype(float); C = curves(x, sr); k = sr/44100; print(n, "%.1f s at %d" % (len(x)/sr, sr)); rng = np.random.default_rng(1)
    for Pq in map(float, sys.argv[3:]):
        N = rng.uniform(Pq*.8, Pq*1.2, 300); N = N[np.abs(N-Pq) > 3]
        for c, v in C.items():
            p = prof(v, Pq*k, 16); m = p.mean(0); z = [agree(prof(v, q*k, 16)) for q in N]; near = {d: agree(prof(v, (Pq+d)*k, 16)) for d in (-1, -.5, -.2, .2, .5, 1)}; i = np.abs(m).argmax(); print("  %7.1f %-11s quarters agree %.2f (others: middle %.2f, highest %.2f; %s) | swing %.2f dB, furthest %+.2f at %.2f of the piece, over half in %.0f%%" % (Pq, c, agree(p), np.median(z), max(z), " ".join("%+.1f: %.2f" % a for a in near.items()), 4.343*np.ptp(m), 4.343*m[i], i/48, 100*(np.abs(m) > np.abs(m[i])/2).mean()), flush=True)
