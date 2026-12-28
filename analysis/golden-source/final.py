"""final.py DIR [RUN ...] : the values of every run, with the volume measured from the name. -> DIR/f_RUN.npz (v, m)"""
import sys, glob, numpy as np; from solve import kernel, bounded
D = sys.argv[1] if len(sys.argv) > 1 else "."; R = 171.485; per = 2; CUT, W, VOL, SH = .955, 80, .966, 1.25; LO, HI = -.6, 258.
_K = {}
def fit(z, n, pad, w, rounds=4):
    if (n, pad) not in _K: pos = np.arange(0, n, 1/per); k = np.arange(-pad, n+pad); _K[n, pad] = np.c_[kernel(pos[:, None]-k[None], CUT, W), np.ones(len(pos)), -np.ones(len(pos))]
    w = np.r_[w, 1., 1.]; A = _K[n, pad]; lo = z < LO; hi = z > HI; use = ~(lo | hi)
    for _ in range(rounds):
        B = A[use]; H = B.T@B; H[np.diag_indices(len(H))] += w**2; v = bounded(H, B.T@z[use]); m = A@v; new = ~(lo | hi) | (lo & (m > LO+.3)) | (hi & (m < HI-1))
        if (new == use).all(): break
        use = new
    e = np.where(lo, np.maximum(m-LO, 0), np.where(hi, np.minimum(m-HI, 0), m-z)); s = slice(5*per, -5*per); return v[:-2], np.sqrt((e[s]**2).mean())
def at(y, a, n): s = (a+np.arange(0, n, 1/per))/R*4410; h = s.astype(int); q = s-h; return ((y[h]*(1-q)+y[h+1]*q)-SH)/VOL
def start(y, k=16, n=120):
    N = int(len(y)/4410*R); A = np.linspace(100, N-n-100, k).astype(int); g = np.arange(0, 1, .05); f = lambda g: np.median([[fit(at(y, a+p, n), n, 12, np.full(n+24, .03))[1] for p in g] for a in A], 0); m = f(g); c = g[m.argmin()]; h = c+np.arange(-.05, .051, .01); return h[f(h).argmin()] % 1, m
def solve(y, a, n=300, pad=24, lam=2., e1=30., e2=1.5, rounds=7):
    z = at(y, a, n); q, e0 = fit(z, n, pad, np.full(n+2*pad, .03))
    for i in range(rounds): q, e = fit(z, n, pad, np.clip(lam/(q+e1*(e2/e1)**(i/(rounds-1))), .01, 1.5), 3)
    return q[pad:pad+n], e, e0
def read(y, p, n=300, hop=150):
    N = int(len(y)/4410*R)-2; v, m, m0 = np.full((3, N), np.nan)
    for a in range(2, N-n-2, hop): q, e, e0 = solve(y, a+p, n); s = slice(0 if a == 2 else 75, n if a+hop >= N-n-2 else 225); v[a:a+n][s] = q[s]; m[a:a+n][s] = e; m0[a:a+n][s] = e0
    return v, m, m0
if __name__ == "__main__":
    for g in sys.argv[2:] or [q[-9:-4] for q in sorted(glob.glob(D+"/src_*.npz"))]:
        y = np.load(D+"/src_%s.npz" % g)["y"].astype("f8")
        if len(y)/4410*R < 700: continue
        p, b = start(y); v, e, e0 = read(y, p); np.savez(D+"/f_%s.npz" % g, v=v, m=e, m0=e0, p=p); print("run %s: %6d values, start %.2f (misfit by start %.2f to %.2f); misfit %.2f, without the rule of zeros %.2f; values under 1.5: %.2f" % (g, np.isfinite(v).sum(), p, b.min(), b.max(), np.nanmedian(e), np.nanmedian(e0), (v < 1.5).mean()), flush=True)
