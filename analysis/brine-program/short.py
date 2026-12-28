"""short.py DIR PROGRAM ...: step 4c of CHECKS.txt."""
import sys, pathlib, numpy as np, scipy.fft as sf
D = sys.argv[1]; W = 240
def hp(x): c = np.cumsum(np.r_[0, np.pad(x, 50, mode="reflect")]).astype("f8"); return (x-(c[101:]-c[:-101])/101).astype("f4")
Q = []
for i in range(300):
    n = (1, 2, 5, 6, 7, 8, 10, 11, 13)[i % 9]; a = 12000+(i//9)*26000+i*97; u = np.clip(hp(np.load(f"{D}/BRINE_{n}_f.npy", mmap_mode="r")[a-200:a+W+200].astype("f8")), -150, 150)[200:200+W]; Q.append((n, a, u-u.mean()))
for f in sys.argv[2:]:
    x = hp(np.fromfile(f, "u1").astype("f8")); N = sf.next_fast_len(len(x)+W, real=True); X = sf.rfft(x, N).astype("c8"); s = np.cumsum(np.r_[0, x.astype("f8")**2]); m = np.cumsum(np.r_[0, x.astype("f8")]); sd = np.sqrt(np.maximum(s[W:]-s[:-W]-(m[W:]-m[:-W])**2/W, W*400)).astype("f4"); R = []
    for n, a, q in Q:
        r = sf.irfft(X*np.conj(sf.rfft(q, N)), N)[:len(sd)]/sd/np.sqrt((q*q).sum()); k = int(np.argmax(r)); R.append((float(r[k]), n, a, k))
    v = np.array([r[0] for r in R]); print(f"{'/'.join(pathlib.Path(f).parts[-4:]):52s} {len(x):9d} bytes: at 0.9 {int((v >= .9).sum()):3d}, at 0.8 {int((v >= .8).sum()):3d} of {len(v)}, median {np.median(v):.3f}", [(r[1], r[2], r[3], round(r[0], 2)) for r in sorted(R, reverse=True)[:4]], flush=True)
