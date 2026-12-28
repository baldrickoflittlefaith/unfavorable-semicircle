"""scan.py DIR FILE VIDEOS FROM TO BLOCK STEP: a few blocks of each video against a big file (or many joined ones). A block is named at 0.3 or more and 1.5 times the second place."""
import sys, numpy as np, scipy.fft as sf
D, f, V, a, z, W, s = sys.argv[1:8]; a, z, W, s = map(int, (a, z, W, s)); b = np.fromfile(f, "u1"); Q = []
def hp(x): c = np.cumsum(np.r_[0, np.pad(x, 50, mode="reflect")]).astype("f8"); return (x-(c[101:]-c[:-101])/101).astype("f4")
for n in V.split(","):
    u = np.clip(hp(np.load(f"{D}/BRINE_{n}_f.npy").astype("f8")[:900000]), -150, 150); Q += [(int(n), k, u[k:k+W]) for k in range(a, min(z, len(u))-W+1, s)]
best = [[] for _ in Q]; C = 16_000_000
for o in range(0, len(b), C):
    x = hp(b[o:o+C+W].astype("f8")); 
    if len(x) < W: continue
    N = sf.next_fast_len(len(x)+W, real=True); X = sf.rfft(x, N); c = np.cumsum(np.r_[0, x.astype("f8")**2]); sd = np.sqrt(np.maximum(c[W:]-c[:-W], W*25)).astype("f4")
    for i, (n, k, q) in enumerate(Q):
        r = sf.irfft(X*np.conj(sf.rfft(q, N)), N)[:len(sd)]/sd/np.sqrt((q*q).sum()+1e-9); j = int(np.argmax(r)); v = float(r[j]); r[max(0, j-5):j+6] = 0; best[i] += [(v, o+j), (float(r.max()), o+int(np.argmax(r)))]
g = 0
for (n, k, q), R in zip(Q, best):
    R = sorted(set(R), reverse=True); ok = R[0][0] >= .3 and R[0][0] >= 1.5*R[1][0]; g += ok
    if ok: print(f"BRINE {n} at {k}: {R[0][0]:.2f} at {R[0][1]} (second {R[1][0]:.2f})")
print(f, len(b), "blocks named", g, "of", len(Q), "best", round(max(max(R)[0] for R in best), 2))
