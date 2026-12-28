"""given_rate.py NAME_PATTERN L|R|D RATE FROM TO [VALUES A PIECE]: rows of 2 to 400 values at a known rate. BACK=1: read backwards. Marks in CHECKS.txt."""
import sys, os, glob, numpy as np
from confirm import load, SR
f = sorted(glob.glob(sys.argv[1]))[0]; ch = sys.argv[2]; R, a, b = map(float, sys.argv[3:6]); W = int(sys.argv[6]) if len(sys.argv) > 6 else 2048
x = load(f, ch, a, b); F = np.fft.rfft(x-x.mean()); q = np.fft.rfftfreq(len(x), 1/SR); F[q > .5*R] = 0; F[q < 2] = 0; x = np.fft.irfft(F, len(x)); x = x[::-1] if os.environ.get("BACK") else x; ns = np.arange(2, 401)
def table(R):
    n = int((len(x)/SR)*R)-2; k = np.arange(n); g = np.arange(len(x)); p = max(np.arange(10)/10, key=lambda p: np.interp((k[:200000]+p)*SR/R, g, x).std()); v = np.interp((k+p)*SR/R, g, x); o = []
    for s in range(0, n-W+1, W//2):
        w = v[s:s+W]; w = w-w.mean(); z = np.zeros(len(ns))
        if w.std() > 1e-5:
            for i, n_ in enumerate(ns):
                N = W//n_
                if N >= 5: M = w[:N*n_].reshape(N, n_); z[i] = (N*M.mean(0).var()/M.var()-1)/(N-1)*N*np.sqrt(n_/2)
        o.append(z)
    return np.array(o), W/2/R
wrong = [table(R*e)[0] for e in (.957, .971, .984, .993, 1.007, 1.016, 1.029, 1.043)]; top = max(w.max() for w in wrong); Z, st = table(R); print(f"{f.split('/')[-1][:24]} {ch} rate {R}, {a:g} to {b:g} s, {len(Z)} pieces of {W}, backwards {bool(os.environ.get('BACK'))}: highest z at wrong rates {top:.1f}")
two = [ns[np.argsort(-z)[:2]] if z.max() > 0 else [] for z in Z]; hit = []
for j in range(len(Z)-1):
    for n in two[j]:
        for m in two[j+1]:
            if (n % m == 0 or m % n == 0) and Z[j][n-2] > top and Z[j+1][m-2] > top: hit.append((round(a+j*st, 1), int(n), round(float(Z[j][n-2]), 1), int(m), round(float(Z[j+1][m-2]), 1)))
print("   passes (second, n, z, next n, z):", hit[:12] or "none", len(hit)); i = np.unravel_index(np.argsort(-Z.ravel())[:5], Z.shape); print("   highest z:", [(round(a+j*st, 1), int(ns[k]), round(float(Z[j, k]), 1)) for j, k in zip(*i)])
for n in (4, 36): print(f"   n = {n}: median z {np.median(Z[:, n-2]):.2f}, highest {Z[:, n-2].max():.1f} at {a+Z[:, n-2].argmax()*st:.1f} s; wrong rates: medians {min(np.median(w[:, n-2]) for w in wrong):.2f} to {max(np.median(w[:, n-2]) for w in wrong):.2f}, highest {max(w[:, n-2].max() for w in wrong):.1f}")
