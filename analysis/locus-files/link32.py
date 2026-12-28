"""link32.py DIR A B: do the pointers and calls of soundtrack A (32-bit code) land in soundtrack B? See CHECKS.txt. python3 -I -B"""
import sys, numpy as np, scipy.fft as sf
D, a, b = sys.argv[1:4]; A, B = (np.fromfile(f"{D}/F{n}.bin", "u1").astype("i8") for n in (a, b)); n = len(B); pr = (B >= 32) & (B < 127); sh = lambda x: (x < 0x40) | ((x >= 0x80) & (x < 0xc0))
s = np.zeros(n, "f4"); s[1:-5] = (B[:-6] == 0) & pr[1:-5] & pr[2:-4] & pr[3:-3] & pr[4:-2]; f = np.zeros(n, "f4"); f[2:-1] = (np.abs(B[1:-2]-0xcc) <= 1) & (np.abs(B[:-3]-0xcc) <= 1) & (np.abs(B[2:-1]-0xcc) > 3)
def scan(v, s, name):
    v = np.unique(v); R = int(v.max())+1; N = sf.next_fast_len(R+2*n, real=True); c = sf.irfft(sf.rfft(np.bincount(v+n, minlength=N).astype("f4"))*np.conj(sf.rfft(s, N)), N)[:R+n]; k = int(c.argmax()); w = c[k]; c[max(0, k-16):k+17] = 0; j = int(c.argmax()); print(f"LOCUS {a} -> {b}, {name}: {len(v)} targets, {int(s.sum())} beginnings; best {k-n} (0x{k-n:x}) {w:.0f} hits; second {j-n} {c[j]:.0f}; mean {c.mean():.1f}, sd {c.std():.1f}")
q = [A[k:len(A)-6+k] for k in range(7)]; i = np.flatnonzero((np.abs(q[0]-0x68) <= 2) & sh(q[1]) & sh(q[2]) & sh(q[3]) & (q[4] <= 1)); v = q[1][i]+(q[2][i] << 8)+(q[3][i] << 16); scan(v[v > 1 << 20], s, "pointers to texts (place in memory of the second)")
i = np.flatnonzero((np.abs(q[0]-0xe8) <= 1) & sh(q[1]) & sh(q[2]) & sh(q[3]) & (q[4] <= 1)); v = i+5+q[1][i]+(q[2][i] << 8)+(q[3][i] << 16); scan(v[(v > 0) & (v < 12000000)], f, "calls to functions (distance)")
