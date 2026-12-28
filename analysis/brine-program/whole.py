"""whole.py DIR PROGRAM [BLOCK]: step 5 of CHECKS.txt. Every video in blocks of 4,096 values against the whole file at every place. Line of a video = place in the file less place in the video. Control: the file with its bytes backwards."""
import sys, pathlib, collections, numpy as np, scipy.fft as sf
D, f = sys.argv[1:3]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 4096; V = [int(v) for v in sys.argv[4].split(",")] if len(sys.argv) > 4 else [n for n in range(16) if n != 14]
def hp(x): c = np.cumsum(np.r_[0, np.pad(x, 50, mode="reflect")]).astype("f8"); return (x-(c[101:]-c[:-101])/101).astype("f4")
def prep(x): N = sf.next_fast_len(len(x)+W, real=True); c = np.cumsum(np.r_[0, x.astype("f8")**2]); return N, sf.rfft(x, N), np.sqrt(np.maximum(c[W:]-c[:-W], W*25)).astype("f4")
x = hp(np.frombuffer(open(f, "rb").read(), "u1").astype("f4")); A = prep(x); B = prep(x[::-1]); print(pathlib.Path(f).name, len(x), "bytes")
def best(q, P):
    N, X, sd = P; c = sf.irfft(X*np.conj(sf.rfft(q, N)), N)[:len(sd)]/sd/np.sqrt((q*q).sum()+1e-9); k = int(np.argmax(c)); v = float(c[k]); c[max(0, k-5):k+6] = 0; return v, k, float(c.max())
for n in V:
    u = hp(np.load(f"{D}/BRINE_{n}_f.npy").astype("f4")[:900000]); u = np.clip(u, -150, 150); K = range(0, len(u)-W+1, W); R = [best(u[a:a+W], A) for a in K]; good = [(R[i][1]-a, a, R[i][0]) for i, a in enumerate(K) if R[i][0] >= .3 and R[i][0] >= 1.5*R[i][2]]
    back = np.median([best(u[a:a+W], B)[0] for a in list(K)[::20]]); L = collections.Counter(g[0] for g in good).most_common(4)
    print(f"BRINE {n:2d}: {len(good):3d} of {len(R)} blocks have one place; median likeness {np.median([r[0] for r in R]):.2f} (second place {np.median([r[2] for r in R]):.2f}, backwards {back:.2f}); lines", [(l, c, min(g[1] for g in good if g[0] == l), max(g[1] for g in good if g[0] == l)+W) for l, c in L], flush=True)
