"""slide.py SOUND RECORD START OUT.tsv [seconds a window, step, Hz lo hi] : is there a copy of the record whose pitch slides? Each window is straightened by a slide of k semitones a second, then laid on the record at every pitch and place. Prints the best three of each window."""
import sys, numpy as np; from snd import *; import search; from scipy.fft import rfft, irfft
HOP = search.HOP = 40; PER = 48; TOP = 48
def pic(x, lo, n, N): return search.even(search.cq(x, lo, n, N, PER), 41)
def straight(Z, k):
    """rows moved so that a line sliding by k semitones a second stands level; what falls outside is 0"""
    n, m = Z.shape; o = np.zeros_like(Z); t = (np.arange(m)-m/2)/HOP; s = k*t*PER/12
    r = np.arange(n)[:, None]+s[None]; i = np.floor(r).astype(int); g = r-i; ok = (i >= 0) & (i < n-1); c = np.broadcast_to(np.arange(m), r.shape); o[ok] = Z[i[ok], c[ok]]*(1-g[ok])+Z[i[ok]+1, c[ok]]*g[ok]; return o
if __name__ == "__main__":
    a = np.load(sys.argv[1]).astype(float) if sys.argv[1].endswith("npy") else read(sys.argv[1]); b = shift(read(sys.argv[2]), float(sys.argv[3]), 0, len(a)); W, ST, lo, hi = [float(v) for v in sys.argv[5:9]] if len(sys.argv) > 8 else (8., 8., 100., 720.)
    nr = int(PER*np.log2(hi/lo)); A = pic(a, lo, nr, 8192); f0 = 50.; nb = int(PER*np.log2(12000/f0)); B = pic(b, f0, nb, 8192); w = int(W*HOP); R = int(20*HOP); BB = np.pad(B, ((0, 0), (R, R+w))); N = 1 << int(np.ceil(np.log2(w+2*R+1))); o = open(sys.argv[4], "w"); base = int(round(PER*np.log2(lo/f0))); print(sys.argv[1].split("/")[-1][:20], "with", sys.argv[2].split("/")[-1], flush=True)
    for s in range(0, A.shape[1]-w+1, int(ST*HOP)):
        FB = rfft(BB[:, s:s+w+2*R], N, axis=1).astype("c8"); T = []
        for k in np.arange(-.6, .601, .04):
            Z = straight(A[:, s:s+w], k); e = (Z**2).sum(); FZ = np.conj(rfft(Z, N, axis=1)).astype("c8")
            for sh in range(-TOP*4, TOP*4+1, 1):                # quarter semitones, record lowered by sh/4
                r0 = base+sh; u0 = max(0, -r0); u1 = min(nr, nb-r0)
                if u1-u0 < 48: continue
                x = irfft(np.einsum("rf,rf->f", FZ[u0:u1], FB[r0+u0:r0+u1]), N)[:2*R+1]; i = int(x.argmax()); T.append((x[i]/(1.48*np.median(np.abs(x))+1e-9), x[i]/e, k, sh/4, (R-i)/HOP))
        T = np.array(T); q = np.argsort(-T[:, 1]); u = []
        for i in q:
            if all(abs(T[i, 3]-T[j, 3]) > .8 or abs(T[i, 4]-T[j, 4]) > .3 for j in u): u.append(i)
            if len(u) == 4: break
        for i in u: print("%.2f" % (s/HOP+W/2), *("%.4f" % v for v in T[i]), sep="\t", file=o)
        print("%6.1f s: " % (s/HOP+W/2)+"; ".join("like %.3f (%.0f) slide %+.2f st/s, %+.2f down, %+.2f s later" % (T[i, 1], T[i, 0], T[i, 2], T[i, 3], T[i, 4]) for i in u), flush=True); o.flush()
