"""read2.py DIR [RUN ...] : values of every run at 171.485 a second, one start a run. -> DIR/v_RUN.npz (v, m)"""
import sys, glob; from solve import *
D = sys.argv[1] if len(sys.argv) > 1 else "."; R = 171.485; per = 3; CUT, W = .957, 60
def at(y, a, n):
    pos = np.arange(0, n, 1/per); s = (a+pos)/R*4410; h = s.astype(int); q = s-h; return pos, y[h]*(1-q)+y[h+1]*q
def start(y, k=24, n=120):
    N = int(len(y)/4410*R); A = np.linspace(100, N-n-100, k).astype(int); g = np.arange(0, 1, .05); B = np.array([[fit(at(y, a+p, n)[1], at(y, a+p, n)[0], n, CUT, W)[1] for p in g] for a in A]); m = np.median(B, 0); return g[m.argmin()], m
def read(y, p, n=240, hop=120):
    N = int(len(y)/4410*R)-2; v = np.full(N, np.nan); m = np.full(N, np.nan)
    for a in range(2, N-n-2, hop):
        pos, z = at(y, a+p, n); q, e, mod = fit(z, pos, n, CUT, W, pad=20); q = q[20:20+n]; r = np.abs(mod-z).reshape(n, per).max(1); r[(q < 1) | (q > 254)] = np.minimum(r[(q < 1) | (q > 254)], 1); s = slice(0 if a == 2 else 60, n if a+hop >= N-n-2 else 180); v[a:a+n][s] = q[s]; m[a:a+n][s] = e
    return v, m
if __name__ == "__main__":
    for g in sys.argv[2:] or [q[-9:-4] for q in sorted(glob.glob(D+"/src_*.npz"))]:
        y = np.load(D+"/src_%s.npz" % g)["y"].astype("f8")
        if len(y)/4410*R < 900: continue
        p, m = start(y); v, e = read(y, p); np.savez(D+"/v_%s.npz" % g, v=v, m=e, p=p); print("run %s: %6d values, start %.2f; misfit by start: best %.2f, worst %.2f; of all windows %.2f, 90%% %.2f" % (g, np.isfinite(v).sum(), p, m.min(), m.max(), np.nanmedian(e), np.nanpercentile(e, 90)), flush=True)
