"""seek.py CORPUS WORK OUT.npz [name-start] : every piece, forwards, and every second one backwards too, on every place of every file, in the piece's own format. Keeps for each piece the best place of each block of about a million values if it is over 0.5, and the best place of all. VOX_SO=path of vox.so."""
import sys, os, pickle, time, numpy as np, torch
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from formats import *
C, W, OUT = sys.argv[1:4]; only = sys.argv[4] if len(sys.argv) > 4 else ""; dev = "cuda"; torch.set_num_threads(2); N = 1 << int(os.environ.get("LOGN", 20)); H = 40
B = np.memmap(C+".bin", "u1", "r"); I = [l.rstrip("\n").split("\t") for l in open(C+".tsv")]; S0 = np.array([int(r[0]) for r in I]); SZ = np.array([int(r[1]) for r in I]); ST = pickle.load(open(W+"/streams.pkl", "rb")); z = np.load(W+"/pieces.npz"); P, M = z["P"], z["M"]
def kernel(cut, step):
    d = torch.arange(-H, H+1, device=dev, dtype=torch.float32); k = torch.sinc(cut*d)*cut*torch.cos(np.pi*d/(2*H+2))**2; k = k/k.sum(); o = torch.zeros(2*H*step+1, device=dev); o[::step] = k; return o
def blocks(f, n, ov):
    """heights and the place of their first in units of the format over the whole corpus"""
    st = N-n-2*ov
    if f == "vox":
        buf = []; have = 0; k0 = 0
        for s, q in zip(S0, SZ):
            for a in range(0, q, 1 << 24):
                buf.append(heights(B[s+a:s+min(q, a+(1 << 24))], f)); have += len(buf[-1])
                while have >= N: v = np.concatenate(buf); yield v[:N], k0; v = v[st:]; buf = [v]; have = len(v); k0 += st
        v = np.concatenate(buf); yield v, k0
    elif f[:3] == "s16":
        o = f[3] == "b"; L = (len(B)-o)//2
        for k in range(0, L, st): yield np.frombuffer(np.asarray(B[o+2*k:o+2*min(L, k+N)]).tobytes(), "<i2").astype("f4")/256, k
    else:
        for k in range(0, len(B), st): yield np.asarray(B[k:k+N]), k
G = defaultdict(list)
for j, (s, a, m, _) in enumerate(M):
    s = ST[int(s)]
    if s["name"].startswith(only): G[(s["fmt"], s["n"], s["cut"], s["step"])].append(j)
F = defaultdict(list); [F[k[0]].append(k) for k in G]; J_ = []; D_ = []; V_ = []; A_ = []; top = np.zeros((len(P), 2)); tw = np.zeros((len(P), 2), np.int64); t0 = time.time()
for f, ks in F.items():
    Q = []
    for k in ks:
        n = k[1]; X = torch.tensor(P[G[k]][:, :n], device=dev); rv = np.flatnonzero(M[G[k], 3] == 1); X = torch.cat([X, X[torch.tensor(rv, device=dev)].flip(1)])
        if f == "vox": w = torch.ones(1, 1, 41, device=dev)/41; X = X-torch.nn.functional.conv1d(torch.nn.functional.pad(X[:, None], (20, 20), mode="replicate"), w)[:, 0]
        X = X-X.mean(1, keepdim=True); X = X/X.norm(dim=1, keepdim=True).clamp(min=1e-9); h = kernel(k[2], k[3])
        if f == "vox": d = torch.zeros(len(h)+40, device=dev); d[20:-20] = h; h = d-torch.nn.functional.conv1d(d[None, None], w, padding=20)[0, 0]
        Q.append((k, n, torch.fft.rfft(h, N), len(h)//2, torch.cat([torch.fft.rfft(X[i:i+64], N).conj() for i in range(0, len(X), 64)]), np.array(G[k]+[G[k][i] for i in rv]), np.array([0]*len(G[k])+[1]*len(rv))))
    ov = max(q[3] for q in Q); nm = max(q[1] for q in Q); tab = torch.tensor(TAB[f], device=dev) if f in TAB else None
    for v, k0 in blocks(f, nm, ov):
        if len(v) < 2*nm+2*ov: continue
        c = tab[torch.from_numpy(v.copy()).long().to(dev)] if tab is not None else torch.from_numpy(v.copy()).to(dev)
        FC = torch.fft.rfft(c, N); L = len(c)
        for k, n, FH, hw, FX, js, ds in Q:
            w = torch.fft.irfft(FC*FH, N).roll(-hw)[:L-hw]; w = w-w.mean(); y = w.double(); s = torch.cat([y.new_zeros(1), y.cumsum(0)]); q2 = torch.cat([y.new_zeros(1), (y*y).cumsum(0)]); sd = (q2[n:]-q2[:-n]-(s[n:]-s[:-n])**2/n).clamp(min=n*(9. if f != "vox" else 1.)).sqrt().float(); R = torch.fft.rfft(w, N); m = len(w)-n+1; b = 32
            for i in range(0, len(FX), b):
                r = torch.fft.irfft(R[None]*FX[i:i+b], N)[:, :m]/sd; u, a = r.max(1); u = u.cpu().numpy(); a = a.cpu().numpy()+k0; d = ds[i:i+len(u)]; e = js[i:i+len(u)]; up = u > top[e, d]; top[e[up], d[up]] = u[up]; tw[e[up], d[up]] = a[up]; g = u > .5
                if g.any(): J_.append(e[g]); D_.append(d[g]); V_.append(u[g]); A_.append(a[g])
    print(f, sum(len(q[5]) for q in Q), "pieces", round(time.time()-t0), "s", flush=True)
cat = lambda L: np.concatenate(L) if L else np.zeros(0, int)
np.savez(OUT, j=cat(J_), d=cat(D_), v=cat(V_).astype("f4"), a=cat(A_), top=top, tw=tw)
