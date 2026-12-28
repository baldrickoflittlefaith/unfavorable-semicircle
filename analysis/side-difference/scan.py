"""How much of each soundtrack cancels between its sides, and what the rest is like. Marks and words: CHECKS.txt.
python -I -B scan.py LIST.tsv OUTDIR PART PARTS   LIST: id, seconds, channels, -, path. Writes OUTDIR/ID.npz, one row per 30 s:
t, level of L and R (dBFS), and for the 30 s fit [0] and the 5 s fit [1]: K, U, rise in S, L, R, L+R (all per band), level of S, H (U, H and rise were given up, see CHECKS.txt);
line: steadiest line of S alone (how far it stands out, Hz, dBFS, loudest side around it); env: loudness of S (5 s fit), L, R, L+R in dBFS, 8.6 a second (envn steps per stretch)."""
import sys, os, subprocess, pathlib, numpy as np
from scipy.ndimage import median_filter, uniform_filter1d
P = pathlib.Path(__file__).resolve().parents[2]; R = 44100; N = 4096; HOP = 1024; BL = 30*R; w = np.hanning(N+1)[:-1].astype(np.float32); NORM = 2/(N*(w**2).sum())
E = [60, 150, 300, 600, 1200, 2400, 4800, 9600, 16000]; F = np.arange(N//2+1)*R/N; B = [np.flatnonzero((F >= a) & (F < b)) for a, b in zip(E, E[1:])]; LO, HI = int(100*N/R), int(4000*N/R)
def spec(x): return np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, N, axis=-1)[..., ::HOP, :] * w, axis=-1).astype(np.complex64)
def mixes(X):
    """X (2, frames, bins). Per bin, the unit mix of the two sides with least power, robustly. Returns S, C, and which moments were kept"""
    k = np.ones(X.shape[1:], np.float32)
    for i in range(3):
        a = (np.abs(X[0])**2*k).sum(0).astype(float); b = (np.abs(X[1])**2*k).sum(0).astype(float); c = (X[0]*np.conj(X[1])*k).sum(0).astype(complex)
        d = np.sqrt((a-b)**2/4 + np.abs(c)**2); lo = (a+b)/2 - d                       # smaller eigenvalue; mix = conj(v).X with v its eigenvector
        v0, v1 = np.where(a >= b, -c, lo-b), np.where(a >= b, a-lo, np.conj(c)); n = np.sqrt(np.abs(v0)**2 + np.abs(v1)**2); z = n < 1e-30; n[z] = 1; v0, v1 = v0/n, v1/n; v0[z] = -2**-.5; v1[z] = 2**-.5
        ph = np.where(np.abs(v1) > .05, np.conj(v1)/np.maximum(np.abs(v1), 1e-12), np.conj(v0)/np.maximum(np.abs(v0), 1e-12)); v0, v1 = v0*ph, v1*ph
        S = (np.conj(v0)*X[0] + np.conj(v1)*X[1]).astype(np.complex64)
        if i < 2: e = np.abs(S)**2; k = (e <= np.quantile(e, .7, axis=0)).astype(np.float32)
    return S, (v1*X[0] - v0*X[1]).astype(np.complex64), k
def bands(p): return np.stack([p[:, b].sum(1) for b in B])*NORM
def db(p): return 10*np.log10(np.maximum(p, 1e-10))
def stand(p):
    q = 10*np.log10(np.maximum(uniform_filter1d(p[:, :HI+15], 5, axis=0)[2:-2:3]*NORM, 1e-13)); return (q - median_filter(q, (1, 31)))[:, LO:HI]
LINE = slice(int(60*N/R)+1, int(8000*N/R))
def stands(p):
    """how far each frequency of an average spectrum stands above the medians of the 15 on either side, the higher of the two (two neighbours left out for the window's width)"""
    q = 10*np.log10(np.pad(p, 18, mode="reflect")*NORM + 1e-16); m = np.median(np.lib.stride_tricks.sliding_window_view(q, 15), 1); return q[18:-18] - np.maximum(m[:len(p)], m[21:21+len(p)])
def block(x):
    X = spec(x); PL, PR = np.abs(X[0])**2, np.abs(X[1])**2; PM = np.abs(X[0]+X[1])**2/2; L, Rr, M = bands(PL), bands(PR), bands(PM); hh = np.maximum(stand(PL), stand(PR)); out = []; T = X.shape[1]
    for step in (T, 5*R//HOP):
        if step >= T: parts = [slice(0, T)]
        else: n = max(1, T//step); c = np.linspace(0, T, n+1).astype(int); parts = [slice(a, b) for a, b in zip(c, c[1:])]
        z = [mixes(X[:, p]) for p in parts]; S, C, k = (np.concatenate([q[i] for q in z]) for i in range(3)); pS = np.abs(S)**2; s = bands(pS); c = bands(np.abs(C)**2)
        K = np.array([10*np.log10((pS[:, b]*k[:, b]).sum()/max(min((PL[:, b]*k[:, b]).sum(), (PR[:, b]*k[:, b]).sum()), 1e-30) + 1e-20) for b in B])
        dl, dr, dc, dm, ds = db(L), db(Rr), db(c), db(M), db(s); U = []; rise = []
        for i in range(8):
            n = range(max(0, i-1), min(8, i+2)); A = np.stack([q[j] for q in (dl, dr, dc) for j in n] + [np.ones(T)], 1); A[:, :-1] -= A[:, :-1].mean(0)
            r = ds[i] - A @ np.linalg.lstsq(A, ds[i], rcond=1e-6)[0]; r = uniform_filter1d(r, 5); U.append(np.quantile(r, .95) - np.median(r))
            q = uniform_filter1d(s[i], 5); t = q >= np.quantile(q, .95); rise.append([(lambda u: u[t].mean() - np.median(u))(db(uniform_filter1d(v[i], 5))) for v in (s, L, Rr, M)])
        h = np.minimum(stand(pS), 99) - hh; H = np.quantile(h.max(1), .95)
        g = lambda v: np.add.reduceat(v, np.arange(0, T//5*5, 5), axis=1)[:, :T//5]/5; env = 10*np.log10(np.stack([g(v) for v in (s, L, Rr, M)]) + 1e-16).astype(np.float16)
        ps, pl, pr = (stands(v.mean(0)) for v in (pS, PL, PR)); q = np.minimum(ps, ps - np.maximum(pl, pr)); j = int(np.argmax(q[LINE])) + LINE.start
        lin = [q[j], F[j], 10*np.log10(pS[:, j].mean()*NORM + 1e-16), 10*np.log10(max(PL[:, max(0,j-15):j+16].mean(0).sum(), PR[:, max(0,j-15):j+16].mean(0).sum())*NORM + 1e-16)]
        out.append(dict(K=K, line=lin, env=env, U=U, rise=np.array(rise).T, lev=np.median(ds, 1), top=np.quantile(ds, .95, axis=1), H=H))
    r = {k: np.array([o[k] for o in out]) for k in out[0]}; r['env'] = r['env'][1]; return r
def stream(f):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(P/f), "-map", "0:a:0", "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL); pos = 0; prev = None
    while True:
        b = p.stdout.read(BL*8); x = np.frombuffer(b[:len(b)//8*8], np.float32).reshape(-1, 2).T
        if prev is not None:
            if x.shape[1] < 5*R and x.shape[1]: prev = np.concatenate([prev, x], 1); x = x[:, :0]                                      # a tail under 5 s joins the last stretch
            yield pos/R, prev; pos += prev.shape[1]; prev = None
        if x.shape[1] < N*3: break
        prev = x
    p.wait()
if __name__ == "__main__":
    out = pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True, parents=True); a, n = int(sys.argv[3]), int(sys.argv[4])
    rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; rows = [r for r in rows if r[2] == "2"]; load = [0]*n; mine = []
    for r in sorted(rows, key=lambda r: -float(r[1])): i = int(np.argmin(load)); load[i] += float(r[1]); mine += [r] if i == a else []
    for r in reversed(mine):
        if (out/(r[0]+".npz")).exists(): continue
        t = []; res = []; lv = []; silent = 0; secs = 0
        for s, x in stream(r[4]):
            q = 10*np.log10((x.astype(float)**2).mean(1) + 1e-20); secs += x.shape[1]/R
            if x.shape[1] < N*3 or q.max() < -80: silent += 1; continue
            t.append(s); lv.append(q); res.append(block(x))
        np.savez_compressed(out/(r[0]+".npz"), t=t, lv=lv, silent=silent, secs=secs, path=r[4], **({k: (np.concatenate([o[k] for o in res], 2) if k == 'env' else np.array([o[k] for o in res])) for k in res[0]} if res else {}), envn=[o['env'].shape[2] for o in res])
        print(r[0], f"{secs:.0f}s", "stretches", len(t), "silent", silent, r[4][-45:], flush=True)
