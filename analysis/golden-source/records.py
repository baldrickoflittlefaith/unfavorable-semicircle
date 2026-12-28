"""records.py DIR : heads of event log records in the values of all runs. No text is read or printed."""
import sys, glob, numpy as np
D = sys.argv[1]
def heads(v, tol=6.):
    """42 42 0 0 | length (4) | number (8) | time (8, the last two 210 or 209 and 1); the number's upper bytes and the length's are 0"""
    v = np.nan_to_num(v, nan=99.); n = len(v)-24; i = np.arange(n); c = [(0, 42), (1, 42), (2, 0), (3, 0), (6, 0), (7, 0), (11, 0), (12, 0), (13, 0), (14, 0), (15, 0), (22, 210), (23, 1)]; e = np.sqrt(np.mean([np.minimum(np.abs(v[i+a]-b), 60)**2 for a, b in c], 0)); o = []
    for k in np.argsort(e):
        if e[k] > tol: break
        if all(abs(k-q) > 20 for q, _ in o): o.append((int(k), e[k]))
    return sorted(o)
if __name__ == "__main__":
    tot = good = same = 0
    for f in sorted(glob.glob(D+"/f_*.npz")):
        v = np.load(f)["v"]; h = heads(v); g = f[-9:-4]; print("run %s: %d heads" % (g, len(h)))
        for j, (k, e) in enumerate(h):
            L = v[k+4]+256*np.round(v[k+5]); nx = h[j+1][0]-k if j+1 < len(h) else -1; b = v[k-4]+256*np.round(v[k-3]) if k > 4 else np.nan; tot += nx > 0; good += nx > 0 and abs(L-nx) <= 6
            print("   at %6d (misfit %.1f): length %6.1f, next head after %5d, copy before it %6.1f; number %5.1f %5.1f %4.1f; time bytes %s" % (k, e, L, nx, b, v[k+8], v[k+9], v[k+10], " ".join("%.0f" % q for q in v[k+16:k+24])))
    print("heads with a next one in the run: %d; length read = distance within 6: %d" % (tot, good))
