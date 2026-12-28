"""figure_data.py DIR PROGRAM OUT: every block of 6,000 values of BRINE 0 at its best place in the program, and in the program backwards. One row a block."""
import sys, numpy as np, scipy.fft as sf
D, f, out = sys.argv[1:4]; W = 6000
def hp(x): c = np.cumsum(np.r_[0, np.pad(x, 50, mode="reflect")]).astype("f8"); return (x-(c[101:]-c[:-101])/101).astype("f4")
b = np.fromfile(f, "u1").astype("f8"); u = np.clip(hp(np.load(f"{D}/BRINE_0_f.npy").astype("f8")[:900000]), -150, 150); K = range(0, 900000-W+1, W); T = [[k] for k in K]
for x in (hp(b), hp(b[::-1])):
    N = sf.next_fast_len(len(x)+W, real=True); X = sf.rfft(x, N); s = np.cumsum(np.r_[0, x.astype("f8")**2]); sd = np.sqrt(np.maximum(s[W:]-s[:-W], W*25)).astype("f4")
    for i, k in enumerate(K):
        q = u[k:k+W]; r = sf.irfft(X*np.conj(sf.rfft(q, N)), N)[:len(sd)]/sd/np.sqrt((q*q).sum()); j = int(np.argmax(r)); v = float(r[j]); r[max(0, j-5):j+6] = 0; T[i] += [round(v, 3), j, round(float(r.max()), 3)]
open(out, "w").write("video_byte likeness place second backwards place_backwards second_backwards\n"+"\n".join(" ".join(map(str, t)) for t in T)+"\n")
