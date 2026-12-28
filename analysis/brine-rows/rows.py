"""rows.py SOUND.npy: reads the two runs of rows of BRINE 12 as well as the sound allows. Scale: lowest and highest hundredth of the video = 0 and 255 (rough; heights are pushed about by the coding)."""
import sys, numpy as np
v = np.load(sys.argv[1]).astype(float)[:900000]; lo, hi = np.percentile(v, [1, 99]); v = (v-lo)/(hi-lo)*255; rng = np.random.default_rng(1)
def run(R, a, b):
    """longest stretch where v agrees with v R later (likeness of windows of one row, step 1/4 row)"""
    q = lambda p: np.corrcoef(v[p:p+R], v[p+R:p+2*R])[0, 1]; p = np.arange(a, b, 4); c = np.array([q(i) for i in p]); g = c > .6; k = np.flatnonzero(g); return p[k[0]], p[k[-1]]+2*R, np.median(c[g])
out = {}
for R, a, b in ((432, 8000, 46000), (256, 43500, 54500)):
    s, e, m = run(R, a, b); n = (e-s)//R; M = v[s:s+n*R].reshape(n, R); d = M.mean(0); res = M-d; h1, h2 = M[::2].mean(0), M[1::2].mean(0)
    print(f"rows of {R}: alike from value {s} to {e} ({s/5000:.4f} to {e/5000:.4f} s), {(e-s)/R:.2f} rows; likeness of neighbours {m:.3f}; spread of one row about the mean, middle place {np.median(res.std(0)):.1f}; error of the mean {np.median(res.std(0))/n**.5:.1f} (random part); odd against even rows {np.std(h1-h2)/2:.1f}")
    k = np.arange(n); E = lambda B: abs(np.exp(2j*np.pi*(B[:, None]-k[:, None, None]*np.arange(256)[None, :, None])/256).mean(0)); e2 = E(M); ch = max(E(M[rng.permutation(n)])[8:249].max() for _ in range(20)); st = [(c, int(e2[:, c].argmax()), round(float(e2[:, c].max()), 2)) for c in range(R) if 8 <= e2[:, c].argmax() < 249 and e2[:, c].max() > ch]
    print("  places that step (value of video = place + first value; step modulo 256; evenness; chance", round(ch, 2), "):", [((s+c) % 16, s+c, t, q) for c, t, q in st]); big = np.argsort(-res.std(0))[:16]; print("  places that change most (place, spread):", [(int(s+c), round(float(res[:, c].std()))) for c in sorted(big)])
    fl = [(i, j) for i in range(R) for j in range(i+4, min(i+17, R+1)) if np.ptp(d[i:j]) < 14]; fl = [f for f in fl if not any(g != f and g[0] <= f[0] and g[1] >= f[1] for g in fl)]; print("  stretches of 4 or more equal values in the mean row (first value, length, height):", [(int(s+i), j-i, round(d[i:j].mean())) for i, j in fl]); out[str(R)] = d; out["start"+str(R)] = s
if len(sys.argv) > 2: np.savez(sys.argv[2], **out)
