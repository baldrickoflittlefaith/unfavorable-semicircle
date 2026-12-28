"""source.py DIR VIDEO FILE ...: step 4b of CHECKS.txt. Pieces of 400 letters of known source files against the whole sound of a video."""
import sys, pathlib, numpy as np, scipy.fft as sf
D, n = sys.argv[1:3]; u = np.load(f"{D}/BRINE_{n}_f.npy").astype(float)[:900000]; W = 400
def hp(x): c = np.cumsum(np.r_[0, np.pad(x, 50, mode="reflect")]); return x-(c[101:]-c[:-101])/101
u = np.clip(hp(u), -120, 120); N = sf.next_fast_len(len(u)+W, real=True); U = sf.rfft(u, N); c2 = np.cumsum(np.r_[0, u*u]); sd = np.sqrt(np.maximum(c2[W:]-c2[:-W], 1))
def best(q): q = hp(q); q = q-q.mean(); c = sf.irfft(U*np.conj(sf.rfft(q, N)), N)[:len(sd)]/sd/np.sqrt((q*q).sum()+1e-9); k = int(np.argmax(c)); v = c[k]; c[max(0, k-5):k+6] = 0; return float(v), k, float(c.max())
for f in sys.argv[3:]:
    b = open(f, "rb").read()
    for how, x in (("", b), ("with CR LF", b.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))):
        q = np.frombuffer(x, "u1").astype(float); R = [best(q[a:a+W]) for a in range(0, len(q)-W+1, W)]; g = [i for i, r in enumerate(R) if r[0] >= .7 and r[0] >= 1.5*r[2]]; back = max(best(q[a:a+W][::-1])[0] for a in range(0, len(q)-W+1, 5*W))
        m = max(R); print(f"{pathlib.Path(f).name:50s}{how:11s} found {len(g)} of {len(R)}, best {m[0]:.2f} at {m[1]} (second {m[2]:.2f}), backwards {back:.2f}", [(i*W, R[i][1], round(R[i][0], 2)) for i in g[:12]], flush=True)
