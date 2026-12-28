"""scan.py OUTDIR [name ...] : curves M, R and B of CHECKS.txt for every sound of sounds.tsv (or OUTDIR/own/*.npy with OWN), averaged spectra to OUTDIR/scan/NAME.npz.
The processor only, four threads, about 1 GB."""
import sys, os, time, pathlib, numpy as np, torch
from sounds import *
torch.set_num_threads(4); F2 = 11025; W, HOP, LO, HI = 110, 44, 88, 2756; ORD = 100
ED = [60, 120, 240, 480, 960, 1920, 3840, 7680, 15000]
def shape(X, sr, lo, hi, out):
    """evened between lo and hi and brought to another rate by its spectrum"""
    n = X.shape[-1]; m = int(round(n*out/sr)); G = torch.fft.rfft(X-X.mean()); k = len(G)//int(n/sr*20)*0+max(3, int(n/sr*20)); p = G.abs()**2; q = p[:len(p)//k*k].reshape(-1, k).mean(1); q = torch.nn.functional.interpolate(q[None, None], size=len(p), mode="linear")[0, 0]; f = torch.arange(len(G))*sr/n
    G = G/torch.sqrt(q+1e-6*q.max()+1e-20)*((f > lo) & (f < hi)); K = m//2+1; Y = torch.zeros(K, dtype=G.dtype); c = min(K, len(G)); Y[:c] = G[:c]; y = torch.fft.irfft(Y, m); return y/(y.std()+1e-20)
def agree(y):
    """M: the best likeness with any place 8 to 250 ms earlier; the way back"""
    n = len(y); N = 4096; st = torch.arange(HI, n-W, HOP); c2 = torch.cat([torch.zeros(1, dtype=torch.float64), (y.double()**2).cumsum(0)]); fr = y.unfold(0, W, 1); big = y.unfold(0, HI-LO+W, 1); M = []; L = []
    for s in st.split(1024):
        A = fr[s]; B = big[s-HI]; r = torch.fft.irfft(torch.fft.rfft(A, N).conj()*torch.fft.rfft(B, N), N)[:, :HI-LO+1]; j = (s-HI)[:, None]+torch.arange(HI-LO+1); e = (c2[j+W]-c2[j]).float(); a = (A*A).sum(1); q = r/torch.sqrt(e*a[:, None]+1e-6*W*W*0+1e-9); q[e < .1*a[:, None]] = 0; v, i = q.max(1); v[a < 1e-3*W] = float("nan"); M.append(v); L.append(HI-i)
    return torch.cat(M), torch.cat(L)
def lines_out(X, sr, seed=0):
    """R: what is left after foretelling each value from the 100 before, by the second (blocks of uneven length, so that they leave no beat)"""
    y = shape(X, sr, 40, 5400, F2); rng = np.random.default_rng(seed); n = len(y); o = torch.zeros(n); a = 0; G = torch.fft.rfft(X-X.mean()); m = n; K = m//2+1; Y = torch.zeros(K, dtype=G.dtype); c = min(K, len(G)); Y[:c] = G[:c]; y = torch.fft.irfft(Y, m).double(); y = y/(y.std()+1e-20)
    while a < n:
        b = min(n, a+int(F2*rng.uniform(.8, 1.3))); b = n if n-b < F2//2 else b; z = y[max(0, a-ORD):b]
        if len(z) > 3*ORD and z.std() > 1e-6:
            q = torch.fft.rfft(z*torch.hann_window(len(z), dtype=z.dtype), 2*len(z)); r = torch.fft.irfft(q.abs()**2)[:ORD+1]; r[0] *= 1+1e-7; i = torch.arange(ORD); w = torch.linalg.solve(r[(i[:, None]-i[None]).abs()], r[1:]); u = z.unfold(0, ORD, 1)[:-1]; e = z[ORD:]-u@w.flip(0); e = e/(e.abs().median()+1e-12); o[b-len(e):b] = e.float()
        a = b
    return o
def loud(e, h): m = e.shape[-1]//h; return (e[..., :m*h].reshape(*e.shape[:-1], m, h)).mean(-1)
def bands(X, sr):
    n = X.shape[-1]; G = torch.fft.fft(X-X.mean()); f = torch.arange(n)*sr/n; o = []; h = round(sr/1000)
    for a, b in zip(ED[:-1], ED[1:]):
        z = torch.fft.ifft(G*(2*torch.clamp(torch.minimum((f-a*.9)/(.2*a), (b*1.1-f)/(.2*b)), 0, 1))); e = loud(z.real**2+z.imag**2, h); o.append(torch.log(e+1e-3*e.mean()+1e-16))
    return torch.stack(o), sr/h
def spec(v, rate):
    """spectrum from 4 Hz up over its surroundings, on a grid of 1/60 Hz"""
    v = v-v.median(); s = 1.48*v.abs().median()+1e-9; v = torch.clamp(v/s, -5, 5); n = len(v); v = (v-v.mean())*torch.hann_window(n); N = int(round(60*rate)); p = torch.fft.rfft(v, N).abs()**2 if N >= n else torch.fft.rfft(v[:N], N).abs()**2; w = 201; m = len(p)//w; b = p[:m*w].reshape(m, w).median(1).values/np.log(2); t = torch.arange(len(p)); b = torch.from_numpy(np.interp(t.numpy(), np.arange(m)*w+w//2, b.numpy())).float(); return p/(b+1e-20)
def one(X, sr, seed=0):
    X = torch.from_numpy(np.array(X, "f4")); y = shape(X, sr, 100, 5000, F2); M, L = agree(y); ok = ~torch.isnan(M); med = M[ok].median() if ok.any() else torch.tensor(0.); C = {"M": spec(torch.where(ok, M, med), F2/HOP)}
    r = lines_out(X, sr, seed); e = loud(r**2, 11); C["R"] = spec(torch.log(e+1e-2), F2/11); B, rt = bands(X, sr)
    for i, b in enumerate(B): C["B%d" % (i+1)] = spec(b, rt)
    q = [float(torch.nanquantile(M, t)) for t in (.1, .5, .9)] if ok.any() else [0, 0, 0]
    return {k: v[:int((120 if k == "M" else 420)*60)].numpy() for k, v in C.items()}, q, np.bincount(L[M > .8].numpy(), minlength=HI+1) if ok.any() else np.zeros(HI+1, int)
def plan(f, ch, sr, d, most=120):
    if d < 90: L = max(6., d/3.02) if d >= 18.2 else d*.99; return L, [(i*L, None) for i in range(max(1, int(d//L)))]
    v = levels(f, ch, sr); return 30., v
def run(name, f, ch, sr, d, out):
    L, v = plan(f, ch, sr, d); acc = {}
    if d < 90: T = {s: [a for a, _ in v] for s in range(ch)}
    else:
        T = {}
        for s in range(ch):
            k = np.flatnonzero(v[:, s] > 1e-3) if len(v) else np.array([], int); T[s] = (k if len(k) <= 120 else k[np.linspace(0, len(k)-1, 120).round().astype(int)])*30.
    same = None; todo = sorted({a for s in T for a in T[s]}); info = {}
    for a in todo:
        x = read(f, a, L, ch, sr)
        if x.shape[-1] < 5*sr: continue
        if ch == 2 and same is None and x.std() > 1e-3: same = np.corrcoef(x)[0, 1] > .9995
        for s in range(ch):
            if a not in T[s] or (same and s) or x[s].std() < 2e-4: continue
            y = x[s]; n = int(L*sr)
            if len(y) < n: y = np.pad(y, (0, n-len(y)))
            C, q, h = one(y[:n], sr, int(a)); A = acc.setdefault(s, {"n": 0, "at": [], "q": [], "lag": 0, "hits": {}}); A["n"] += 1; A["at"].append(a); A["q"].append(q); A["lag"] = A["lag"]+h
            for k, p in C.items(): A[k] = A.get(k, 0)+np.minimum(p, 30.); A["hits"][k] = A["hits"].get(k, 0)+(p > 9)
    for s, A in acc.items():
        np.savez(out/("%s_%d.npz" % (name.replace("/", "~"), s)), n=A["n"], at=A["at"], q=A["q"], lag=A["lag"], L=L, **{k: (A[k]/A["n"]).astype("f4") for k in A["hits"]}, **{"h"+k: v.astype("i2") for k, v in A["hits"].items()})
    return {s: A["n"] for s, A in acc.items()}, same
if __name__ == "__main__":
    O = pathlib.Path(sys.argv[1]); out = O/"scan"; out.mkdir(parents=True, exist_ok=True)
    for n, c, sr, ch, d, f in table():
        if sys.argv[2:] and not any(n == s or (s.endswith("*") and n.startswith(s[:-1])) for s in sys.argv[2:]): continue
        if (out/(n.replace("/", "~")+".done")).exists(): continue
        t = time.time(); k = run(n, P/f, min(2, int(ch)), int(sr), float(d), out); open(out/(n.replace("/", "~")+".done"), "w").write("%s\n" % (k,)); print("%-28s %s sr %s, %s stretches, same sides %s, %.0f s" % (n, c, sr, k[0], k[1], time.time()-t), flush=True)
