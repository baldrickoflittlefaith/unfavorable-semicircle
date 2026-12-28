"""repeated.py BASE TEXT BEFORE AFTER [utf16] [MARK]: BASE.bin/.npy from tofile.py. Finds every copy of TEXT (bytes within one step in height), reads BEFORE + len + AFTER characters round it from all copies together, even and odd copies apart."""
import sys, numpy as np; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from decode import law
from tofile import LO, L
def near(h, lo, text, tol, w=1):
    t = np.frombuffer(text, "u1").astype(int); ok = np.ones(len(h)-len(t)*w, bool)
    for k, c in enumerate(t): k *= w; ok &= np.abs(h[k:k+len(ok)]-L[(c-lo[k:k+len(ok)]) & 255]) < tol
    return np.flatnonzero(ok)
if __name__ == "__main__":
    X = np.load(sys.argv[1]+".npy", mmap_mode="r"); l = np.asarray(X[::2]); h = np.asarray(X[1::2]); lo = np.empty(len(l), int)
    for i in range(0, len(l), 65536): lo[i:i+65536] = LO[np.abs(l[i:i+65536, None]-L[LO]).argmin(1)] > 127
    w = 2 if "utf16" in sys.argv else 1; sys.argv = [a for a in sys.argv if a != "utf16"]; T = sys.argv[2].encode(); B, A = int(sys.argv[3]), int(sys.argv[4]); p = near(h, lo, T, 1.5, w); p = p[(p > B*w) & (p < len(h)-(A+len(T))*w)]; C = np.arange(32, 127); out = ["", "", ""]; rows = []
    for k in range(-B, len(T)+A):
        r = []
        for q in (p, p[::2], p[1::2]):
            e = h[q+k*w][:, None]-L[(C[None]-lo[q+k*w][:, None]) & 255]; s = -(np.minimum(e*e, 9)/(2*.25)).sum(0); o = s.argsort()[::-1]; r.append((chr(C[o[0]]), s[o[0]]-s[o[1]], chr(C[o[1]]), float(np.sqrt(np.minimum(e*e, 9)[:, o[0]].mean()))))
        good = r[1][0] == r[2][0] and min(r[1][1], r[2][1]) >= 10; out[0] += r[0][0]; out[1] += r[0][0] if good else "?"; rows.append(f"{k:4d} {r[0][0]} rms {r[0][3]:.2f} lead {r[0][1]:.0f} over {r[0][2]}")
    print(len(p), "copies; most likely:", repr(out[0])); print("read by the mark:  ", repr(out[1])); print("\n".join(rows) if len(sys.argv) > 5 else "")
