"""read3.py DIR [RUN ...] : as read2.py, but of all lists that fit equally the one with most zeros. -> DIR/z_RUN.npz (v, m)"""
import sys, glob; from solve import *; import read2 as r2; from read2 import at, start, D, per, CUT, W
def sparse(pos, z, n, pad=20, lam=.6, eps=2., rounds=14):
    q, e0, m = fit(z, pos, n, CUT, W, pad=pad)
    for i in range(rounds): q, e, m = fit(z, pos, n, CUT, W, pad=pad, w=np.maximum(.01, lam/(q+eps)), rounds=3)
    return q, e, m, e0
def read(y, p, n=300, hop=150):
    N = int(len(y)/4410*r2.R)-2; v = np.full(N, np.nan); m = np.full(N, np.nan); m0 = m.copy()
    for a in range(2, N-n-2, hop):
        pos, z = at(y, a+p, n); q, e, mod, e0 = sparse(pos, z, n); q = q[20:20+n]; s = slice(0 if a == 2 else 75, n if a+hop >= N-n-2 else 225); v[a:a+n][s] = q[s]; m[a:a+n][s] = e; m0[a:a+n][s] = e0
    return v, m, m0
if __name__ == "__main__":
    for g in sys.argv[2:] or [q[-9:-4] for q in sorted(glob.glob(D+"/src_*.npz"))]:
        y = np.load(D+"/src_%s.npz" % g)["y"].astype("f8")
        if len(y)/4410*r2.R < 900: continue
        p, b = start(y); v, e, e0 = read(y, p); np.savez(D+"/z_%s.npz" % g, v=v, m=e, m0=e0, p=p); print("run %s: %6d values, start %.2f (misfit by start %.2f to %.2f); misfit %.2f, without the rule %.2f; at 0 +- 1.5: %.2f" % (g, np.isfinite(v).sum(), p, b.min(), b.max(), np.nanmedian(e), np.nanmedian(e0), (v < 1.5).mean()), flush=True)
