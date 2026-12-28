"""take.py RETIO RECORD START [MOVE s] : share of RETIO that the record explains, by band, for filters from stiff to loose. Fitted on even blocks of 4 s, judged on odd ones, and the other way round (blocks 1 s inside the edges only).
MOVE: the record moved by that many seconds more (control)."""
import sys, numpy as np; from snd import *
def frames(x, N, H): w = np.sin(np.pi*(np.arange(N)+.5)/N); return np.stack([np.fft.rfft(x[i:i+N]*w) for i in range(0, len(x)-N, H)]).astype("c8")
def solve(X, y, lam=1e-3):
    """X: frames x freq x regressors; y: frames x freq. One set of weights for each frequency."""
    G = np.einsum("tfi,tfj->fij", np.conj(X), X); c = np.einsum("tfi,tf->fi", np.conj(X), y); d = np.einsum("fii->fi", G).real; G = G+lam*np.einsum("fi,ij->fij", d+1e-6, np.eye(X.shape[2])); return np.linalg.solve(G, c[..., None])[..., 0]
def share(A, X, seg, half, N, H):
    """seg: number of the stretch each frame belongs to; half: 0, 1 or -1 (left out)"""
    P = np.zeros_like(A)
    for s in np.unique(seg):
        for h in (0, 1):
            f = (seg == s) & (half == h); t = (seg == s) & (half == 1-h)
            if f.sum() > 3*X.shape[2] and t.any(): P[t] = np.einsum("tfi,fi->tf", X[t], solve(X[f], A[f]))
    k = half >= 0; o = []
    for lo, hi in BANDS: j = slice(int(np.ceil(lo*N/SR)), max(int(np.ceil(hi*N/SR)), int(np.ceil(lo*N/SR))+1)); o.append(100*(1-(np.abs(A[k, j]-P[k, j])**2).sum()/(np.abs(A[k, j])**2).sum()))
    return np.array(o), P
def halves(nf, N, H, L=4.): c = (np.arange(nf)*H+N/2)/SR; u = c % L; e = N/2/SR; h = ((c//L) % 2).astype(int); h[(u < e) | (u > L-e)] = -1; return c, h
if __name__ == "__main__":
    a = read(sys.argv[1]); b = read(sys.argv[2]); st = float(sys.argv[3]); mv = float(sys.argv[4]) if len(sys.argv) > 4 else 0; b = shift(b, st+mv*SR, 0, len(a)); b *= a.std()/b.std()
    print(sys.argv[2].split("/")[-1], "moved %g s | share explained (%%) in " % mv+", ".join("%d-%d" % q for q in BANDS))
    for N in (2048, 8192, 32768):
        H = N//4; A = frames(a, N, H); B = frames(b, N, H); c, h = halves(len(A), N, H)
        for name, seg in (("one filter", c*0), ("each 60 s", c//60), ("each 24 s", c//24)):
            if N == 32768 and name == "each 24 s": continue
            print("  blocks of %5d, %-10s: " % (N, name)+" ".join("%5.1f" % v for v in share(A, B[..., None], seg.astype(int), h, N, H)[0]), flush=True)
