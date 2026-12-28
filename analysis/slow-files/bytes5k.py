"""bytes5k.py LIST.tsv OUT.npzdir NAME_PART ...: measurement E of CHECKS.txt. Whole soundtrack at most 1,200 s (from the start), decoded at its own rate."""
import sys, pathlib, subprocess, numpy as np, scipy.fft as sf
P = pathlib.Path(__file__).resolve().parents[2]; rng = np.random.default_rng(0); OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(exist_ok=True)
def vals(x, r, sr, D=24):
    """n values at each of D places, by oversampling 8 times, in pieces of 2^20 samples with overlap"""
    n = int((len(x)-4000)*r/sr); o = np.zeros((D, n), "f4"); M = 1 << 20; st = 0; k0 = 0
    while k0 < n:
        i0 = max(0, int(k0*sr/r)-1000); s = x[i0:i0+M]; up = sf.irfft(sf.rfft(s, M), M*8)*8; k1 = min(n, int((i0+len(s)-1000)*r/sr)-1) if i0+M < len(x) else n
        for d in range(D): q = ((np.arange(k0, k1)+d/D)*sr/r-i0)*8; j = np.minimum(q.astype(int), len(up)-2); w = q-j; o[d, k0:k1] = up[j]*(1-w)+up[j+1]*w
        k0 = k1
    return o
ku = lambda v: float(((v-v.mean())**4).mean()/(v.var()**2+1e-30))
def mink(v, T=24, it=60):
    X = np.lib.stride_tricks.sliding_window_view(v-v.mean(), 2*T+1); C = np.cov(X.T); w, U = np.linalg.eigh(C); W = U/np.sqrt(w+1e-4*w.max()); Z = (X-X.mean(0))@W; h = np.zeros(2*T+1); h[T] = 1; h = W.T@C@h; h /= np.linalg.norm(h); h0 = h.copy(); best = (ku(Z@h), W@h)
    for _ in range(it):
        y = Z@h; g = (Z*(y**3)[:, None]).mean(0)-3*h; h = -g/np.linalg.norm(g); k = ku(Z@h)
        if k < best[0]: best = (k, W@h)
    return best
def records(y):
    R = []; loud = np.median(np.abs(y))
    for s in range(0, len(y)-9999, 10000):
        q = y[s:s+10000]; q = q-q.mean()
        if q.std() < .1*loud or q.std() == 0: continue
        F = sf.rfft(q, 1 << 15); c = sf.irfft(np.abs(F)**2)[:3002]; c = c/c[0]; p = int(np.argmax(c[4:3001]))+4
        if c[p] >= .3 and c[p]-max(c[p-1], c[p+1]) >= .15: R.append((s//10000, p, round(float(c[p]), 2)))
    return R
for l in open(sys.argv[1]):
    i, d, ch, _, f = l.rstrip("\n").split("\t"); nm = f.split("/")[-1]
    if not any(t in f or t == i for t in sys.argv[3:]): continue
    sr = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", str(P/f)], capture_output=True, text=True).stdout.strip().strip(",")); ch = int(ch)
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-t", "1200", "-i", str(P/f), "-map", "0:a:0", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, ch)
    for c in range(ch):
        x = a[:, c].astype("f8")
        if np.abs(x).max() < 1e-3: continue
        res = []
        for r in (5000., 4937., 5065.):
            V = vals(x, r, sr); e = np.flatnonzero(np.abs(V[0]) > 1e-3); K = [ku(v[e[0]:e[-1]]) for v in V]; b = int(np.argmin(K)); v = V[b].astype("f8"); mid = (e[0]+e[-1])//2; seg = v[max(e[0], mid-50000):min(e[-1], mid+50000)]; k, h = mink(seg) if len(seg) > 2000 else (9, np.eye(1, 49, 24)[0]); y = np.convolve(v, h[::-1], "same"); R = records(y); res.append((R, k, np.ptp(K)/np.median(K), b, len(y)//10000))
            if r == 5000.: np.save(OUT/f"{i}_{c}.npy", y.astype("f4"))
        R = res[0][0]; n = [len(q[0]) for q in res]; ok = n[0] >= 3 and n[0] >= 3*max(n[1:]); lag = {}
        for q in R: lag[q[1]] = lag.get(q[1], 0)+1
        print(f"{'BYTE RECORDS' if ok else '-':13s}{i} {nm[:34]:34s} side {c} blocks {res[0][4]} with a record {n[0]} (wrong rates {n[1]}, {n[2]}) kurtosis {res[0][1]:.2f} ({res[1][1]:.2f}, {res[2][1]:.2f}) change over the places {res[0][2]:.3f} ({res[1][2]:.3f}, {res[2][2]:.3f}) lags", sorted(lag.items(), key=lambda q: -q[1])[:8], flush=True)
