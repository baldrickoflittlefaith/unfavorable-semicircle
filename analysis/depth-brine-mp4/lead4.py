"""Added to step 5: the only lead, BRINE 4 near 173.8 s. Is it in both copies' differences, and is it in the hiss itself? PYTHON -B lead4.py WORK > lead4.txt"""
from lib import *; import joined as J; C = np.load(pathlib.Path(sys.argv[1])/"pieces.npy"); w, m = webm(4), mp4(4); a = 168*R//N*N+448; n = 10*R//N*N; w, m = w[:, a:a+n], m[:, a:a+n]; B, lev, lock, hs, g = J.basis(w, m, n, n)
V = {"WebM, right less left": imdct(B[0]), "MP4, right less left": imdct(B[1]), "the hiss itself (WebM left)": w[0].astype("f8"), "the hiss itself (MP4 left)": m[0].astype("f8")}; X = bp(C[:, N:-N], 200, 1700).astype("f8")
i0 = int(173.8*R)-a
for nm, y in V.items():
    z = bp(y, 200, 1700); r = {k: slide(z, X[k-1], 200, 1700) for k in (2, 29, 72, 92)}; b = [(slide(z, x[::-1].copy(), 200, 1700)[1], j+1) for j, x in enumerate(X)]; seg = z[i0:i0+2*R]; F = np.abs(sf.rfft(seg*np.hanning(len(seg)), 1 << 18))**2; f = np.arange(len(F))*R/(1 << 18); pk = f[F.argmax()]
    print(f"{nm:28s}: " + ", ".join(f"piece {k} {l:.3f} at {(a+i-N)/R:.2f} s" for k, (i, l) in r.items())+f" | best of 100 backwards {max(b)[0]:.3f} | strongest pitch 173.8-175.8 s {pk:.0f} Hz | level {db((seg**2).mean()):.0f} dB")
d, e = [bp(V[k], 200, 1700)[i0:i0+2*R] for k in list(V)[:2]]; h = bp(V["the hiss itself (WebM left)"], 200, 1700)[i0:i0+2*R]; print(f"the two copies' differences against each other there: {like(d, e):+.3f}; WebM's difference against the hiss {like(d, h):+.3f}, MP4's {like(e, h):+.3f}")
for p in ("B8", "B2"): Z = np.load(pathlib.Path(sys.argv[1])/"places.npz"); _, o0, o1, _, _ = Z[f"{p}/grid"]; s = slice(int(o0+900), int(o1-900)); print(f"   the same in {p}, where the recording is: {like(bp(Z[f'{p}/webm'], 200, 1700)[s], bp(Z[f'{p}/mp4'], 200, 1700)[s]):+.3f}")
