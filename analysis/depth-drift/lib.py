"""Shared by this folder. Usage of every script: PYTHON -B script.py ORDERFOLDER SIDES.npz
ORDERFOLDER holds edges.npz and fold.npz (analysis/depth-order/run.sh); SIDES.npz comes from analysis/depth-order2/sides.py. All read only."""
import sys, pathlib, subprocess, numpy as np, scipy.fft as sf
R = 44100; N = 99328; P = pathlib.Path(__file__).resolve().parents[2]
RUNS = [[36, 45, 51, 52, 95, 26, 71, 48, 6, 1], [18, 82, 30, 97, 13, 68], [76, 54, 39, 34], [56, 64, 38, 60, 50], [11, 47]]
JOIN = [(a-1, b-1) for r in RUNS for a, b in zip(r, r[1:])]; KNOWN = sorted(k-1 for r in RUNS for k in r)
NB = [420, 480, 600, 750, 900, 1050, 1200, 1600, 2200, 3000, 4000, 6000, 8000]; LB = [20, 45, 75, 110, 150, 200]
FR = 4410; HP = 2205; W = np.hanning(FR); NF = 1 << 15; f = np.arange(NF//2+1)*R/NF; SEG = int(1.1*R)
def pieces():
    z = np.load(sys.argv[1]+"/edges.npz")["med"]; s = np.load(sys.argv[1]+"/fold.npz")["S0"].astype(int).copy(); s[35] -= 798
    M = np.stack([z[j, s[j]:s[j]+N] for j in range(100)]).astype(float)/32768; q = np.load(sys.argv[2]); return M[:, 1024:-1024], q["L"][:, 1024:-1024].astype(float)/32768, q["R"][:, 1024:-1024].astype(float)/32768
def spec(x): n = (len(x)-FR)//HP+1; return sf.rfft(np.stack([x[i*HP:i*HP+FR] for i in range(n)])*W, NF, axis=1)
def band(S, a, b): return S[:, (f >= a) & (f < b)].sum(1)
def feats(x, l=None, r=None):
    """groups N, L, F, S of one segment"""
    X = np.abs(spec(x))**2; v = band(X, 480, 1200); q = np.argsort(v)[:max(4, int(.35*len(v)))]; Q = X[q].mean(0); db = lambda a, b: 10*np.log10(Q[(f >= a) & (f < b)].mean()+1e-14); A = X.mean(0); o = {}
    o["N"] = [db(a, b) for a, b in zip(NB, NB[1:])]; o["L"] = [db(a, b) for a, b in zip(LB, LB[1:])]
    def cg(a, b): k = (f >= a) & (f < b); return (f[k]*A[k]).sum()/A[k].sum(), f[k][np.argmax(A[k])]
    o["F"] = [cg(45, 75)[0], cg(75, 110)[0], cg(120, 150)[0], cg(45, 75)[1], cg(120, 150)[1]]
    if l is not None:
        a, b = spec(l)[q], spec(r)[q]; s = []
        for u, w in ((20, 200), (420, 1200), (1200, 3000)): k = (f >= u) & (f < w); p, c = a[:, k], b[:, k]; e, g = (np.abs(p)**2).sum(), (np.abs(c)**2).sum(); s += [10*np.log10(e/g), (p*c.conj()).sum().real/np.sqrt(e*g)]
        o["S"] = s
    return o
def table(M, L=None, Rr=None):
    """per piece: start segment, end segment, whole. Values divided by their spread over the 100"""
    cuts = [slice(0, SEG), slice(M.shape[1]-SEG, None), slice(None)]; F = [[feats(M[j][c], *(() if L is None else (L[j][c], Rr[j][c]))) for j in range(len(M))] for c in cuts]; o = {}
    for g in F[0][0]:
        A = np.array([[F[c][j][g] for j in range(len(M))] for c in range(3)]); sd = np.concatenate([A[0], A[1]]).std(0)+1e-9; A[:2] /= sd; A[2] /= A[2].std(0)+1e-9; o[g] = A
    return o
def dist(a, b): return ((a[:, None]-b[None])**2).mean(-1)
