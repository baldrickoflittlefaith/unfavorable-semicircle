"""one32.py DIR N STRETCH: address in memory of soundtrack N of a 32-bit program, from its own 4-byte pointers to beginnings of its texts. Each target once. python3 -I -B"""
import sys, numpy as np, scipy.fft as sf
D, n = sys.argv[1:3]; t = np.fromfile(f"{D}/F{n}.bin", "u1").astype("i8"); N0 = len(t); pr = (t >= 32) & (t < 127); s = np.zeros(N0, "f4"); s[1:-5] = (t[:-6] == 0) & pr[1:-5] & pr[2:-4] & pr[3:-3] & pr[4:-2] & pr[5:-1]
sh = lambda x: (x < 0x40) | ((x >= 0x80) & (x < 0xc0)); out = []
for al, nm in ((None, "after push 68"), (0, "4-byte tables")):
    q = [t[k:N0-5+k] for k in range(6)]
    if al is None: i = np.flatnonzero((np.abs(q[0]-0x68) <= 2) & sh(q[1]) & sh(q[2]) & (q[4] == 0)); v = q[1][i]+(q[2][i] << 8)+(q[3][i] << 16); hi = q[3][i]
    else: i = np.flatnonzero(sh(q[0]) & sh(q[1]) & (q[3] == 0)); v = q[0][i]+(q[1][i] << 8)+(q[2][i] << 16); hi = q[2][i]
    v = np.unique(v[(v > 1 << 20)]); N = sf.next_fast_len((1 << 24)+N0*2, real=True); c = sf.irfft(sf.rfft(np.bincount(v+N0, minlength=N).astype("f4"))*np.conj(sf.rfft(s, N)), N)[:(1 << 24)+N0]; mu, sd = c.mean(), c.std(); k = int(c.argmax()); b = c[k]; c[max(0, k-16):k+17] = 0; k2 = int(c.argmax()); print("LOCUS %s, %s: %d targets, %d beginnings; soundtrack begins at 0x%x, %.0f hits (%.1f sd); second 0x%x, %.0f hits (%.1f sd)" % (n, nm, len(v), s.sum(), k-N0, b, (b-mu)/sd, k2-N0, c[k2], (c[k2]-mu)/sd))
