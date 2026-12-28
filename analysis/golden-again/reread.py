"""reread.py OUT [RUN ...] : the values of every run with the measured filter (filter.npz). Reads OUT/new_RUN.npz -> OUT/fit_RUN.npz
As final.py, but: filter, volume, shift from calib2.py; heights under 2 or over 250.5 only bound the wave (it is cut off there); the free constant of each window is held near 0; the start is refined on windows of 300."""
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+"/../golden-source"); sys.dont_write_bytecode = True
import numpy as np; OUT = sys.argv[1]; RUNS = sys.argv[2:]; sys.argv = [sys.argv[0], OUT]; import final as f; from solve import bounded
q = np.load(OUT+"/filter.npz"); G, K = q["g"], q["K"]; f.VOL = 1.; f.SH = float(q["shift"]); f.LO, f.HI = LO, HI = 2., 250.5; per = 2; _K = {}; OFF = 5.
def fit(z, n, pad, w, rounds=4):
    if (n, pad) not in _K: pos = np.arange(0, n, 1/per); k = np.arange(-pad, n+pad); _K[n, pad] = np.c_[np.interp(np.abs(pos[:, None]-k[None]), G, K), np.ones(len(pos)), -np.ones(len(pos))]
    w = np.r_[w, OFF, OFF]; A = _K[n, pad]; lo = z < LO; hi = z > HI; use = ~(lo | hi)
    for _ in range(rounds):
        B = A[use]; H = B.T@B; H[np.diag_indices(len(H))] += w**2; v = bounded(H, B.T@z[use]); m = A@v; new = ~(lo | hi) | (lo & (m > LO+.3)) | (hi & (m < HI-1))
        if (new == use).all(): break
        use = new
    e = np.where(lo, np.maximum(m-LO, 0), np.where(hi, np.minimum(m-HI, 0), m-z)); s = slice(5*per, -5*per); return v[:-2], np.sqrt((e[s]**2).mean())
f.fit = fit
def start(y, p, N):
    A = np.linspace(100, N-500, 16).astype(int); D = np.arange(-.1, .101, .02); m = [np.median([fit(f.at(y, a+p+d, 300), 300, 24, np.full(348, .03))[1] for a in A]) for d in D]; return p+D[int(np.argmin(m))], min(m)
if __name__ == "__main__":
    for g in RUNS or [a[-9:-4] for a in sorted(glob.glob(OUT+"/new_*.npz"))]:
        q = np.load(OUT+"/new_%s.npz" % g); y = q["y"].astype("f8"); f.R = float(q["R"]); p, b = start(y, float(q["p"]), len(q["v"])); v, m, m0 = f.read(y, p); np.savez(OUT+"/fit_%s.npz" % g, y=q["y"], v=v, m=m, p=p, e=q["e"], R=q["R"]); print("run %s: %6d values, start %.2f (before %.2f), misfit %.3f, without the liking for zeros %.3f" % (g, np.isfinite(v).sum(), p, q["p"], np.nanmedian(m), np.nanmedian(m0)), flush=True)
