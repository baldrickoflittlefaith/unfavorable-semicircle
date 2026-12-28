"""place.py DIR: at which address does each video lie? See CHECKS.txt, step 3b. Works on parts of 180,000 values too (last lines), so that a change inside a video shows."""
import sys, numpy as np, scipy.fft as sf
D = sys.argv[1]; r = np.load(D+"/begins.npy").astype(np.int64)*8; L = int(r[-1])+1000000; N = 1 << 24; rng = np.random.default_rng(0); P0 = 900000
def comb(r): c = np.zeros(N); c[r+P0] = 1; return c
def ready(c): return sf.rfft(c), np.r_[0, np.cumsum(c)]
C, cn = ready(comb(r)); d = np.diff(r); Cs, _ = ready(comb(np.r_[0, np.cumsum(rng.permutation(d))]))
def strength(v, C):
    n = len(v); v = np.clip((v-v.mean())/v.std(), -2.5, 2.5); x = sf.irfft(C*np.conj(sf.rfft(v, N)), N)                       # x[p] = sum of v at the starts, video laid from p
    p = np.arange(L+P0); cnt = cn[np.minimum(p+n, N)]-cn[p]; z = x[p]/np.sqrt(np.maximum(cnt, 200)); e = z*z; w = np.convolve(e, np.ones(33), "same")/33; return w, z
def best(v):
    w, z = strength(v, C); k = int(np.argmax(w)); q = w.copy(); q[max(0, k-40):k+41] = 0; return k-P0, w[k], q.max(), strength(v, Cs)[0].max(), z[k-20:k+21]
for n in [m for m in range(16) if m != 14]:
    v = np.load(f"{D}/BRINE_{n}_f.npy").astype(float)[:900000]; a, s, t, u, z = best(v); print(f"BRINE {n:2d} at {a:9d} = {a/65536:7.2f} turns, strength {s:7.1f}, second {t:5.1f}, shuffled {u:5.1f}", "PLACED" if s > 3*max(t, u) else "-", "| parts:", " ".join(f"{x[0]}({x[1]/max(x[2], x[3]):.1f})" for x in (best(v[k:k+180000]) for k in range(0, 900000, 180000))), flush=True)
