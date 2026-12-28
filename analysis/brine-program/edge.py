"""edge.py DIR PROGRAM VIDEO LINE FROM TO STEP: likeness on one line in blocks of STEP values, to find where the file begins and ends to run beside the sound."""
import sys, numpy as np
D, f, n = sys.argv[1:4]; L, a, b, s = map(int, sys.argv[4:8])
def hp(x): c = np.cumsum(np.r_[0, np.pad(x, 50, mode="reflect")]).astype("f8"); return x-(c[101:]-c[:-101])/101
u = np.clip(hp(np.load(f"{D}/BRINE_{n}_f.npy").astype("f8")[:900000]), -150, 150); x = np.frombuffer(open(f, "rb").read(), "u1").astype("f8"); a = max(a, -L); b = min(b, len(u), len(x)-L); x = hp(x[L+a:L+b])
for o in range(0, b-a-s+1, s): p, q = u[a+o:a+o+s], x[o:o+s]; print(a+o, L+a+o, round(float(np.corrcoef(p, q)[0, 1]), 2) if q.std() > 0 else "flat", end=" | ")
print()
